"""Compare two saved runs receipt by receipt. No extractor runs, and the run folders are only read.

    uv run python eval/compare.py --old eval/runs/<name> --new eval/runs/<name> --out eval/runs/<name>.json

The totals are compared as docs/verifiability.md, section 7.2, describes: the receipts that became correct and that
stopped being correct, a two-sided exact McNemar test and a paired bootstrap interval. `overall_coverage` is the headline
and counts every receipt. `total_exact_match` leaves out the receipts without a labelled total.
"""

import argparse
import json
import math
import sys
from collections.abc import Sequence
from pathlib import Path
from typing import Any

from receiptlens_core.extraction import ExtractorDescriptor

import harness
from field_f1 import bootstrap95

RAW_DIR = harness.RAW_DIR


def mcnemar_exact(b: int, c: int) -> float:
    """Two-sided: how likely a split at least this uneven is, if both directions are equally likely."""
    n = b + c
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(min(b, c) + 1)) / 2**n)


def mean(values: Sequence[int]) -> float:
    return sum(values) / len(values)


def _scores(run_folder: Path) -> dict[str, dict[str, Any]]:
    with (run_folder / "scores.jsonl").open(encoding="utf-8") as lines:
        return {score["receipt"]: score for score in map(json.loads, lines)}


def _paired(pairs: Sequence[tuple[dict[str, Any], dict[str, Any]]]) -> dict[str, Any]:
    results = [(old["receipt"], old["outcome"] == "correct", new["outcome"] == "correct") for old, new in pairs]
    gained = [receipt for receipt, before, after in results if after and not before]
    lost = [receipt for receipt, before, after in results if before and not after]
    return {
        "receipts": len(results),
        "both_correct": sum(before and after for _, before, after in results),
        "both_not_correct": sum(not before and not after for _, before, after in results),
        "became_correct": gained,
        "stopped_being_correct": lost,
        "difference": (len(gained) - len(lost)) / len(results),
        "bootstrap95": bootstrap95([after - before for _, before, after in results], mean),
        "mcnemar_exact_p": mcnemar_exact(len(gained), len(lost)),
    }


def compare(old: Path, new: Path, raw_dir: Path) -> dict[str, Any]:
    folders = {"old": old, "new": new}
    records = {name: json.loads((folder / "run.json").read_text(encoding="utf-8")) for name, folder in folders.items()}
    scores = {name: _scores(folder) for name, folder in folders.items()}
    if any(len({record[key] for record in records.values()}) > 1 for key in ("split", "dataset_sha256")):
        raise ValueError("the two runs are not on the same receipts")

    def summary(name: str) -> dict[str, Any]:
        record, outcomes = records[name], {receipt: score["outcome"] for receipt, score in scores[name].items()}
        kept = ("extractor", "git_sha", "all", "latency_seconds", "cost_usd")
        descriptor = ExtractorDescriptor.model_validate(record["extractor"])
        more = harness.more_metrics(harness.saved_outputs(folders[name]), outcomes, descriptor, raw_dir, record["split"])
        return {"run": folders[name].name, **{key: record[key] for key in kept}, **more}

    pairs = [(scores["old"][receipt], scores["new"][receipt]) for receipt in scores["old"]]
    return {
        "split": records["old"]["split"],
        "dataset_sha256": records["old"]["dataset_sha256"],
        "old": summary("old"),
        "new": summary("new"),
        "overall_coverage": _paired(pairs),
        "total_exact_match": _paired([(o, n) for o, n in pairs if o["label"] is not None]),
        "changed_receipts": [
            {
                "receipt": o["receipt"],
                "label": o["label"],
                "old": o["outcome"],
                "old_total": o["predicted"],
                "new": n["outcome"],
                "new_total": n["predicted"],
            }
            for o, n in pairs
            if (o["outcome"], o["predicted"]) != (n["outcome"], n["predicted"])
        ],
    }


def main(arguments: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Compare two saved runs on the same receipts.")
    parser.add_argument("--old", required=True, type=Path)
    parser.add_argument("--new", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path, help="a new file, such as eval/runs/<name>.json")
    options = parser.parse_args(arguments)
    text = json.dumps(compare(options.old, options.new, RAW_DIR), indent=2, ensure_ascii=False) + "\n"
    with options.out.open("x", encoding="utf-8", newline="\n") as file:  # "x" fails when the file exists
        file.write(text)
    print(text)


if __name__ == "__main__":
    main(sys.argv[1:])
