"""Run one extractor on an open CORD split and score its totals against the labels.

    uv run python eval/harness.py --split dev_validation --extractor baseline --out eval/runs/<name>

The extractor gets image bytes only. Every prediction is saved before the first label is opened. The core
amount parser is used here, on both the prediction and the label, so every extractor is scored alike.
"""

import argparse
import hashlib
import json
import math
import platform
import statistics
import subprocess
import sys
from collections import Counter
from collections.abc import Callable, Iterator, Mapping, Sequence
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from typing import Any, cast

from receiptlens_core.amounts import parse_amount
from receiptlens_core.extraction import (
    Extracted,
    ExtractionRequest,
    Extractor,
    ExtractorDescriptor,
    ExtractorFailure,
    ExtractorOutput,
    FieldName,
    RawState,
    complete,
)
from receiptlens_core.posting_policy import ExpenseCategory, PostingDecision, PostingOutcome, check_receipt, decide_posting
from receiptlens_core.receipt_checks import CheckSettings

from baseline import extractor as baseline
from field_f1 import field_level_f1

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data/raw/cord-v2"
MANIFEST: dict[str, Any] = json.loads((ROOT / "data/manifests/cord_v2_splits.json").read_text(encoding="utf-8"))
DEVELOPMENT: dict[str, Any] = json.loads((ROOT / "eval/baseline/development_images.json").read_text(encoding="utf-8"))
CURRENCY = "IDR"  # CORD is Indonesian; the Baseline does not read the currency marker

EXTRACTORS: Mapping[str, Callable[[], Extractor]] = {"baseline": baseline.create}  # the VLM extractor is added here


def rows(raw_dir: Path, split: str) -> Iterator[dict[str, Any]]:
    with (raw_dir / f"{split}.jsonl").open(encoding="utf-8") as lines:
        yield from map(json.loads, lines)


def images(raw_dir: Path, split: str) -> Iterator[tuple[str, bytes]]:
    """(receipt, image bytes). The label in the same row is not passed on."""
    for row in rows(raw_dir, split):
        receipt, image = f"{split}/{row['row_idx']}", (raw_dir / row["image"]).read_bytes()
        if hashlib.sha256(image).hexdigest() != row["image_sha256"]:
            raise ValueError(f"the image of {receipt} differs from the fetched one")
        yield receipt, image


def gold_labels(raw_dir: Path, split: str) -> dict[str, dict[str, Any]]:
    return {f"{split}/{row['row_idx']}": json.loads(row["ground_truth"])["gt_parse"] for row in rows(raw_dir, split)}


def gold_totals(raw_dir: Path, split: str) -> dict[str, str | None]:
    """The labelled total of every receipt as printed, or None. Of several values the first counts."""
    totals: dict[str, str | None] = {}
    for receipt, label in gold_labels(raw_dir, split).items():
        group: Any = label.get("total")
        value: Any = cast(dict[str, Any], group).get("total_price") if isinstance(group, dict) else None
        texts = cast(list[Any], value) if isinstance(value, list) else [value]
        totals[receipt] = str(texts[0]) if texts and texts[0] else None
    return totals


def saved_outputs(run_folder: Path) -> dict[str, ExtractorOutput]:
    """The outputs of a finished run, so that a metric can be calculated without running the extractor again."""
    outputs: dict[str, ExtractorOutput] = {}
    with (run_folder / "predictions.jsonl").open(encoding="utf-8") as lines:
        for record in map(json.loads, lines):
            kind = ExtractorFailure if "kind" in record["output"] else Extracted
            outputs[record["receipt"]] = kind.model_validate(record["output"])
    return outputs


def same_total(predicted: str, label: str) -> bool:
    amount = parse_amount(predicted, CURRENCY)
    return amount is not None and amount == parse_amount(label, CURRENCY)


