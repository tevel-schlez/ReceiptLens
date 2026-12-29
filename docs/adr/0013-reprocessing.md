# ADR 13: Re-processing old Receipts when the model changes

| Field | Value |
| --- | --- |
| Status | Accepted |
| Date | 2026-12-29 |
| Author | Aviel Pertsovsky |
| Deciders | Whole team |
| Related | `EXT-07`, `POL-08`, `LED-01`, [ADR 12](0012-event-sourced-ledger.md), [ADR 17](0017-shared-extractor-interface.md), [m1-shared-context.md](m1-shared-context.md) |

Terms follow [glossary.md](../glossary.md).

## Question

Re-process old `Receipt`s automatically when the model or prompt changes?

## Context

ReceiptLens pins dated model snapshots and prompt versions for provenance (`EXT-07`, `POL-08`). The `Ledger` is append-only (`INV-4`): once a `Receipt` is `auto_posted` or `posted`, changing its posted `Amount` or `Expense Category` requires a `reversal` and a new `posting` (`Correction`, `INV-6`). Re-running a new model across historical `Receipt`s would incur API cost, risk rewriting books that a `Reviewer` already confirmed, and blur which model produced a historical decision.

## Decision

**No — never automatically re-process old `Receipt`s when the model or prompt changes.**

- Every `Extraction` stores its `model_id` (dated snapshot) and `prompt_version` (`EXT-07`); the `Decision Record` stores `policy_version` (`POL-08`).
- Existing `auto_posted`, `posted`, `rejected`, and `needs_review` `Receipt`s remain tied to the version that processed them.
- A new model or prompt applies only to newly uploaded `Receipt`s (and offline evaluation runs over `eval/` datasets).
- If a past `Receipt` genuinely needs a change, it goes through `Human Review` as a `Correction` (never a silent automatic overwrite).

## Alternatives Considered

| Option | Why Not Chosen |
| --- | --- |
| **Auto-reprocess all historical `Receipt`s on model upgrade** | High API cost, silent churn of the append-only `Ledger` (mass `reversal` + new `posting` entries), and risk of overriding human-confirmed (`posted`) decisions. |
| **Auto-reprocess only `needs_review` `Receipt`s** | Still unpredictable without explicit human opt-in, mixes model versions inside the active `Review Queue`, and hides whether a backlog cleared due to a better model vs. human review. |

## When to Switch

- Revisit only if a confirmed, systematic defect in a specific `model_id` / `prompt_version` requires an explicit, human-approved, dry-run-previewed backfill script restricted to `needs_review` (or flagged) `Receipt`s from that affected version, recorded as a new OpenSpec change — never automatic on deploy.

## Consequences

- **Positive:** Zero unexpected API cost on model upgrades; historical audit trail and `Ledger` stay stable and reproducible; human-confirmed (`posted`) `Receipt`s are never overwritten.
- **Negative:** Historical `needs_review` `Receipt`s do not automatically benefit from a better model unless reviewed manually or targeted by an explicit future migration.
