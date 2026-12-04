# Design

## Context

See [proposal.md](proposal.md) for motivation. There is no application code yet: `build/compose.yaml` has no services and no stack is chosen (ADR 16). Constraints that shape the design:

- The brief requires separate deployable units, an event-sourced Ledger, typed model boundaries, and no LLM SDK import in the domain core.
- [domain-model.md](../../../docs/domain-model.md) defines two bounded contexts, Extraction (untrusted) and Ledger (deterministic), with an anti-corruption layer between them.
- The decisions below rely on ADRs that are `Proposed`. See [m1-decisions.md](../../../docs/adr/m1-decisions.md). **ADR 2 needs a group decision**, and the Posting Policy and rules below follow it until then.

## Goals / Non-Goals

**Goals:**
- Keep every posting decision reproducible from stored data.
- Keep the decisions most likely to change (ADR 2, ADR 5 and ADR 12) each behind one boundary.
- Make repair measurable and possible to switch off.

**Non-Goals:**
- Choosing provider, model, storage products or stack (ADRs 9, 11, 16).
- Numeric targets (ADR 7).
- CLI, GUI and MCP design.

## Decisions

### Pipeline

```
upload --> validate --> SHA-256 --> store image (fails: error, no Receipt)
                                        |
              one database transaction: exact-byte Duplicate?
              |                                          |
        yes (ING-05)                               no (ING-03)
   Receipt needs_review, reason            Receipt received
   duplicate, linked to original,          + ProcessingJob
   no ProcessingJob                                |
              |                                    |
           commit --> new receipt id,           commit --> 202 Accepted,
                      status needs_review                  status received
                                                   |
                                (transaction fails: error, nothing committed)
                                                   |
                                                   v  worker claims the ProcessingJob
              +------- worker --------+
              | extraction       [AI] |
              | schema validation     |
              | normalisation         |
              | Arithmetic Validation |<--+
              | extraction-repair     |---+  bounded [AI calls]
              | categorization   [AI] |
              +-----------+-----------+
                          v
                   Posting Policy           decides only (pure function)
                   /      |      \
           eligible for   |    Needs Review
           Auto-posted    |         |
                |  Provisionally    |
                |     Posted        |
                v         v         v
     +----- one atomic write -----+  status needs_review
     | posting Ledger Entry       |  Review Queue
     | + new Receipt Status       |
     +----------------------------+
       fails: nothing written, Receipt stays received,
       posting runs again (LED-04); after the Delivery
       Attempts are used up: needs_review, processing_failed (ING-06)
```

The upload request waits only for the image to be stored and for the Receipt and its ProcessingJob to commit together, not for the model (ING-03). An exact-byte Duplicate gets no ProcessingJob and is never processed (ING-05). The worker is a separate deployable unit. It runs the model calls and the deterministic validation in its own process, and hands the results to the application layer, which runs the Posting Policy and writes the outcome. **Alternative:** let the worker post directly. Rejected because untrusted output would reach the Ledger without the anti-corruption layer.

The PostgreSQL-backed queue, claim ownership, Delivery Attempts and how the Repair Limit survives redelivery are decided in the [asynchronous receipt processing ADR](../../../docs/adr/asynchronous-receipt-processing.md).

### Decision and status are separate

The Posting Policy returns a decision. Only the Ledger module changes a Receipt Status to `auto_posted`, `provisionally_posted` or `posted`, in the same atomic write as the posting Ledger Entry (INV-9, LED-03). A Receipt is therefore never `auto_posted` without its posting. A failed write leaves it `received`, and running posting again is safe because only one posting can be active (INV-7). **Alternative:** set the status first and post later. Rejected because a crash between the two writes breaks INV-9.

### Pure functions for rules and policy

Normalisation, Arithmetic Validation, choice of change, repair classification, the Posting Policy and Category Allocation take data in and return data, with no I/O. This makes each row of the ADR 2 and ADR 3 tables a test case. **Alternative:** rules inside worker steps. Rejected because they could not be tested without a model.

