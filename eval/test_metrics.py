"""The M2 metrics, on made-up receipts and fake extractors. No CORD data is read."""

import json
import sys
from datetime import date
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest
from receiptlens_core.arithmetic import ArithmeticResult, RuleResult, TaxTreatment
from receiptlens_core.expense_category import ExpenseCategory
from receiptlens_core.extraction import Extracted, ExtractionRequest, ExtractorFailure, ExtractorOutput, FieldName, RawExtraction
from receiptlens_core.posting_policy import (
    DecisionRecord,
    PostingDecision,
    PostingOutcome,
    Repair,
    RepairClassification,
    RepairSource,
)
from receiptlens_core.receipt_checks import ReviewReason

import harness
import metrics
from test_harness import Fake, dataset, predictions, printed


class FakeWithLineItems(Fake):
    """Reads every Field. The image says quantity, unit price, line amount and total of a receipt with one Line Item."""

    descriptor = Fake.descriptor.model_copy(update={"declared_fields": frozenset(FieldName)})

    def extract(self, request: ExtractionRequest) -> ExtractorOutput:
        output = super().extract(request)
        if isinstance(output, ExtractorFailure):
            return output
        not_printed = {"state": "not_printed"}
        quantity, unit_price, line_amount, total = ({"state": "read", "text": t} for t in printed(request.image).split())
        line = {
            "description": not_printed, "quantity": quantity, "unit_price": unit_price, "line_discount": not_printed,
            "line_amount": line_amount, "is_sub_item": False, "is_voided": False,
        }  # fmt: skip
        fields = {name: not_printed for name in FieldName} | {"line_items": {"state": "read", "items": [line]}, "total": total}
        return Extracted(raw=RawExtraction.model_validate(fields), provenance=output.provenance)


def run(tmp_path: Path, receipts: list[tuple[str, str | None]], extractor: Fake | None = None) -> dict[str, Any]:
    raw = dataset(tmp_path / "raw", receipts)
    harness.run(extractor or Fake(), "dev_validation", raw, tmp_path / "out")
    return metrics.more_metrics(tmp_path / "out", raw)


def test_one_command_runs_the_extractor_and_saves_the_metrics_beside_the_run(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
):
    monkeypatch.setitem(sys.modules, "fake", SimpleNamespace(create=Fake))
    monkeypatch.setattr(harness, "RAW_DIR", dataset(tmp_path / "raw", [("45.500", "45,500"), ("", "1.000")]))
    out = tmp_path / "out"
    metrics.main(["--split", "dev_validation", "--extractor", "fake", "--out", str(out)])
    assert json.loads((out / "run.json").read_text(encoding="utf-8"))["all"]["correct"] == 1
    saved = json.loads((out / "metrics.json").read_text(encoding="utf-8"))
    assert saved == json.loads(json.dumps(metrics.more_metrics(out, tmp_path / "raw")))
    assert '"overall_coverage"' in capsys.readouterr().out


def test_the_context_of_the_extractor_is_saved_with_every_output(tmp_path: Path):
    harness.run(Fake(context="the prompt"), "dev_validation", dataset(tmp_path / "raw", [("1.000", None), ("timeout", None)]), tmp_path / "out")
    assert [p["output"]["provenance"]["context"] for p in predictions(tmp_path)] == ["the prompt", "the prompt"]


@pytest.mark.parametrize(
    ("correct", "n", "low"), [(52, 52, 0.951), (51, 51, 0.950), (60, 60, 0.957), (59, 60, 0.929), (24, 24, 0.899), (25, 25, 0.902)]
)  # the values of the verification plan, sections 6.2 and 8.1
def test_one_sided_wilson_bound(correct: int, n: int, low: float):
    assert metrics.wilson95_lower_one_sided(correct, n) == pytest.approx(low, abs=0.001)


