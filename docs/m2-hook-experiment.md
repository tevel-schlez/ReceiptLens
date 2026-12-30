# M2 hook experiment: what does the Repair Loop buy?

**Status on 2026-12-30:** designed, and the tools are tested offline. Not run. It waits for ADR 9. The hypothesis and the prediction are empty, because a member writes them before the run. Owner: Aviel ([#19](https://github.com/tevel-schlez/ReceiptLens/issues/19)), with Tevel ([handover](m2-aviel-handover.md)). Design and analysis follow [verifiability.md §7](verifiability.md#7-architectural-hook-experiment-measuring-the-repair-loop) and claim C-07.

## Question

What does the Repair Loop add to Total Exact Match, and what does it cost in money and latency?

## Hypothesis and prediction

```markdown
**Hypothesis** (<member>, <date> <time>): __

**Prediction** (written before the run, <date> <time>, <member>):
Total Exact Match: no repair ≈ __, Repair Attempts ≈ __, Blind Extractions ≈ __, both ≈ __.
Rescued / broken Receipts of the best arm ≈ __ / __. The 3 most common failures will be: __, __, __.
The Baseline has 50 of 98 (known). Cost per Receipt ≈ __; 95th percentile latency ≈ __.
```

## Design

The same 100 receipts of `dev_validation`, model, prompt and temperature 0 in every arm. One try and no Fallback.

| Arm | Configuration | Repair Limit | Blind Extractions | Repair Attempts |
| --- | --- | ---: | --- | --- |
| 0 | [arm-0-no-repair](../eval/experiments/repair-loop/arm-0-no-repair.json) | 0 | Off | Off |
| 1 | [arm-1-repair-attempts](../eval/experiments/repair-loop/arm-1-repair-attempts.json) | 4 | Off | On |
| 2 | [arm-2-blind-extractions](../eval/experiments/repair-loop/arm-2-blind-extractions.json) | 4 | On | Off |
| 3 | [arm-3-both](../eval/experiments/repair-loop/arm-3-both.json) | 4 | On, for the first 2 calls | On |

A Repair Limit of 4 is the value of the contract. A Candidate Value has to appear at least twice (ADR 3). Switching after 2 calls splits the limit evenly, and is a starting value.

## Commands

`MODEL` is the model that ADR 9 chooses. The four files stay unchanged: `--model` fills it in. If the compiled program is submitted, add `--compiled-program <program.json>`. The [preconditions](../eval/experiments/README.md#before-any-paid-run) are the same as for every run.

```bash
X=eval/experiments/repair-loop; D=$(date +%F)
for ARM in arm-0-no-repair arm-1-repair-attempts arm-2-blind-extractions arm-3-both; do
  uv run python eval/experiment.py run --config $X/$ARM.json --model $MODEL --out eval/runs/hook-$ARM-dev-$D \
    --prediction "$PREDICTION" --confirm-paid-calls || break
done

# Analysis: no model calls
for ARM in arm-1-repair-attempts arm-2-blind-extractions arm-3-both; do
  uv run python eval/compare.py --old eval/runs/hook-arm-0-no-repair-dev-$D --new eval/runs/hook-$ARM-dev-$D \
    --out eval/runs/hook-arm-0-against-$ARM-dev-$D.json
  uv run python eval/repair_sweep.py eval/runs/hook-$ARM-dev-$D > eval/runs/hook-$ARM-sweep-dev-$D.json
done
uv run python eval/run_report.py eval/runs/hook-arm-*-dev-$D/ > eval/runs/hook-report-dev-$D.json
```

In the report, `differences` may only list the four repair settings and `git_sha`. A different `git_sha` is acceptable only if no code changed in between.

## Decision rule (from claim C-07)

- An arm helps if it rescues more Receipts than it breaks. An exact McNemar test gives p < 0.05 at 6 rescued and 0 broken, or 10 and 2.
- A member looks at every broken Receipt.
- Mean cost stays at or under 0.02 USD, and the 95th percentile latency at or under 30 s.
- **Repair Limit (ADR 10):** `repair_sweep.py` gives every figure at the limits 0 to 4. Start from `smallest_limit_without_a_later_rescue`. It looks only at the total, and one Receipt can decide it. So also compare `rules_pass`, the broken Receipts, the cost and the latency before choosing.

**Known limits**

- Every arm makes its own First Extraction. Even at temperature 0 these can differ, so a small part of a difference may be noise.
- The sweep describes the answers of this one run. A new run at the chosen limit can give other answers.
- With both steps on, the limits 1 and 2 only make Blind Extractions, because the switch comes after 2 calls. Another threshold needs its own run.
- The latency in the sweep is the measured one without the later calls.
- The limit is chosen on the receipts that it is reported on, so its result is slightly optimistic. The sealed run is the independent check.
- Auto-post Precision cannot be measured until the categorizer is integrated, because every Receipt without an Expense Category Needs Review.

## Result

*Empty until the run. Report every arm with its 95% interval, the cost, the latency, and what the result changed.*
