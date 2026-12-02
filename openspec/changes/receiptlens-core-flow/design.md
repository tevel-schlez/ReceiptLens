# Design

## Context

See [proposal.md](proposal.md) for motivation. There is no application code yet: `build/compose.yaml` has no services and no stack is chosen (ADR 16). Constraints that shape the design:

- The brief requires separate deployable units, an event-sourced Ledger, typed model boundaries, and no LLM SDK import in the domain core.
- [domain-model.md](../../../docs/domain-model.md) defines two bounded contexts, Extraction (untrusted) and Ledger (deterministic), with an anti-corruption layer between them.
- The decisions below rely on ADRs that are `Proposed`. See [m1-decisions.md](../../../docs/adr/m1-decisions.md).

## Goals / Non-Goals

**Goals:**
- Keep every posting decision reproducible from stored data.
- Keep the decisions most likely to change (ADR 5 and ADR 12) each behind one boundary.
- Make repair measurable and possible to switch off.

**Non-Goals:**
- Choosing provider, model, storage products or stack (ADRs 9, 11, 16).
- Numeric targets (ADR 7).
- CLI, GUI and MCP design.

## Decisions

### Pipeline

```
upload -> object store -> job queue
                             |
                             v
              +------- worker --------+
              | extraction       [AI] |
              | schema validation     |
              | normalisation         |
              | Arithmetic Validation |<--+
              | extraction-repair     |---+  bounded [AI calls]
              | categorization   [AI] |
              +-----------+-----------+
                          v
                    Posting Policy
                    /      |      \
            Auto-posted    |    Needs Review
                 |  Provisionally   |
                 |     Posted       |
                 v         v        v
               Ledger  Ledger +   Review Queue
                       Review Queue
```

The worker produces results and the domain core decides. **Alternative:** let the worker post directly. Rejected because untrusted output would reach the Ledger without the anti-corruption layer.

### Pure functions for rules and policy

Normalisation, Arithmetic Validation, choice of fix, repair classification, the Posting Policy and Category Allocation take data in and return data, with no I/O. This makes each row of the ADR 2 and ADR 3 tables a test case. **Alternative:** rules inside worker steps. Rejected because they could not be tested without a model.

### Model calls behind two interfaces

An Extractor and a categorizer interface hide providers. The VLM extractor and the Baseline implement the same Extractor. Blind Extraction reuses the normal extraction request, so it cannot leak a Rule Result. A Repair Attempt uses a separate request type that has no field for a target value.

### Fields carry a state

Each Field holds printed text, a state (read, Not Printed or Unreadable), a normalised value and its source Extraction. **Alternative:** nullable values. Rejected because null merges the two absent states, which lead to different outcomes.

### Tax Treatment search

Arithmetic Validation tries the four treatments in a fixed order and records the first that satisfies the Subtotal Rule and Total Rule together. **Alternative:** test each rule separately. Rejected because B could pass with one treatment and C with another.

### Repair order

1. Blind Extractions.
2. Search for one unique single-Field fix.
3. Repair Attempts up to the Repair Limit.
4. Classify by comparison with the first Extraction.

The arithmetic outcome, not only `fail`, triggers repair. A Receipt that would already be Auto-posted, such as one with only an Unreadable unit price, is not repaired, which saves model calls.

### Review reasons

Existing glossary reasons are kept: `extraction_failed`, `schema_invalid`, `missing_total`, `arithmetic_failed`, `duplicate` and `no_category`. New proposed reasons: `arithmetic_uncheckable`, `unreadable_line_amount`, `line_rule_failed`, `missing_date`, `currency_conflict`, `total_out_of_range`, `inconsistent_separators`, `repaired_amount` and `risky_repair`. The glossary's list belongs to its Needs Review entry, so the team must approve the additions.

### Receipt Status

Adds `provisionally_posted` to the domain model's lifecycle:

```
received --> auto_posted
received --> provisionally_posted --> posted | rejected
received --> needs_review ----------> posted | rejected
```

The decision is made once, after repair, as the domain model requires.

### Changing a posted Receipt (ADR 12)

Follows the team documents: a reversal and a new posting in one transaction. Only the Ledger module knows this. Other modules ask it to apply a Correction, so switching to amendments changes one module and the two matching requirements in `expense-ledger`.

### Who can decide (ADR 5)

The application layer receives an authenticated actor with a role and checks it on every confirm, reject and Correction. The specs do not say how authentication works. The proposed mechanism is a secret typed at confirmation. **Alternatives** are in ADR 5.

### Amounts

Integers in the smallest unit, as in the glossary. Multiplication for Category Allocations uses integers with largest-remainder rounding.

## Risks / Trade-offs

- **The team rejects conflicts 1, 3 or 4** → Settle them in task 1.1 before any code. The affected requirements are isolated in `posting-policy`, `expense-categorization`, `expense-ledger` and `receipt-validation`.
- **The four Tax Treatments admit wrong Extractions** → Report precision per treatment and narrow the list if needed.
- **The rules were not measured as written** → Task 2.1 measures them on CORD validation labels first.
- **Whole-rupiah rounding with exact comparison can fail a correct Receipt by 1** → Settle the smallest unit with the tolerance (conflict 5) in task 1.1.
- **The model confuses Not Printed and Unreadable** → Test with smudged-subtotal images; ADR 3 treats a change to Not Printed as `risky`.
- **Blind Extractions repeat the same mistake** → Agreement alone never applies a fix.
- **Provisionally Posted Receipts stay unreviewed** → Their total is shown in every report.
- **A plausible but wrong date, default currency or category passes every rule** → Documented limits, each needing its own evaluation.

## Migration Plan

None. There is no existing data or deployment.
