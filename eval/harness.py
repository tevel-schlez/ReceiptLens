"""Run one extractor on an open CORD split and score its totals against the labels.

    uv run python eval/harness.py --split dev_validation --extractor <module> --out eval/runs/<name>-dev-<date>

Adding an extractor needs no change here: see eval/README.md.

The extractor gets image bytes only. Each JSONL row holds the image path and the label, so reading the images
also loads the label text. Its ground_truth value is not parsed into label values or used for scoring until
every prediction has been saved. The core amount
parser is used here, on both the prediction and the label, so every extractor is scored alike.

`all` covers every receipt of the split. `held_out` leaves out those that were seen while the extractor was built. It
is null when the extractor does not say which ones it has seen.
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
from collections.abc import Iterator, Sequence
from datetime import UTC, datetime
from importlib import import_module
from pathlib import Path
from typing import Any, Literal, cast

from receiptlens_core.amounts import parse_amount
from receiptlens_core.extraction import (
    Extracted,
    ExtractionRequest,
    Extractor,
    ExtractorFailure,
    ExtractorOutput,
    RawState,
    complete,
)

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data/raw/cord-v2"
MANIFEST: dict[str, Any] = json.loads((ROOT / "data/manifests/cord_v2_splits.json").read_text(encoding="utf-8"))
CURRENCY = "IDR"  # CORD is Indonesian


def open_split(split: str) -> dict[str, Any]:
    """The manifest entry of a split that may be read. A sealed split and any name outside the manifest are refused."""
    if split not in MANIFEST["splits"]:
        raise ValueError(f"{split!r} is not a split of the manifest")
    if MANIFEST["splits"][split]["sealed"]:
        raise ValueError(f"{split} is sealed")
    return MANIFEST["splits"][split]


def rows(raw_dir: Path, split: str) -> list[tuple[str, dict[str, Any]]]:
    """(receipt, row) for every receipt of the split.

    Every read of the dataset goes through here, so none can open a sealed split or its rows, and none can use a split
    with missing or repeated receipts. The same photo under two IDs is allowed, and it occurs in CORD.
    """
    spec = open_split(split)
    found: list[tuple[str, dict[str, Any]]] = []
    with (raw_dir / f"{split}.jsonl").open(encoding="utf-8") as lines:
        for row in map(json.loads, lines):
            if row["hf_split"] != spec["hf_split"] or row["row_idx"] not in spec["indices"]:
                raise ValueError(f"{row['hf_split']} row {row['row_idx']} is not a receipt of {split}")
            found.append((f"{split}/{row['row_idx']}", row))
    counts = Counter(row["row_idx"] for _, row in found)
    missing = [n for n in spec["indices"] if n not in counts]
    repeated = [n for n in spec["indices"] if counts[n] > 1]
    if missing or repeated:
        raise ValueError(f"{split} is not complete: missing rows {missing}, repeated rows {repeated}")
    return found


def images(raw_dir: Path, split: str) -> Iterator[tuple[str, bytes]]:
    """(receipt, image bytes). The label in the same row is not passed on."""
    for receipt, row in rows(raw_dir, split):
        image = (raw_dir / row["image"]).read_bytes()
        if hashlib.sha256(image).hexdigest() != row["image_sha256"]:
            raise ValueError(f"the image of {receipt} differs from the fetched one")
        yield receipt, image


def media_type(receipt: str, image: bytes) -> Literal["image/jpeg", "image/png"]:
    """The format that the first bytes show. A file name can be wrong."""
    if image.startswith(b"\xff\xd8\xff"):
        return "image/jpeg"
    if image.startswith(b"\x89PNG\r\n\x1a\n"):
        return "image/png"
    raise ValueError(f"the image of {receipt} is neither JPEG nor PNG")


def _identities(row: dict[str, Any]) -> set[str]:
    """Two rows are the same receipt when they have the same photo or are the same row of CORD."""
    return {row["image_sha256"], f"{row['hf_split']}/{row['row_idx']}"}


def seen_receipts(raw_dir: Path, split: str, seen: frozenset[str]) -> list[str]:
    """The receipts of `split` that are in `seen`, also when `seen` has the same receipt under another ID."""
    known: dict[str, set[str]] = {}
    for name in sorted({receipt.split("/")[0] for receipt in seen}):
        known |= {receipt: _identities(row) for receipt, row in rows(raw_dir, name) if receipt in seen}
    if missing := seen - known.keys():
        raise ValueError(f"SEEN has receipts that are not in the dataset: {sorted(missing)}")
    identities = set[str]().union(*known.values())
    return [receipt for receipt, row in rows(raw_dir, split) if _identities(row) & identities]


def gold_labels(raw_dir: Path, split: str) -> dict[str, dict[str, Any]]:
    return {receipt: json.loads(row["ground_truth"])["gt_parse"] for receipt, row in rows(raw_dir, split)}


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


def all_known(values: Sequence[float | None]) -> list[float] | None:
    """The values, or None when one of them is unknown: an unknown value is not 0 (`Provenance`)."""
    known = [value for value in values if value is not None]
    return known if len(known) == len(values) else None


def git(*arguments: str) -> str:
    return subprocess.run(["git", *arguments], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()


def load_extractor(module_name: str) -> tuple[Extractor, frozenset[str] | None]:
    """What the module's `create()` returns, and its `SEEN` receipts. None means that the module has no list."""
    module = import_module(module_name)
    seen = getattr(module, "SEEN", None)
    return module.create(), None if seen is None else frozenset(seen)