def outcome(output: ExtractorOutput, label: str | None) -> str:
    if label is None:
        return "no_label"
    if isinstance(output, ExtractorFailure):
        return "failed"
    total = output.raw.total
    if total is None or total.state is not RawState.READ:
        return "not_found"
    return "correct" if same_total(total.text or "", label) else "wrong"


def _wilson(correct: int, n: int, z: float) -> tuple[float, float]:
    p = correct / n
    centre, half = p + z * z / (2 * n), z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    scale = 1 + z * z / n
    return (centre - half) / scale, (centre + half) / scale


def wilson95(correct: int, n: int) -> tuple[float, float]:
    return _wilson(correct, n, 1.96)


def wilson95_lower_one_sided(correct: int, n: int) -> float:
    return _wilson(correct, n, 1.645)[0]


def summary(outcomes: Sequence[str]) -> dict[str, Any]:
    """Total Exact Match: a wrong, missing or failed total counts as wrong; only a missing label is left out."""
    counts = Counter(outcomes)
    n = len(outcomes) - counts["no_label"]
    return {
        "receipts": len(outcomes),
        **{name: counts[name] for name in ("correct", "wrong", "not_found", "failed", "no_label")},
        "with_label": n,
        "total_exact_match": counts["correct"] / n if n else None,
        "wilson95": wilson95(counts["correct"], n) if n else None,
    }


def overall_coverage(outcomes: Sequence[str]) -> dict[str, Any]:
    """The headline figure: totals read correctly, out of every receipt. One without a labelled total is not correct."""
    n, correct = len(outcomes), outcomes.count("correct")
    return {"receipts": n, "correct": correct, "share": correct / n, "wilson95": wilson95(correct, n)}


def posting_decisions(outputs: Sequence[ExtractorOutput], descriptor: ExtractorDescriptor) -> list[PostingDecision] | None:
    """The Posting Policy's decisions for an extractor that does not read Line Items, such as the Baseline. Otherwise None.

    Without Line Items no Receipt is eligible, whatever the undecided settings and the Expense Category are (POL-04). The
    settings below therefore cannot change Coverage. They are not decisions of the team, and a category is assumed.
    shortcut: an extractor that reads Line Items needs the decided settings, the categorizer and the Repair Loop first.
    """
    if FieldName.LINE_ITEMS in descriptor.declared_fields:
        return None
    settings = CheckSettings(CURRENCY, {}, {CURRENCY: (1, 10**15)}, day_first=True, max_receipt_age=timedelta(days=36_500))

    def decide(output: ExtractorOutput) -> PostingDecision:
        if isinstance(output, ExtractorFailure):
            return decide_posting(output)
        result = complete(output.raw, descriptor)
        return decide_posting(check_receipt(result, date.today(), settings, ExpenseCategory.OTHER, repair=None))

    return [decide(output) for output in outputs]


def auto_post(decisions: Sequence[PostingDecision], outcomes: Sequence[str]) -> dict[str, Any]:
    """Auto-post Coverage and Precision (docs/verifiability.md, section 6.2). Precision looks at the total only.

    An Auto-posted Receipt without a labelled total counts as not correct, because nothing confirms it.
    """
    posted = [o for decision, o in zip(decisions, outcomes, strict=True) if decision.outcome is PostingOutcome.ELIGIBLE]
    n, k, correct = len(decisions), len(posted), posted.count("correct")
    return {
        "receipts": n,
        "auto_posted": k,
        "coverage": k / n,
        "coverage_wilson95": wilson95(k, n),
        "precision_total_only": correct / k if k else None,
        "precision_wilson95_lower_one_sided": wilson95_lower_one_sided(correct, k) if k else None,
        "review_reasons": dict(Counter(reason.value for decision in decisions for reason in decision.review_reasons)),
    }


