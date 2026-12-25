"""The scoring layer, on made-up receipts and a fake extractor. No CORD data is read."""

import hashlib
import json
from pathlib import Path
from typing import Any

import pytest
from receiptlens_core.arithmetic import ArithmeticResult, RuleResult, TaxTreatment
from receiptlens_core.extraction import (
    Extracted,
    ExtractionRequest,
    ExtractorDescriptor,
    ExtractorFailure,
    ExtractorOutput,
    FieldName,
    Provenance,
    RawExtraction,
)
from receiptlens_core.posting_policy import (
    DecisionRecord,
    ExpenseCategory,
    PostingDecision,
    PostingOutcome,
    Repair,
    RepairClassification,
    RepairSource,
)
from receiptlens_core.receipt_checks import ReviewReason

import harness


class Fake:
    """Reads the total from the image bytes; `timeout` and `` stand for a failure and a miss."""

    descriptor = ExtractorDescriptor(
        extractor_id="fake", version="1", declared_fields=frozenset({FieldName.TOTAL}), supports_repair_attempts=False
    )

    def extract(self, request: ExtractionRequest) -> ExtractorOutput:
        provenance = Provenance(extractor_id="fake", version="1", context="the prompt", cost_usd=0.0, latency_seconds=0.5)
        text = request.image.decode()
        if text == "timeout":
            return ExtractorFailure(kind="timeout", detail="", provenance=provenance)
        total = {"state": "read", "text": text} if text else {"state": "unreadable"}
        return Extracted(raw=RawExtraction.model_validate({"total": total}), provenance=provenance)


class FakeWithLineItems(Fake):
    """Reads every Field. The image says quantity, unit price, line amount and total of a receipt with one Line Item."""

    descriptor = Fake.descriptor.model_copy(update={"declared_fields": frozenset(FieldName)})

    def extract(self, request: ExtractionRequest) -> ExtractorOutput:
        output = super().extract(request)
        if isinstance(output, ExtractorFailure):
            return output
        not_printed = {"state": "not_printed"}
        quantity, unit_price, line_amount, total = ({"state": "read", "text": t} for t in request.image.decode().split())
        line = {
            "description": not_printed, "quantity": quantity, "unit_price": unit_price, "line_discount": not_printed,
            "line_amount": line_amount, "is_sub_item": False, "is_voided": False,
        }  # fmt: skip
        fields = {name: not_printed for name in FieldName} | {"line_items": {"state": "read", "items": [line]}, "total": total}
        return Extracted(raw=RawExtraction.model_validate(fields), provenance=output.provenance)


def dataset(folder: Path, receipts: list[tuple[str, str | None]], split: str = "dev_validation") -> Path:
    """Write (what the image says, the labelled total) in the layout of data/fetch_cord.py."""
    (folder / "images").mkdir(parents=True)
    rows: list[str] = []
    for n, (image, label) in enumerate(receipts):
        (folder / f"images/{n}.jpg").write_bytes(image.encode())
        parse = {"total": {} if label is None else {"total_price": label}}
        row = {"row_idx": n, "image": f"images/{n}.jpg", "image_sha256": hashlib.sha256(image.encode()).hexdigest()}
        rows.append(json.dumps(row | {"ground_truth": json.dumps({"gt_parse": parse})}))
    (folder / f"{split}.jsonl").write_text("\n".join(rows), encoding="utf-8")
    return folder


def run(tmp_path: Path, receipts: list[tuple[str, str | None]], extractor: Fake | None = None) -> dict[str, Any]:
    harness.run(extractor or Fake(), "dev_validation", dataset(tmp_path / "raw", receipts), tmp_path / "out", seen=frozenset({"dev_validation/0"}))
    return json.loads((tmp_path / "out/run.json").read_text(encoding="utf-8"))


def test_outcomes_and_denominators(tmp_path: Path):
    result = run(
        tmp_path,
        [
            ("45.500", "45,500"),  # correct: the same amount in another format
            ("45.501", "45.500"),  # wrong
            ("", "45.500"),  # not found
            ("timeout", "45.500"),  # failed
            ("45.500", None),  # no label: not in the denominator
        ],
    )
    assert result["all"] | {"wilson95": None} == {
        "receipts": 5, "correct": 1, "wrong": 1, "not_found": 1, "failed": 1, "no_label": 1,
        "with_label": 4, "total_exact_match": 0.25, "wilson95": None,
    }  # fmt: skip
    held_out = result["held_out"]  # without the photo seen during development
    assert (held_out["receipts"], held_out["correct"], held_out["with_label"]) == (4, 0, 3)
    assert result["seen_during_development"] == ["dev_validation/0"]


