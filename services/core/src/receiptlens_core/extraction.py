"""The shared Extractor interface (docs/adr/0017-shared-extractor-interface.md, EXT-01 to EXT-07).

An extractor returns a `RawExtraction` with only its Declared Fields. `complete` turns it into an
`ExtractionResult` with every Field, and is the only code that writes Not Extracted.
"""

from enum import StrEnum
from typing import Annotated, Literal, Protocol, Self

from pydantic import BaseModel, ConfigDict, Field, StringConstraints, model_validator


class FieldName(StrEnum):
    MERCHANT_NAME = "merchant_name"
    RECEIPT_DATE = "receipt_date"
    CURRENCY_MARKER = "currency_marker"
    LINE_ITEMS = "line_items"
    SUBTOTAL = "subtotal"
    DISCOUNT = "discount"
    TAX = "tax"
    SERVICE_CHARGE = "service_charge"
    OTHER_CHARGE = "other_charge"
    PRINTED_ROUNDING = "printed_rounding"
    TOTAL = "total"


class RawState(StrEnum):
    READ = "read"
    NOT_PRINTED = "not_printed"
    UNREADABLE = "unreadable"


class FieldState(StrEnum):
    READ = "read"
    NOT_PRINTED = "not_printed"
    UNREADABLE = "unreadable"
    NOT_EXTRACTED = "not_extracted"


class _Model(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)


class RawValue(_Model):
    state: RawState
    text: str | None = None  # as printed (EXT-02)

    @model_validator(mode="after")
    def _text_only_when_read(self) -> Self:
        if (self.text is not None) != (self.state is RawState.READ):
            raise ValueError("text must be present if and only if the state is read")
        if self.text is not None and not self.text.strip():
            raise ValueError("text must not be blank: a Field without text was not read")
        return self


class RawLineItem(_Model):
    description: RawValue
    quantity: RawValue
    unit_price: RawValue
    line_discount: RawValue
    line_amount: RawValue
    is_sub_item: bool
    is_voided: bool


class RawLineItems(_Model):
    state: RawState
    items: list[RawLineItem] = []

    @model_validator(mode="after")
    def _items_only_when_read(self) -> Self:
        if bool(self.items) != (self.state is RawState.READ):
            raise ValueError("items must be non-empty if and only if the state is read")
        return self


# None means the Field is absent from the output, and a null that the extractor writes means the same. It is accepted
# for an undeclared Field, which `complete` marks Not Extracted. For a declared Field it is rejected, because the Field
# is missing (EXT-03, checked by `validate_raw`). This is not in the docstring, because DSPy sends that to the model.
class RawExtraction(_Model):
    """What an extractor returns."""

    merchant_name: RawValue | None = None
    receipt_date: RawValue | None = None
    currency_marker: RawValue | None = None
    line_items: RawLineItems | None = None
    subtotal: RawValue | None = None
    discount: RawValue | None = None
    tax: RawValue | None = None
    service_charge: RawValue | None = None
    other_charge: RawValue | None = None
    printed_rounding: RawValue | None = None
    total: RawValue | None = None


class FieldValue(_Model):
    state: FieldState
    text: str | None = None

    @model_validator(mode="after")
    def _text_only_when_read(self) -> Self:
        if (self.text is not None) != (self.state is FieldState.READ):
            raise ValueError("text must be present if and only if the state is read")
        return self


class LineItem(_Model):
    description: FieldValue
    quantity: FieldValue
    unit_price: FieldValue
    line_discount: FieldValue
    line_amount: FieldValue
    is_sub_item: bool
    is_voided: bool


class LineItems(_Model):
    state: FieldState
    items: list[LineItem] = []

    @model_validator(mode="after")
    def _items_only_when_read(self) -> Self:
        if bool(self.items) != (self.state is FieldState.READ):
            raise ValueError("items must be non-empty if and only if the state is read")
        return self


class ExtractionResult(_Model):
    """What validation, repair and posting use: every Field, whichever extractor read it."""

    merchant_name: FieldValue
    receipt_date: FieldValue
    currency_marker: FieldValue
    line_items: LineItems
    subtotal: FieldValue
    discount: FieldValue
    tax: FieldValue
    service_charge: FieldValue
    other_charge: FieldValue
    printed_rounding: FieldValue
    total: FieldValue


class ExtractorDescriptor(_Model):
    extractor_id: str  # e.g. "baseline:tesseract-regex"
    version: str
    declared_fields: frozenset[FieldName]
    supports_repair_attempts: bool


