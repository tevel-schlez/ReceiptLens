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
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, cast

from receiptlens_core.amounts import parse_amount
from receiptlens_core.extraction import Extracted, ExtractionRequest, Extractor, ExtractorFailure, ExtractorOutput, RawState

from baseline import extractor as baseline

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


def gold_totals(raw_dir: Path, split: str) -> dict[str, str | None]:
    """The labelled total of every receipt as printed, or None. Of several values the first counts."""
    totals: dict[str, str | None] = {}
    for row in rows(raw_dir, split):
        group: Any = json.loads(row["ground_truth"])["gt_parse"].get("total")
        value: Any = cast(dict[str, Any], group).get("total_price") if isinstance(group, dict) else None
        texts = cast(list[Any], value) if isinstance(value, list) else [value]
        totals[f"{split}/{row['row_idx']}"] = str(texts[0]) if texts and texts[0] else None
    return totals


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


def wilson95(correct: int, n: int) -> tuple[float, float]:
    z, p = 1.96, correct / n
    centre, half = p + z * z / (2 * n), z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    scale = 1 + z * z / n
    return (centre - half) / scale, (centre + half) / scale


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
