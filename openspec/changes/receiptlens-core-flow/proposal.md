# Proposal

## Why

ReceiptLens must turn receipt photos into an auditable Ledger in which every posted number either satisfies the receipt's own arithmetic or was confirmed by a human. M1 needs this stated as testable requirements, including a measurable definition of Auto-posted, before implementation starts.

**Status: preliminary.** The requirements follow [m1-decisions.md](../../../docs/adr/m1-decisions.md). Its ADRs are `Proposed`, not accepted by the team.

## What Changes

- Add the core flow from receipt upload to a posted, reviewable Ledger.
- Define the arithmetic rules, their four Rule Results, and how Amounts are normalised.
- Define three posting outcomes: Auto-posted, Provisionally Posted and Needs Review.
- Define a bounded repair process that starts with Blind Extractions.
- Define per-item Expense Categories and Category Allocations.
- Define who can confirm a Receipt and how posted Receipts are changed.

Numeric targets for quality, cost and latency are **not** included (ADR 7, pending).

## Capabilities

### New Capabilities

- `receipt-ingestion`: upload, image storage, receipt status and Duplicate detection
- `receipt-extraction`: reading Fields from an image into typed, untrusted output
- `receipt-validation`: amount, currency and date normalisation, and Arithmetic Validation
- `extraction-repair`: bounded repair of a Receipt that does not pass Arithmetic Validation
- `expense-categorization`: one Expense Category per Line Item from a closed list
- `posting-policy`: deciding the posting outcome, its review reasons, and how it is measured
- `human-review`: the Review Queue, Corrections, confirmation and rejection
- `expense-ledger`: postings, Category Allocations, history, queries and exports

### Modified Capabilities

None. No specs exist yet.

### AI boundary and scope

| Capability | AI? | Out of scope |
| --- | --- | --- |
| `receipt-ingestion` | No | Email or bank import, PDF, several receipts in one photo, matching two photos of one receipt |
| `receipt-extraction` | **Yes** (VLM) | Inferring missing values, fine-tuning, handwriting |
| `receipt-validation` | No | Currency conversion, tax-law checks, fraud detection, currencies with three decimal places |
| `extraction-repair` | **Only** the model calls; triggers, limits, choice of fix and outcome are deterministic | Applying a calculated value, unbounded attempts, sources outside the image |
| `expense-categorization` | **Yes** (LLM); checks and fallback are deterministic | User-made categories, learning per user, any effect on Amounts |
| `posting-policy` | No | LLM judge or model confidence in the decision |
| `human-review` | No | Multi-step approval, assignment, AI-suggested Corrections, bulk confirm |
| `expense-ledger` | No | Double-entry accounting, reimbursement, tax filing, accounting-tool sync, several ledgers |

### Left for later changes

`model-gateway`, `application-api`, `cli`, `web-gui`, `agent-tools` and `extraction-evaluation`.

## Impact

- **Team documents:** these requirements conflict with parts of `docs/glossary.md` and `docs/domain-model.md`. The conflicts and the position used here are listed in [m1-decisions.md](../../../docs/adr/m1-decisions.md#conflicts-with-the-team-documents). Conflicts 1 (outcomes), 3 (categories) and 4 (rules) change the core of the domain model.
- **Glossary:** 22 proposed entries are added; existing entries are unchanged.
- **Code:** none exists yet. New backend domain core, extraction worker, object store, queue and Ledger persistence.
- **External:** a VLM and an LLM provider, not chosen yet (ADR 9).
- **M1 gap:** the dataset split and draft thresholds are M1 deliverables and are not covered here.
