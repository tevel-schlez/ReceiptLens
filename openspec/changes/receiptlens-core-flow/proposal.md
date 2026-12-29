# Proposal

## Why

ReceiptLens must turn receipt photos into an auditable Ledger in which every posted number either satisfies the receipt's own arithmetic or was confirmed by a human. M1 needs this stated as testable requirements, including a measurable definition of Auto-posted, before implementation starts. The project brief is the [P1 ReceiptLens topic](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm) in the course repository.

**Status: preliminary.** The requirements follow the ADRs in the [ADR index](../../../docs/adr/README.md). The group decided on 2026-12-05: ADR 2 is decided (two posting outcomes, exact comparison), ADR 1 is not adopted, and ADR 8 gives each Receipt one Expense Category from a closed list. ADR 6 was accepted on 2026-12-25, and ADR 3, ADR 4, ADR 5, ADR 12 and the four additions to ADR 2 on 2026-12-26.

## What Changes

- Add the core flow from receipt upload to a posted, reviewable Ledger.
- Define the arithmetic rules, their four Rule Results, and how Amounts are normalised (ADR 2, decided).
- Define two posting outcomes: Auto-posted and Needs Review, with one review reason for each failed Auto-posted condition (ADR 2, decided).
- Define the brief's bounded Repair Loop, a Repair Attempt that names the violated rule, with Blind Extractions as an additional step that is measured separately.
- Classify every repair by its evidence, not by the step that produced it, so repaired Receipts can be Auto-posted and the hook can be measured.
- Define one Expense Category per Receipt from a closed list (ADR 8, decided).
- Define who can confirm a Receipt and how posted Receipts are changed.
- Write every Receipt Status change and its Ledger Entry in one atomic write (INV-9).

Numeric targets for quality, cost and latency are kept out of the behavioral specs and defined as draft contracts in [ADR 7](../../../docs/adr/0007-dataset-split-and-thresholds.md) and [eval/contract.yaml](../../../eval/contract.yaml).

## Capabilities

### New Capabilities

- `receipt-ingestion` (ING): upload, image storage, receipt status and Duplicate detection
- `receipt-extraction` (EXT): reading Fields from an image into typed, untrusted output
- `receipt-validation` (VAL): amount, currency and date normalisation, and Arithmetic Validation
- `extraction-repair` (REP): bounded repair of a Receipt that does not pass Arithmetic Validation
- `expense-categorization` (CAT): one Expense Category per Receipt from a closed list
- `posting-policy` (POL): deciding the posting outcome, its review reasons, and how it is measured
- `human-review` (REV): the Review Queue, Corrections, confirmation and rejection
- `expense-ledger` (LED): postings, history, queries and exports

### Modified Capabilities

None. No specs exist yet.

### Requirement IDs and types