def more_metrics(
    outputs: Mapping[str, ExtractorOutput], outcomes: Mapping[str, str], descriptor: ExtractorDescriptor, raw_dir: Path, split: str
) -> dict[str, Any]:
    """The metrics that need only the outputs of a run and the labels, for a new run and for a saved one."""
    decisions = posting_decisions(list(outputs.values()), descriptor)
    in_order = [outcomes[receipt] for receipt in outputs]
    return {
        "overall_coverage": overall_coverage(in_order),
        "auto_post": auto_post(decisions, in_order) if decisions else None,
        "field_level_f1": field_level_f1(outputs, gold_labels(raw_dir, split)),
    }


def git(*arguments: str) -> str:
    return subprocess.run(["git", *arguments], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()


def run(extractor: Extractor, split: str, raw_dir: Path, out: Path, seen: frozenset[str]) -> None:
    if MANIFEST["splits"][split]["sealed"]:
        raise ValueError(f"{split} is sealed")
    out.mkdir(parents=True)  # fails when the run exists: a finished run is never overwritten
    started = datetime.now(UTC).isoformat(timespec="seconds")
    outputs: dict[str, ExtractorOutput] = {}
    with (out / "predictions.jsonl").open("w", encoding="utf-8", newline="\n") as file:
        for receipt, image in images(raw_dir, split):
            outputs[receipt] = extractor.extract(ExtractionRequest(image=image, media_type="image/jpeg"))
            record = {"receipt": receipt, "output": outputs[receipt].model_dump(mode="json")}
            file.write(json.dumps(record, ensure_ascii=False) + "\n")

    labels = gold_totals(raw_dir, split)
    outcomes = {receipt: outcome(output, labels[receipt]) for receipt, output in outputs.items()}
    with (out / "scores.jsonl").open("w", encoding="utf-8", newline="\n") as file:
        for receipt, output in outputs.items():
            predicted = output.raw.total.text if isinstance(output, Extracted) and output.raw.total else None
            score = {"receipt": receipt, "outcome": outcomes[receipt], "predicted": predicted, "label": labels[receipt]}
            file.write(json.dumps(score, ensure_ascii=False) + "\n")

    latencies = sorted(output.provenance.latency_seconds or 0.0 for output in outputs.values())
    result = {
        "started": started,
        "split": split,
        "extractor": extractor.descriptor.model_dump(mode="json"),
        "git_sha": git("rev-parse", "HEAD"),
        "uncommitted_files": git("status", "--porcelain").splitlines(),
        "dataset_sha256": hashlib.sha256((raw_dir / f"{split}.jsonl").read_bytes()).hexdigest(),
        "splits_sha256": MANIFEST["splits_sha256"],
        "python": platform.python_version(),
        "platform": platform.platform(),
        "all": summary(list(outcomes.values())),
        "held_out": summary([o for receipt, o in outcomes.items() if receipt not in seen]),
        "seen_during_development": sorted(seen & outcomes.keys()),
        **more_metrics(outputs, outcomes, extractor.descriptor, raw_dir, split),
        "unparseable_labels": [r for r, label in labels.items() if label and parse_amount(label, CURRENCY) is None],
        "latency_seconds": {
            "p50": statistics.median(latencies),
            "p95": latencies[math.ceil(0.95 * len(latencies)) - 1],
        },
        "cost_usd": sum(output.provenance.cost_usd or 0.0 for output in outputs.values()),
    }
    (out / "run.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


def main(arguments: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Run one extractor on an open CORD split and score its totals.")
    parser.add_argument("--split", required=True, choices=[n for n, s in MANIFEST["splits"].items() if not s["sealed"]])
    parser.add_argument("--extractor", required=True, choices=list(EXTRACTORS))
    parser.add_argument("--out", required=True, type=Path, help="a new folder, such as eval/runs/baseline-dev-<date>")
    options = parser.parse_args(arguments)
    seen = frozenset([*DEVELOPMENT["tuning"], *DEVELOPMENT["check"], *DEVELOPMENT["seen_only"]])
    run(EXTRACTORS[options.extractor](), options.split, RAW_DIR, options.out, seen)
    print((options.out / "run.json").read_text(encoding="utf-8"))


if __name__ == "__main__":
    main(sys.argv[1:])