def run(extractor: Extractor, split: str, raw_dir: Path, out: Path, seen: frozenset[str] | None = None) -> None:
    rows(raw_dir, split)  # refuses a sealed or an incomplete split before a folder is made or a receipt is sent
    seen_here = None if seen is None else seen_receipts(raw_dir, split, seen)
    out.mkdir(parents=True)  # fails when the run exists: a finished run is never overwritten
    started = datetime.now(UTC).isoformat(timespec="seconds")
    outputs: dict[str, ExtractorOutput] = {}
    with (out / "predictions.jsonl").open("w", encoding="utf-8", newline="\n") as file:
        for receipt, image in images(raw_dir, split):
            request = ExtractionRequest(image=image, media_type=media_type(receipt, image))
            sent = {"image_sha256": hashlib.sha256(image).hexdigest(), "media_type": request.media_type}
            output = outputs[receipt] = extractor.extract(request)
            record = {"receipt": receipt, "input": sent, "output": output.model_dump(mode="json")}
            file.write(json.dumps(record, ensure_ascii=False) + "\n")
            if isinstance(output, Extracted):
                complete(output.raw, extractor.descriptor)  # raises when the output breaks the Declared Fields

    labels = gold_totals(raw_dir, split)
    outcomes = {receipt: outcome(output, labels[receipt]) for receipt, output in outputs.items()}
    with (out / "scores.jsonl").open("w", encoding="utf-8", newline="\n") as file:
        for receipt, output in outputs.items():
            predicted = output.raw.total.text if isinstance(output, Extracted) and output.raw.total else None
            score = {"receipt": receipt, "outcome": outcomes[receipt], "predicted": predicted, "label": labels[receipt]}
            file.write(json.dumps(score, ensure_ascii=False) + "\n")

    latencies = all_known([output.provenance.latency_seconds for output in outputs.values()])
    costs = [output.provenance.cost_usd for output in outputs.values()]
    known_costs = [cost for cost in costs if cost is not None]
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
        "held_out": None if seen_here is None else summary([o for receipt, o in outcomes.items() if receipt not in seen_here]),
        "seen_during_development": seen_here,
        "unparseable_labels": [r for r, label in labels.items() if label and parse_amount(label, CURRENCY) is None],
        "latency_seconds": None if latencies is None else {
            "p50": statistics.median(latencies),
            "p95": sorted(latencies)[math.ceil(0.95 * len(latencies)) - 1],
        },
        "cost_usd": sum(known_costs) if len(known_costs) == len(costs) else None,  # the total of the run
        "mean_cost_per_receipt_usd": statistics.mean(known_costs) if known_costs else None,  # EXT-10
        "receipts_with_unknown_cost": len(costs) - len(known_costs),  # not in the mean, and never counted as 0
    }
    (out / "run.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


def main(arguments: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Run one extractor on an open CORD split and score its totals.")
    parser.add_argument("--split", required=True, choices=[n for n, s in MANIFEST["splits"].items() if not s["sealed"]])
    parser.add_argument("--extractor", required=True, help="a module with create(), such as receiptlens_ai.my_extractor")
    parser.add_argument("--out", required=True, type=Path, help="a new folder, such as eval/runs/<name>-dev-<date>")
    options = parser.parse_args(arguments)
    extractor, seen = load_extractor(options.extractor)
    run(extractor, options.split, RAW_DIR, options.out, seen)
    print((options.out / "run.json").read_text(encoding="utf-8"))


if __name__ == "__main__":
    main(sys.argv[1:])
