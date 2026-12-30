"""Field-level F1 (docs/verifiability.md, section 6.2), on made-up receipts. No CORD data is read."""

from typing import Any

import pytest
from receiptlens_core.extraction import Extracted, ExtractorFailure, ExtractorOutput, Provenance, RawExtraction

from field_f1 import bootstrap95, field_level_f1

PROVENANCE = Provenance(extractor_id="fake", version="1")
UNREADABLE = {"state": "unreadable"}
NOT_PRINTED = {"state": "not_printed"}


def read(text: str) -> dict[str, str]:
    return {"state": "read", "text": text}


def line(name: str, amount: str, **other: Any) -> dict[str, Any]:
    empty = {"quantity": NOT_PRINTED, "unit_price": NOT_PRINTED, "line_discount": NOT_PRINTED}
    flags = {"is_sub_item": False, "is_voided": False}
    return empty | flags | {"description": read(name), "line_amount": read(amount)} | other


def extracted(*lines: dict[str, Any], **fields: Any) -> ExtractorOutput:
    items = {"line_items": {"state": "read", "items": list(lines)}} if lines else {}
    return Extracted(raw=RawExtraction.model_validate(items | fields), provenance=PROVENANCE)


def score(*receipts: tuple[ExtractorOutput, dict[str, Any]]) -> dict[str, Any]:
    outputs = {f"r/{n}": output for n, (output, _) in enumerate(receipts)}
    return field_level_f1(outputs, {f"r/{n}": label for n, (_, label) in enumerate(receipts)})


def counts(result: dict[str, Any]) -> tuple[int, int, int]:
    return result["matched"], result["extracted"], result["labelled"]


LABEL = {
    "menu": [
        {"nm": "Kopi Susu", "cnt": "2 x", "unitprice": "10.000", "price": "20.000"},
        {"nm": "Teh", "cnt": "1", "price": "5.000", "discountprice": "-1.000"},
    ],
    "sub_total": {"subtotal_price": "24.000", "tax_price": "2.400"},
    "total": {"total_price": "Rp 26.400", "cashprice": "30.000", "changeprice": "3.600"},
}  # 11 values count: 8 on the lines, subtotal, tax and total. Cash and change are not in section 6.2


def test_a_complete_extraction_scores_one_after_normalisation():
    output = extracted(
        line("Kopi  Susu", "20,000", quantity=read("2"), unit_price=read("10,000")),
        line("Teh", "5000", quantity=read("1x"), line_discount=read("-1,000")),
        subtotal=read("24,000"),
        tax=read("2,400.00"),
        total=read("26400"),
    )
    result = score((output, LABEL))
    assert counts(result) == (11, 11, 11)
    assert (result["f1"], result["precision"], result["recall"], result["bootstrap95"]) == (1.0, 1.0, 1.0, (1.0, 1.0))
    assert set(result["fields"]) == {
        "menu.nm", "menu.cnt", "menu.unitprice", "menu.price", "menu.discountprice",
        "sub_total.subtotal_price", "sub_total.tax_price", "total.total_price",
    }  # fmt: skip


def test_fields_that_are_not_extracted_are_misses():
    result = score((extracted(total=read("26.400"), receipt_date=UNREADABLE), LABEL))  # like the Baseline
    assert counts(result) == (1, 1, 11)
    assert (result["precision"], result["recall"], result["f1"]) == (1.0, 1 / 11, 2 / 12)
    assert result["fields"]["total.total_price"]["f1"] == 1.0
    assert (result["fields"]["menu.nm"]["f1"], result["fields"]["menu.nm"]["labelled"]) == (0.0, 2)


def test_a_wrong_value_is_an_error_and_a_miss():
    assert counts(score((extracted(total=read("26.401")), LABEL))) == (0, 1, 11)


@pytest.mark.parametrize(
    "output",
    [
        extracted(total=UNREADABLE),
        extracted(total=NOT_PRINTED),
        extracted(merchant_name=read("Warung")),
        ExtractorFailure(kind="timeout", detail="", provenance=PROVENANCE),
        ExtractorFailure(kind="error", detail="", provenance=PROVENANCE),
        ExtractorFailure(kind="schema_invalid", detail="", provenance=PROVENANCE),
    ],
)
def test_a_missing_total_or_a_failure_misses_every_labelled_value(output: ExtractorOutput):
    result = score((output, LABEL))
    assert counts(result) == (0, 0, 11)
    assert (result["f1"], result["precision"], result["recall"]) == (0.0, None, 0.0)