def record(
    *reasons: ReviewReason, treatment: TaxTreatment | None = TaxTreatment.ADDED, repair: Repair | None = None, dated: bool = True
) -> DecisionRecord:
    """A stored Decision Record. Without a Review Reason the Receipt is Auto-posted."""
    outcome = PostingOutcome.NEEDS_REVIEW if reasons else PostingOutcome.ELIGIBLE
    result = RuleResult.PASS if treatment else RuleResult.UNCHECKABLE
    arithmetic = ArithmeticResult(result, (), result, result, treatment, tax_unverified=False)
    return DecisionRecord(PostingDecision(outcome, reasons), arithmetic, repair, has_valid_date=dated, policy_version="v1")


REVIEW = record(ReviewReason.NO_CATEGORY, ReviewReason.MISSING_DATE)
MEALS, OFFICE, OTHER = ExpenseCategory.MEALS, ExpenseCategory.OFFICE, ExpenseCategory.OTHER


def nonzero(counts: dict[str, int]) -> dict[str, int]:
    return {name: n for name, n in counts.items() if n}


def test_coverage_counts_every_receipt_and_precision_only_the_auto_posted_ones():
    result = metrics.auto_post([record(), record(), REVIEW, REVIEW], ["correct", "wrong", "correct", "failed"])
    assert (result["receipts"], result["auto_posted"], result["coverage"]) == (4, 2, 0.5)
    assert result["coverage_wilson95"] == pytest.approx(harness.wilson95(2, 4))
    assert result["precision_total_only"] == 0.5
    assert result["precision_wilson95"] == pytest.approx(harness.wilson95(1, 2))
    assert result["precision_wilson95_lower_one_sided"] == pytest.approx(metrics.wilson95_lower_one_sided(1, 2))
    assert nonzero(result["review_reasons"]) == {"no_category": 2, "missing_date": 2}


def test_precision_is_undefined_when_nothing_is_auto_posted():
    result = metrics.auto_post([REVIEW], ["correct"])
    assert (result["coverage"], result["precision"], result["precision_total_only"]) == (0.0, None, None)
    assert (result["precision_wilson95"], result["precision_wilson95_lower_one_sided"]) == (None, None)


def test_pol_09_precision_needs_the_total_and_the_expense_category():
    # 60 of 100 are Auto-posted: 57 right, 1 with a wrong total, 2 with a wrong Expense Category.
    # The other 40 Need Review. A Reviewer may confirm them later, but they never count in Precision.
    records = [record()] * 60 + [REVIEW] * 40
    outcomes = ["correct"] * 57 + ["wrong"] + ["correct"] * 42
    categories = [(MEALS, MEALS)] * 58 + [(MEALS, OFFICE)] * 2 + [(None, MEALS)] * 40
    result = metrics.auto_post(records, outcomes, categories)
    assert (result["precision"], result["coverage"]) == (0.95, 0.6)
    assert result["precision_total_only"] == 59 / 60
    assert result["precision_wilson95_lower_one_sided"] == pytest.approx(metrics.wilson95_lower_one_sided(57, 60))
    assert result["auto_posted_with_category_label"] == 60


def test_the_expense_category_counts_only_where_the_team_labelled_it():
    categories = [(MEALS, None), (MEALS, MEALS), (MEALS, OFFICE), (MEALS, None)]
    result = metrics.auto_post([record()] * 4, ["correct", "correct", "correct", "wrong"], categories)
    assert (result["precision"], result["precision_total_only"], result["auto_posted_with_category_label"]) == (0.5, 0.75, 2)


def test_an_auto_posted_receipt_without_a_labelled_total_is_not_correct():
    assert metrics.auto_post([record(), record()], ["correct", "no_label"], [(MEALS, MEALS)] * 2)["precision"] == 0.5


def figures(breakdown: dict[str, Any]) -> dict[str, tuple[int, int, float | None, float | None]]:
    return {
        name: (s["receipts"], s["auto_posted"], s["precision_total_only"], s["totals"]["total_exact_match"])
        for name, s in breakdown.items()
    }


