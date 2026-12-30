# ADR 19: Decomposition of the AI Component

*This was ADR 18 until 2026-12-30. The frozen evaluation contract on `19-m2-contract-freeze` links to another ADR 18, the threshold derivation, so this one got the next free number.*

| Field | Value |
| --- | --- |
| Status | Proposed |
| Date | 2026-12-30 |
| Author | Tevel Schlezinger ([#18](https://github.com/tevel-schlez/ReceiptLens/issues/18)); drafted by the agent |
| Deciders | Whole team |
| Approval | Tevel's positions. Stays Proposed until the whole team approves it. The parts under [Already accepted](#already-accepted) were approved with their own ADRs. |
| Related | [ADR 2](0002-arithmetic-rules-and-posting-outcomes.md), [ADR 3](0003-repairing-a-failed-receipt.md), [ADR 8](0008-expense-categories.md), [ADR 9](0009-provider-and-model.md), [ADR 10](0010-repair-limit.md), [ADR 17](0017-shared-extractor-interface.md) |

Terms follow [glossary.md](../glossary.md). The steps, contracts and degradation table are in [m2-decomposition.md](../m2-decomposition.md).

## Context

The M2 brief asks for an explicit decomposition of the AI component, split where the evidence or the verification changes. Several accepted ADRs already fix parts of it, but no ADR states the whole split or why Extraction is a single call.

- A Receipt has related values: Line Items, a subtotal, charges and a total. The arithmetic rules check them against each other.
- Model output is untrusted, and a check must not come from the model that it checks.
- Every further model call adds cost and latency.

## Decision

### Already accepted

- Extraction and categorization are separate model calls behind separate interfaces (ADR 17 §4).
- A Repair Attempt is its own operation. A Blind Extraction is a normal Extraction (ADR 17 §6, ADR 3).
- Normalisation, Arithmetic Validation, repair control and the Posting Policy never call a model (ADR 2, ADR 17 §4).

### Proposed here: Tevel's positions, pending team approval

1. The AI component has exactly three L steps: **Extraction**, **Repair Attempt** and **categorization**. Every other step is deterministic.
2. **Extraction is one call** that returns every Field. It is not split by Field or by region of the image.
3. **The VLM reads the image directly.** There is no mandatory OCR step before it.
4. A new L step is added only where the evidence or the verification changes, and only with its own contract, failure policy and tests.

Extraction and Repair Attempts are implemented this way and tested offline. Categorization ([PR #29](https://github.com/tevel-schlez/ReceiptLens/pull/29), Roni) is connected to the evaluation pipeline and tested offline too. No live model has been called, so nothing measured supports this decision yet.

## Alternatives Considered

**Documented earlier**, with the reasons in the linked records:

| Option | Recorded in |
| --- | --- |
| Extraction and repair as one operation with optional feedback | [ADR 17](0017-shared-extractor-interface.md#alternatives-considered) |
| Normalising amounts inside the extractor | [ADR 17](0017-shared-extractor-interface.md#alternatives-considered) |
| Repair that shows the model the numbers | [ADR 3](0003-repairing-a-failed-receipt.md#alternatives-considered) |
| Retries inside the extractor | [Retry and Fallback Policy §9](../retry-fallback-policy.md#9-alternatives-considered) (Proposed) |

**Proposed by the agent on 2026-12-30, and rejected by Tevel on the same day.** There is no record that the team considered them. None has been measured.

| Option | Advantage | Why not preferred |
| --- | --- | --- |
| One call returns the Fields and the Expense Category | One call fewer | They are different tasks and need different validation |
| Several Extraction calls, for example Line Items and totals separately | Each part can be measured and improved alone | Unnecessary calls, and results that can be inconsistent with each other |
| OCR first, then an LLM that structures the text | The text can be checked against the OCR output, which gives a grounding check | An additional source of errors, and more complexity |

## Rationale

- **One direct Extraction call:** all Fields share the same evidence and the same validation, so a split adds cost without a new check.
- **Separate Repair Attempt:** only this step gets a trigger. Its own request type makes it impossible to pass the target value.
- **Separate categorization:** its answer comes from world knowledge and is checked against a closed list, so it can use another model and be evaluated alone.

## Consequences

**Positive**

- A failure can be traced to one step, and each step can be tested and measured alone.
- The deterministic steps are tested without a model.
- A category error cannot change an Amount.

**Negative**

- One schema failure discards every Field of that call.
- A successfully processed Receipt that needs both VLM Extraction and LLM categorization takes at least two model calls. Retry, Fallback and repair add more. A Receipt whose Extraction fails, or an exact Duplicate, does not follow this minimum.
- Categorization sees only extracted text, so an Extraction error can lead to a wrong category.
- Grounding is not checked at run time, and Arithmetic Validation does not replace that check ([m2-decomposition.md §3](../m2-decomposition.md#postconditions-of-l1-and-l2)).

## Switching Conditions

Each condition is a reason to reconsider, not a decision. They are to be measured on `dev` against the [evaluation contract](../../eval/contract.yaml), which is frozen as version 1.0.0. None of these comparisons has been made.

| Reconsider | When | Measured with |
| --- | --- | --- |
| One Extraction call → several calls | Total Exact Match or Field-level F1 misses its Must threshold, and the errors are concentrated in one group of Fields, such as Line Items | F1 per Field, and the failure analysis |
| No OCR step → an OCR step | Values that are not printed on the image are a leading cause of wrong totals | Failure analysis of wrong totals |
| Separate categorization → one combined call | Cost or latency per Receipt exceeds its budget because of categorization, and a paired comparison shows no loss beyond the contract's non-regression limits | Cost and latency per step, paired `dev` runs |

The conditions for the repair steps are in [ADR 3](0003-repairing-a-failed-receipt.md#switching-conditions), and those for schema failures in [ADR 17](0017-shared-extractor-interface.md#switching-conditions).

"Concentrated" and "leading cause" have no agreed number. The team has to write one down before it sees the results.

## Open points

- Whole-team approval of this ADR.
- The numbers for the switching conditions.
- Whether the missing grounding check is acceptable for M2.
