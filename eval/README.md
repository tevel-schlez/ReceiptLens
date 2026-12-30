# Evaluation harness

[harness.py](harness.py) runs one extractor on an open [Dataset Split](../docs/glossary.md#dataset-split), saves everything the extractor returned, and calculates [Total Exact Match](../docs/glossary.md#total-exact-match). It works for every extractor behind the [shared interface](../docs/adr/0017-shared-extractor-interface.md).

## Add an extractor

Write a module in your own folder. `harness.py` does not change. The module needs `create()`, and it can have `SEEN`:

```python
from receiptlens_core.extraction import (
    Extracted, ExtractionRequest, Extractor, ExtractorDescriptor, ExtractorOutput, FieldName, Provenance, validate_raw,
)

SEEN = frozenset({"dev_validation/0"})  # the receipts you looked at while you built the extractor


class MyExtractor:
    descriptor = ExtractorDescriptor(
        extractor_id="my-extractor", version="1", declared_fields=frozenset({FieldName.TOTAL}), supports_repair_attempts=False
    )

    def extract(self, request: ExtractionRequest) -> ExtractorOutput:
        raw = validate_raw({"total": {"state": "unreadable"}}, self.descriptor)  # read request.image here
        return Extracted(raw=raw, provenance=Provenance(extractor_id="my-extractor", version="1"))


def create() -> Extractor:
    return MyExtractor()
```

- **Images:** JPEG or PNG. The harness detects the format from the bytes and passes it as `request.media_type`. An image of another format stops the run.
- **[Declared Fields](../docs/glossary.md#declared-fields):** return exactly these. The run stops at the first output that has another Field or misses one.
- **Failures:** return an `ExtractorFailure` for a timeout, an error or invalid model output. An exception stops the run.
- **Cost and latency:** the extractor reports them in `Provenance`. Leave an unknown value out, and never write 0 for it. If one value is unknown, the latency and the total cost of the whole run are `null`. The mean cost per Receipt uses only the known costs, and `receipts_with_unknown_cost` says how many are missing from it.
- **`SEEN`:** receipts used for prompts, examples, rules or settings, as `<split>/<row>`. The same receipt under another ID is found too, for example in `ci_slice`. Fetch every split that the list names. Without `SEEN`, the held-out result is `null`, which means unknown. An empty list means that you saw nothing.

## Run it

```powershell
python data/fetch_cord.py --split dev
uv run python eval/harness.py --split dev_validation --extractor receiptlens_ai.my_extractor --out eval/runs/my-extractor-dev-<date>
```

`--extractor` is the import name of the module: a file in `eval/`, or a module of an installed package such as `receiptlens_ai`.

The fetched split must hold every receipt that the [manifest](../data/manifests/cord_v2_splits.json) lists for it, each one once. Otherwise the run stops before it creates the folder or calls the extractor.

| File in the run folder | Content |
| --- | --- |
| `predictions.jsonl` | The image hash, the media type and the full output for every receipt. Written before any label value is used |
| `scores.jsonl` | The total of every receipt beside its label |
| `run.json` | Total Exact Match for all receipts and for the held-out ones, the settings, the Git SHA, the dataset hashes, latency, the total cost and the mean cost per Receipt. A folder without it is an unfinished run |

The VLM pipeline also writes an audit file with every model call. Set its path to `audit.jsonl` in the run folder: `metrics.py` then uses the repair and the Expense Category of every Receipt for the Auto-post figures, and it refuses an audit file of other Receipts.

**Expense Categories:** the `categorization` part of the pipeline configuration sets the categorizer: `model`, `max_tries`, `timeout_seconds`, `initial_backoff_seconds` and `max_backoff_seconds`. Its temperature is the one of the run. The category is chosen from the result after repair. Its tokens, cost and time count in the totals of the Receipt, so also in the mean cost per Receipt (EXT-10). With `null` the run has no categories, so it has no Auto-post figures, and its cost leaves categorization out.

## Add a metric

Put it in its own file, not in `harness.py`. `saved_outputs(run_folder)` loads the outputs of a run without the extractor and without labels. `gold_labels(raw_dir, split)` gives the labels of an open split.

[metrics.py](metrics.py) works this way. It takes the same options as `harness.py`, runs it, and saves overall coverage, field-level F1 and the Auto-post figures as `metrics.json` in the run folder.

## Run the VLM

[experiments/README.md](experiments/README.md) has the tools, the preconditions, the order of the runs and their cost. Use [experiment.py](experiment.py) for every VLM run: it refuses to start while an approval, a key or a setting is missing.

## Compare two runs

[compare.py](compare.py) compares two saved runs receipt by receipt.

**Known limitation** (Tevel's review of PR #26, 2026-12-30): overall coverage and Total Exact Match use the saved outcomes, which each run scored with the amount parser of its time. Field-level F1 is calculated again with the current parser. If the parser changed between the two runs, a gain in the first two can come from the parser alone. Before you report such a gain, score the saved outputs of the older run with both parsers. For [versions 1 and 2 of the Baseline](baseline/README.md#comparison-with-version-1) this gave the same 100 results.

## Sealed splits

`test_official` and `test_extended` are refused by every function of the harness that reads the dataset. Read the dataset only through these functions, never by opening its files yourself.