def test_pol_09_breakdown():
    blind = Repair(RepairClassification.TWO_RULES, RepairSource.BLIND_EXTRACTION)
    risky = Repair(RepairClassification.RISKY, RepairSource.REPAIR_ATTEMPT)
    failed = DecisionRecord(
        PostingDecision(PostingOutcome.NEEDS_REVIEW, (ReviewReason.EXTRACTION_FAILED,)), None, None, has_valid_date=False, policy_version="v1"
    )
    result = metrics.auto_post(
        [record(), record(treatment=TaxTreatment.INCLUDED, repair=blind), record(ReviewReason.RISKY_REPAIR, repair=risky), failed],
        ["correct", "wrong", "correct", "failed"],
    )

    assert figures(result["by_tax_treatment"]) == {"added": (2, 1, 1.0, 1.0), "included": (1, 1, 0.0, 0.0), "none": (1, 0, None, 0.0)}
    assert figures(result["by_repair_source"]) == {
        "no_repair": (2, 1, 1.0, 0.5), "blind_extraction": (1, 1, 0.0, 0.0), "repair_attempt": (1, 0, None, 1.0),
    }  # fmt: skip
    assert figures(result["by_repair_classification"]) == {
        "no_repair": (2, 1, 1.0, 0.5), "two_rules": (1, 1, 0.0, 0.0), "risky": (1, 0, None, 1.0),
    }  # fmt: skip
    assert figures(result["by_review_reason"]) == {
        "none": (2, 2, 0.5, 0.5), "risky_repair": (1, 0, None, 1.0), "extraction_failed": (1, 0, None, 0.0),
    }  # fmt: skip


def test_a_receipt_counts_under_each_of_its_review_reasons():
    result = metrics.auto_post([REVIEW, record(ReviewReason.NO_CATEGORY), record()], ["correct", "wrong", "correct"])
    assert figures(result["by_review_reason"]) == {
        "no_category": (2, 0, None, 0.5), "missing_date": (1, 0, None, 1.0), "none": (1, 1, 1.0, 1.0),
    }  # fmt: skip


def test_the_review_reason_distribution_lists_every_reason():
    counts = metrics.auto_post([REVIEW], ["correct"])["review_reasons"]
    assert list(counts) == list(ReviewReason) and sum(counts.values()) == 2


def test_breakdown_by_expense_category_uses_the_label_of_the_team():
    categories = [(MEALS, MEALS), (MEALS, OFFICE), (None, OFFICE), (MEALS, None)]
    result = metrics.auto_post([record(), record(), REVIEW, record()], ["correct", "correct", "wrong", "wrong"], categories)
    assert figures(result["by_expense_category"]) == {
        "meals": (1, 1, 1.0, 1.0), "office": (2, 1, 1.0, 0.5), "not_labelled": (1, 1, 0.0, 0.0),
    }  # fmt: skip
    assert result["by_expense_category"]["office"]["precision"] == 0.0  # the total is right, the Expense Category is not


def test_expense_category_f1_shows_a_rare_category_that_is_never_found():
    # 4 labelled meals, all found; 1 labelled office, extracted as meals; 1 labelled other without a category.
    # The last Receipt has no label, so its category counts nowhere.
    categories = [(MEALS, MEALS)] * 4 + [(MEALS, OFFICE), (None, OTHER), (OFFICE, None)]
    result = metrics.auto_post([record()] * 7, ["correct"] * 7, categories)["expense_category_f1"]
    assert list(result) == list(ExpenseCategory)
    assert result["meals"] == {"matched": 4, "extracted": 5, "labelled": 4, "f1": 8 / 9}
    assert result["office"] == {"matched": 0, "extracted": 0, "labelled": 1, "f1": 0.0}
    assert result["other"] == {"matched": 0, "extracted": 0, "labelled": 1, "f1": 0.0}
    assert result["transport"] == {"matched": 0, "extracted": 0, "labelled": 0, "f1": None}


