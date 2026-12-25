"""Field-level F1 over the Fields that CORD labels (docs/verifiability.md, section 6.2).

A value matches when its CORD path and its normalised value both equal a labelled value of the same receipt. Each
labelled value is matched at most once. A wrong value is an error and also a miss. A Field that is Not Extracted or
Unreadable, and every Field of a failed Extraction, is a miss.

Three details that section 6.2 leaves open:
- A Sub-item is left out on both sides, because the section does not list `menu.sub`.
- A value that cannot be normalised counts, but never matches, as in Total Exact Match.
- VAL-02 covers amounts only. A quantity is compared as a number, and an item name as text with single spaces.
"""

import random
from collections import Counter
from collections.abc import Callable, Mapping, Sequence
from typing import Any, NamedTuple, cast

from receiptlens_core.amounts import parse_amount, parse_quantity
from receiptlens_core.extraction import Extracted, ExtractorOutput, RawState, RawValue

LINE_FIELDS = {
    "nm": "description",
    "cnt": "quantity",
    "unitprice": "unit_price",
    "price": "line_amount",
    "discountprice": "line_discount",
}
RECEIPT_FIELDS = {
    "sub_total.subtotal_price": "subtotal",
    "sub_total.discount_price": "discount",
    "sub_total.service_price": "service_charge",
    "sub_total.othersvc_price": "other_charge",
    "sub_total.tax_price": "tax",
    "total.total_price": "total",
}

type Values = Counter[tuple[str, object]]  # (CORD path, normalised value); None for a value that cannot be normalised


class Counts(NamedTuple):
    matched: int
    extracted: int
    labelled: int


def _normalise(path: str, text: str) -> object:
    if path == "menu.nm":
        return " ".join(text.split())
    if path == "menu.cnt":
        return parse_quantity(text)
    return parse_amount(text, "IDR")  # CORD is Indonesian


def _as_list(value: Any) -> list[Any]:
    return cast(list[Any], value) if isinstance(value, list) else [value]


def labelled_values(label: Mapping[str, Any]) -> Values:
    """`label` is a CORD `gt_parse`. A group or a value in it can be a list."""
    texts: list[tuple[str, Any]] = []
    for group, keys in (("menu", LINE_FIELDS), ("sub_total", None), ("total", ("total_price",))):
        for part in _as_list(label.get(group)):
            for key, value in cast(dict[str, Any], part).items() if isinstance(part, dict) else ():
                if keys is None or key in keys:
                    texts += [(f"{group}.{key}", text) for text in _as_list(value) if text]
    return Counter((path, _normalise(path, str(text))) for path, text in texts)


def extracted_values(output: ExtractorOutput) -> Values:
    if not isinstance(output, Extracted):
        return Counter()
    raw = output.raw
    fields: list[tuple[str, RawValue | None]] = [(path, getattr(raw, name)) for path, name in RECEIPT_FIELDS.items()]
    for line in raw.line_items.items if raw.line_items else ():
        if not line.is_sub_item:
            fields += [(f"menu.{key}", getattr(line, name)) for key, name in LINE_FIELDS.items()]
    read = [(path, field.text or "") for path, field in fields if field is not None and field.state is RawState.READ]
    return Counter((path, _normalise(path, text)) for path, text in read)


def _count(extracted: Values, labelled: Values, path: str | None = None) -> Counts:
    """The counts of one receipt, for one Field or for all of them."""

    def total(values: Values) -> int:
        return sum(n for (field, _), n in values.items() if path in (None, field))

    matched = Counter({key: n for key, n in (extracted & labelled).items() if key[1] is not None})
    return Counts(total(matched), total(extracted), total(labelled))


def f1(receipts: Sequence[Counts]) -> float | None:
    """Micro-F1: the counts of all receipts are added first. None when there is nothing to find and nothing was extracted."""
    matched, extracted, labelled = (sum(column) for column in zip(*receipts, strict=True))
    return 2 * matched / (extracted + labelled) if extracted + labelled else None


def bootstrap95[T](
    receipts: Sequence[T], statistic: Callable[[Sequence[T]], float | None], resamples: int = 10_000
) -> tuple[float, float]:
    """Percentile interval. Each resample draws whole receipts, so what belongs to one receipt stays together.

    The seed is fixed. A resample for which the statistic is undefined is left out.
    """
    generator = random.Random(17)
    drawn = (statistic(generator.choices(receipts, k=len(receipts))) for _ in range(resamples))
    values = sorted(value for value in drawn if value is not None)
    return values[int(0.025 * len(values))], values[int(0.975 * len(values)) - 1]


def _result(receipts: Sequence[Counts]) -> dict[str, Any]:
    matched, extracted, labelled = (sum(column) for column in zip(*receipts, strict=True))
    return {
        "f1": f1(receipts),
        "bootstrap95": bootstrap95(receipts, f1),
        "precision": matched / extracted if extracted else None,
        "recall": matched / labelled if labelled else None,
        "matched": matched,
        "extracted": extracted,
        "labelled": labelled,
    }


def field_level_f1(outputs: Mapping[str, ExtractorOutput], labels: Mapping[str, Mapping[str, Any]]) -> dict[str, Any]:
    """Micro-F1 over all Fields, and the same for each Field that was labelled or extracted."""
    if outputs.keys() != labels.keys():
        raise ValueError("the outputs and the labels are not of the same receipts")
    pairs = [(extracted_values(outputs[receipt]), labelled_values(labels[receipt])) for receipt in outputs]
    paths = sorted({path for pair in pairs for values in pair for path, _ in values})
    if not paths:
        return {"f1": None, "fields": {}}
    fields = {path: _result([_count(extracted, labelled, path) for extracted, labelled in pairs]) for path in paths}
    return _result([_count(extracted, labelled) for extracted, labelled in pairs]) | {"fields": fields}
