# Baseline: Tesseract + regular expressions

Receipt image → Tesseract → regular expressions → total and receipt date.

It is the simple approach the VLM has to beat ([glossary](../../docs/glossary.md#baseline)). It shares only the output contract with the VLM extractor (`receiptlens_core.extraction`). It uses no arithmetic rule and no amount parser, and it returns every value as printed.

| File | Purpose |
| --- | --- |
| [extractor.py](extractor.py) | Runs Tesseract and returns the Extraction output |
| [fields.py](fields.py) | The regular expressions |
| [tune.py](tune.py) | Compares Tesseract settings on the development photos |
| [development_images.json](development_images.json) | Every receipt seen while building the Baseline |
| [../harness.py](../harness.py) | Scores any extractor against the CORD labels. |

## Versions

| Version | Code | Result |
| --- | --- | --- |
| `regex-1` | commit c580676 | [Below](#result-of-version-1-on-dev_validation) |
| `regex-2` | the current files | Not run yet |

## Result of version 1 on `dev_validation`

One run on 2026-12-25 ([run.json](../runs/baseline-dev-2026-12-25/run.json)).

| Measure | Result |
| --- | --- |
| **Overall coverage** (primary): receipts whose total was read correctly, out of all 100 | **48 of 100 (48%)** |
| Total Exact Match (secondary): the same 48, out of the receipts with a labelled total | 48 of 98 (49.0%, 95% interval 39.3% to 58.7%) |

The other 52 receipts: 13 wrong, 37 not found, and 2 without a labelled total.

- **The two receipts without a labelled total** are `dev_validation/29` and `dev_validation/49`. Overall coverage counts them as not covered. [Total Exact Match](../../docs/glossary.md#total-exact-match) leaves them out, because there is no label to compare with. `run.json` holds Total Exact Match only.
- **Beside M1's 90 of 100:** both figures are out of the same 100 receipts, and neither counts these two as a success. They measure different things. M1 checked whether the correct labels add up under the ADR 2 rules ([domain model](../../docs/domain-model.md#10-evidence-from-cord-v2-dev-labels)). This run checked whether the total was read from the photo.
- **Not [Auto-post Coverage](../../docs/glossary.md#auto-post-coverage):** that is the share of Receipts that are Auto-posted. The Baseline cannot Auto-post any, because it reads no Line Items.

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

**The comparison on `dev_validation` is not an independent evaluation.** Before version 2 was written, the coding agent and Shay went through version 1's 50 failures there, using the saved OCR text and the labels. The new label pattern was written for two of them (26 and 79). The result will be optimistic, and it says nothing certain about unseen receipts.

- **Same receipts:** version 2 runs once on the same 100 receipts, and its result is compared with the saved result of version 1. Version 1 is not run again.
- **Measures:** the ones used for version 1, overall coverage (out of 100) and Total Exact Match (out of 98), and how many receipts became correct or stopped being correct.
- **`held_out` in `run.json` will be empty.** All 100 receipts are listed as seen. Leaving out only the 50 failures would keep just the receipts that version 1 read correctly and the two without a labelled total, so that figure would be misleading.
- **Unseen photos:** a comparison of both versions on unseen `dev_train` photos needs the group's approval first, because most of `dev_train` is in reserve. It has not been approved or run.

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

## Photos used

[development_images.json](development_images.json) lists every receipt seen during development. The harness reports its result for all receipts and again without these (`held_out`), for every extractor.

- **`dev_train`, 62 receipts:** 40 for tuning, 20 for the check, `dev_train/0`, which was only looked at, and `dev_train/58`, which is the same photo as `dev_train/109` in the check. The other 438 are unseen by the Baseline, and 421 of them have a labelled total.
- **`dev_validation`, all 100:** `dev_validation/0` was opened before version 1 ran. The others were added before version 2 ran, for the reason [above](#comparison-with-version-1). The saved run of version 1 still lists only `dev_validation/0`, which was right at that time.
