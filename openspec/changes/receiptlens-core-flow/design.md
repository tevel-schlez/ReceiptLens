# Design

## Context

See [proposal.md](proposal.md) for motivation. The repository has the deterministic core, the Extractor interface and the evaluation harness ([PR #21](https://github.com/tevel-schlez/ReceiptLens/pull/21)), in Python ([ADR 16](../../../docs/adr/0016-technology-stack.md), accepted). There is no application API, worker or web front end yet, and `build/compose.yaml` has no services. Constraints that shape the design:

- The brief requires separate deployable units, an event-sourced Ledger, typed model boundaries, and no LLM SDK import in the domain core.
- [domain-model.md](../../../docs/domain-model.md) defines two bounded contexts, Extraction (untrusted) and Ledger (deterministic), with an anti-corruption layer between them.
- The decisions below follow the ADRs in the [ADR index](../../../docs/adr/README.md). ADR 2 (two posting outcomes, exact comparison) and ADR 8 (one Expense Category per Receipt) were decided by the group on 2026-12-05, and ADR 1 was not adopted. ADR 6 was accepted on 2026-12-25, and ADR 3, ADR 4, ADR 5, ADR 12 and the four additions to ADR 2 on 2026-12-26. ADR 14 (what reaches a model provider, and image retention) and ADR 15 (same receipt photographed twice), proposed by Roni, were accepted by the group on 2026-12-26 and recorded on 2026-12-28. Each requirement that still depends on an open decision names its owner.

## Goals / Non-Goals

**Goals:**
- Keep every posting decision reproducible from stored data.
- Keep the decision most likely to change (ADR 12) and the authorization of Reviewer actions (ADR 5, accepted) each behind one boundary.
- Make repair measurable and possible to switch off.

**Non-Goals:**
- Choosing provider, model, storage products or stack (ADRs 9, 11, 16).
- Numeric targets (ADR 7). The latency and cost requirements (ING-11, EXT-10) point to the budget in `eval/contract.yaml` and do not repeat its numbers.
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
                   /                \
           eligible for          Needs Review
           Auto-posted                |
                |                     |
                v                     v
     +----- one atomic write -----+  status needs_review
     | posting Ledger Entry       |  Review Queue
     | + new Receipt Status       |
     +----------------------------+
       fails: nothing written, Receipt stays received,
       posting runs again (LED-04); after the Delivery
       Attempts are used up: needs_review, processing_failed (ING-06)
```

The upload request waits only for the image to be stored and for the Receipt and its ProcessingJob to commit together, not for the model (ING-03). An exact-byte Duplicate gets no ProcessingJob and is never processed (ING-05). The worker is a separate deployable unit. It runs the model calls and the deterministic validation in its own process, and hands the results to the application layer, which runs the Posting Policy and writes the outcome. **Alternative:** let the worker post directly. Rejected because untrusted output would reach the Ledger without the anti-corruption layer.

The PostgreSQL-backed queue, claim ownership, Delivery Attempts and how the Repair Limit survives redelivery are decided in the [asynchronous receipt processing ADR](../../../docs/adr/0011-asynchronous-receipt-processing.md).

### Decision and status are separate

The Posting Policy returns a decision. Only the Ledger module changes a Receipt Status to `auto_posted` or `posted`, in the same atomic write as the posting Ledger Entry (INV-9, LED-03). A Receipt is therefore never `auto_posted` without its posting. A failed write leaves it `received`, and running posting again is safe because only one posting can be active (INV-7). **Alternative:** set the status first and post later. Rejected because a crash between the two writes breaks INV-9.

### Pure functions for rules and policy

Normalisation, Arithmetic Validation, choice of change, repair classification and the Posting Policy take data in and return data, with no I/O. This makes each row of the ADR 2 and ADR 3 tables a test case. **Alternative:** rules inside worker steps. Rejected because they could not be tested without a model.

### Model calls behind two interfaces

An Extractor and a categorizer interface hide providers. Categorization is a separate LLM call behind the categorizer interface, not part of the Extractor. The VLM extractor and the Baseline implement the same Extractor, and each declares the Fields it extracts. Its raw output holds exactly the declared Fields and is validated at the boundary; deterministic code then completes it with Not Extracted for every other Field. Blind Extraction reuses the normal extraction request, which carries only the image, so it cannot leak a Rule Result. A Repair Attempt uses a separate, optional operation whose request names the violated rule or the Unreadable Field and has no field for any value. The Baseline does not support Repair Attempts. Details are in the [Shared Extractor Interface ADR](../../../docs/adr/0017-shared-extractor-interface.md) (Accepted).

### Fields carry a state

Each Field holds printed text, a state, a normalised value and its source Extraction. The state is one of:

| State | Set by | Meaning | In arithmetic rules |
| --- | --- | --- | --- |
| read | extractor | A value was extracted | Its Amount. `uncheckable` if the Receipt has no currency (VAL-03; Shay's decision of 2026-12-25, approved by the group later) |
| Not Printed | extractor | Not on the receipt | 0 only for the Fields VAL-08 lists; the subtotal, date and total follow their own rules |
| Unreadable | extractor, or deterministic code when the printed text cannot be normalised | On the receipt, cannot be read or normalised | `uncheckable` |
| Not Extracted | deterministic code | The extractor does not extract this Field | `uncheckable`, like Unreadable |

**Alternative:** nullable values. Rejected because null merges the absent states, which lead to different outcomes. **Alternative for the Baseline:** mark Fields it does not extract as Unreadable. Rejected because it would describe the image wrongly and inflate `unreadable_line_amount`.

### Tax Treatment search

Arithmetic Validation tries the four treatments in a fixed order and records the first that satisfies the Subtotal Rule and Total Rule together. **Alternative:** test each rule separately. Rejected because B could pass with one treatment and C with another.

### A subtotal without Line Items

When the receipt prints a subtotal but no Line Items, the Subtotal Rule gives `uncheckable`, so the Receipt Needs Review (VAL-11). This is Shay's decision of 2026-12-25, approved by the group on 2026-12-26. **Alternative:** `not_applicable`, as for other values that the receipt does not print (VAL-07). Rejected because the Receipt could then be Auto-posted only because its subtotal and total agree.

### Neither a subtotal nor Line Items

When the receipt prints neither, the Total Rule has nothing to compare the total with. It gives `not_applicable`, and the Receipt Needs Review with `arithmetic_not_applicable` (VAL-12, POL-04). Repair does not start for it (REP-01). This is Shay's decision of 2026-12-25, approved by the group on 2026-12-26. **Alternative:** `uncheckable`, which needs no new review reason. Rejected because the general wording of VAL-07 gives `not_applicable` when the receipt does not print what a rule needs.

### Repair order and evidence

The brief's Repair Loop is the Repair Attempt. Blind Extractions are an optional first step. Both share one Repair Limit per Receipt; the first Extraction does not count (REP-02):

1. Blind Extractions, if switched on. Each one counts against the Repair Limit; there is no separate limit for them. None are made with the deterministic Baseline (REP-03).
2. Search for one unique single-Field change among Candidate Values.
3. Repair Attempts, if switched on, with what is left of the Repair Limit. The rule for switching from Blind Extractions to Repair Attempts is open (async ADR); job redelivery does not reset the count (REP-11). Every repair call counts, also one that times out or fails schema validation; the tries of the first Extraction do not (REP-12, EXT-04). A failed repair call leaves the current extraction result and Rule Results unchanged (REP-12). Among violated rules, a Repair Attempt names the Line Rule first, by lowest line index, then the Subtotal Rule, then the Total Rule (REP-06). An Unreadable Field takes the place of the rule it blocks (REP-14), and REP-15 says when a Repair Attempt is accepted. The order, the outcome of a failed repair call and the exclusion of the Baseline were approved by the whole team on 2026-12-30 (ADR 17, questions 2, 3 and 5).
4. Classify by comparison with the first Extraction.

A repair is classified by the evidence for what it changed (`two_rules`, `one_rule`, and so on), not by the step that produced the value. The step is stored separately as the repair source. A value from a Repair Attempt that two independent rules confirm can therefore be Auto-posted, and Auto-post Precision can be reported per source. That is what the hook asks for. **Alternative:** send every Receipt with a Repair Attempt value to Needs Review. Rejected because no repaired Receipt could then be Auto-posted in the "Repair Attempts only" arm, so the hook could not be measured.

The arithmetic results, not only `fail`, trigger repair. A Receipt that would already be eligible for Auto-posted, such as one with only an Unreadable unit price, is not repaired, which saves model calls.

### Review reasons

The full list is in the glossary's Needs Review entry, one reason for each failed Auto-posted condition (AP-1 to AP-8), plus `duplicate`, `processing_failed` and `missing_date`. The group adopted it on 2026-12-05. The conditions that ADR 2 first proposed for a third outcome (`line_rule_failed`, `repaired_amount`, `inconsistent_separators` and `no_category`) are Needs Review reasons (POL-06).

On 2026-12-25 the group agreed that a recognised currency we do not support Needs Review (ADR 6). Shay added one reason to the list for it, `unsupported_currency` (AP-6). Shay also decided that it is not only an internal code: the user is told that the printed currency is not supported (REV-02, POL-05). The group approved that part later (exact date not recorded).

On the same day Shay added `arithmetic_not_applicable` (AP-3), so that a Receipt cannot be Auto-posted without a Total Rule that gives `pass`. The group approved it on 2026-12-26.

`missing_date` never changes the decision. Every decision record says whether a valid date was found. `missing_date` is a review reason only when the Receipt is in the Review Queue for another reason.

### Receipt Status

The lifecycle of the domain model (§3), with two outcomes (ADR 2). Each arrow into a posted status is one atomic write with the posting Ledger Entry:

```
received --(write fails: stays received)--+
   |                                      |
   +--> auto_posted                       |
   +--> needs_review --> posted           |  (Reviewer confirms)
                     --> rejected            (Reviewer rejects: no Ledger Entry)
```

The decision is made once, after repair, as the domain model requires. A Receipt leaves the Review Queue when it is confirmed or rejected. A Receipt in the Review Queue has no posting, so rejecting it appends nothing to the Ledger. A reversal is appended only as part of a Correction, and an Agent cannot reverse a posting (LED-10).

### One Expense Category per Receipt (ADR 8)

A posting holds the single `expense_category` of its Receipt and the category list version, as in the domain model's class diagram (LED-05, LED-07). A reversal copies the total, currency and category of the posting it cancels. A mixed Receipt gets the category whose items have the highest sum of line amounts (CAT-06), so the categorizer receives line amounts as data; its output is only the category (CAT-04). **Alternative:** a category per Line Item with the total split between categories (ADR 1). Not adopted by the group on 2026-12-05: sharing out tax, service charge and discounts needs extra code and rounding, and labelling every Line Item costs more.

### Changing a posted Receipt (ADR 12)

Follows the team documents: a reversal and a new posting, only when the Correction changes what the active posting records (LED-09). The Correction, the corrected Receipt Fields, the reversal and the new posting are written in one database transaction. Every Ledger write for a Receipt (automatic posting, confirmation, Correction, rejection) locks that Receipt's row and checks its expected status, active posting and version, so a repeated or concurrent action cannot create a second active posting (LED-16). Only the Ledger module knows this. Other modules ask it to apply a Correction, so switching to amendments changes one module and the two matching requirements in `expense-ledger`. Details, including the 100 ILS to 110 ILS example, are in the [Event-Sourced Ledger ADR](../../../docs/adr/0012-event-sourced-ledger.md) (Accepted).

### Who can decide (ADR 5)

A Reviewer confirms, rejects and applies a Correction only in the GUI, logged in with their own user account. The CLI and MCP do not offer these actions. The application layer receives an authenticated actor with a role and checks it on every confirm, reject and Correction, because the GUI alone is not the protection (REV-07). It accepts only a GUI login session for them: a Personal CLI Token names a Reviewer in the CLI, but is refused here ([cli design](../cli/design.md#the-tokens)). The login is enough: the password is not asked again for each action. The group approved this with ADR 5, accepted on 2026-12-26. **Alternatives** are in ADR 5.

### Amounts

Integers in the smallest unit, as in the glossary. Each currency has a configured number of decimal places: 2 for ILS, and 0 for IDR, rounded half up (ADR 6, decided 2026-12-25). The Line Rule rounds its calculated amount the same way before the exact comparison (VAL-10).

### What reaches a model provider, and image retention (ADR 14)

A model request carries only what the call needs: the image re-encoded without its metadata, the versioned prompt, and the rule and Field names of a Repair Attempt or the categorizer input of CAT-04 (EXT-08). Identifiers, people, Corrections, Ledger data and other Receipts never leave the system. Re-encoding happens only on the way out; the stored image keeps its uploaded bytes, so the content hash and Duplicate detection are unaffected. Only a provider and model whose terms ADR 14 records, with no training on inputs, may be configured (EXT-09). The provider is chosen in ADR 9, which then adds its terms to ADR 14.

The stored image is deleted a fixed, configured period after the Receipt first reaches `auto_posted`, `posted` or `rejected` (ING-10). The period is 90 days ([ADR 14](../../../docs/adr/0014-image-retention-and-privacy.md), accepted). A Receipt in the Review Queue keeps its image, because a Reviewer needs it to decide. Every Receipt has its own stored copy, so deleting the image of an original leaves the image of its Duplicate. The content hash, Fields, Extractions, Corrections and Ledger Entries stay, so the Ledger remains auditable from its stored data and a re-upload of the same bytes is still a Duplicate.

**Alternative:** keep every image as long as its Receipt. Rejected because a receipt photo can show personal data, such as a name or part of a card number, and the Ledger does not need the photo once the Receipt is decided. **Alternative:** redact printed personal data before a model call. Rejected for now: it needs an OCR pass before Extraction, it changes what the model reads, so a mask can hide a Field, and whether it found everything is hard to verify. **Condition for switching:** redaction is reconsidered when ReceiptLens processes real users' receipts rather than CORD v2, or when a provider's recorded terms allow it to keep inputs.

### Same receipt photographed twice (ADR 15)

Accepted by the group ([ADR 15](../../../docs/adr/0015-duplicate-receipts.md)).

Only an exact match of the SHA-256 hash of the image bytes makes a Receipt a Duplicate (ING-05). Two photos of one paper receipt are two Receipts, and the system gives no warning when their Fields match. A Reviewer who notices it can reject one of them while that Receipt Needs Review (REV-06). When both are already posted, whether one can be rejected stays open in [ADR 12](../../../docs/adr/0012-event-sourced-ledger.md#open-questions), question 2.

**Alternative:** a perceptual hash that matches similar-looking images. Rejected because two receipts from the same Merchant look alike, so a false match would hide a real expense, and the threshold would need its own labelled evaluation. **Alternative:** a warning when Merchant, total and date match an earlier Receipt. Rejected because repeated purchases from the same Merchant produce the same Fields, it would add a review reason without a measured need, and the date is often Not Printed or Unreadable (ADR 4). **Condition for switching:** re-photographed receipts appear in the team's labelled receipts or in Reviewer rejections.

## Risks / Trade-offs

- **The four Tax Treatments admit wrong Extractions** → Report precision per treatment and narrow the list if needed.
- **Exact comparison fails a correct Receipt that rounds without printing a rounding line** → Measured: 2 of 100 CORD dev receipts (`domain-model.md` §10). They Need Review, which the group accepted.
- **Whole-rupiah rounding with exact comparison can fail a correct Receipt by 1** → Accepted in ADR 6 (2026-12-25): 5 of 600 CORD `dev` receipts have a meaningful fraction, and 2 decimal places changed none of their results.
- **The model confuses Not Printed and Unreadable** → Test with smudged-subtotal images; a repair that changes a read Field to Not Printed is not accepted (REP-15), and one that changes an Unreadable Field to Not Printed is `risky` (REP-08).
- **Blind Extractions repeat the same mistake** → Agreement alone never applies a change.
- **A Repair Attempt fits its answer to the named rule** → The target is withheld, two independent rules are required, and precision is reported per repair source.
- **Two outcomes make the Review Queue larger** → Accepted by the group: Auto-post Precision then counts only Receipts no human looked at. Auto-post Coverage measures the cost.
- **A mixed Receipt is posted under one category** → Documented limit; the highest-sum rule makes it predictable and the same for labellers.
- **Undated Auto-posted Receipts are never queued** → Reports state the Undated count and total, and Undated postings are listed for a Reviewer.
- **A plausible but wrong date, default currency or category passes every rule** → Documented limits, each needing its own evaluation.
- **After the image retention period, a Reviewer cannot check a posted Receipt against its photo** → Corrections remain possible from the stored Fields and Extractions; the period is 90 days (ADR 14).
- **Personal data printed on a receipt reaches the model provider** → Only metadata is removed. The provider's terms must exclude training on inputs (EXT-09); redaction is deferred with a switching condition (ADR 14).
- **The same paper receipt photographed twice is posted twice** → Documented limit (ADR 15); the Reviewer rejects one of them.

## Migration Plan

None. There is no existing data or deployment.