def test_an_unparseable_label_is_never_correct_and_is_listed(tmp_path: Path):
    result = run(tmp_path, [("1071.000", "1071.000")])
    assert (result["all"]["correct"], result["all"]["wrong"]) == (0, 1)
    assert result["unparseable_labels"] == ["dev_validation/0"]


def test_run_is_reproducible_from_its_record(tmp_path: Path):
    result = run(tmp_path, [("45.500", "45.500")])
    data = (tmp_path / "raw/dev_validation.jsonl").read_bytes()
    assert result["dataset_sha256"] == hashlib.sha256(data).hexdigest()
    assert (result["split"], result["extractor"]["extractor_id"]) == ("dev_validation", "fake")
    assert len(result["git_sha"]) == 40 and result["splits_sha256"] and result["python"]
    assert result["latency_seconds"] == {"p50": 0.5, "p95": 0.5}
    [prediction] = (tmp_path / "out/predictions.jsonl").read_text(encoding="utf-8").splitlines()
    logged = json.loads(prediction)
    assert logged["input"] == {"image_sha256": hashlib.sha256(b"45.500").hexdigest(), "media_type": "image/jpeg"}
    assert logged["output"]["provenance"]["context"] == "the prompt"
    assert logged["output"]["raw"]["total"]["text"] == "45.500"


def test_a_failed_extraction_keeps_its_input_and_context(tmp_path: Path):
    run(tmp_path, [("timeout", "45.500")])
    logged = json.loads((tmp_path / "out/predictions.jsonl").read_text(encoding="utf-8"))
    assert logged["input"]["image_sha256"] == hashlib.sha256(b"timeout").hexdigest()
    assert (logged["output"]["kind"], logged["output"]["provenance"]["context"]) == ("timeout", "the prompt")


