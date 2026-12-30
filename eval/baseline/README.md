# Baseline: Tesseract + regular expressions

Receipt image → Tesseract → regular expressions → total and receipt date.

It is the simple approach the VLM has to beat ([glossary](../../docs/glossary.md#baseline)). It shares only the output contract with the VLM extractor (`receiptlens_core.extraction`). It uses no arithmetic rule and no amount parser, and it returns every value as printed.

| File | Purpose |
| --- | --- |
| [extractor.py](extractor.py) | Runs Tesseract and returns the Extraction output |
| [fields.py](fields.py) | The regular expressions |
| [tune.py](tune.py) | Compares Tesseract settings on the development photos |
| [development_images.json](development_images.json) | Every receipt seen while building the Baseline |
| [../harness.py](../harness.py) | Scores any extractor against the CORD labels |
| [../field_f1.py](../field_f1.py) | Calculates field-level F1 |
| [../compare.py](../compare.py) | Compares two saved runs receipt by receipt |

## Versions

| Version | Code | Result |
| --- | --- | --- |
| `regex-1` | commit c580676 | [Below](#result-of-version-1-on-dev_validation) |
| `regex-2` | commit f0c5cba, the current files | [Below](#result-of-version-2-on-dev_validation) |

## Result of version 1 on `dev_validation`

One run on 2026-12-25 ([run.json](../runs/baseline-dev-2026-12-25/run.json)).

| Measure | Result |
| --- | --- |
| **Overall coverage** (headline): receipts whose total was read correctly, out of all 100 | **48 of 100 (48.0%, 95% interval 38.5% to 57.7%)** |
| Total Exact Match (supplementary): the same 48, out of the receipts with a labelled total | 48 of 98 (49.0%, 95% interval 39.3% to 58.7%) |

The other 52 receipts: 13 wrong, 37 not found, and 2 without a labelled total.

- **The two receipts without a labelled total** are `dev_validation/29` and `dev_validation/49`. Overall coverage counts them as not covered. [Total Exact Match](../../docs/glossary.md#total-exact-match) leaves them out, because there is no label to compare with. The saved `run.json` holds Total Exact Match only. The [comparison](../runs/baseline-v1-against-v2-field-f1-dev-2026-12-25.json) holds both figures.
- **Beside M1's 90 of 100:** both figures are out of the same 100 receipts, and neither counts these two as a success. They measure different things. M1 checked whether the correct labels add up under the ADR 2 rules ([domain model](../../docs/domain-model.md#10-evidence-from-cord-v2-dev-labels)). This run checked whether the total was read from the photo.
- **Not [Auto-post Coverage](../../docs/glossary.md#auto-post-coverage):** that is the share of Receipts that are Auto-posted. The Baseline cannot Auto-post any, because it reads no Line Items.

## Result of version 2 on `dev_validation`

One run on 2026-12-25 ([run.json](../runs/baseline-v2-dev-2026-12-25/run.json)), compared with the saved run of version 1 ([comparison](../runs/baseline-v1-against-v2-field-f1-dev-2026-12-25.json)).

| Measure | Version 1 | Version 2 |
| --- | --- | --- |
| **Overall coverage** (headline, 95% interval) | **48 of 100, 48.0%** (38.5% to 57.7%) | **50 of 100, 50.0%** (40.4% to 59.6%) |
| Total Exact Match (supplementary, 95% interval) | 48 of 98, 49.0% (39.3% to 58.7%) | 50 of 98, 51.0% (41.3% to 60.7%) |
| Wrong / not found / failed | 13 / 37 / 0 | 13 / 35 / 0 |
| [Field-level F1](#field-level-f1) (95% interval) | 9.6% (7.4% to 12.0%) | 10.0% (7.8% to 12.3%) |
| Time per receipt, median / 95th percentile | 0.59 s / 4.15 s | 0.59 s / 4.40 s |
| Cost | 0 | 0 |
| Auto-post Coverage (95% interval) | 0 of 100 (0% to 3.7%) | 0 of 100 (0% to 3.7%) |
| Auto-post Precision | Undefined, because nothing is Auto-posted | Undefined |

**Receipt by receipt**, on all 100 receipts:

- Correct in both versions: 48. Correct in neither: 50, among them the two receipts without a labelled total.
- Became correct: 2, `dev_validation/26` (35.000) and `/79` (72.000). Stopped being correct: 0.
- No other receipt changed its result or its extracted total.
- The difference is +2.0 percentage points (paired 95% bootstrap interval 0.0 to 5.0). The exact McNemar test gives p = 0.5.

**This does not show that version 2 is better on other receipts.** The new pattern was written for exactly these two receipts. OCR gave the same text as in version 1, so the result was almost certain before the run. The difference is also too small to be significant.

**Auto-post Coverage** comes from the Posting Policy, applied to the saved outputs. It is 0 because the Baseline reads neither the subtotal nor the Line Items. Both are Not Extracted, so the Subtotal Rule and the Total Rule are `uncheckable` for every receipt, and every Receipt Needs Review (POL-04).

Missing Line Items do not always make the Total Rule `uncheckable`. When a receipt prints no Line Items, the result depends on the subtotal:

- **No subtotal printed:** the Total Rule is `not_applicable` (VAL-12).
- **Subtotal printed:** the Subtotal Rule is `uncheckable` (VAL-11), but the Total Rule can still be evaluated.

Such a Receipt also Needs Review in both cases (POL-04), so none can be Auto-posted.

[metrics.py](../metrics.py) assumes an Expense Category and uses the five settings that Shay chose on 2026-12-25 (`INITIAL_SETTINGS` in [receipt_checks.py](../../services/core/src/receiptlens_core/receipt_checks.py)). The group approved the three settings of ADR 6 later (exact date not recorded). It has not confirmed the two settings of ADR 4. Neither the category nor the settings can change this result.

**Slices** of the [verification plan, §6.2](../../docs/verifiability.md):

| Slice | For the Baseline |
| --- | --- |
| Review Reason | Version 2: `arithmetic_uncheckable` 100, `missing_date` 100, `missing_total` 37. The 37 include the two receipts without a labelled total. `no_category` is left out, because a category is assumed. |
| Repair Source, Repair Classification | No receipt is repaired, so these equal the overall result. |
| Tax Treatment | None is determined, because the rules cannot be checked. |
| Expense Category | Not possible yet: no receipt has a category label. |

## Failures left in version 2

Counted from the saved OCR text and the labels. The photos were not opened. The numbers are receipts of `dev_validation`.

| Result | What the OCR text shows | Count | Receipts |
| --- | --- | ---: | --- |
| Not found | No total label, and not the right amount | 20 | 3, 4, 5, 7, 20, 25, 27, 36, 37, 43, 44, 45, 60, 67, 69, 81, 82, 92, 93, 96 |
| Not found | No total label. The right amount is on another line, such as an item or `CASH` | 5 | 1, 9, 10, 30, 87 |
| Not found | A label pattern matches, and the right amount is elsewhere in the text | 6 | 28, 41, 66, 68, 73, 80 |
| Not found | A label pattern matches, but the right amount is not in the text | 4 | 59, 70, 77, 89 |
| Wrong | One digit misread | 5 | 0, 6, 61, 76, 85 |
| Wrong | Digits lost, such as `2,00` for 20,000 | 4 | 2, 55, 56, 78 |
| Wrong | Unclear | 4 | 16, 62, 63, 65 |

- **OCR is the limit, not the rules.** In the group of 6, only receipt 41 fails because of the rules alone: its amount is on the line above `TOTAL :`. In 28, 66, 68 and 73 the amount beside the label is damaged, and the right one is on an item or cash line. In 80 the matched label is noise.
- **Receipt 16** gives 22000 instead of 20,000. That is one digit, but also exactly 10% more, so it may be an amount with tax.
- **The slowest receipts** are 3 (43.5 s) and 59 (37.8 s). Their OCR text is mostly noise. All others took less than 10 s.

## Field-level F1

Calculated once, on 2026-12-25, from the saved outputs of both versions ([result](../runs/baseline-v1-against-v2-field-f1-dev-2026-12-25.json), code at commit 09b5530). The Baseline was not run again. [field_f1.py](../field_f1.py) implements the definition of the [verification plan, §6.2](../../docs/verifiability.md). Aviel's review of it is open.

| `dev_validation`, 95% bootstrap interval over receipts | Version 1 | Version 2 |
| --- | --- | --- |
| **Micro-F1 over all labelled Fields** | **9.6%** (7.4% to 12.0%) | **10.0%** (7.8% to 12.3%) |
| F1 of the total alone | 60.4% (50.3% to 69.6%) | 62.1% (52.2% to 71.3%) |
| Precision / recall over all labelled Fields | 78.7% / 5.1% | 79.4% / 5.3% |
| Matched / extracted / labelled values | 48 / 61 / 939 | 50 / 63 / 939 |

Every other Field has an F1 of 0, because the Baseline does not read it. The two versions differ by two matched totals, the same two receipts as above.

**Low by design.** The Baseline reads one Field that CORD labels, the total. With the Fields listed in §6.2, `dev_validation` has 939 labelled values, and 98 of them are totals. Even a perfect reader of the total would reach a micro-F1 of only about 19%.

### Beside the published numbers

| System | Field-level F1 on CORD | Source |
| --- | ---: | --- |
| Donut | 84.1% | [Kim et al.](https://arxiv.org/abs/2111.15664), Table 2 |
| LayoutLMv2, on OCR text | 78.9% | The same table |
| BERT, on OCR text | 73.0% | The same table |
| Baseline version 2, on OCR text | 10.0% | This run, `dev_validation` |

The paper's other column is a tree-edit-distance accuracy, not F1.

**Why the gap to Donut is about 74 points:**

- **Fields:** this is the largest known reason. The paper describes 30 labelled fields, and the Baseline reads one of them. That alone limits it to about 19%.
- **Reading the total:** the Baseline finds only 50 of the 98 labelled totals, mostly because of OCR ([failures](#failures-left-in-version-2)).
- **Training:** the published models were trained on CORD. The Baseline is not trained.

**The numbers are also not measured in the same way:**

- **Data:** the paper cites CORD v1, and we use v2. The paper does not name the split of Table 2. Donut's test script uses `test` by default. We report `dev_validation`, and `test` stays sealed.
- **Matching:** Donut's script compares the text exactly. Our plan normalises amounts first. We did not run Donut's script on our outputs.

### Three details that §6.2 leaves open

They are for Aviel's review. The Baseline extracts no Line Items, so none of them changes its matches.

- **Sub-items** are left out on both sides, because §6.2 does not list `menu.sub`. `dev_validation` has 95 such labelled values. Counting them would lower the Baseline's F1 slightly, because they would be 95 more misses.
- **A value that cannot be normalised** counts, but never matches, as in Total Exact Match.
- **Quantities and item names:** VAL-02 covers amounts only. A quantity is compared as a number, and a name as text with single spaces.

## Tesseract settings

`-l eng+ind --psm 6`, Sauvola threshold (`thresholding_method=2`), window 0.6, k-factor 0.2. If no total is found, a second pass runs with k-factor 0.3.

The settings were chosen by how many totals the whole Baseline gets right on 40 `dev_train` photos. The true totals were read from the photos, not from the CORD labels. `uv run python eval/baseline/tune.py` printed this table with version 1. It has not been run with version 2:

| Settings | Correct | Wrong | Not found |
| --- | --- | --- | --- |
| Tesseract defaults | 3 | 3 | 34 |
| Page mode 6, global threshold | 10 | 6 | 24 |
| Page mode 6, adaptive Otsu | 0 | 2 | 38 |
| Page mode 6, Sauvola with default window and k-factor | 16 | 5 | 19 |
| Page mode 4, Sauvola with default window and k-factor | 15 | 5 | 20 |
| Page mode 11, global threshold | 10 | 2 | 28 |
| Chosen, first pass only | 21 | 2 | 17 |
| **Chosen, both passes** | **25** | **2** | **13** |

- **Why Sauvola:** it sets the black/white threshold for each area of the photo. A single threshold for the whole photo fails on shadows and dark tables.
- **Why page mode 6:** it reads the receipt as one block, which keeps a label and its amount on the same line.
- **Why no image library:** greyscale, resizing and background removal gave 24 correct and 3 wrong with two passes, no better than Tesseract alone. A third pass added one receipt. These two trials are not part of `tune.py`.

## Rules

**Total**

1. Labels, strongest first:
   1. `GRAND TOTAL`, `TOTAL DUE`, `TOTAL PAYABLE`, `TOTAL BAYAR`, `AMOUNT DUE`, `JUMLAH TOTAL`
   2. `TOTAL`, `JUMLAH`
   3. `TL`, `DUE`, `JML RUPIAH`, which were seen on the development photos
   4. `TOTA` and `OTA`: `TOTAL` without its final letter (version 2)
2. A weaker label counts only when no stronger one has an amount. Of equal labels, the last one on the receipt wins.
3. A line is skipped when a subtotal, tax, service charge, cash, change, discount or item count word stands before the amount. Since version 2, an item count is also recognised after a damaged label, such as `Tota Item` or `Otal QTY`.
4. The amount is the first one after the label. If the line has none, only the next line is tried, and only if it has no words of its own.

**Receipt date**

- Day/month/year, month/day/year, year-month-day, and English or Indonesian month names.
- A date on or just below `DATE`, `TANGGAL` or `TGL` is preferred.
- When day and month could be swapped (`03/04/2025`), the text is returned as printed and `date_is_ambiguous` is set in the raw output. The order is not guessed.

A Field that is not found is Unreadable, never Not Printed, because the Baseline cannot tell the two apart.

## Version 2: labels that lost their last letter

The saved run of version 1 has 50 failures on `dev_validation`. In two of them, 26 (`Tota Rp, 35.000`) and 79 (`OTA 72.000`), OCR read the amount correctly and lost the `L` of the label.

| Change | Pattern | Who |
| --- | --- | --- |
| New label, tried after all others | `T?[O0]TA(?![A-Z])` | Shay wrote it and chose its place |
| `\b` in front of it, so that `Nota 12345` and `Kota` do not match | `\bT?[O0]TA(?![A-Z])` | The coding agent suggested it, and Shay approved it |
| Item counts after a damaged label are excluded, such as `Tota Item: 600` | `T?[O0]TA[L1I\|]?` instead of `TOTAL` before `ITEM`, `QTY` or `PCS` | The coding agent suggested it, and Shay approved it |

Before Shay wrote the pattern, the agent had grouped the failures and explained which part of the version 1 pattern refused each label. Shay decided not to accept `Tama` (30) and `Tome` (0), because looser middle letters could match product names.

### Comparison with version 1

**The comparison on `dev_validation` is not an independent evaluation.** Before version 2 was written, the coding agent and Shay went through version 1's 50 failures there, using the saved OCR text and the labels. The new label pattern was written for two of them (26 and 79). The [result](#result-of-version-2-on-dev_validation) is optimistic, and it says nothing certain about unseen receipts.

- **Same receipts:** version 2 ran once on the same 100 receipts, and its result is compared with the saved result of version 1. Version 1 was not run again.
- **Same scoring:** the amount parser changed between the two runs. Scoring version 1's saved outputs with the old and the new parser gives the same 100 results.
- **Measures:** the ones used for version 1, overall coverage (out of 100) and Total Exact Match (out of 98), and how many receipts became correct or stopped being correct.
- **`held_out` in `run.json` is empty.** All 100 receipts are listed as seen. Leaving out only the 50 failures would keep just the receipts that version 1 read correctly and the two without a labelled total, so that figure would be misleading.
- **Unseen photos:** the two versions were not compared on unseen `dev_train` photos. Shay decided on 2026-12-25 not to run this comparison.

### Known limits

- A misread count word is not excluded: `Tota Oty 100` gives `100`.
- A misread change line is not excluded: `Tota Kembajian 1800` gives `1800`.
- A subtotal without the first `T` is not excluded: `Sub OTA 56,000` gives `56,000`.
- A damaged label in the first pass stops the second pass, which may have read the total correctly.

## Check on photos not used for tuning

This check was made with version 1.

After the settings and rules were fixed, the Baseline ran once on 20 other `dev_train` photos: **10 correct, 5 wrong, 5 not found**. This is a better guide than the 25 of 40 above, which the settings were chosen on. It is a small sample, and it is not the evaluation result.

| Photo | Printed | Result | Cause |
| --- | --- | --- | --- |
| 111 | 72,600 | 12,600 | OCR read 7 as 1 |
| 294 | 78.000 | 18.000 | OCR read 7 as 1 |
| 729 | 7,000 | 7,00 | OCR lost a digit |
| 6 | 61,799 | 5,418 | Faint print. `GRAND TOTAL` was unreadable, and the line below `TOTAL` was a damaged tax amount |
| 109 | 35.000,00 | 3.000,00 | OCR split the amount over two lines, and the next-line rule took the second part |
| 28 | 8,800 | not found | Faint print |
| 425 | 135,000 | not found | OCR read `Total.........` as `Totaiaeees` |
| 514 | 35,000 | not found | OCR split the label: `TOT AL` |
| 649 | 90,000 | not found | OCR read the amount as `00,000` |
| 682 | 15000 | not found | No total label is printed, only `CASH` |

The rules of version 1 were not changed after this check. Two candidates were noted then, and version 2 does not include them:

- accept a space inside `TOTAL`;
- do not try the next line when the label's own line already has a number.

The same 20 photos cannot check version 2. It needs new ones.

## Known limits

- Photo 88 prints `TOTAL` before tax and calls the final amount `Netto`. The Baseline returns the first.
- Photo 193 labels its total `Qty: 8 Amount:`, which no rule covers. `AMOUNT` is not a label because photo 203 uses it for the tax.
- CORD blurs the header and has no date labels. The date rules are tested only on made-up text and cannot be scored on CORD.
- The tax can be returned as the total. When a total label has no amount on its line, the next line is read if it has no word of three letters, and `NOT_THE_TOTAL` is not applied to it. `TOTAL`, then `PB1 4.500`, then `GRAND 49.500` gives `4.500`. This was found in Tevel's review of PR #26 (2026-12-30). A fix needs a new version of the rules and a new run, so it is only recorded here.

## Photos used

[development_images.json](development_images.json) lists every receipt seen during development. [extractor.py](extractor.py) gives them to the harness as `SEEN`, so the result is reported for all receipts and again without these (`held_out`).

- **`dev_train`, 62 receipts:** 40 for tuning, 20 for the check, `dev_train/0`, which was only looked at, and `dev_train/58`, which is the same photo as `dev_train/109` in the check. The other 438 are unseen by the Baseline, and 421 of them have a labelled total.
- **`dev_validation`, all 100:** `dev_validation/0` was opened before version 1 ran. The others were added before version 2 ran, for the reason [above](#comparison-with-version-1). The saved run of version 1 still lists only `dev_validation/0`, which was right at that time.