### Model calls behind two interfaces

An Extractor and a categorizer interface hide providers. Categorization is a separate LLM call behind the categorizer interface, not part of the Extractor. The VLM extractor and the Baseline implement the same Extractor, and each declares the Fields it extracts. Its raw output holds exactly the declared Fields and is validated at the boundary; deterministic code then completes it with Not Extracted for every other Field. Blind Extraction reuses the normal extraction request, which carries only the image, so it cannot leak a Rule Result. A Repair Attempt uses a separate, optional operation whose request names the violated rule or the Unreadable Field and has no field for any value. The Baseline does not support Repair Attempts. Details are in the [Shared Extractor Interface ADR](../../../docs/adr/shared-extractor-interface.md) (Proposed).

### Fields carry a state

Each Field holds printed text, a state, a normalised value and its source Extraction. The state is one of:

| State | Set by | Meaning | In arithmetic rules |
| --- | --- | --- | --- |
| read | extractor | A value was extracted | Its Amount |
| Not Printed | extractor | Not on the receipt | 0 only for the Fields VAL-08 lists; the subtotal, date and total follow their own rules |
| Unreadable | extractor | On the receipt, cannot be read | `uncheckable` |
| Not Extracted | deterministic code | The extractor does not extract this Field | `uncheckable`, like Unreadable |

**Alternative:** nullable values. Rejected because null merges the absent states, which lead to different outcomes. **Alternative for the Baseline:** mark Fields it does not extract as Unreadable. Rejected because it would describe the image wrongly and inflate `unreadable_line_amount`.

### Tax Treatment search

Arithmetic Validation tries the four treatments in a fixed order and records the first that satisfies the Subtotal Rule and Total Rule together. **Alternative:** test each rule separately. Rejected because B could pass with one treatment and C with another.

### Repair order and evidence

The brief's Repair Loop is the Repair Attempt. Blind Extractions are an optional first step. Both share one Repair Limit per Receipt; the first Extraction does not count (REP-02):

1. Blind Extractions, if switched on. Each one counts against the Repair Limit; there is no separate limit for them.
2. Search for one unique single-Field change among Candidate Values.
3. Repair Attempts, if switched on, with what is left of the Repair Limit. The rule for switching from Blind Extractions to Repair Attempts is open (async ADR); job redelivery does not reset the count (REP-11). Every repair call counts, also one that times out or fails schema validation; the tries of the first Extraction do not (REP-12, EXT-04).
4. Classify by comparison with the first Extraction.

A repair is classified by the evidence for what it changed (`two_rules`, `one_rule`, and so on), not by the step that produced the value. The step is stored separately as the repair source. A value from a Repair Attempt that two independent rules confirm can therefore be Auto-posted, and Auto-post Precision can be reported per source. That is what the hook asks for. **Alternative:** make every Repair Attempt value Provisionally Posted. Rejected because no repaired Receipt could then be Auto-posted in the "Repair Attempts only" arm, so the hook could not be measured.

The arithmetic results, not only `fail`, trigger repair. A Receipt that would already be eligible for Auto-posted, such as one with only an Unreadable unit price, is not repaired, which saves model calls.

### Review reasons

Existing glossary reasons are kept: `extraction_failed`, `schema_invalid`, `missing_total`, `arithmetic_failed`, `duplicate` and `no_category`. New proposed reasons: `arithmetic_uncheckable`, `unreadable_line_amount`, `line_rule_failed`, `missing_date`, `currency_conflict`, `total_out_of_range`, `inconsistent_separators`, `repaired_amount` and `risky_repair`. The glossary's list belongs to its Needs Review entry, so the team must approve the additions.

`missing_date` never changes the decision. It is stored in every decision record and shown as a review reason when the Receipt is in the Review Queue for another reason.

### Receipt Status

Adds `provisionally_posted` to the domain model's lifecycle (ADR 2, group decision). Each arrow into a posted status is one atomic write with the posting Ledger Entry:

```
received --(write fails: stays received)--+
   |                                      |
   +--> auto_posted                       |
   +--> provisionally_posted --> posted   |  (Reviewer confirms)
   |                         --> rejected |  (Reviewer rejects: reversal, no new posting)
   +--> needs_review ----------> posted   |  (Reviewer confirms)
                     ----------> rejected    (Reviewer rejects: no Ledger Entry)
```

The decision is made once, after repair, as the domain model requires. A Receipt leaves the Review Queue when it is confirmed or rejected. Only a Reviewer reverses a posting without replacing it, by rejecting a Provisionally Posted Receipt. An Agent cannot reverse a posting (LED-10).

### One posting with several Category Allocations (conflict 3)

If categories are per Line Item, a posting holds its Category Allocations as value objects. They replace the single `expense_category` of a Ledger Entry in the domain model:

```
+--------------------------+         +--------------------------+
| LedgerEntry              | 1  1..* | CategoryAllocation       |
|--------------------------|-------->|--------------------------|
| entry_id                 |         | expense_category         |
| kind: posting | reversal |         | amount : Amount          |
| amount : Amount (total)  |         | category_list_version    |
| receipt_date [0..1]      |         +--------------------------+
| posted_at, posted_by     |
| reverses_entry_id [0..1] |         sum(allocation amounts) = amount
+--------------------------+
```

A reversal copies the allocations of the posting it cancels. With one category per Receipt, a posting has exactly one allocation, which is the current domain model. The class diagram in `domain-model.md` is changed only after the team decides (task 1.3).

### Changing a posted Receipt (ADR 12)

Follows the team documents: a reversal and a new posting, only when the Correction changes what the active posting records (LED-09). The Correction, the corrected Receipt Fields, the reversal and the new posting are written in one database transaction. Every Ledger write for a Receipt (automatic posting, confirmation, Correction, rejection) locks that Receipt's row and checks its expected status, active posting and version, so a repeated or concurrent action cannot create a second active posting (LED-16). Only the Ledger module knows this. Other modules ask it to apply a Correction, so switching to amendments changes one module and the two matching requirements in `expense-ledger`. Details, including the 100 ILS to 110 ILS example, are in the [Event-Sourced Ledger ADR](../../../docs/adr/event-sourced-ledger.md) (Proposed).

### Who can decide (ADR 5)

The application layer receives an authenticated actor with a role and checks it on every confirm, reject and Correction. The specs do not say how authentication works. The proposed mechanism is a secret typed at confirmation. **Alternatives** are in ADR 5.

### Amounts

Integers in the smallest unit, as in the glossary. Each currency has a configured number of decimal places: 2 for ILS, and 0 for IDR until the team decides (ADR 6). Multiplication for Category Allocations uses integers with largest-remainder rounding.

## Risks / Trade-offs

- **The team rejects ADR 2, or conflicts 1, 3 or 4** → Settle them in task 1.2 before any code. The affected requirements are listed in the proposal's "Decisions still open" table.
- **The four Tax Treatments admit wrong Extractions** → Report precision per treatment and narrow the list if needed.
- **The rules were not measured as written** → Task 1.1 measures them on CORD validation labels before the group decides ADR 2.
- **Whole-rupiah rounding with exact comparison can fail a correct Receipt by 1** → Settle the smallest unit with the tolerance (conflict 5) in task 1.2.
- **The model confuses Not Printed and Unreadable** → Test with smudged-subtotal images; ADR 3 treats a change to Not Printed as `risky`.
- **Blind Extractions repeat the same mistake** → Agreement alone never applies a change.
- **A Repair Attempt fits its answer to the named rule** → The target is withheld, two independent rules are required, and precision is reported per repair source.
- **Provisionally Posted Receipts stay unreviewed** → Their total is shown in every report.
- **Undated Auto-posted Receipts are never queued** → Reports state the Undated count and total, and Undated postings are listed for a Reviewer.
- **A plausible but wrong date, default currency or category passes every rule** → Documented limits, each needing its own evaluation.

## Migration Plan

None. There is no existing data or deployment.
