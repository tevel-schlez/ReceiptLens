# Shared context of the M1 decision register

> **This is a supporting document, not an ADR.** It decides nothing. It keeps the parts of the former `m1-decisions.md` (the M1 decision register) that belong to no single ADR. The decisions are in the numbered ADR files, and their current status is in the [ADR index](README.md).

The sections up to "Old filenames" are copied from the register. Only links, heading levels and section titles changed, and notes in italics marked "Note" were added. Where it says "this file" or "these ADRs", it means the register and its ADRs.

## Register header

| Field | Value |
| --- | --- |
| Date | 2026-12-02 |
| Proposed by | Roni |
| Deciders | Whole team |

`Decided` and `Not adopted` are group decisions of 2026-12-05 ([journal.md](../journal.md)). `Accepted` means the group agreed, on the date given, to the decisions that the ADR lists as group decisions. The ADR can also hold decisions that one member made, and it marks them as individual. `Proposed` means Roni's preferred option, waiting for a team decision. `Pending` means not decided.

**Ownership:** Tevel owns the final ADR files ([#2](https://github.com/tevel-schlez/ReceiptLens/issues/2)), agreed between Roni and Tevel on 2026-12-04. This file is input to them: once the team decides an ADR, it moves into Tevel's ADR files and is removed from here (task 1.7).

Terms follow [glossary.md](../glossary.md). The "brief" is the [ReceiptLens project description](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm).

## Register summary

*Note: statuses as they stood when the register was split on 2026-12-28. The [index](README.md) has the current ones.*

| ADR | Topic | Status | Likely to change? |
| --- | --- | --- | --- |
| [1](0001-ledger-entries-and-category-allocations.md) | Ledger Entries and Category Allocations | **Not adopted** (2026-12-05) | |
| [2](0002-arithmetic-rules-and-posting-outcomes.md) | Arithmetic rules and posting outcomes | **Accepted** (2026-12-26): the rules were decided on 2026-12-05, and the group then approved the four additions | |
| [3](0003-repairing-a-failed-receipt.md) | Repairing a failed receipt | **Accepted** (2026-12-26) | |
| [4](0004-missing-or-invalid-dates.md) | Missing or invalid dates | **Accepted** (2026-12-26); its settings are Shay's individual decisions | |
| [5](0005-reviewer-authorization.md) | Who can confirm a receipt | **Accepted** (2026-12-26) | |
| [6](0006-currency-and-amount-normalisation.md) | Currency and amount normalisation | **Accepted** (2026-12-25); its settings are Shay's individual decisions | |
| [7](#adr-7-draft-notes-superseded) | Dataset split and thresholds | **Accepted** (2026-12-26, [standalone ADR](0007-dataset-split-and-thresholds.md)); the thresholds stay drafts until they are frozen | **Yes** |
| [8](0008-expense-categories.md) | Expense Categories | **Decided** (2026-12-05; list fixed 2026-12-06) | |
| [9-16](#register-rows-of-adrs-11-12-and-16) | Design-stage topics | Pending, except ADR 12 (**Accepted**, 2026-12-26), the queue part of ADR 11 (**Accepted**, 2026-12-04) and ADR 16 (**Accepted**, 2026-12-26, extended 2026-12-29) | **12: yes** |

## Posting outcomes

| Outcome | Ledger | Review Queue |
| --- | --- | --- |
| **Auto-posted** | Posted | No |
| **Needs Review** | Not posted until a Reviewer confirms | Yes |

A Receipt is Auto-posted only if every Auto-posted condition holds (AP-1 to AP-8 in the glossary's [Auto-posted](../glossary.md#auto-posted) entry). Otherwise it Needs Review and carries every reason that applies. There is no third outcome (group decision 2026-12-05).

## Conflicts with the team documents

These compare the ADRs with [glossary.md](../glossary.md), [domain-model.md](../domain-model.md) and [AGENTS.md](../../AGENTS.md). Existing entries in those files have not been changed. The last column is what the preliminary specs use until the team decides.

| # | Topic | Team documents | These ADRs | Preliminary specs use |
| --- | --- | --- | --- | --- |
| 1 | Outcomes | Auto-posted or Needs Review; the Review Queue holds only unposted receipts | Adds Provisionally Posted (ADR 2) | **Decided:** team documents |
| 2 | Changing a posted receipt | Correction: reversal and new posting; updating an entry is banned | Amendment (leaning for ADR 12) | **Decided:** team documents |
| 3 | Category | One per Receipt | Per Line Item, as Category Allocations (ADR 1) | **Decided:** team documents |
| 4 | Rules | INV-1 and INV-2; a rule that cannot be evaluated counts as violated | Adds the Line Rule and four Rule Results (ADR 2) | **Decided:** ADR |
| 5 | Tolerance | 1 rupiah (Q2) | Zero (ADR 2) | **Decided:** ADR |
| 6 | Repair | Re-prompt names the rule and shows the numbers | Re-prompt withholds the target; Blind Extractions as an extra, separately measured step; repairs classified by evidence (ADR 3) | **Decided:** ADR |
| 7 | Missing date | Not an Auto-posted condition; export falls back to `posted_at` (Q5) | Not a condition either; the posting is Undated instead of using `posted_at` (ADR 4) | **Decided:** ADR |
| 8 | Reviewer | No user accounts; `posted_by` is system or reviewer | An individual user account for each Reviewer, and Reviewer actions only in the GUI (ADR 5) | **Decided:** ADR |
| 9 | Amounts | Integers in the smallest unit | Previously exact decimals | **Decided:** team documents |

Rows 1, 3, 4 and 5 were decided by the group on 2026-12-05 ([journal.md](../journal.md)). The glossary and domain model follow them ([PR #8](https://github.com/tevel-schlez/ReceiptLens/pull/8), merged through [PR #9](https://github.com/tevel-schlez/ReceiptLens/pull/9)). Row 9 is part of ADR 6, accepted on 2026-12-25. Rows 2, 6, 7 and 8 were decided with ADR 12, ADR 3, ADR 4 and ADR 5, accepted on 2026-12-26.

## Evidence and its limits

- CORD's published labels contain no merchant or date, so neither can be scored on CORD.
- [domain-model.md §10](../domain-model.md) measured the labels of the 100 CORD validation receipts:
  - The brief's rules pass 53 of 100.
  - The domain model's refined rules pass 88 exactly and 90 with a tolerance of 1.
  - 33 of 100 have no subtotal.
  - 67 of 100 have a subtotal. On 6 of them the line amounts do not add up to it, and on 2 of those 6 the reason is that line prices include tax. *(Corrected on 2026-12-25. This line used to say that 8 of 66 receipts fail only because of tax-inclusive line prices; see the [improvement log, E9](../improvement-log.md).)*
  - 6 have a discount.
- **The ADR 2 rules were measured on 2026-12-05** (task 1.1, [domain-model.md §10](../domain-model.md)): 90 of 100 pass exactly, 8 fail and 2 have no total. A tolerance of 1 would pass 92. Other numeric values in this file are starting points.

## ADR 7 draft notes (superseded)

**Status:** **Accepted** (2026-12-26) — standalone ADR in [0007-dataset-split-and-thresholds.md](0007-dataset-split-and-thresholds.md) (2026-12-07, Aviel Pertsovsky). The thresholds stay drafts until they are frozen in `eval/contract.yaml`. Left out of the OpenSpec specs until frozen in M2.

> **Standalone ADR & M1 artifacts:** [docs/adr/0007-dataset-split-and-thresholds.md](0007-dataset-split-and-thresholds.md), [data/manifests/cord_v2_splits.json](../../data/manifests/cord_v2_splits.json), [data/fetch_cord.py](../../data/fetch_cord.py), [data/README.md](../../data/README.md), and [eval/contract.yaml](../../eval/contract.yaml).

### Draft notes (superseded by [0007-dataset-split-and-thresholds.md](0007-dataset-split-and-thresholds.md))

**Split**

| Set | Contents | Use |
| --- | --- | --- |
| `dev` | 500 CORD train + 100 validation | Development and tuning |
| `test-official` | CORD's published 100 test | Sealed, scored once |
| `test-extended` | 300 other CORD train receipts | Sealed, scored once; confirm with course staff |
| CI slice | About 30 from `dev` | Regression gate |

The domain model currently uses "dev" for the 100 validation receipts only.

The 100 test receipts alone cannot support a strong precision claim. With 60 Auto-posted and none wrong, the one-sided 95% lower bound is about 95%.

**Draft thresholds, not measured**

| Measure | Draft |
| --- | --- |
| Auto-post Precision | 95% lower bound is at least 95% |
| Auto-post Coverage | At least 40% |
| Total exact match | At least 90% as measured, with interval reported; above the Baseline |
| Field F1 | At least 0.80, CORD-labelled Fields only |
| Repair | More exact matches, no precision drop beyond a set margin |
| Cost, including repair | At most $0.02 per Receipt |
| Latency | 95% of Receipts within 30 seconds |
| Injection red-team set | No Ledger change caused by injected text |

**Agreed leanings**

- Precision decides. If it misses the target, automatic posting is turned off.
- Thresholds are committed before `test` is scored.
- Label errors may be fixed in `dev` with a log. In `test` they are reported beside the original score.
- Hosted models may have seen CORD, so SROIE and our own photos are reported separately.
- CI uses a tolerance and repeated runs.

## Register rows of ADRs 11, 12 and 16

*Note: the rows of the pending ADRs 9, 10 and 13, and of ADRs 14 and 15 (accepted 2026-12-26), are in their own files.*

| ADR | Question | Starting suggestion |
| --- | --- | --- |
| 11 | Event store, queue and object store | Postgres for events and queue, if load allows. The queue and upload hand-off are covered by the standalone [asynchronous receipt processing ADR](0011-asynchronous-receipt-processing.md). |
| 12 | Changing a posted Receipt (**likely to change**) | **Accepted** (2026-12-26): reversal plus replacement. See below |
| 16 | Python and Next.js, or another stack | Follow the brief; deviations need an ADR. Decided in the [stack ADR](0016-technology-stack.md): the Python part (**Accepted**, 2026-12-26), the CLI in Python and the web front end in Next.js (**Accepted**, 2026-12-29). |

## ADR 12 position

**Status:** **Accepted** (2026-12-26). The group approved the [Event-Sourced Ledger ADR](0012-event-sourced-ledger.md), which uses reversal plus replacement. ADRs 2 and 4 rely on changing a posting after review.

**Preliminary specs follow the team documents:** a Correction that changes a posted value (total, category or date) appends a `reversal` and a new `posting`. A Correction that changes only evidence, such as a quantity, appends no Ledger Entry. The glossary and domain model now say the same (they could earlier be read as requiring a reversal and posting for every Correction on a posted Receipt).

**Standalone ADR:** the [Event-Sourced Ledger ADR](0012-event-sourced-ledger.md) (Accepted) works this position out: what postings and reversals record, which writes commit together, how retries and concurrent Reviewer actions keep one active posting, and the comparison with amendment below. It chooses reversal plus replacement.

**Roni's leaning, kept as the alternative:**

> Stored events are never changed or deleted. An entry's current values may change by adding an `EntryAmended` event with the old values, new values, actor and reason. Reversal is only for an entry that should not exist, such as a duplicate or rejected receipt.

Both options keep history and can be undone. Amending keeps one entry ID for the Receipt. Reversing needs no new event type and already matches AGENTS.md, INV-4 and INV-5.

**Under either option:**

- A change after posting needs a Reviewer.
- Each export records the Ledger position it was made from, so it can be reproduced later.
- **Wording for specs:** say "every change keeps its history and can be undone". Name reversal and posting only in the `expense-ledger` spec, so the mechanism can change in one place.

## Questions for course staff

| ADR | Question |
| --- | --- |
| 5 | Can an Agent "resolve" a Receipt by submitting a Proposed Correction for a human to confirm? |
| 6 | What does "currency normalisation" mean? |
| 7 | May we seal extra CORD train receipts as a second test set? |

## Old filenames

The ADR files were renamed for [#18](https://github.com/tevel-schlez/ReceiptLens/issues/18) (feedback F5). Session exports in `history/` and saved evaluation runs in `eval/runs/` keep the old names.

| Old file in `docs/adr/` | New file |
| --- | --- |
| `dataset-split-and-thresholds.md` | [0007-dataset-split-and-thresholds.md](0007-dataset-split-and-thresholds.md) |
| `asynchronous-receipt-processing.md` | [0011-asynchronous-receipt-processing.md](0011-asynchronous-receipt-processing.md) |
| `event-sourced-ledger.md` | [0012-event-sourced-ledger.md](0012-event-sourced-ledger.md) |
| `stack.md` | [0016-technology-stack.md](0016-technology-stack.md) |
| `shared-extractor-interface.md` | [0017-shared-extractor-interface.md](0017-shared-extractor-interface.md) |
| `m1-decisions.md`, ADRs 1 to 6, 8 to 10 and 13 to 15 | The file with that number, see the [index](README.md) |
| `m1-decisions.md`, everything else | This file |

**Known exception:** the `adr` field of [cord_v2_splits.json](../../data/manifests/cord_v2_splits.json) still names `docs/adr/dataset-split-and-thresholds.md`. [eval/contract.yaml](../../eval/contract.yaml) pins the hash of that file, so the field and the pinned hash have to change together. This needs the review of Aviel Pertsovsky, who owns the evaluation contract.