def test_labels_are_opened_only_after_every_prediction_is_saved(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    def gold_totals(raw_dir: Path, split: str) -> dict[str, str | None]:
        assert len((tmp_path / "out/predictions.jsonl").read_text(encoding="utf-8").splitlines()) == 2
        return {"dev_validation/0": "1.000", "dev_validation/1": "2.000"}

    monkeypatch.setattr(harness, "gold_totals", gold_totals)
    assert run(tmp_path, [("1.000", None), ("2.000", None)])["all"]["correct"] == 2


def test_a_finished_run_is_never_overwritten(tmp_path: Path):
    run(tmp_path, [("1.000", "1.000")])
    with pytest.raises(FileExistsError):
        harness.run(Fake(), "dev_validation", tmp_path / "raw", tmp_path / "out", seen=frozenset())


def test_a_changed_image_stops_the_run(tmp_path: Path):
    raw = dataset(tmp_path / "raw", [("1.000", "1.000")])
    (raw / "images/0.jpg").write_bytes(b"9.999")
    with pytest.raises(ValueError, match="dev_validation/0"):
        harness.run(Fake(), "dev_validation", raw, tmp_path / "out", seen=frozenset())


@pytest.mark.parametrize("split", ["test_official", "test_extended"])
def test_sealed_splits_are_refused(split: str, tmp_path: Path):
    with pytest.raises(SystemExit):
        harness.main(["--split", split, "--extractor", "baseline", "--out", str(tmp_path / "out")])
    raw = dataset(tmp_path / "raw", [("1.000", "1.000")], split)
    with pytest.raises(ValueError, match="sealed"):
        harness.run(Fake(), split, raw, tmp_path / "out", seen=frozenset())


@pytest.mark.parametrize(("correct", "n", "low", "high"), [(90, 100, 0.826, 0.945), (0, 10, 0.0, 0.278), (10, 10, 0.722, 1.0)])
def test_wilson_interval(correct: int, n: int, low: float, high: float):
    assert harness.wilson95(correct, n) == pytest.approx((low, high), abs=0.001)


@pytest.mark.parametrize(
    ("correct", "n", "low"), [(52, 52, 0.951), (51, 51, 0.950), (60, 60, 0.957), (59, 60, 0.929), (24, 24, 0.899), (25, 25, 0.902)]
)  # the values of the verification plan, sections 6.2 and 8.1
def test_one_sided_wilson_bound(correct: int, n: int, low: float):
    assert harness.wilson95_lower_one_sided(correct, n) == pytest.approx(low, abs=0.001)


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
    result = harness.auto_post([record(), record(), REVIEW, REVIEW], ["correct", "wrong", "correct", "failed"])
    assert (result["receipts"], result["auto_posted"], result["coverage"]) == (4, 2, 0.5)
    assert result["coverage_wilson95"] == pytest.approx(harness.wilson95(2, 4))
    assert result["precision_total_only"] == 0.5
    assert result["precision_wilson95"] == pytest.approx(harness.wilson95(1, 2))
    assert result["precision_wilson95_lower_one_sided"] == pytest.approx(harness.wilson95_lower_one_sided(1, 2))
    assert nonzero(result["review_reasons"]) == {"no_category": 2, "missing_date": 2}


def test_precision_is_undefined_when_nothing_is_auto_posted():
    result = harness.auto_post([REVIEW], ["correct"])
    assert (result["coverage"], result["precision"], result["precision_total_only"]) == (0.0, None, None)
    assert (result["precision_wilson95"], result["precision_wilson95_lower_one_sided"]) == (None, None)


def test_pol_09_precision_needs_the_total_and_the_expense_category():
    # 60 of 100 are Auto-posted: 57 right, 1 with a wrong total, 2 with a wrong Expense Category.
    # The other 40 Need Review. A Reviewer may confirm them later, but they never count in Precision.
    records = [record()] * 60 + [REVIEW] * 40
    outcomes = ["correct"] * 57 + ["wrong"] + ["correct"] * 42
    categories = [(MEALS, MEALS)] * 58 + [(MEALS, OFFICE)] * 2 + [(None, MEALS)] * 40
    result = harness.auto_post(records, outcomes, categories)
    assert (result["precision"], result["coverage"]) == (0.95, 0.6)
    assert result["precision_total_only"] == 59 / 60
    assert result["precision_wilson95_lower_one_sided"] == pytest.approx(harness.wilson95_lower_one_sided(57, 60))
    assert result["auto_posted_with_category_label"] == 60


def test_the_expense_category_counts_only_where_the_team_labelled_it():
    categories = [(MEALS, None), (MEALS, MEALS), (MEALS, OFFICE), (MEALS, None)]
    result = harness.auto_post([record()] * 4, ["correct", "correct", "correct", "wrong"], categories)
    assert (result["precision"], result["precision_total_only"], result["auto_posted_with_category_label"]) == (0.5, 0.75, 2)


def test_an_auto_posted_receipt_without_a_labelled_total_is_not_correct():
    assert harness.auto_post([record(), record()], ["correct", "no_label"], [(MEALS, MEALS)] * 2)["precision"] == 0.5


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
    result = harness.auto_post(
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
    result = harness.auto_post([REVIEW, record(ReviewReason.NO_CATEGORY), record()], ["correct", "wrong", "correct"])
    assert figures(result["by_review_reason"]) == {
        "no_category": (2, 0, None, 0.5), "missing_date": (1, 0, None, 1.0), "none": (1, 1, 1.0, 1.0),
    }  # fmt: skip


def test_the_review_reason_distribution_lists_every_reason():
    counts = harness.auto_post([REVIEW], ["correct"])["review_reasons"]
    assert list(counts) == list(ReviewReason) and sum(counts.values()) == 2


def test_breakdown_by_expense_category_uses_the_label_of_the_team():
    categories = [(MEALS, MEALS), (MEALS, OFFICE), (None, OFFICE), (MEALS, None)]
    result = harness.auto_post([record(), record(), REVIEW, record()], ["correct", "correct", "wrong", "wrong"], categories)
    assert figures(result["by_expense_category"]) == {
        "meals": (1, 1, 1.0, 1.0), "office": (2, 1, 1.0, 0.5), "not_labelled": (1, 1, 0.0, 0.0),
    }  # fmt: skip
    assert result["by_expense_category"]["office"]["precision"] == 0.0  # the total is right, the Expense Category is not


def test_expense_category_f1_shows_a_rare_category_that_is_never_found():
    # 4 labelled meals, all found; 1 labelled office, extracted as meals; 1 labelled other without a category.
    # The last Receipt has no label, so its category counts nowhere.
    categories = [(MEALS, MEALS)] * 4 + [(MEALS, OFFICE), (None, OTHER), (OFFICE, None)]
    result = harness.auto_post([record()] * 7, ["correct"] * 7, categories)["expense_category_f1"]
    assert list(result) == list(ExpenseCategory)
    assert result["meals"] == {"matched": 4, "extracted": 5, "labelled": 4, "f1": 8 / 9}
    assert result["office"] == {"matched": 0, "extracted": 0, "labelled": 1, "f1": 0.0}
    assert result["other"] == {"matched": 0, "extracted": 0, "labelled": 1, "f1": 0.0}
    assert result["transport"] == {"matched": 0, "extracted": 0, "labelled": 0, "f1": None}


def test_without_category_labels_no_category_figure_is_invented():
    result = harness.auto_post([record(), REVIEW], ["correct", "wrong"])
    assert figures(result["by_expense_category"]) == {"not_labelled": (2, 1, 1.0, 0.5)}
    assert {s["f1"] for s in result["expense_category_f1"].values()} == {None}


def test_every_receipt_needs_a_record_and_an_outcome():
    with pytest.raises(ValueError, match="zip"):
        harness.auto_post([record(), record()], ["correct"])


def test_pol_09_a_dataset_without_dates_gives_the_same_figures():
    outcomes = ["correct", "wrong"]
    assert harness.auto_post([record(dated=False)] * 2, outcomes) == harness.auto_post([record()] * 2, outcomes)


def test_overall_coverage_keeps_receipts_without_a_label_in_the_denominator(tmp_path: Path):
    result = run(tmp_path, [("45.500", "45.500"), ("45.501", "45.500"), ("45.500", None), ("", None)])
    assert result["overall_coverage"] == {"receipts": 4, "correct": 1, "share": 0.25, "wilson95": list(harness.wilson95(1, 4))}
    assert result["all"]["total_exact_match"] == 0.5  # its definition is unchanged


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


GOOD, BAD_LINE = "2 12.000 24.000 24.000", "3 12.000 24.000 24.000"


def test_auto_post_is_not_reported_for_line_items_without_categories_and_repairs(tmp_path: Path):
    assert run(tmp_path, [(GOOD, "24.000")], FakeWithLineItems())["auto_post"] is None  # it would be eligible
    outputs = list(harness.saved_outputs(tmp_path / "out").values())
    assert harness.decision_records(outputs, FakeWithLineItems.descriptor, categories=[MEALS]) is None
    assert harness.decision_records(outputs, FakeWithLineItems.descriptor, repairs=[None]) is None


def test_auto_post_of_an_extractor_that_reads_line_items(tmp_path: Path):
    # Eligible; Needs Review; failed; and repaired into Amounts that add up, although the labelled total is another one.
    run(tmp_path, [(GOOD, "24.000"), (BAD_LINE, "24.000"), ("timeout", "24.000"), (GOOD, "42.000")], FakeWithLineItems())
    outputs = list(harness.saved_outputs(tmp_path / "out").values())
    repair = Repair(RepairClassification.TWO_RULES, RepairSource.REPAIR_ATTEMPT)
    records = harness.decision_records(
        outputs, FakeWithLineItems.descriptor, categories=[MEALS, MEALS, None, MEALS], repairs=[None, None, None, repair]
    )
    assert records is not None
    result = harness.auto_post(records, ["correct", "correct", "failed", "wrong"])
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
    records = harness.decision_records(outputs, FakeWithLineItems.descriptor, categories=[None, MEALS], repairs=[None, repair])
    assert records is not None
    assert [r.decision.review_reasons for r in records] == [
        (ReviewReason.NO_CATEGORY, ReviewReason.MISSING_DATE), (ReviewReason.REPAIRED_AMOUNT, ReviewReason.MISSING_DATE),
    ]  # fmt: skip


@pytest.mark.parametrize(("categories", "repairs"), [(2, 1), (1, 2), (2, 0), (0, 2)])
def test_every_output_needs_a_category_and_a_repair_entry(categories: int, repairs: int):
    output = FakeWithLineItems().extract(ExtractionRequest(image=GOOD.encode(), media_type="image/jpeg"))
    with pytest.raises(ValueError, match="zip"):
        harness.decision_records([output] * 2, FakeWithLineItems.descriptor, [MEALS] * categories, [None] * repairs)


def test_a_run_reports_field_level_f1(tmp_path: Path):
    result = run(tmp_path, [("45.500", "45,500"), ("45.501", "45.500"), ("", "45.500"), ("timeout", "45.500")])["field_level_f1"]
    assert (result["matched"], result["extracted"], result["labelled"]) == (1, 2, 4)
    assert result["f1"] == 2 / 6


def test_saved_outputs_are_the_outputs_of_the_run(tmp_path: Path):
    run(tmp_path, [("45.500", "45.500"), ("", None), ("timeout", "1.000")])
    outputs = harness.saved_outputs(tmp_path / "out")
    assert [type(output) for output in outputs.values()] == [Extracted, Extracted, ExtractorFailure]
    assert outputs["dev_validation/0"] == Fake().extract(ExtractionRequest(image=b"45.500", media_type="image/jpeg"))
