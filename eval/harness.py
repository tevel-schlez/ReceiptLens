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
from datetime import UTC, date, datetime
from pathlib import Path
from typing import Any, NamedTuple, cast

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
from receiptlens_core.posting_policy import (
    DecisionRecord,
    ExpenseCategory,
    PostingOutcome,
    Repair,
    check_receipt,
    decide_posting,
    record_decision,
)
from receiptlens_core.receipt_checks import INITIAL_SETTINGS, ReviewReason

from baseline import extractor as baseline
from field_f1 import Counts, f1, field_level_f1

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


def decision_records(
    outputs: Sequence[ExtractorOutput],
    descriptor: ExtractorDescriptor,
    categories: Sequence[ExpenseCategory | None] | None = None,
    repairs: Sequence[Repair | None] | None = None,
) -> list[DecisionRecord] | None:
    """The Decision Record of every output, or None when the inputs do not allow a decision.

    `categories` and `repairs` have one entry per output, which is None for a Receipt without a category or a repair.
    An extractor that reads Line Items needs both: a guess could make a Receipt eligible. Without Line Items, as with the
    Baseline, no Receipt is eligible whatever they are (POL-04), so `other` and no repair are assumed.
    shortcut: `run` does not pass them yet; add that with the categorizer and the Repair Loop.
    """
    if FieldName.LINE_ITEMS in descriptor.declared_fields and (categories is None or repairs is None):
        return None

    def decide(output: ExtractorOutput, category: ExpenseCategory | None, repair: Repair | None) -> DecisionRecord:
        if isinstance(output, ExtractorFailure):
            return record_decision(output, decide_posting(output))
        result = complete(output.raw, descriptor)
        receipt = check_receipt(result, date.today(), INITIAL_SETTINGS, category, repair)
        return record_decision(receipt, decide_posting(receipt))

    if categories is None:
        categories = [ExpenseCategory.OTHER] * len(outputs)
    if repairs is None:
        repairs = [None] * len(outputs)
    return [decide(*inputs) for inputs in zip(outputs, categories, repairs, strict=True)]


class Scored(NamedTuple):
    record: DecisionRecord
    total: str  # the outcome of the total
    category: ExpenseCategory | None = None
    category_label: ExpenseCategory | None = None  # None where the team did not label it


def _auto_post_figures(receipts: Sequence[Scored]) -> dict[str, Any]:
    posted = [r for r in receipts if r.record.decision.outcome is PostingOutcome.ELIGIBLE]
    n, k = len(receipts), len(posted)
    right_total = [r for r in posted if r.total == "correct"]
    correct = sum(r.category_label in (None, r.category) for r in right_total)
    return {
        "receipts": n,
        "auto_posted": k,
        "coverage": k / n,
        "coverage_wilson95": wilson95(k, n),
        "precision": correct / k if k else None,
        "precision_wilson95": wilson95(correct, k) if k else None,
        "precision_wilson95_lower_one_sided": wilson95_lower_one_sided(correct, k) if k else None,
        "precision_total_only": len(right_total) / k if k else None,
        "auto_posted_with_category_label": sum(r.category_label is not None for r in posted),
    }


def _category_f1(receipts: Sequence[Scored], category: ExpenseCategory) -> dict[str, Any]:
    """Over the Receipts whose category the team labelled. A Receipt without a category is a miss, never left out."""
    labelled = [r for r in receipts if r.category_label]
    matched = sum(r.category is category and r.category_label is category for r in labelled)
    counts = Counts(matched, sum(r.category is category for r in labelled), sum(r.category_label is category for r in labelled))
    return counts._asdict() | {"f1": f1([counts])}


def auto_post(
    records: Sequence[DecisionRecord],
    outcomes: Sequence[str],
    categories: Sequence[tuple[ExpenseCategory | None, ExpenseCategory | None]] | None = None,
) -> dict[str, Any]:
    """Auto-post Coverage and Precision with their breakdowns (POL-09; docs/verifiability.md, section 6.2).

    `categories` holds the Expense Category of every Receipt and the team's label, which is None where there is none.
    Precision then looks at the total only. An Auto-posted Receipt without a labelled total counts as not correct.
    A Receipt that a Reviewer confirmed has a record that Needs Review, so Precision never counts it.
    `no_repair` includes a repair that did not make the needed rules pass, because it has no classification (REP-08).
    A Receipt counts under each of its Review Reasons, so those groups overlap; `none` is the Auto-posted Receipts.
    """
    pairs = categories or [(None, None)] * len(records)
    receipts = [Scored(r, total, *pair) for r, total, pair in zip(records, outcomes, pairs, strict=True)]
    reasons = Counter(reason for record in records for reason in record.decision.review_reasons)

    def breakdown(names: Callable[[Scored], Sequence[str]]) -> dict[str, Any]:
        groups: dict[str, list[Scored]] = {}
        for receipt in receipts:
            for name in names(receipt):
                groups.setdefault(name, []).append(receipt)
        return {name: _auto_post_figures(group) | {"totals": summary([r.total for r in group])} for name, group in groups.items()}

    return {
        **_auto_post_figures(receipts),
        "review_reasons": {reason.value: reasons[reason] for reason in ReviewReason},
        "by_tax_treatment": breakdown(lambda r: [(r.record.arithmetic and r.record.arithmetic.tax_treatment) or "none"]),
        "by_repair_source": breakdown(lambda r: [r.record.repair.source if r.record.repair else "no_repair"]),
        "by_repair_classification": breakdown(lambda r: [r.record.repair.classification if r.record.repair else "no_repair"]),
        "by_review_reason": breakdown(lambda r: r.record.decision.review_reasons or ["none"]),
        "by_expense_category": breakdown(lambda r: [r.category_label or "not_labelled"]),
        "expense_category_f1": {category.value: _category_f1(receipts, category) for category in ExpenseCategory},
    }


def more_metrics(
    outputs: Mapping[str, ExtractorOutput], outcomes: Mapping[str, str], descriptor: ExtractorDescriptor, raw_dir: Path, split: str
) -> dict[str, Any]:
    """The metrics that need only the outputs of a run and the labels, for a new run and for a saved one."""
    records = decision_records(list(outputs.values()), descriptor)
    in_order = [outcomes[receipt] for receipt in outputs]
    return {
        "overall_coverage": overall_coverage(in_order),
        "auto_post": auto_post(records, in_order) if records else None,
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
            request = ExtractionRequest(image=image, media_type="image/jpeg")
            sent = {"image_sha256": hashlib.sha256(image).hexdigest(), "media_type": request.media_type}
            outputs[receipt] = extractor.extract(request)
            record = {"receipt": receipt, "input": sent, "output": outputs[receipt].model_dump(mode="json")}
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