class ExtractionRequest(_Model):
    """Only the image: a call to `extract` cannot carry earlier values or Rule Results."""

    image: bytes
    media_type: Literal["image/jpeg", "image/png"]


class Provenance(_Model):
    """EXT-07. None means unknown or not applicable, never 0."""

    extractor_id: str
    version: str
    model: str | None = None
    prompt_version: str | None = None
    context: str | None = None  # what the model was sent, with its sampling parameters; the image is left out
    raw_output: str | None = None
    input_tokens: int | None = None
    output_tokens: int | None = None
    cost_usd: float | None = None
    latency_seconds: float | None = None


class Extracted(_Model):
    raw: RawExtraction
    provenance: Provenance


class ExtractorFailure(_Model):
    kind: Literal["error", "timeout", "schema_invalid"]
    detail: str
    provenance: Provenance


ExtractorOutput = Extracted | ExtractorFailure


class Extractor(Protocol):
    @property
    def descriptor(self) -> ExtractorDescriptor: ...
    def extract(self, request: ExtractionRequest) -> ExtractorOutput: ...


# [0-9] and not \d, which also matches the digits of other scripts. Without leading zeros a line has one spelling.
_LINE_ITEM_PATH = r"line_items\[(0|[1-9][0-9]*)\]\.(description|quantity|unit_price|line_discount|line_amount)"
# e.g. "subtotal" or "line_items[2].line_amount"
FieldPath = Annotated[str, StringConstraints(pattern=f"^({'|'.join(FieldName)}|{_LINE_ITEM_PATH})$")]


class ViolatedRule(_Model):
    kind: Literal["violated_rule"] = "violated_rule"
    rule: Literal["line_rule", "subtotal_rule", "total_rule"]
    line_index: Annotated[int, Field(ge=0)] | None = None  # Line Rule only
    fields_involved: Annotated[list[FieldPath], Field(min_length=1)]

    @model_validator(mode="after")
    def _line_fits_the_rule(self) -> Self:
        if (self.line_index is not None) != (self.rule == "line_rule"):
            raise ValueError("line_index must be present if and only if the rule is line_rule")
        line = f"line_items[{self.line_index}]."
        if self.rule == "line_rule" and not all(path.startswith(line) for path in self.fields_involved):
            raise ValueError(f"a line_rule involves only the Fields of its own line, {line}*")
        return self


class UnreadableField(_Model):
    kind: Literal["unreadable_field"] = "unreadable_field"
    field: FieldPath


RepairTrigger = Annotated[ViolatedRule | UnreadableField, Field(discriminator="kind")]


class RepairRequest(_Model):
    """Names Fields but has no place for their values, so it cannot give away the target (REP-06).

    `FieldPath` accepts only the path of a Field. A request does not know how many lines the receipt has, so the caller
    must take a line index from the extraction.
    """

    image: bytes
    media_type: Literal["image/jpeg", "image/png"]
    trigger: RepairTrigger


class RepairCapableExtractor(Extractor, Protocol):
    def repair(self, request: RepairRequest) -> ExtractorOutput: ...


def _check_declared(raw: RawExtraction, descriptor: ExtractorDescriptor) -> None:
    present = frozenset(name for name in FieldName if getattr(raw, name) is not None)
    if present != descriptor.declared_fields:
        missing = sorted(descriptor.declared_fields - present)
        undeclared = sorted(present - descriptor.declared_fields)
        raise ValueError(f"declared Fields missing: {missing}; undeclared Fields present: {undeclared}")


def validate_raw(raw: object, descriptor: ExtractorDescriptor) -> RawExtraction:
    """The model boundary (EXT-04). Raises ValueError, which the adapter reports as `schema_invalid`."""
    parsed = RawExtraction.model_validate(raw)
    _check_declared(parsed, descriptor)
    return parsed


def complete(raw: RawExtraction, descriptor: ExtractorDescriptor) -> ExtractionResult:
    """Mark every undeclared Field Not Extracted.

    A failure here is a defect in our code, not in model output. It raises RuntimeError, so that no
    adapter reports it as `schema_invalid`.
    """
    fields: dict[str, object] = {name: {"state": "not_extracted"} for name in FieldName}
    try:
        _check_declared(raw, descriptor)
        return ExtractionResult.model_validate(fields | raw.model_dump(mode="json", exclude_none=True))
    except ValueError as error:
        raise RuntimeError("a validated extraction could not be completed") from error
