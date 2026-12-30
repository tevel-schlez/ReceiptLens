# Labelling instructions for Tevel and Roni

You each label the same 100 receipts, alone, for two things that CORD does not label: the Expense Category, and whether a careful person would need to check the Receipt. Your agreement (Cohen's κ) shows whether the rubric is clear, before a judge is built on it.

Sources: [ADR 8](../../../docs/adr/0008-expense-categories.md), [verifiability.md §6.4](../../../docs/verifiability.md#64-team-labelled-dimensions-rubrics--inter-annotator-agreement-adr-8), the [M2 spec](https://github.com/melhadad/llm-se-2027/blob/main/M2/milestone_2.md) §3.5 and §4.4.

| File | Use |
| --- | --- |
| [manifest.json](manifest.json) | The shared list of receipts and their order. Do not change it after round 1 starts |
| [tevel.csv](tevel.csv), [roni.csv](roni.csv) | One file per labeller. Edit only your own |
| `../rubric.md` | The rubric. Roni drafts it, and it does not exist yet |

## What can start when

| Task | Needs |
| --- | --- |
| Fetch the photos, draft the category part of the rubric | Nothing: **can start now** |
| Label the Expense Category, round 1 | The draft rubric is committed, and the open points below are settled. No model run |
| Draft the review part of the rubric | Extracted fields for the 20 `rubric_draft` receipts |
| Label the gates, the grade and the Review Decision | The draft rubric, and extracted fields from one saved run on `dev_validation`, named in `extraction_run` in the manifest |

The two gates could be answered from the photo alone, but §6.4 asks you to see the photo and the extracted fields together. Answer all four review columns in one pass, after the run. The two dimensions can therefore go through their rounds at different times.

## Rules

- No AI help and no discussion of any receipt until both of you have finished the round.
- Do not open the other person's file, and do not push or send your labels before both of you have finished the round. Then commit both files together.
- Do not look at the Posting Policy's decision, Review Reasons, Rule Results, repair information, or the categorizer's answer.
- Never open a `test_official` or `test_extended` receipt.
- After a round is committed, never change its labels. Corrections go into the adjudicated file.

## See a receipt

```bash
python3 data/fetch_cord.py --split dev_validation   # do not add --record-checksums: it changes the frozen manifest
```

The photo of `dev_validation/17` is `data/raw/cord-v2/images/dev_validation/17.*`. Open only the photo. The `.jsonl` file beside the images holds CORD's own labels.

For the review columns, this prints the extracted fields and nothing else. Do not open the other files of the run:

```bash
python3 - eval/runs/<extraction_run> dev_validation/17 <<'PY'
import json, sys
for line in open(sys.argv[1] + "/predictions.jsonl", encoding="utf-8"):
    row = json.loads(line)
    if row["receipt"] == sys.argv[2]:
        print(json.dumps(row["output"].get("raw", "no extracted fields"), indent=2, ensure_ascii=False))
PY
```

## Columns

Leave a cell empty only if you have not labelled it yet.

| Column | Values |
| --- | --- |
| `expense_category` | `meals`, `groceries`, `household`, `health_personal`, `office`, `electronics`, `clothing`, `transport`, `other`, or `none` if you can read neither an item nor the Merchant |
| `mixed_receipt` | `yes` if the items belong to more than one category, else `no` |
| `gate_total_legible` | `pass` / `fail`: is the total legible and unambiguous? |
| `gate_lines_consistent` | `pass` / `fail`: are the printed lines free of contradictions? |
| `grade_safe_to_post` | `0`, `1` or `2`: how confident are you that posting without a manual check is safe? The rubric defines each level |
| `review_decision` | `auto_post` / `needs_review`. If a gate fails, it is `needs_review`, whatever the grade |
| `category_date`, `review_date` | The day you labelled it, `YYYY-MM-DD` |
| `notes` | Optional: what made you hesitate, for the discussion after the round |

**Mixed receipt:** choose the category whose items have the highest sum of line amounts. On a tie, choose the one that comes first in the list above. If there are no items, use the Merchant.

## Steps

Do these for each dimension.

1. **Draft.** Roni writes the first rubric from about 20 real outputs (`rubric_draft`) and commits it before any label.
2. **Round 1, the pilot (items 1–50).** Label alone, in order. Commit both files together.
3. **Agreement.** Compute κ on items 1–30, which the course asks for, and on items 1–50. Write both into `../agreement.md` before you discuss anything.
4. **Revise.** For each disagreement, find the rubric clause that allowed both readings and change it. Keep the old rubric version. Put disputed terms in the glossary. A rare or confusing category may be merged now, as a new list version.
5. **Round 2 (items 51–100).** Label alone with the revised rubric. Do not label round 1 again: you would measure your memory of the discussion.
6. **Agreement again.** Compute κ on items 51–100 only, and add it to `../agreement.md`.
7. **Adjudicate.** Only after κ is recorded, settle each disagreement together using the rubric, and write the result to `adjudicated.csv` with the reason. Both original files stay as they are.
8. **Judge.** Only now may an LLM judge see the rubric. Tune it on part of the labels and calibrate it on the rest.

## Cohen's κ

κ = (pₒ − pₑ) / (1 − pₑ). pₒ is the share of items where you agree. pₑ is the agreement expected by chance: for each value, multiply the share of items to which each of you gave it, then add the products.

- Compute it separately for `expense_category`, each gate and `review_decision`. Use weighted κ for `grade_safe_to_post`, because its levels are ordered.
- Report the number of items, percent agreement, the confusion table and a bootstrap 95% interval beside each κ. For categories, add the count of each category.
- If almost all receipts are `meals`, κ can be low although you agree often. The table and the counts show this.
- There is no pass mark. A low κ means the rubric or a term is unclear: explain it and fix the rubric before building the judge.

## Settle before round 1

1. **Pilot size.** The course asks for κ on the first 30 items, and ADR 8 for a pilot of about 50. The proposal does both: 50 items without discussion, with κ on the first 30 reported too.
2. **Sample.** It is the whole of `dev_validation`, so no receipt was chosen by its content. It is not stratified, as §6.4 asks, because the categories are unknown before labelling. If round 1 is mostly food, add SROIE or team photos and report them separately. Using the `dev_train` reserve needs a recorded amendment.
3. **Voided Line Items.** [PR #29](https://github.com/tevel-schlez/ReceiptLens/pull/29) leaves them out of the sum for mixed receipts. Merge or reject that wording first, so that you and the categorizer use the same rule.
4. **Rubric.** Roni confirms the gates and the 0–2 scale, which is a proposal. §6.4 names these two gates only as examples. A third gate, "the extracted total matches the photo", may be needed, because neither gate checks the extracted fields.
