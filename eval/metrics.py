"""The M2 metrics of a run: overall coverage, the Auto-post figures and field-level F1.

    uv run python eval/metrics.py --split dev_validation --extractor <module> --out eval/runs/<name>-dev-<date>

Takes the options of harness.py, runs it, and saves the metrics as metrics.json in the same run folder. The metrics are
calculated from the saved run, so no extractor is needed for them.
"""

import argparse
import json
import math
import sys
from collections import Counter
from collections.abc import Callable, Sequence
from datetime import date, datetime
from pathlib import Path
from typing import Any, NamedTuple

from receiptlens_core.expense_category import ExpenseCategory
from receiptlens_core.extraction import ExtractorDescriptor, ExtractorFailure, ExtractorOutput, FieldName, complete
from receiptlens_core.posting_policy import (
    DecisionRecord,
    PostingOutcome,
    Repair,
    RepairClassification,
    RepairSource,
    check_receipt,
    decide_posting,
    record_decision,
)
from receiptlens_core.receipt_checks import INITIAL_SETTINGS, ReviewReason

import harness
from field_f1 import Counts, f1, field_level_f1
from harness import summary, wilson95


def wilson95_lower_one_sided(correct: int, n: int) -> float:
    z, p = 1.645, correct / n
    return (p + z * z / (2 * n) - z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))) / (1 + z * z / n)


def overall_coverage(outcomes: Sequence[str]) -> dict[str, Any]:
    """The headline figure: totals read correctly, out of every receipt. One without a labelled total is not correct."""
    n, correct = len(outcomes), outcomes.count("correct")
    return {"receipts": n, "correct": correct, "share": correct / n, "wilson95": wilson95(correct, n)}


def decision_records(
    outputs: Sequence[ExtractorOutput],
    descriptor: ExtractorDescriptor,
    today: date,
    categories: Sequence[ExpenseCategory | None] | None = None,
    repairs: Sequence[Repair | None] | None = None,
) -> list[DecisionRecord] | None:
    """The Decision Record of every output, or None when the inputs do not allow a decision.

    `categories` and `repairs` have one entry per output, which is None for a Receipt without a category or a repair.
    An extractor that reads Line Items needs both: a guess could make a Receipt eligible. Without Line Items, as with the
    Baseline, no Receipt is eligible whatever they are (POL-04), so `other` and no repair are assumed.
    `more_metrics` passes the saved ones.
    """
    if FieldName.LINE_ITEMS in descriptor.declared_fields and (categories is None or repairs is None):
        return None

    def decide(output: ExtractorOutput, category: ExpenseCategory | None, repair: Repair | None) -> DecisionRecord:
        if isinstance(output, ExtractorFailure):
            return record_decision(output, decide_posting(output))
        result = complete(output.raw, descriptor)
        receipt = check_receipt(result, today, INITIAL_SETTINGS, category, repair)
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


def saved_audit(run_folder: Path) -> list[dict[str, Any]] | None:
    """The audit record of every Receipt, in the order of predictions.jsonl, or None when the run saved no audit file.

    The audit file is audit.jsonl in the run folder. It must describe the same Receipts, so another run's file is refused.
    """
    path = run_folder / "audit.jsonl"
    if not path.exists():
        return None

    def read(file: Path) -> list[dict[str, Any]]:
        return [json.loads(line) for line in file.read_text(encoding="utf-8").splitlines()]

    audits = read(path)
    predictions = read(run_folder / "predictions.jsonl")
    if [a["image_sha256"] for a in audits] != [p["input"]["image_sha256"] for p in predictions]:
        raise ValueError(f"{path} does not describe the Receipts of this run")
    if [a["final_output"] for a in audits] != [p["output"] for p in predictions]:
        raise ValueError(f"{path} belongs to another run on the same Receipts")
    return audits


def saved_repairs(run_folder: Path) -> list[Repair | None] | None:
    """The repair of every Receipt, or None when the run saved no audit file."""
    audits = saved_audit(run_folder)
    if audits is None:
        return None
    return [
        Repair(RepairClassification(audit["repair_classification"]), RepairSource(audit["repair_source"]))
        if audit["repair_classification"] else None
        for audit in audits
    ]


def saved_categories(run_folder: Path) -> list[ExpenseCategory | None] | None:
    """The Expense Category of every Receipt, or None when the run had no categorizer or saved no audit file.

    The entry of a Receipt without a valid category, or whose Extraction failed, is None (CAT-05).
    """
    audits = saved_audit(run_folder)
    if audits is None or any(audit["configuration"].get("categorization") is None for audit in audits):
        return None
    found = [audit["categorization"] and audit["categorization"]["expense_category"] for audit in audits]
    return [ExpenseCategory(category) if category else None for category in found]


def more_metrics(
    run_folder: Path, raw_dir: Path, categories: Sequence[ExpenseCategory | None] | None = None
) -> dict[str, Any]:
    """The metrics of a saved run. They need only its files and the labels.

    `categories` replaces the Expense Categories that the run saved. Without either, an extractor that reads Line Items has
    no Auto-post figures.
    """
    record = json.loads((run_folder / "run.json").read_text(encoding="utf-8"))
    with (run_folder / "scores.jsonl").open(encoding="utf-8") as lines:
        outcomes = {score["receipt"]: score["outcome"] for score in map(json.loads, lines)}
    outputs = harness.saved_outputs(run_folder)
    ran_on = datetime.fromisoformat(record["started"]).date()  # so that a saved run always gives the same result
    records = decision_records(
        list(outputs.values()),
        ExtractorDescriptor.model_validate(record["extractor"]),
        ran_on,
        saved_categories(run_folder) if categories is None else categories,
        saved_repairs(run_folder),
    )
    in_order = [outcomes[receipt] for receipt in outputs]
    return {
        "overall_coverage": overall_coverage(in_order),
        "auto_post": auto_post(records, in_order) if records else None,
        "field_level_f1": field_level_f1(outputs, harness.gold_labels(raw_dir, record["split"])),
    }


def main(arguments: Sequence[str]) -> None:
    harness.main(arguments)  # it also checks the options
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path)
    out: Path = parser.parse_known_args(arguments)[0].out
    text = json.dumps(more_metrics(out, harness.RAW_DIR), indent=2, ensure_ascii=False) + "\n"
    (out / "metrics.json").write_text(text, encoding="utf-8", newline="\n")
    print(text)


if __name__ == "__main__":
    main(sys.argv[1:])
