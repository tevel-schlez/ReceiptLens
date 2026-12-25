# Baseline: Tesseract + regular expressions

Receipt image → Tesseract → regular expressions → total and receipt date.

It is the simple approach the VLM has to beat ([glossary](../../docs/glossary.md#baseline)). It shares only the output contract with the VLM extractor (`receiptlens_core.extraction`). It uses no arithmetic rule and no amount parser, and it returns every value as printed.

| File | Purpose |
| --- | --- |
| [extractor.py](extractor.py) | Runs Tesseract and returns the Extraction output |
| [fields.py](fields.py) | The regular expressions |
| [tune.py](tune.py) | Compares Tesseract settings on the development photos |
| [development_images.json](development_images.json) | Every photo looked at while building the Baseline |
| [../harness.py](../harness.py) | Scores any extractor against the CORD labels. Result of version 1 on `dev_validation`: [run.json](../runs/baseline-dev-2026-12-25/run.json) |

## Tesseract settings

`-l eng+ind --psm 6`, Sauvola threshold (`thresholding_method=2`), window 0.6, k-factor 0.2. If no total is found, a second pass runs with k-factor 0.3.

The settings were chosen by how many totals the whole Baseline gets right on 40 `dev_train` photos. The true totals were read from the photos, not from the CORD labels. `uv run python eval/baseline/tune.py` prints this table:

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
2. A weaker label counts only when no stronger one has an amount. Of equal labels, the last one on the receipt wins.
3. A line is skipped when a subtotal, tax, service charge, cash, change, discount or item count word stands before the amount.
4. The amount is the first one after the label. If the line has none, only the next line is tried, and only if it has no words of its own.

**Receipt date**

- Day/month/year, month/day/year, year-month-day, and English or Indonesian month names.
- A date on or just below `DATE`, `TANGGAL` or `TGL` is preferred.
- When day and month could be swapped (`03/04/2025`), the text is returned as printed and `date_is_ambiguous` is set in the raw output. The order is not guessed.

A Field that is not found is Unreadable, never Not Printed, because the Baseline cannot tell the two apart.

## Check on photos not used for tuning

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

The rules were not changed after this check. Candidates for version 2:

- accept a space inside `TOTAL`;
- do not try the next line when the label's own line already has a number.

The same 20 photos cannot check version 2. It needs new ones.

## Known limits

- Photo 88 prints `TOTAL` before tax and calls the final amount `Netto`. The Baseline returns the first.
- Photo 193 labels its total `Qty: 8 Amount:`, which no rule covers. `AMOUNT` is not a label because photo 203 uses it for the tax.
- CORD blurs the header and has no date labels. The date rules are tested only on made-up text and cannot be scored on CORD.

## Photos used

[development_images.json](development_images.json) lists 62 photos: 40 for tuning, 20 for the check, and 2 only looked at (`dev_train/0`, `dev_validation/0`). The harness reports its result for all receipts and again without these photos.