def test_without_category_labels_no_category_figure_is_invented():
    result = metrics.auto_post([record(), REVIEW], ["correct", "wrong"])
    assert figures(result["by_expense_category"]) == {"not_labelled": (2, 1, 1.0, 0.5)}
    assert {s["f1"] for s in result["expense_category_f1"].values()} == {None}


def test_every_receipt_needs_a_record_and_an_outcome():
    with pytest.raises(ValueError, match="zip"):
        metrics.auto_post([record(), record()], ["correct"])


def test_pol_09_a_dataset_without_dates_gives_the_same_figures():
    outcomes = ["correct", "wrong"]
    assert metrics.auto_post([record(dated=False)] * 2, outcomes) == metrics.auto_post([record()] * 2, outcomes)


def test_overall_coverage_keeps_receipts_without_a_label_in_the_denominator(tmp_path: Path):
    result = run(tmp_path, [("45.500", "45.500"), ("45.501", "45.500"), ("45.500", None), ("", None)])
    assert result["overall_coverage"] == {"receipts": 4, "correct": 1, "share": 0.25, "wilson95": harness.wilson95(1, 4)}
    record = json.loads((tmp_path / "out/run.json").read_text(encoding="utf-8"))
    assert record["all"]["total_exact_match"] == 0.5  # its definition is unchanged


@pytest.mark.parametrize(("correct", "low", "high"), [(48, 0.385, 0.577), (50, 0.404, 0.596)])
def test_wilson_interval_of_the_headline_figures(correct: int, low: float, high: float):
    assert harness.wilson95(correct, 100) == pytest.approx((low, high), abs=0.0005)


def test_an_extractor_without_line_items_is_never_auto_posted(tmp_path: Path):
    result = run(tmp_path, [("45.500", "45.500"), ("Rp 45.500", "45.500"), ("", "45.500"), ("timeout", "45.500")])["auto_post"]
    assert (result["receipts"], result["auto_posted"], result["precision_total_only"]) == (4, 0, None)
    # A category is assumed, so `no_category` is not among the reasons.
    assert nonzero(result["review_reasons"]) == {
        "arithmetic_uncheckable": 3, "missing_date": 3, "missing_total": 1, "extraction_failed": 1,
    }  # fmt: skip
    assert {name: s["receipts"] for name, s in result["by_tax_treatment"].items()} == {"none": 4}
    assert {name: s["receipts"] for name, s in result["by_repair_source"].items()} == {"no_repair": 4}


def test_the_decision_records_use_the_initial_settings(tmp_path: Path):
    result = run(tmp_path, [("Rp 999", "999"), ("Rp 1.000", "1.000"), ("Rp 5.000.001", "5.000.001")])["auto_post"]
    assert result["review_reasons"]["total_out_of_range"] == 2


TODAY = date(2026, 12, 26)
GOOD, BAD_LINE = "2 12.000 24.000 24.000", "3 12.000 24.000 24.000"


def test_auto_post_is_not_reported_for_line_items_without_categories_and_repairs(tmp_path: Path):
    assert run(tmp_path, [(GOOD, "24.000")], FakeWithLineItems())["auto_post"] is None  # it would be eligible
    outputs = list(harness.saved_outputs(tmp_path / "out").values())
    assert metrics.decision_records(outputs, FakeWithLineItems.descriptor, TODAY, categories=[MEALS]) is None
    assert metrics.decision_records(outputs, FakeWithLineItems.descriptor, TODAY, repairs=[None]) is None


