# Handover to Aviel: evaluation runs of the VLM

From Tevel ([#18](https://github.com/tevel-schlez/ReceiptLens/issues/18)) to Aviel ([#19](https://github.com/tevel-schlez/ReceiptLens/issues/19)), 2026-12-30. Terms follow [glossary.md](glossary.md).

**In short:** the tools for all your `dev` runs are ready and tested offline. No live model has been called, so there are no results yet. The first run waits for your contract tag and for the team's approvals.

## What we need from you first

1. **Merge the frozen contract and set the tag `m2-contract`.** `experiment.py` and `optimize.py` refuse to start until the tag is part of the branch.
   - Before you tag, check whether the course staff accept the ID of Gemini 3.1 Flash-Lite. It has no date, and the contract asks for a dated snapshot. After the tag, a new wording needs an entry in `eval/contract-changes.md`.
   - The same applies to values that are filled in later: `model_id`, and `repair_limit` if ADR 10 changes it from 4.
   - Expect merge conflicts in `docs/journal.md` and `docs/adr/README.md`. Keep both sides. My decomposition ADR is now [ADR 19](adr/0019-ai-decomposition.md), so your ADR 18 keeps its number.
2. **Agree with Shay how the harness opens `test_official` once.** It refuses every sealed split today, so there is no command for the final run yet.
3. **Give your position** on the finalists, the decision rule and the proposed budget of 30 USD, which is not approved ([ADR 9](adr/0009-provider-and-model.md#approvals-needed-before-the-experiment)).

## Your tasks and what is ready

| Your task in #19 | Ready | Left for you |
| --- | --- | --- |
| Optimize the program | [optimize.py](../eval/optimize.py): GEPA on the fixed slice, with Total Exact Match | Run it, read the new instructions, note every contradiction with the spec in the improvement log, and commit `artifacts/` |
| Compiled against uncompiled | `experiment.py run --compiled-program`, then [compare.py](../eval/compare.py) | Prediction, run, decision |
| Hook experiment | [Design](m2-hook-experiment.md), four configurations, commands | Hypothesis and prediction **before** the run, then the result |
| Repair Limit (ADR 10) | [repair_sweep.py](../eval/repair_sweep.py) | Read the sweep with me, and propose a value to the team |
| `test` run | Nothing | See point 2 above |

The comparison of the two finalists (ADR 9) comes first, because the other runs use the chosen model. On 2026-12-30 Tevel handed this run over to Aviel too.

The commands, their order and the estimated cost are in the [run order](../eval/experiments/README.md). Start with `experiment.py check`: it calls no model and lists what is still missing.

## Where the numbers of the report come from

| Section of `m2-eval-report.md` | Source |
| --- | --- |
| 1. System under test | `run.json` (Git SHA, dataset hash), `experiment.json` (configuration, contract commit), `run_report.py` (sampling, reported model version) |
| 2. Results against the contract | `run.json` and `metrics.json`. The verdict per threshold is not automated |
| 3. Baseline comparison | `compare.py` against `eval/runs/baseline-v2-dev-2026-12-25` |
| 4. Optimization | `compare.py`, and the cost in `optimization.json` |
| 6. Predictions | The journal |
| 7. Failure analysis | `scores.jsonl`, `audit.jsonl`, `failure_details` in `run_report.py`. Categorize the first failures yourself, before any agent does |

## What to be careful with

- **Auto-post Precision and Auto-post Coverage are empty (C-01 to C-03).** They need Expense Categories. The categorizer is connected since PR #29, but every prepared configuration has `"categorization": null`, so a run needs real categorizer settings first. `run_report.py` and `repair_sweep.py` do not count its calls yet and refuse such a run. `rules_pass` in the report is not a replacement: it leaves out other conditions of the Posting Policy.
- **The sweep compares limits on the answers of one run.** A new run can give other answers, even at temperature 0. It also covers only the switch after 2 Blind Extractions. One Receipt can decide the suggested limit.
- **GEPA looks only at the total.** Check Field-level F1 too before you submit the compiled program.
- **An unknown cost is not 0.** If a call fails without usage data, the total cost of the run is `null`. `run_report.py` shows the known part and the number of unknown calls.
- **The latency and cost budgets include repair.** With a limit of 4, only about a third of the Receipts can use every repair call before the mean passes 0.02 USD. This is an estimate, not a measurement.
- **Commit before every run,** also the new `artifacts/` folder. Only folders in `eval/runs/` may be uncommitted. Never run again because of a score.

## Handover talk

*Empty until we meet. Record the date, the questions and the answers here, as in [m2-ownership.md](m2-ownership.md#handover-talk).*
