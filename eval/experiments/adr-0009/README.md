# ADR 9 experiment: two VLMs on `dev_validation`

**Status:** prepared on 2026-12-30, not run and not approved. The decision is postponed ([ADR 9](../../../docs/adr/0009-provider-and-model.md)). No live model call has been made. It supplies the measurement for [ADR 9](../../../docs/adr/0009-provider-and-model.md).

**Question:** which of the two finalists should make the First Extraction?

| File | Purpose |
| --- | --- |
| [gpt-5.4-mini.json](gpt-5.4-mini.json), [claude-haiku-4.5.json](claude-haiku-4.5.json) | The two configurations. They differ only in `primary_model` |
| [gemini-3.1-flash-lite.json](gemini-3.1-flash-lite.json) | The conditional alternative, with the same settings. Use it only if its [blockers](../../../docs/adr/0009-provider-and-model.md#gemini-as-a-zero-cost-option) are resolved. The complete workflow was not tested with the answer format of Google |

The tools are described in the [run order](../README.md#tools).

## Design

| Held constant | Value | Reason |
| --- | --- | --- |
| Receipts | `dev_validation`, all 100, same order | ADR 7 names this split for the choice of ADR 9 |
| Prompt, output schema, image encoding, code | The same commit for both runs | Only the model differs |
| Temperature | 0.0 | `conditions.temperature` in the contract |
| Repair | Off (`repair_limit` 0) | Measures the model alone. Repair is the ADR 10 experiment, on the chosen model |
| Tries, Fallback | 1 try, no Fallback | What a Retry changes after a schema failure is still open, and a Fallback would mix the models |
| Time limit | 60 s per call | Twice the 30 s budget, so that slow calls are measured and not cut off |
| Prices | The price list packaged with DSPy 3.5.1 | It matches the official prices of 2026-12-30. The default would download a newer list at run time |

Not equal, because each provider sets it: the output limit (Haiku 4.5: 64,000 tokens sent by DSPy; GPT-5.4 mini: none sent) and how an image is scaled (at most 3,000 image tokens for GPT-5.4 mini, 1,568 for Haiku 4.5).

## Before the run

The general preconditions are in the [run order](../README.md#before-any-paid-run). This experiment also needs the approvals listed in [ADR 9](../../../docs/adr/0009-provider-and-model.md#approvals-needed-before-the-experiment), and the prediction below in the [journal](../../../docs/journal.md).

### Record a model

In one commit:

1. Add its proposed row of ADR 9 to the table in ADR 14.
2. Add the same entry to `RECORDED_PROVIDERS` in [recorded_providers.py](../../../services/ai/src/receiptlens_ai/recorded_providers.py):

   ```python
   RecordedProvider(
       "OpenAI", "openai/gpt-5.4-mini-2026-03-17", "https://api.openai.com/v1", False,
       "<text of the ADR 14 row>", "https://developers.openai.com/api/docs/guides/your-data",
   ),
   RecordedProvider(
       "Anthropic", "anthropic/claude-haiku-4-5-20251001", "https://api.anthropic.com/v1", False,
       "<text of the ADR 14 row>", "https://privacy.claude.com/en/articles/7996866-how-long-do-you-store-my-organization-s-data",
   ),
   ```

3. Replace `test_ext_09_no_provider_is_recorded_yet`, which requires an empty list.

## Commands

From the repository root, in bash.

```bash
export OPENAI_API_KEY=... ANTHROPIC_API_KEY=...   # in the shell only
export LITELLM_LOCAL_MODEL_COST_MAP=true
X=eval/experiments/adr-0009; D=$(date +%F); PREDICTION="<a sentence of the prediction>"

python3 data/fetch_cord.py --split dev        # open receipts only, about 600 images

# Free: is everything ready?
for M in gpt-5.4-mini claude-haiku-4.5; do
  uv run python eval/experiment.py check --config $X/$M.json --out eval/runs/$M-dev-$D --prediction "$PREDICTION"
done

# Gate: 2 calls per model. Do not run a model that fails
for M in gpt-5.4-mini claude-haiku-4.5; do
  uv run python eval/experiment.py smoke --config $X/$M.json --confirm-paid-calls || echo "STOP: $M failed"
done

# Runs: 100 calls per model
for M in gpt-5.4-mini claude-haiku-4.5; do
  uv run python eval/experiment.py run --config $X/$M.json --out eval/runs/$M-dev-$D \
    --prediction "$PREDICTION" --confirm-paid-calls
done

# Analysis: no model calls
uv run python eval/run_report.py eval/runs/gpt-5.4-mini-dev-$D eval/runs/claude-haiku-4.5-dev-$D \
  > eval/runs/adr-0009-report-dev-$D.json
uv run python eval/compare.py --old eval/runs/gpt-5.4-mini-dev-$D --new eval/runs/claude-haiku-4.5-dev-$D \
  --out eval/runs/gpt-5.4-mini-against-claude-haiku-4.5-dev-$D.json
for M in gpt-5.4-mini claude-haiku-4.5; do
  uv run python eval/compare.py --old eval/runs/baseline-v2-dev-2026-12-25 --new eval/runs/$M-dev-$D \
    --out eval/runs/baseline-v2-against-$M-dev-$D.json
done
```

In the report, `differences` may list only `configuration.retry.primary_model`. `sampling` shows what our code sets. The output limit that DSPy adds for Haiku 4.5 is not in it.

`test_official` and `test_extended` are not used. Do not pass `--i-confirm-unseal-test-for-m2`.

**What the smoke test settles**, because the documentation does not:

- **Haiku 4.5, output schema.** Anthropic allows at most 16 parameters with a union type for this model. Our schema has 12 as written, but 26 if every `$ref` is counted where it is used. The documentation does not say which count applies. If the call fails with status 400, do not start its run. Changing the schema is a change to the shared interface (ADR 17).
- **GPT-5.4 mini, temperature 0.** The OpenAI guide allows a temperature for GPT-5.4 when the reasoning effort is `none`. That is also the default of the mini model, but the guide does not name the mini model.
- Usage and cost are reported for both.

## Measures

| Measure | Source | Contract value (Must) |
| --- | --- | --- |
| **Total Exact Match** (primary), with 95% interval | `run.json` | 0.90, and better than the Baseline |
| Paired difference, exact McNemar test, paired bootstrap interval | `compare.py` | — |
| Overall coverage, Field-level F1 | `metrics.json` | F1 lower bound 0.80 |
| Receipts whose rules all pass, and those among them with a wrong total | `run_report.py` | None. A wrong total that passes the rules is the most harmful error |
| Failures by kind | `run_report.py` | Counted as wrong |
| Mean cost per Receipt | `run.json` | 0.02 USD, including repair and categorization |
| Latency, median and 95th percentile | `run.json` | 95th percentile 30 s, including repair |

The Must values are gates for the sealed split. Here they only show whether a finalist is within reach. Auto-post Precision and Auto-post Coverage stay `null`, because no run has Expense Categories yet.

## Decision rule (proposed; fix it before the run)

1. **Exclude** a finalist that fails the smoke test, has a mean cost above 0.02 USD, has a 95th percentile above 30 s, or does not beat the Baseline (paired 95% interval above 0).
2. If the exact McNemar test on Total Exact Match gives p < 0.05, choose the better one.
3. Otherwise the result is a tie on the primary measure. Choose the one with fewer wrong totals among the Receipts whose rules all pass. If equal, the higher Field-level F1, then the lower mean cost.
4. If both are excluded, neither is chosen, and ADR 9 goes back to the candidates.

**What 98 labelled totals can show:** the test needs a clear split of the Receipts on which the models disagree, such as 6 to 0, 8 to 1 or 10 to 2. A smaller gap is a tie, not proof that the models are equal.

**Invalid run:** if more than 2 Receipts fail with a rate limit, server or connection error, the run measures the provider's availability and not the model. Keep the folder, note it in the journal, and repeat that run once under another name. Never repeat a run because of its score. The harness cannot resume a run that stopped.

## Estimated cost

Assumptions: about 2,000 prompt and schema tokens (8,300 characters), the highest possible number of image tokens, and one call per Receipt. The output size is an estimate from made-up answers with 4 to 10 Line Items. The real image and output sizes are unknown until the first calls.

| | GPT-5.4 mini | Haiku 4.5 |
| --- | ---: | ---: |
| Price per million tokens, input / output | $0.75 / $4.50 | $1.00 / $5.00 |
| Input tokens per call | up to 5,000 | up to 3,900 |
| Cost per Receipt at 1,000 output tokens (expected) | $0.0083 | $0.0089 |
| Cost per Receipt at 2,500 output tokens (high) | $0.0150 | $0.0164 |
| 100 Receipts plus 2 smoke calls, expected / high | $0.84 / $1.53 | $0.91 / $1.67 |

**Total: about $1.75, and $3.20 in the high case.** With one repeated run each, at most about $6.40. The budget for all M2 runs is in the [run order](../README.md).

**The later repair runs:** with a Repair Limit of 4, a Receipt that uses all repair calls costs five times as much. The mean stays under 0.02 USD only while at most about 35% (GPT-5.4 mini) or 31% (Haiku 4.5) of the Receipts do so, and only 8% or 5% in the high case. Categorization comes on top.

## Prediction (a member fills this in before the run)

```markdown
**Prediction** (written before the run, <date> <time>, <member>):
`dev_validation` Total Exact Match: GPT-5.4 mini ≈ __, Haiku 4.5 ≈ __. The better one will be __, because __.
The 3 most common failures will be: __, __, __.
The Baseline has 50 of 98 (known). Cost per Receipt ≈ __ / __; 95th percentile latency ≈ __ / __.

**Observed** (after the run, link to eval/runs/...): ...

**What I believed that was wrong:** ...
```

## Offline test

[test_experiment.py](../../test_experiment.py) runs the complete workflow against a fake server on the same computer, in the formats of OpenAI and Anthropic, with made-up receipts and answers. This shows that the commands and the accounting work. It says nothing about the quality of the models, or about whether the real providers accept the requests.