def test_auto_post_of_an_extractor_that_reads_line_items(tmp_path: Path):
    # Eligible; Needs Review; failed; and repaired into Amounts that add up, although the labelled total is another one.
    run(tmp_path, [(GOOD, "24.000"), (BAD_LINE, "24.000"), ("timeout", "24.000"), (GOOD, "42.000")], FakeWithLineItems())
    outputs = list(harness.saved_outputs(tmp_path / "out").values())
    repair = Repair(RepairClassification.TWO_RULES, RepairSource.REPAIR_ATTEMPT)
    records = metrics.decision_records(
        outputs, FakeWithLineItems.descriptor, TODAY, categories=[MEALS, MEALS, None, MEALS], repairs=[None, None, None, repair]
    )
    assert records is not None
    result = metrics.auto_post(records, ["correct", "correct", "failed", "wrong"])
    assert (result["receipts"], result["auto_posted"], result["coverage"], result["precision"]) == (4, 2, 0.5, 0.5)
    assert nonzero(result["review_reasons"]) == {
        "arithmetic_uncheckable": 1, "line_rule_failed": 1, "missing_date": 1, "extraction_failed": 1,
    }  # fmt: skip
    assert figures(result["by_tax_treatment"]) == {"added": (2, 2, 0.5, 0.5), "none": (2, 0, None, 0.5)}
    assert figures(result["by_repair_source"]) == {"no_repair": (3, 1, 1.0, 2 / 3), "repair_attempt": (1, 1, 0.0, 0.0)}


def test_a_missing_category_or_a_weak_repair_of_one_receipt_is_used_as_it_is(tmp_path: Path):
    run(tmp_path, [(GOOD, "24.000")] * 2, FakeWithLineItems())
    outputs = list(harness.saved_outputs(tmp_path / "out").values())
    repair = Repair(RepairClassification.ONE_RULE, RepairSource.BLIND_EXTRACTION)
    records = metrics.decision_records(outputs, FakeWithLineItems.descriptor, TODAY, categories=[None, MEALS], repairs=[None, repair])
    assert records is not None
    assert [r.decision.review_reasons for r in records] == [
        (ReviewReason.NO_CATEGORY, ReviewReason.MISSING_DATE), (ReviewReason.REPAIRED_AMOUNT, ReviewReason.MISSING_DATE),
    ]  # fmt: skip


class FakeWithDate(Fake):
    """The image is the receipt date. The total is always the same."""

    descriptor = Fake.descriptor.model_copy(update={"declared_fields": frozenset({FieldName.TOTAL, FieldName.RECEIPT_DATE})})

    def extract(self, request: ExtractionRequest) -> ExtractorOutput:
        fields = {"total": {"state": "read", "text": "1.000"}, "receipt_date": {"state": "read", "text": printed(request.image)}}
        return Extracted(raw=RawExtraction.model_validate(fields), provenance=self.provenance)


def test_a_saved_run_gives_the_same_dates_whenever_its_metrics_are_calculated(tmp_path: Path):
    """The age of a receipt counts from the day of the run, not from the day of the calculation."""
    run(tmp_path, [("25/12/2020", None), ("25/12/2018", None)], FakeWithDate())
    path = tmp_path / "out/run.json"
    record = json.loads(path.read_text(encoding="utf-8")) | {"started": "2021-03-01T09:00:00+00:00"}
    path.write_text(json.dumps(record), encoding="utf-8")
    assert metrics.more_metrics(tmp_path / "out", tmp_path / "raw")["auto_post"]["review_reasons"]["missing_date"] == 1


@pytest.mark.parametrize(("categories", "repairs"), [(2, 1), (1, 2), (2, 0), (0, 2)])
def test_every_output_needs_a_category_and_a_repair_entry(categories: int, repairs: int):
    output = FakeWithLineItems().extract(ExtractionRequest(image=GOOD.encode(), media_type="image/jpeg"))
    with pytest.raises(ValueError, match="zip"):
        metrics.decision_records([output] * 2, FakeWithLineItems.descriptor, TODAY, [MEALS] * categories, [None] * repairs)


def test_a_run_reports_field_level_f1(tmp_path: Path):
    result = run(tmp_path, [("45.500", "45,500"), ("45.501", "45.500"), ("", "45.500"), ("timeout", "45.500")])["field_level_f1"]
    assert (result["matched"], result["extracted"], result["labelled"]) == (1, 2, 4)
    assert result["f1"] == 2 / 6
