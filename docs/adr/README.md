# ReceiptLens Architecture Decision Records (ADR Index)

This directory holds the team's Architecture Decision Records. Standalone ADRs use descriptive filenames to preserve stable cross-links across `openspec/`, [glossary.md](../glossary.md), [domain-model.md](../domain-model.md), and [verifiability.md](../verifiability.md). Preliminary and pending M1 decisions are tracked together in [m1-decisions.md](m1-decisions.md) and graduate into standalone files as they are worked out.

## Standalone ADRs

| ADR | File | Topic | Status | Owner |
| --- | --- | --- | --- | --- |
| **ADR 7** | [dataset-split-and-thresholds.md](dataset-split-and-thresholds.md) | CORD v2 dataset split manifest, sealing policy, and draft evaluation thresholds (`eval/contract.yaml`) | Proposed | Aviel Pertsovsky |
| **ADR 9 / Interface** | [shared-extractor-interface.md](shared-extractor-interface.md) | Shared `Extractor` and `RepairCapableExtractor` interface for VLM and `Baseline` | Proposed | Tevel Schlezinger |
| **ADR 11 / Queue** | [asynchronous-receipt-processing.md](asynchronous-receipt-processing.md) | PostgreSQL-backed `ProcessingJob` queue, upload hand-off, claim guards, and shared `Repair Limit` | **Accepted** (2026-12-04) | Tevel Schlezinger |
| **ADR 12** | [event-sourced-ledger.md](event-sourced-ledger.md) | Append-only `Ledger`, reversal plus replacement vs. amendment, locking, and reproducible exports | Proposed | Tevel Schlezinger |
| **ADR 16** | [stack.md](stack.md) | uv workspace with `services/core/` (deterministic) and `services/ai/` (DSPy); the web front end is still open | Proposed | Shay Hahiashvili |

## M1 Decision Register ([m1-decisions.md](m1-decisions.md))

| ADR # | Topic | Status | Notes |
| --- | --- | --- | --- |
| **ADR 1** | Ledger Entries and Category Allocations | **Not adopted** (2026-12-05) | Replaced by one `Expense Category` per `Receipt` (`ADR 8`). |
| **ADR 2** | Arithmetic rules and posting outcomes | **Decided** (2026-12-05) | Two outcomes (`Auto-posted`, `Needs Review`), exact comparison (`Tolerance = 0`), Line/Subtotal/Total Rules, four `Tax Treatment`s, four `Rule Result`s. Four additions of 2026-12-25 are Shay's individual decisions and wait for the group's validation: rounding in the Line Rule (`VAL-10`), a subtotal without `Line Item`s (`VAL-11`), neither of them printed (`VAL-12`), and the amount of a `Voided Line Item` (`POL-04`). |
| **ADR 3** | Repairing a failed receipt | Proposed | `AP-8` posting rule decided (2026-12-05); `Blind Extraction` adoption and `REP-06` remain proposed. |
| **ADR 4** | Missing or invalid dates | Proposed | Group decision (2026-12-25): the century of a two-digit year is not inferred, and the date is `Unreadable`. Shay's individual settings, not group decisions (2026-12-25): ambiguous dates are read day first, and a date more than 365 days old is not valid. The accepted date formats stay as they are. `Undated` postings instead of falling back to `posted_at` remain proposed. |
| **ADR 5** | Who can confirm a receipt | Proposed, until the group reviews the text | Group decisions: each `Reviewer` has their own user account, and confirming, rejecting and applying a `Correction` are possible only in the GUI. An `Agent` can only make a `Proposed Correction` (`REV-07`, `REV-09`). |
| **ADR 6** | Currency and amount normalisation | **Accepted** (2026-12-25) | Group decisions: `AP-6` and `AP-7` (2026-12-05); IDR has 0 decimal places, rounded half up, and a recognised currency that is not supported means `Needs Review`, never the default (2026-12-25). Shay's individual settings, not group decisions (2026-12-25): the default currency is IDR, a configurable default for receipts without a currency marker; ambiguous markers such as `$`, `Dollar` or `Peso` have no configured meaning, so they are `Unreadable` and the Receipt `Needs Review`; `Plausible Range` is Rp 1,000 to 5,000,000, from the open labels, and ₪1 to ₪10,000, a provisional judgement. |
| **ADR 7** | Dataset split and thresholds | Proposed | Graduated to [dataset-split-and-thresholds.md](dataset-split-and-thresholds.md). |
| **ADR 8** | Expense Categories | **Decided** (2026-12-05 / 2026-12-06) | Closed 9-category list (`CAT-01`) and highest-spend mixed-Receipt rule (`CAT-06`). |
| **ADRs 9–16** | Design-stage topics (provider, `Repair Limit` value, storage, retention, stack) | Pending / Partly graduated | Queue in [asynchronous-receipt-processing.md](asynchronous-receipt-processing.md); Ledger in [event-sourced-ledger.md](event-sourced-ledger.md); Extractor interface in [shared-extractor-interface.md](shared-extractor-interface.md); Python part of the stack in [stack.md](stack.md). |