Every requirement has a stable ID in its header, such as `VAL-02`, made of the capability prefix above and a number. IDs are not reused. `docs/verifiability.md` (#4) maps claims to these IDs.

Every requirement also has a type:

| Type | Meaning | Example |
| --- | --- | --- |
| functional | What the system does | VAL-02 Amount normalisation |
| quality attribute | How well it does it, with the attribute named | LED-15 Safe CSV export (security) |
| constraint | A rule imposed from outside, by the course brief or AGENTS.md | VAL-01 Deterministic validation |

### Decisions still open

Requirements marked **Open decision** may change. They follow individual decisions that the group has not confirmed, or an open question of an accepted ADR. ADR 2 (conflicts 1, 4 and 5), ADR 1 (conflict 3, not adopted) and ADR 8 were decided by the group on 2026-12-05, so the requirements that follow them carry no marker. The same holds for ADR 3, ADR 4, ADR 5, ADR 12 and the four additions to ADR 2, approved on 2026-12-26. ADR 6 was accepted on 2026-12-25, but the VAL-03, POL-05 and REV-02 points below are not confirmed by the group.

**Pending Roni Ostrovsky's review:** the changes of 2026-12-25 for [#17](https://github.com/tevel-schlez/ReceiptLens/issues/17) to VAL-03, VAL-06, VAL-12, POL-03, POL-04, POL-05, POL-07, REV-02, REV-07, [design.md](design.md) and this file, and the status changes of 2026-12-26 for the accepted ADRs.

| Decision | Requirements |
| --- | --- |
| Unreadable and Not Extracted currency markers (ADR 6, Shay's decision of 2026-12-25, not confirmed by the group) | VAL-03 |
| The user is told that the printed currency is not supported (ADR 6, Shay's decision of 2026-12-25, not confirmed by the group) | POL-05, REV-02 |
| Review reasons for Line Items that are Unreadable or Not Extracted as a whole, after a failed Extraction and after an unsuccessful repair (Shay's decisions of 2026-12-25, not confirmed by the group) | POL-04, POL-07 |
| Outcome of a failed repair call, the order of violated rules, no earlier values in a Repair Attempt, and no Blind Extraction with the Baseline ([Shared Extractor Interface ADR](../../../docs/adr/0017-shared-extractor-interface.md), questions 2 to 5: Tevel's positions of 2026-12-28 with Roni's support, not confirmed by the whole team) | REP-03, REP-06, REP-12, and EXT-04 where it refers to REP-12 |
| Early end of the first Extraction, and its last actual failure as the review reason ([Retry and Fallback Policy](../../../docs/retry-fallback-policy.md), proposed by Tevel, pending team approval and Roni Ostrovsky's review) | EXT-04 |
| Repair trigger cases that the order of 2026-12-28 does not cover: when a repair counts as accepted, repeated failures of the same trigger, the priority among Unreadable Fields and violated rules, and no valid trigger ([Shared Extractor Interface ADR](../../../docs/adr/0017-shared-extractor-interface.md), open question 3) | REP-06 |

The glossary and domain model were aligned with the 2026-12-05 decisions in [PR #8](https://github.com/tevel-schlez/ReceiptLens/pull/8), merged through [PR #9](https://github.com/tevel-schlez/ReceiptLens/pull/9) (task 1.3).

### AI boundary and scope

| Capability | AI? | Out of scope |
| --- | --- | --- |
| `receipt-ingestion` | No | Email or bank import, PDF, several receipts in one photo, matching two photos of one receipt, upload idempotency keys |
| `receipt-extraction` | **Yes** (VLM) | Inferring missing values, fine-tuning, handwriting, matching Merchants (see below) |
| `receipt-validation` | No | Currency conversion, tax-law checks, fraud detection, currencies with three decimal places |
| `extraction-repair` | **Only** the model calls; triggers, limits, choice of change and outcome are deterministic | Applying a calculated value, unbounded attempts, sources outside the image |
| `expense-categorization` | **Yes** (LLM); validation and fallback are deterministic | User-made categories, learning per user, any effect on Amounts |
| `posting-policy` | No | LLM judge or model confidence in the decision |
| `human-review` | No | Multi-step approval, assignment, AI-suggested Corrections, bulk confirm |
| `expense-ledger` | No | Double-entry accounting, reimbursement, tax filing, accounting-tool sync, several ledgers, expenses grouped by Merchant (see below) |

**Merchant matching and grouping are out of scope** (Shay, 2026-12-25, not confirmed by the group). The Merchant name stays a Field that is extracted (EXT-01) and can appear in the CSV export (LED-15). It can still help to choose the Expense Category (CAT-03). The system does not decide whether two names are the same Merchant, stores no Merchant ID, and reports no expenses per Merchant. Reasons: it is not one of our requirements, Merchants are not evaluated or handled as a separate concept, and CORD v2 has no Merchant labels, so matching could not be measured on it.

### Left for later changes

`model-gateway`, `application-api`, `cli`, `web-gui`, `agent-tools` and `extraction-evaluation`.

## Notes for verification (#4)

- **Dates do not affect the outcome.** CORD v2 has no date labels, so the Extraction of dates cannot be scored on it. A missing date therefore does not change the posting decision (POL-03): the posting is Undated and is listed for a Reviewer (LED-11). Auto-post Coverage and Auto-post Precision do not depend on dates and are computed with the production configuration (POL-09). Date accuracy needs another dataset, such as SROIE, or stays unmeasured.
- **Four evaluation arms for repair** (REP-02, REP-10): repair off, Repair Attempts only (the brief's Repair Loop), Blind Extractions only, and both. All four use one shared Repair Limit per Receipt, so their token cost is bounded the same way. Auto-post Precision is reported per repair source and per repair classification.
- **The Baseline** marks every Field it does not extract as Not Extracted (EXT-03). Field-level F1 counts a Not Extracted Field as a miss.
- **Pass rate of the ADR 2 rules.** On the labels of the 100 CORD v2 dev receipts, 90 pass exactly, 8 fail and 2 have no total; a tolerance of 1 would pass 92 (`domain-model.md` §10, task 1.1). 90% is therefore the upper bound on Auto-post Coverage with perfect Extraction.

## Impact

- **Team documents:** these requirements conflict with parts of `docs/glossary.md` and `docs/domain-model.md`. The conflicts and the position used here are listed in [m1-shared-context.md](../../../docs/adr/m1-shared-context.md#conflicts-with-the-team-documents). Conflicts 1 (outcomes), 3 (categories), 4 (rules) and 5 (tolerance) were decided by the group on 2026-12-05, and the glossary and domain model follow them.
- **Glossary:** this change first proposed 23 entries, including Not Extracted. [PR #8](https://github.com/tevel-schlez/ReceiptLens/pull/8) merged them into the glossary with a status each (Decided, Proposed or Not adopted).
- **Code:** none exists yet. New backend domain core, extraction worker, object store, queue and Ledger persistence.
- **External:** a VLM and an LLM provider, not chosen yet (ADR 9).
- **Dataset split & draft thresholds (ADR 7):** delivered in [docs/adr/0007-dataset-split-and-thresholds.md](../../../docs/adr/0007-dataset-split-and-thresholds.md), [data/manifests/cord_v2_splits.json](../../../data/manifests/cord_v2_splits.json), [data/fetch_cord.py](../../../data/fetch_cord.py), and [eval/contract.yaml](../../../eval/contract.yaml).
