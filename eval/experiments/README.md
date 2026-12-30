# M2 run order for the VLM

**Status on 2026-12-30:** the tools are complete and tested offline. Nothing has been run. The choice of the model is [postponed](../../docs/adr/0009-provider-and-model.md). Every step below makes paid calls and needs the approvals in [ADR 9](../../docs/adr/0009-provider-and-model.md#approvals-needed-before-the-experiment). Before every run, a member writes a prediction into the [journal](../../docs/journal.md), and the working tree is committed.

| # | Step | Decides | Expected / high cost |
| --- | --- | --- | ---: |
| 1 | [Compare the two finalists](adr-0009/README.md) | ADR 9 | $1.75 / $3.20 |
| 2 | [Compile the program](#step-2-compile) | `artifacts/` | $2.60 / $4.50 |
| 3 | Run the compiled program, and compare it with the run of step 1 | Which program is submitted | $0.90 / $1.65 |
| 4 | [Repair Loop experiment](../../docs/m2-hook-experiment.md), 4 arms | ADR 10 and the hook | $6.50 / $12.00 |
| 5 | The single sealed run on `test_official` | Contract verdict | $1.90 / $3.50 |
| | **Total** | | **$13.65 / $24.85** |

Proposed budget: **$30, not approved**. The whole team decides ([ADR 9](../../docs/adr/0009-provider-and-model.md#approvals-needed-before-the-experiment)). It leaves room for one repeated run. The categorizer and the judge are not included. The cost of repair assumes that 30% of the Receipts use the whole Repair Limit of 4.

## Tools

| Command | Purpose | Model calls |
| --- | --- | --- |
| [experiment.py](../experiment.py) `check` | Lists everything that still prevents a run | None |
| `experiment.py smoke` | Two calls on a drawn receipt, to see whether the provider accepts the request | 2 |
| `experiment.py run` | Checks again, runs the harness and the metrics, and saves `experiment.json` with the configuration, the prediction and the contract commit | Paid |
| [optimize.py](../optimize.py) | Compiles the program | Paid |
| [compare.py](../compare.py) | Compares two runs Receipt by Receipt, also with the Baseline | None |
| [run_report.py](../run_report.py) | Tokens, cost and failures of every kind of call, sampling parameters, reported model versions, and the conditions in which runs differ | None |
| [repair_sweep.py](../repair_sweep.py) | The Repair Limit sweep of ADR 10 from one run | None |

The model is a setting. A configuration names it, or `--model` fills it in. Only a new provider or model needs a reviewed code change: its entry in `RECORDED_PROVIDERS` (EXT-09).

## Before any paid run

`run` and `optimize.py` refuse to start, without a call or a file, until all of these are true. `check` shows which are missing.

1. ADR 14 and `RECORDED_PROVIDERS` list the model ([how](adr-0009/README.md#record-a-model)).
2. The API key of the provider is set, in the shell only. Set a spending limit at the provider too.
3. `LITELLM_LOCAL_MODEL_COST_MAP=true`, so that the installed price list decides the cost.
4. The frozen contract is merged and the tag `m2-contract` is part of the branch.
5. All files are committed. Folders in `eval/runs/` do not count.
6. `--confirm-paid-calls` states that the team approved the cost.

`run` also needs the receipts, a new output folder, the temperature of the contract, and `--prediction` with a sentence of the prediction in the [journal](../../docs/journal.md).

```bash
export LITELLM_LOCAL_MODEL_COST_MAP=true
MODEL=openai/gpt-5.4-mini-2026-03-17               # the model that ADR 9 chooses
BASE=eval/experiments/adr-0009/gpt-5.4-mini.json   # its configuration
PREDICTION="<a sentence of the prediction>"
UNCOMPILED=eval/runs/<its run folder of step 1>
D=$(date +%F)
```

## Step 2: compile

```bash
uv run python eval/optimize.py --model $MODEL --out artifacts/extraction-gepa-$D --confirm-paid-calls
```

- [optimize.py](../optimize.py) uses GEPA on the 100 receipts of the optimizer slice (ADR 7). It stops after about 250 scored Extractions, at about 5 USD, or when a cost is unknown.
- **Why GEPA:** it only rewrites the instructions. BootstrapFewShot and MIPROv2 with examples would put another Receipt into every request, which EXT-08 forbids.
- A failed request is not in the cost of `optimization.json`. The spending limit at the provider is the hard limit.
- **Read the instructions** in `optimization.json`. Note any that contradict the spec in the [improvement log](../../docs/improvement-log.md), as M2 requires. Then commit the folder.

## Step 3: compiled against uncompiled

```bash
OUT=eval/runs/compiled-dev-$D
uv run python eval/experiment.py run --config $BASE --compiled-program artifacts/extraction-gepa-$D/program.json \
  --out $OUT --prediction "$PREDICTION" --confirm-paid-calls
uv run python eval/compare.py --old $UNCOMPILED --new $OUT --out eval/runs/uncompiled-against-compiled-dev-$D.json
```

**Proposed rule:** submit the compiled program only if its Total Exact Match is higher, with a paired 95% interval above 0, and it stays inside the cost and latency budget. Otherwise submit the uncompiled one, which is simpler and matches the reviewed prompt.

## Step 5: the sealed run

Not possible yet: [harness.py](../harness.py) refuses every sealed split. Shay and Aviel have to add a deliberate way to open `test_official` once.
