# Instructions for Aviel: finish the M2 evaluation

> **Temporary file.** When the checklist in [section 3](#3-checklist) is done, delete `docs/aviel-instructions.md` and commit its removal. Keep everything else: ADRs, journal entries, evaluation documents, runs and other evidence.

Aviel, you are taking over the remaining evaluation work of [#19](https://github.com/tevel-schlez/ReceiptLens/issues/19) and the experiments of [#18](https://github.com/tevel-schlez/ReceiptLens/issues/18). Continue independently with the existing implementation. **M2 is due on Wednesday 30 December, in the evening.**

**Five rules**

1. **No paid model call before the approvals** in [section 4](#4-approvals). The smoke test and `optimize.py` are paid too.
2. **Sealed data stays untouched** (`test_official`, `test_extended`) until the team authorises the single final run.
3. **Offline checks are not an evaluation.** 1680 tests pass against fake servers. No live model has been called, so there is no result about any model yet.
4. **"Proposed" does not mean approved.** This holds for ADR 9, 10 and 19, the Retry and Fallback Policy, the decision rules and the budget of 30 USD.
5. **Prediction first.** Before every run, a member writes a prediction in the [journal](journal.md) and commits it. Members write hypotheses, predictions and reflections themselves.

> **Update, 2026-12-30, 23:10.** Done since this was written: the contract is frozen and tagged `m2-contract` (PR #31), and PRs #28 and #29 are merged without Aviel's answers, which are still wanted. Where the text below calls these open, this note is right. The live runs are postponed until after the M2 submission. Before a run with the categorizer: give the configurations real `categorization` settings, and let `run_report.py` and `repair_sweep.py` count its calls. Both refuse such a run for now.

## 1. Where to start

| | |
| --- | --- |
| Branch | `18-m2-experiment-tools`, based on `main` at `7cc83de` |
| Commit | The newest commit of that branch. Its hash is in the comment for you on the PR. The code is in `c1099c9`, the documents in `ca5b998` |
| After the PR is merged | Continue from `main` |

Work on your own branch, so that this PR stays reviewable:

```bash
git fetch origin
git switch -c 19-m2-evaluation-runs origin/18-m2-experiment-tools
uv sync
```

## 2. Already done: do not repeat

- **Research:** candidates, prices, privacy terms, Gemini and the student credits, with sources ([ADR 9](adr/0009-provider-and-model.md)).
- **Implementation:** Extraction, Retry, Fallback, Repair Loop, audit file, preflight, usage report, Repair Limit sweep and GEPA ([tools](../eval/experiments/README.md#tools)).
- **Configurations:** three candidates and the four Repair Loop arms, in `eval/experiments/`.
- **Baseline run:** `eval/runs/baseline-v2-dev-2026-12-25`, with 50 of 98 totals correct.
- **Offline tests** of the complete workflow. Run the suite again only after code changes and once at the end.

The permanent [handover](m2-aviel-handover.md) shows what is ready for each of your tasks, and where the numbers of the report come from.

## 3. Checklist

### A. Immediate, no model needed

- [ ] Review the PR of `18-m2-experiment-tools`.
- [ ] Send the questions of [section 4](#4-approvals) now, because the answers take the longest.
- [ ] Merge the contract and set the tag ([section 6](#6-contract-and-tag)).
- [ ] Answer the ten questions of [PR #29](https://github.com/tevel-schlez/ReceiptLens/pull/29).
- [ ] Agree with Shay how the harness opens `test_official` once. There is no command for it yet.
- [ ] Hold the handover talk with Tevel, and record it in the [handover](m2-aviel-handover.md#handover-talk).
- [ ] Write the hypothesis and the prediction in the [hook experiment](m2-hook-experiment.md#hypothesis-and-prediction), and the predictions for the other runs.
- [ ] Start `docs/m2-eval-report.md` with its 11 sections. Sections 1, 8 and 10 can be written in part already.

### B. External blockers

- [ ] Course staff: the ID of Gemini 3.1 Flash-Lite, only if the team wants this option.
- [ ] Team: the approvals of section 4.
- [ ] API keys, with a spending limit at the provider.
- [ ] Roni: the ADR 14 rows, and the categorizer.

### C. Experiments, in this order

- [ ] Smoke test, then the candidates on `dev_validation` ([8.1](#81-smoke-test-and-candidates), [8.2](#82-comparison-with-the-baseline)).
- [ ] Decide ADR 9 ([section 5](#5-choose-the-model-and-finish-adr-9)).
- [ ] GEPA, then compiled against uncompiled ([8.3](#83-gepa-and-the-compiled-program)).
- [ ] The four Repair Loop arms and the sweep ([8.4](#84-repair-loop-and-repair-limit)), then decide ADR 10 ([section 9](#9-finish-adr-10-and-the-report)).
- [ ] The single final run ([section 10](#10-final-run-and-submission)).

### D. Submission

- [ ] Finish the report, ADR statuses and documents ([sections 9 to 11](#9-finish-adr-10-and-the-report)).
- [ ] Delete this file and commit its removal.

**If there is not enough time for every run:** keep the order above. Do not skip an approval, the tag or a prediction to save time. Report every missing run as "not done", with the reason.

## 4. Approvals

Ask in the PR or the team chat, by number, and record who answered and when in the journal.

| # | Question | Who answers | Record it in |
| --- | --- | --- | --- |
| 1 | Finalists GPT-5.4 mini and Claude Haiku 4.5, and the [decision rule](../eval/experiments/adr-0009/README.md#decision-rule-proposed-fix-it-before-the-run) | Whole team | ADR 9 |
| 2 | Both providers may get CORD v2 images before the choice, without redaction, although they keep inputs for up to 30 days | Whole team, Roni for ADR 14 | ADR 14 |
| 3 | API keys and the **proposed** budget of 30 USD | Whole team | Journal |
| 4 | What a Retry changes after a schema failure | Whole team | [Retry and Fallback Policy](retry-fallback-policy.md) |
| 5 | ADR 19 (decomposition) and the Retry and Fallback Policy | Whole team | Their status |
| 6 | Only for Gemini: does an ID without a date satisfy M2 rule 4? | Course staff, in writing | ADR 9 and the contract |

Text for the course staff:

> M2 asks for a dated model snapshot. Google publishes no dated ID for `gemini-3.1-flash-lite`, only a stable ID with a release date (2026-05-07). We would record the ID, the run date and the version that the provider reports. Does this satisfy the rule?

**After approval 2,** record the models in one commit: the ADR 14 rows, `RECORDED_PROVIDERS` and one test. The [exact steps](../eval/experiments/adr-0009/README.md#record-a-model) are written down. Until then, every live call is refused (EXT-09).

### The Gemini alternative

It could pay for the runs with the $10 monthly developer credits of a member's Google AI Pro student plan. All planned runs would cost about $3.60 to $7.20. It is **not available now.** All of these have to be true first:

1. The course staff accept the ID (question 6), and the contract is reworded **before** the tag.
2. The member's [benefits page](https://developers.google.com/profile/help/benefits) shows the credit. Student plans probably qualify, but Google does not say so.
3. Someone accepts a prepayment of usually $5, which is not refundable.
4. The team approves its [ADR 14 row](adr/0009-provider-and-model.md#gemini-as-a-zero-cost-option), for the **paid tier only.** The free tier trains on inputs, which EXT-09 forbids.

Then use `eval/experiments/adr-0009/gemini-3.1-flash-lite.json`, the key `GEMINI_API_KEY`, and the endpoint `https://generativelanguage.googleapis.com/v1beta` in `RECORDED_PROVIDERS`. The full workflow was not tested with Google's answer format, so check the smoke test carefully: tokens, cost and the reported model must not be empty.

## 5. Choose the model and finish ADR 9

1. Apply the approved decision rule to the results of 8.1 and 8.2. In short: exclude a model that fails the smoke test, costs more than 0.02 USD per Receipt on average, has a 95th percentile latency above 30 s, or does not beat the Baseline. Then p < 0.05 in the McNemar test on Total Exact Match decides. In a tie, the tie-breakers of the rule decide.
2. Look at every Receipt in `rules_pass_with_wrong_total`. These errors are the most harmful.
3. Fill in the Decision section of [ADR 9](adr/0009-provider-and-model.md#decision): model, Fallback, date, who approved, link to the runs. If the team departs from the recommendation, add the line "The agent proposed X; we chose Y because Z."
4. Set the status in ADR 9 and in the [index](adr/README.md). Remove the model that was not chosen from ADR 14 and `RECORDED_PROVIDERS`, unless it is the Fallback.

## 6. Contract and tag

The frozen version 1.0.0 is on `19-m2-contract-freeze` (`c749cf6`). `main` still has the draft.

1. Settle the Gemini question first, or decide to go without it. After the tag, any new wording is an amendment.
2. Bring `main` into your branch. Expect conflicts in `docs/journal.md` and `docs/adr/README.md`: keep both sides. ADR 18 is yours, and ADR 19 is the decomposition.
3. Merge it into `main` through a reviewed PR.
4. Set the tag on the merged commit, **before the first full `dev` run:**

   ```bash
   git switch main && git pull
   git tag -a m2-contract -m "Evaluation contract v1.0.0"
   git push origin m2-contract
   ```

5. Merge `main` into your working branch. `experiment.py` and `optimize.py` check that the tag is part of it.

Every later change needs an entry in `eval/contract-changes.md`: date, old and new value, reason, evidence. This includes `model_id` (now a placeholder) and `repair_limit`, if it changes from 4. Never change a threshold after seeing `test`.

## 7. Categorizer and other dependencies

| Dependency | Why it matters | Owner |
| --- | --- | --- |
| Ten questions of PR #29, then its merge | Without Expense Categories, Auto-post Precision and Coverage (C-01 to C-03) are empty | Roni, answers from the whole team |
| Save one category per Receipt in a run, and count its cost | `more_metrics` accepts categories, but no run saves them yet | Roni, with Shay |
| Harness opens `test_official` once | Final run | Shay, with you |
| Labels, agreement, judge and calibration | Claim C-06 and section 9 of the report | Roni; Tevel labels too |

**Do not use the single final run before the categorizer is connected,** unless the team decides so knowingly. Otherwise the three Auto-post claims can no longer be measured on `test`.

## 8. Commands

From the repository root, in bash. Keys stay in the shell, never in a file.

```bash
export OPENAI_API_KEY=... ANTHROPIC_API_KEY=...
export LITELLM_LOCAL_MODEL_COST_MAP=true
D=$(date +%F)
X=eval/experiments/adr-0009
H=eval/experiments/repair-loop
PREDICTION="<a sentence of the committed prediction, word for word>"

python3 data/fetch_cord.py --split dev                 # open receipts only
sha256sum data/raw/cord-v2/dev_validation.jsonl        # must start with 4e97d6b8, as in the Baseline run
```

If the hash differs, `compare.py` refuses the comparison with the saved Baseline. Then ask Shay before you go on.

Commit everything before each run. Only `eval/runs/` may be uncommitted. Set `PREDICTION` again for each experiment. A run cannot be resumed, and is never repeated because of its score.

### 8.1 Smoke test and candidates

```bash
# Free: lists what is still missing
for M in gpt-5.4-mini claude-haiku-4.5; do
  uv run python eval/experiment.py check --config $X/$M.json --out eval/runs/$M-dev-$D --prediction "$PREDICTION"
done

# Paid: 2 calls per model. Do not run a model that fails
for M in gpt-5.4-mini claude-haiku-4.5; do
  uv run python eval/experiment.py smoke --config $X/$M.json --confirm-paid-calls || echo "STOP: $M failed"
done

# Paid: 100 calls per model
for M in gpt-5.4-mini claude-haiku-4.5; do
  uv run python eval/experiment.py run --config $X/$M.json --out eval/runs/$M-dev-$D \
    --prediction "$PREDICTION" --confirm-paid-calls
done
```

### 8.2 Comparison with the Baseline

```bash
for M in gpt-5.4-mini claude-haiku-4.5; do
  uv run python eval/compare.py --old eval/runs/baseline-v2-dev-2026-12-25 --new eval/runs/$M-dev-$D \
    --out eval/runs/baseline-v2-against-$M-dev-$D.json
done
uv run python eval/compare.py --old eval/runs/gpt-5.4-mini-dev-$D --new eval/runs/claude-haiku-4.5-dev-$D \
  --out eval/runs/gpt-5.4-mini-against-claude-haiku-4.5-dev-$D.json
uv run python eval/run_report.py eval/runs/gpt-5.4-mini-dev-$D eval/runs/claude-haiku-4.5-dev-$D \
  > eval/runs/adr-0009-report-dev-$D.json
```

### 8.3 GEPA and the compiled program

After ADR 9. The example uses GPT-5.4 mini: replace both names if another model is chosen.

```bash
MODEL=openai/gpt-5.4-mini-2026-03-17
BASE=$X/gpt-5.4-mini.json
UNCOMPILED=eval/runs/gpt-5.4-mini-dev-$D              # the run of 8.1
PROGRAM=artifacts/extraction-gepa-$D

uv run python eval/optimize.py --model $MODEL --out $PROGRAM --confirm-paid-calls
```

Read the instructions in `optimization.json`. Note every contradiction with the spec in the [improvement log](improvement-log.md). Commit the folder, then:

```bash
uv run python eval/experiment.py run --config $BASE --compiled-program $PROGRAM/program.json \
  --out eval/runs/compiled-dev-$D --prediction "$PREDICTION" --confirm-paid-calls
uv run python eval/compare.py --old $UNCOMPILED --new eval/runs/compiled-dev-$D \
  --out eval/runs/uncompiled-against-compiled-dev-$D.json
```

### 8.4 Repair Loop and Repair Limit

If the compiled program is submitted, add `--compiled-program $PROGRAM/program.json` to the run command.

```bash
for ARM in arm-0-no-repair arm-1-repair-attempts arm-2-blind-extractions arm-3-both; do
  uv run python eval/experiment.py run --config $H/$ARM.json --model $MODEL --out eval/runs/hook-$ARM-dev-$D \
    --prediction "$PREDICTION" --confirm-paid-calls || break
done

# No model calls
for ARM in arm-1-repair-attempts arm-2-blind-extractions arm-3-both; do
  uv run python eval/compare.py --old eval/runs/hook-arm-0-no-repair-dev-$D --new eval/runs/hook-$ARM-dev-$D \
    --out eval/runs/hook-arm-0-against-$ARM-dev-$D.json
  uv run python eval/repair_sweep.py eval/runs/hook-$ARM-dev-$D > eval/runs/hook-$ARM-sweep-dev-$D.json
done
uv run python eval/run_report.py eval/runs/hook-arm-*-dev-$D/ > eval/runs/hook-report-dev-$D.json
```

### 8.5 Output, cost and how to read it

| Step | Files | Estimated cost, expected / high |
| --- | --- | ---: |
| 8.1, 8.2 | One folder per model with `run.json`, `scores.jsonl`, `predictions.jsonl`, `audit.jsonl`, `metrics.json`, `experiment.json`; the comparisons and the report | $1.75 / $3.20 |
| 8.3 | `program.json`, `optimization.json`, one run folder, one comparison | $3.50 / $6.15 |
| 8.4 | Four run folders, three comparisons, three sweeps, one report | $6.50 / $12.00 |
| Final run | One run folder | $1.90 / $3.50 |

These are estimates before any real call. The categorizer and the judge are not included.

| Look at | Where | How to read it |
| --- | --- | --- |
| Total Exact Match | `run.json` | Contract Must: 0.90 on `test`, and better than the Baseline. On `dev` it only shows whether this is within reach |
| Paired difference | `compare.py` | The 95% interval above 0 shows a gain. A small gap on 98 Receipts is a tie, not proof of equality |
| Field-level F1 | `metrics.json` | Must: lower bound 0.80. GEPA optimises only the total, so check this for the compiled program too |
| Mean cost, 95th percentile latency | `run.json` | At most 0.02 USD and 30 s, including repair |
| Fair comparison | `differences` in `run_report.py` | Only the model, or only the repair settings, may differ. Another `git_sha` is fine if no code changed |
| Failures | `failure_details` | More than 2 rate limit, server or connection errors make the run invalid. Keep the folder and repeat once under another name |
| Unknown cost | `calls_with_unknown_cost` | Report it. Never count it as 0 |

## 9. Finish ADR 10 and the report

**ADR 10**

1. Keep only steps that rescue more Receipts than they break. Read every broken Receipt.
2. Start from `smallest_limit_without_a_later_rescue` in the sweep. One Receipt can decide it, so also compare `rules_pass`, cost and latency.
3. Name the limits of the method: the sweep describes the answers of one run and one switching threshold ([ADR 10](adr/0010-repair-limit.md#proposal)).
4. The team decides. Fill in the Decision section and the status, record a changed `repair_limit` as an amendment, and write the result into the [hook experiment](m2-hook-experiment.md#result).

**Report** (`docs/m2-eval-report.md`): the [handover](m2-aviel-handover.md#where-the-numbers-of-the-report-come-from) names the source of each section.

- Give every threshold a point estimate, a 95% interval and a verdict: pass, fail or inconclusive. What was not measured is "not measured", never "pass".
- Categorize the first failures yourself, before any agent does.
- Section 8 says that the red-team set is left for M3.
- Section 11 links what the measurements changed in the ADRs and in `openspec/`.

## 10. Final run and submission

**Before the single run on `test_official`,** all of this has to be true:

- [ ] ADR 9 and ADR 10 are decided, and the submitted program, its configuration and the contract are committed.
- [ ] The categorizer is connected, or the team has decided to go without it.
- [ ] Shay's change to the harness is reviewed, and tested without sealed data.
- [ ] The prediction for `test` is committed.
- [ ] The team authorised the run, and the journal says so.

Only then unseal the data, as [data/README.md](../data/README.md) describes. Run once, and commit the folder as it is, even if a threshold fails. `test_extended` stays sealed.

**Final checks,** once on the commit that will be submitted:

```bash
uv run pytest
uv run pyright
openspec validate receiptlens-core-flow --strict
uv lock --check
git diff --check origin/main HEAD
```

**Submission:** everything is on `main`, no ADR is still Proposed, and the submitted commit has the tag `m2`. Tevel sets this tag ([#18](https://github.com/tevel-schlez/ReceiptLens/issues/18)). The [M2 brief](https://github.com/melhadad/llm-se-2027/blob/main/M2/milestone_2.md) has the full submission checklist.

## 11. Reviews, documents and decisions that are left

| What | Who |
| --- | --- |
| Reviews of the PR `18-m2-experiment-tools`, PR #28 (agent tools) and PR #29 (categorizer) | The requested reviewers |
| ADR 9, 10, 19, your ADR 18, the judge ADR: Accepted or Rejected | Whole team |
| `docs/verifiability.md`: claims, ladder and artifacts up to date | Aviel |
| `docs/m2-index.md` with owners and reviewers; glossary; `openspec/` | Roni |
| Improvement log and journal after every run | Whoever runs it |
| Session exports in `history/`, linked from the journal | Every member |
| `docs/reflections/m2-<name>.md`, written personally | Every member. Only Shay's exists on this branch |

## 12. Known limits and work for M3

**Known limits**

- The preflight checks that a prediction is quoted, not that it is good or was written by a member.
- `sampling` shows what our code sends. It leaves out the output limit that DSPy adds for Haiku 4.5.
- Anthropic may reject our output schema. The smoke test shows it. A change to the schema is a change to the shared interface (ADR 17).
- A stopped run leaves a folder without `run.json`. It is unfinished, so it does not count as a result.

**Left for M3 by team decision:** the gating policy and CI job, the regression set and the red-team set (items 19 to 21 of the M2 brief). Do not start them now.
