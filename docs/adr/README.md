# ReceiptLens Architecture Decision Records (ADR Index)

This directory holds the team's Architecture Decision Records. Standalone ADRs use descriptive filenames to preserve stable cross-links across `openspec/`, [glossary.md](../glossary.md), [domain-model.md](../domain-model.md), and [verifiability.md](../verifiability.md). Preliminary and pending M1 decisions are tracked together in [m1-decisions.md](m1-decisions.md) and graduate into standalone files as they are worked out.

## Standalone ADRs

| ADR | File | Topic | Status | Owner |
| --- | --- | --- | --- | --- |
| **ADR 7** | [dataset-split-and-thresholds.md](dataset-split-and-thresholds.md) | CORD v2 dataset split manifest, sealing policy, and draft evaluation thresholds (`eval/contract.yaml`) | Proposed | Aviel Pertsovsky |
| **ADR 9 / Interface** | [shared-extractor-interface.md](shared-extractor-interface.md) | Shared `Extractor` and `RepairCapableExtractor` interface for VLM and `Baseline` | Proposed | Tevel Schlezinger |
| **ADR 11 / Queue** | [asynchronous-receipt-processing.md](asynchronous-receipt-processing.md) | PostgreSQL-backed `ProcessingJob` queue, upload hand-off, claim guards, and shared `Repair Limit` | **Accepted** (2026-12-04) | Tevel Schlezinger |
| **ADR 12** | [event-sourced-ledger.md](event-sourced-ledger.md) | Append-only `Ledger`, reversal plus replacement vs. amendment, locking, and reproducible exports | Proposed | Tevel Schlezinger |

## M1 Decision Register ([m1-decisions.md](m1-decisions.md))

| ADR # | Topic | Status | Notes |
| --- | --- | --- | --- |
| **ADR 1** | Ledger Entries and Category Allocations | **Not adopted** (2026-12-05) | Replaced by one `Expense Category` per `Receipt` (`ADR 8`). |
| **ADR 2** | Arithmetic rules and posting outcomes | **Decided** (2026-12-05) | Two outcomes (`Auto-posted`, `Needs Review`), exact comparison (`Tolerance = 0`), Line/Subtotal/Total Rules, four `Tax Treatment`s, four `Rule Result`s. |
| **ADR 3** | Repairing a failed receipt | Proposed | `AP-8` posting rule decided (2026-12-05); `Blind Extraction` adoption and `REP-06` remain proposed. |
| **ADR 4** | Missing or invalid dates | Proposed | `Undated` postings instead of falling back to `posted_at`. |
| **ADR 5** | Who can confirm a receipt | Proposed | Separate `Agent` and `Reviewer` credentials (`REV-07`, `REV-09`). |
| **ADR 6** | Currency and amount normalisation | Proposed | `AP-6` and `AP-7` decided (2026-12-05); IDR decimal places decided: 0, rounded half up (2026-12-25). `Plausible Range` bounds, default currency and symbol meanings open. |
| **ADR 7** | Dataset split and thresholds | Proposed | Graduated to [dataset-split-and-thresholds.md](dataset-split-and-thresholds.md). |
| **ADR 8** | Expense Categories | **Decided** (2026-12-05 / 2026-12-06) | Closed 9-category list (`CAT-01`) and highest-spend mixed-Receipt rule (`CAT-06`). |
| **ADRs 9–16** | Design-stage topics (provider, `Repair Limit` value, storage, retention, stack) | Pending / Partly graduated | Queue in [asynchronous-receipt-processing.md](asynchronous-receipt-processing.md); Ledger in [event-sourced-ledger.md](event-sourced-ledger.md); Extractor interface in [shared-extractor-interface.md](shared-extractor-interface.md). |
