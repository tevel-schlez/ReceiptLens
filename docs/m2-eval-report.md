# M2 evaluation report

| Field | Value |
| --- | --- |
| Owner | Aviel Pertsovsky ([#19](https://github.com/tevel-schlez/ReceiptLens/issues/19)) |
| Prepared by | Claude Code in Tevel Schlezinger's session of 2026-12-30, from the saved Baseline runs. Aviel was not available and has not reviewed it |
| Status | **Incomplete.** Only the Baseline is measured |

**No live model has been called.** This report therefore has no result about the AI component: not for Extraction, the Repair Loop, categorization, the compiled program or the judge. "Not measured" means that no run exists. It is never a pass. The sealed splits were not opened.

Terms follow [glossary.md](glossary.md).

## 1. System under test

| | AI component | Baseline |
| --- | --- | --- |
| Program | [services/ai/](../services/ai/), not run with a live model | Tesseract + regex, `tesseract-5.4.0.20240606/regex-2` |
| Model snapshot | Not chosen ([ADR 9](adr/0009-provider-and-model.md)) | None |
| Git SHA of the run | No run | `d853a0f`, with uncommitted documents, listed in [run.json](../eval/runs/baseline-v2-dev-2026-12-25/run.json) |
| Dataset | No run | `dev_validation`, 100 Receipts, SHA-256 `4e97d6b8…` |
| Sampling parameters | Temperature 0.0 in the contract, not used yet | None |

## 2. Results against the contract

[Contract](../eval/contract.yaml) version 1.0.0, tag `m2-contract`. Every quality gate is defined on `test_official`, which has not been scored. The Baseline column is on `dev_validation`, for orientation, and is not a verdict.

| Threshold (Must) | AI component | Verdict | Baseline on `dev_validation` |
| --- | --- | --- | --- |
| C-01 Auto-post Precision: lower 95% bound ≥ 0.95, at least 52 Auto-posted | Not measured | None | Undefined: 0 Auto-posted |
| C-02 Precision per slice: lower bound ≥ 0.90 | Not measured | None | Undefined |
| C-03 Auto-post Coverage ≥ 0.52 | Not measured | None | 0 of 100 (95% CI 0.0% to 3.7%) |
| C-04 Total Exact Match ≥ 0.90, and better than the Baseline | Not measured | None | 50 of 98, 51.0% (41.3% to 60.7%) |
| C-05 Field-level F1: lower bound ≥ 0.80 | Not measured | None | 10.0% (7.8% to 12.3%) |
| C-06 Expense Category macro-F1: 0.15 above both simple baselines | Not measured, no labels | None | Not measured |
| C-08 Mean cost ≤ 0.02 USD per Receipt | Not measured | None | 0 USD |
| C-08 Latency, 95th percentile ≤ 30 s | Not measured | None | 4.40 s |

C-07 (Repair Loop) and C-09 (red team, M3) in [claims.md](../eval/claims.md) are not measured either. C-10 (deterministic rules) is checked by the offline tests, only for the parts that exist: there is no Ledger yet. The Baseline reads only the total and the date, so its Arithmetic Validation is never complete and it Auto-posts nothing. That also explains its low Field-level F1: on the total alone it is 62.1% (52.2% to 71.3%).

**Slices:** not reported, because without Auto-posted Receipts they say nothing.

## 3. Baseline comparison

**AI component against the Baseline: not measured.** We cannot say whether the AI component justifies its cost.

What was compared is version 1 of the Baseline against version 2, paired on the same 98 Receipts: 48 against 50 correct, a difference of +2.0 percentage points (95% CI 0.0 to 5.1), McNemar p = 0.5 ([comparison](../eval/runs/baseline-v1-against-v2-field-f1-dev-2026-12-25.json)). This does not show an improvement on other Receipts, because the failures of version 1 on these Receipts were read before version 2 was written.

## 4. Optimization

**Not measured.** No program is compiled, and `artifacts/` does not exist. The optimizer script is in [PR #30](https://github.com/tevel-schlez/ReceiptLens/pull/30).

## 5. `dev` against `test`

**Not measured.** `test_official` has not been scored, and the harness has no command for the single run yet.

## 6. Predictions against observations

From the [journal](journal.md), all by Shay Hahiashvili on 2026-12-25. No prediction exists for a live run, and none may be added after one.

| Run | Predicted | Observed | Belief that was wrong |
| --- | --- | --- | --- |
| Arithmetic rules on the labels of `dev_train` | 450 of 500 pass | 408 of 500 | That the 90% of `dev_validation` would hold elsewhere. The rules had been refined on it |
| Receipts with a fractional amount | About 300 of 600 | 5 of 600 | In the journal entry |
| Baseline version 1 | 49 correct, 24 wrong, 24 not found, 1 failed | 48, 13, 37, 0 | More wrong and fewer missing totals were expected. The Baseline mostly finds nothing instead of a wrong total |
| Baseline version 2 | 50 correct, 13 wrong, 35 not found, 0 failed | The same | None of the numbers. The third cause of failure, which the agent added, was mostly wrong |
| Field-level F1, versions 1 and 2 | 9.6% and 10.0% | 9.6% and 10.0% | In the journal entry. This was close to a calculation, not a forecast |

## 7. Failure analysis

**AI component: not measured.** The categories have to come from a member before any agent categorises a failure.

**Baseline version 2,** counted from the saved OCR text ([details and Receipts](../eval/baseline/README.md#failures-left-in-version-2)). The agent grouped these failures and Shay reviewed them.

| Result | What the OCR text shows | Receipts |
| --- | --- | ---: |
| Not found | No total label, and not the right amount | 20 |
| Not found | No total label, and the right amount is on another line | 5 |
| Not found | A label matches, and the right amount is elsewhere | 6 |
| Not found | A label matches, and the right amount is missing | 4 |
| Wrong | One digit misread | 5 |
| Wrong | Digits lost | 4 |
| Wrong | Unclear | 4 |

## 8. Red-team results

**Not measured.** The team left the red-team set for M3.

## 9. Judge

**Not measured.** There is no rubric, human label, κ, judge or calibration yet. Every claim about the Expense Category (C-06) depends on them.

## 10. Threats to validity

- **Nothing measured supports the AI component.** Its offline tests use fake models. They show that the code handles answers and failures as specified, not that a real model reads receipts well.
- **Small sample.** On 98 Receipts, the interval of the Baseline is about 19 points wide.
- **The Baseline result is not independent.** All 100 Receipts were seen during its development.
- **Label noise.** With the labels as a perfect Extraction, only 90 of the 100 Receipts pass the arithmetic rules.
- **Distribution.** CORD v2 has Indonesian receipts from 2019 or earlier, without date and store labels. It does not describe receipts from other countries ([datasheet](../eval/datasheet.md)).
- **Leakage.** CORD is public, so a hosted model may have seen it in training.

## 11. Specification changes

**From live results: none, because there are none.** What the measurements on the labels and the Baseline changed is in [ADR 6](adr/0006-currency-and-amount-normalisation.md) (IDR has no decimal places) and in the contract, whose thresholds name the Baseline result as a source ([ADR 18](adr/0018-threshold-derivation.md)).

## What is needed to complete this report

1. Decide ADR 9: approve the finalists, the ADR 14 terms, the API keys and a budget. None is approved.
2. Label at least 100 Receipts, then build and calibrate the judge.
3. Commit a prediction, then run `dev`, the compiled program and the [hook experiment](https://github.com/tevel-schlez/ReceiptLens/pull/30).
4. Score `test_official` once, with the submitted program.