def test_a_total_on_a_receipt_without_a_labelled_total_is_an_error():
    assert counts(score((extracted(total=read("9.000")), {"menu": {"nm": "Teh"}, "total": {}}))) == (0, 1, 1)


def test_each_labelled_value_is_matched_once():
    label = {"menu": [{"nm": "Teh", "price": "5.000"}, {"nm": "Teh", "price": "5.000"}]}
    output = extracted(*[line("Teh", "5.000")] * 3)
    assert counts(score((output, label))) == (4, 6, 4)


def test_a_value_matches_only_in_its_own_field():
    assert counts(score((extracted(total=read("24.000")), {"sub_total": {"subtotal_price": "24.000"}}))) == (0, 1, 1)


def test_values_outside_section_6_2_are_left_out_on_both_sides():
    label = {
        "menu": {"nm": "Paket", "num": "12", "vatyn": "Y", "sub": [{"nm": "Es", "price": "1.000"}]},
        "total": {"total_price": "9.000", "cashprice": "10.000", "menuqty_cnt": "1"},
    }
    output = extracted(
        line("Paket", "", line_amount=NOT_PRINTED),
        line("Es", "1.000", is_sub_item=True),
        total=read("9.000"),
        merchant_name=read("Warung"),
        receipt_date=read("25/12/2025"),
        currency_marker=read("Rp"),
        printed_rounding=read("0"),
    )
    assert counts(score((output, label))) == (2, 2, 2)


def test_every_sub_total_label_counts():
    label = {
        "sub_total": {
            "subtotal_price": "1.000", "discount_price": "200", "service_price": "300", "othersvc_price": "400",
            "tax_price": ["500", "600"], "etc": ["700", "800"],
        }
    }  # fmt: skip
    output = extracted(
        subtotal=read("1.000"), discount=read("200"), service_charge=read("300"), other_charge=read("400"), tax=read("600")
    )
    assert counts(score((output, label))) == (5, 5, 8)
    assert counts(score((extracted(tax=read("500")), {"sub_total": [{"tax_price": "500"}, {"etc": "1"}]}))) == (1, 1, 2)


def test_a_value_that_cannot_be_normalised_counts_but_never_matches():
    label = {"menu": {"cnt": "a few"}, "sub_total": {"tax_price": "---"}, "total": {"total_price": "1071.000"}}
    a_few = line("", "", quantity=read("a few"), description=NOT_PRINTED, line_amount=NOT_PRINTED)
    output = extracted(a_few, tax=read("---"), total=read("1071.000"))
    assert counts(score((output, label))) == (0, 3, 3)


def test_micro_f1_pools_the_values_of_all_receipts():
    one = {"total": {"total_price": "1.000"}}
    result = score((extracted(total=read("1.000")), one), (extracted(total=UNREADABLE), LABEL))
    assert counts(result) == (1, 1, 12)
    assert result["f1"] == 2 / 13  # not the mean of the two receipts, 0.5
    assert result["fields"]["total.total_price"]["f1"] == 2 / 3


def test_the_interval_resamples_whole_receipts():
    label = {"menu": [{"nm": f"item {n}", "price": f"{n}.000"} for n in range(1, 21)]}
    right = extracted(*[line(f"item {n}", f"{n}.000") for n in range(1, 21)])
    low, high = score(*[(right, label), (extracted(total=UNREADABLE), label)] * 5)["bootstrap95"]
    # 5 of 10 receipts are right, with 40 values each. Resampling single values would give about 0.63 to 0.70.
    assert low < 0.40 and high > 0.85


def test_the_interval_is_reproducible():
    values = [n * n % 97 for n in range(60)]  # so uneven that two different seeds give different intervals
    intervals = {bootstrap95(values, lambda sample: sum(sample) / len(sample), resamples=200) for _ in range(3)}
    assert len(intervals) == 1


def test_the_outputs_must_cover_exactly_the_labelled_receipts():
    with pytest.raises(ValueError, match="same receipts"):
        field_level_f1({}, {"r/0": LABEL})


def test_a_resample_without_a_value_of_the_field_is_left_out():
    assert bootstrap95([None, 1.0], lambda sample: max((v for v in sample if v is not None), default=None)) == (1.0, 1.0)
