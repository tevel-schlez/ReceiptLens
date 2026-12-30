# pyright: reportMissingTypeStubs=false, reportUnknownMemberType=false

import base64
import json
from collections.abc import Callable, Iterator, Mapping, Sequence
from pathlib import Path
from typing import cast
from unittest.mock import Mock

import dspy
import pytest

from dspy.utils import DummyLM
from dspy.utils.exceptions import (
    AdapterParseError,
    LMAuthError,
    LMBillingError,
    LMConfigurationError,
    LMServerError,
    LMTimeoutError,
    LMTransportError,
    LMUnexpectedError,
    LMUnsupportedModelError,
)

from receiptlens_core.arithmetic import (
    RuleResult,
    normalise,
    validate_arithmetic,
)
from receiptlens_core.extraction import (
    Extracted,
    ExtractionRequest,
    ExtractionResult,
    Extractor,
    ExtractorDescriptor,
    ExtractorFailure,
    ExtractorOutput,
    FieldName,
    FieldState,
    Provenance,
    RawExtraction,
    RepairRequest,
    UnreadableField,
    ViolatedRule,
)
from receiptlens_core.posting_policy import RepairClassification

from receiptlens_ai import vlm_extractor
from receiptlens_ai.pipeline import VLMExtractionPipeline, create, sum_cost, sum_tokens
from receiptlens_ai.retry_fallback import WorkerLimit
from receiptlens_ai.modules import ExtractionModule, RepairModule
from receiptlens_ai.signatures import ExtractionSignature
from receiptlens_ai.vlm_extractor import VLMExtractor
from receiptlens_ai.repair import (
    RepairCallRecord,
    RepairLimit,
    RepairLoopResult,
    SwitchPolicy,
    ValidatedExtraction,
    arithmetic_eligible,
    arithmetic_field_state,
    classify_repair,
    collect_candidate_values,
    detect_changes,
    matching_line_items,
    no_arithmetic_regression,
    no_information_loss,
    proposed_accept_repair,
    proposed_repair_triggers,
    read_fields,
    replace_candidate_value,
    trigger_resolved,
    run_blind_extraction,
    run_blind_phase,
    run_repair_attempt,
    run_repair_loop,
    select_candidate_repair,
    validate_extraction,
)

IMAGE = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk"
    "+A8AAQUBAScY42YAAAAASUVORK5CYII="
)


class Script:
    """Scripted answers and failures. Counts every model call, also a failed or an unexpected one."""

    def __init__(self, steps: Sequence[dict[str, object] | Exception]) -> None:
        self._steps = iter(steps)
        self.calls = 0

    def __iter__(self) -> Iterator[dict[str, object]]:
        return self

    def __next__(self) -> dict[str, object]:
        self.calls += 1
        step = next(self._steps)
        if isinstance(step, Exception):
            raise step
        return step


class StubLM(DummyLM):
    """The extractor calls a copy of its LM. All copies share one Script, so the count is complete."""

    def __init__(self, steps: Sequence[dict[str, object] | Exception]) -> None:
        super().__init__([])
        self.num_retries = 0  # as in the extractor's own LM
        self.script = Script(steps)
        self.answers = self.script

    @property
    def calls(self) -> int:
        return self.script.calls


@pytest.fixture
def extractor() -> VLMExtractor:
    return VLMExtractor(
        model="openai/test-model",
        version="test",
        timeout_seconds=5,
    )


@pytest.fixture
def valid_raw() -> RawExtraction:
    fields = {
        field.value: {"state": "not_printed"}
        for field in FieldName
    }

    fields["total"] = {
        "state": "read",
        "text": "15.90",
    }

    return RawExtraction.model_validate(fields)


def test_descriptor(extractor: VLMExtractor) -> None:
    assert extractor.descriptor.declared_fields == frozenset(FieldName)
    assert extractor.descriptor.supports_repair_attempts


@pytest.mark.parametrize(
    ("failure", "expected_kind"),
    [
        (
            LMTimeoutError("Model timed out"),
            "timeout",
        ),
        (
            LMTransportError("Connection failed"),
            "error",
        ),
        (
            LMUnexpectedError("Unclassified engine failure"),
            "error",
        ),
        (
            AdapterParseError(
                adapter_name="JSONAdapter",
                # DSPy annotates an instance, but its adapters pass the Signature class.
                signature=ExtractionSignature,  # pyright: ignore[reportArgumentType]
                lm_response="Invalid JSON",
                message="Unable to parse model response",
            ),
            "schema_invalid",
        ),
    ],
)
def test_extraction_failure(
    extractor: VLMExtractor,
    monkeypatch: pytest.MonkeyPatch,
    failure: Exception,
    expected_kind: str,
) -> None:
    calls = 0

    def fake_forward(
        self: ExtractionModule,
        image: dspy.Image,
    ) -> dspy.Prediction:
        nonlocal calls
        calls += 1
        raise failure

    monkeypatch.setattr(
        ExtractionModule,
        "forward",
        fake_forward,
    )

    result = extractor.extract(
        ExtractionRequest(
            image=IMAGE,
            media_type="image/png",
        )
    )

    assert isinstance(result, ExtractorFailure)
    assert result.kind == expected_kind
    assert result.provenance.model == "openai/test-model"
    assert result.provenance.latency_seconds is not None
    assert calls == 1

@pytest.mark.parametrize("is_repair", [False, True])
def test_vlm_with_stub_lm(
    extractor: VLMExtractor,
    valid_raw: RawExtraction,
    monkeypatch: pytest.MonkeyPatch,
    is_repair: bool,
) -> None:
    lm = StubLM([
        {"raw_extraction": valid_raw.model_dump(mode="json")}
    ])

    monkeypatch.setattr(extractor, "_lm", lm)

    if is_repair:
        result = extractor.repair(
            RepairRequest(
                image=IMAGE,
                media_type="image/png",
                trigger=UnreadableField(field="total"),
            )
        )
    else:
        result = extractor.extract(
            ExtractionRequest(
                image=IMAGE,
                media_type="image/png",
            )
        )

    assert isinstance(result, Extracted)
    assert result.raw == valid_raw
    assert lm.calls == 1


@pytest.mark.parametrize(
    "invalid_tax",
    [None, {"state": "not_extracted"}],
)
def test_vlm_with_invalid_stub_output(
    extractor: VLMExtractor,
    valid_raw: RawExtraction,
    monkeypatch: pytest.MonkeyPatch,
    invalid_tax: dict[str, str] | None,
) -> None:
    answer = valid_raw.model_dump(mode="json")
    answer["tax"] = invalid_tax

    lm = StubLM([{"raw_extraction": answer}])
    monkeypatch.setattr(extractor, "_lm", lm)

    result = extractor.extract(
        ExtractionRequest(
            image=IMAGE,
            media_type="image/png",
        )
    )

    assert isinstance(result, ExtractorFailure)
    assert result.kind == "schema_invalid"
    assert lm.calls == 1

@pytest.mark.parametrize(
    ("total", "expected"),
    [
        ("200", RuleResult.PASS),
        ("250", RuleResult.FAIL),
    ],
)
def test_extraction_arithmetic_validation(
    extractor: VLMExtractor,
    valid_raw: RawExtraction,
    monkeypatch: pytest.MonkeyPatch,
    total: str,
    expected: RuleResult,
) -> None:
    answer = valid_raw.model_dump(mode="json")

    answer["line_items"] = {
        "state": "read",
        "items": [
            {
                "description": {
                    "state": "read",
                    "text": "Coffee",
                },
                "quantity": {
                    "state": "read",
                    "text": "2",
                },
                "unit_price": {
                    "state": "read",
                    "text": "100",
                },
                "line_discount": {
                    "state": "not_printed",
                },
                "line_amount": {
                    "state": "read",
                    "text": "200",
                },
                "is_sub_item": False,
                "is_voided": False,
            }
        ],
    }

    answer["subtotal"] = {
        "state": "read",
        "text": "200",
    }

    answer["total"] = {
        "state": "read",
        "text": total,
    }

    lm = StubLM([{"raw_extraction": answer}])
    monkeypatch.setattr(extractor, "_lm", lm)

    result = extractor.extract(
        ExtractionRequest(
            image=IMAGE,
            media_type="image/png",
        )
    )

    assert isinstance(result, Extracted)

    validated = validate_extraction(
        raw=result.raw,
        descriptor=extractor.descriptor,
        currency="IDR",
    )

    assert validated.arithmetic.line_rule is RuleResult.PASS
    assert validated.arithmetic.subtotal_rule is RuleResult.PASS
    assert validated.arithmetic.total_rule is expected
    assert lm.calls == 1

@pytest.mark.parametrize(
    ("amounts", "subtotal", "total", "expected_rule", "expected_index"),
    [
        ((200, 250, 200, 250), 800, 750, "line_rule", 1),
        ((200, 200), 350, 300, "subtotal_rule", None),
        ((200, 200), 400, 450, "total_rule", None),
        ((200, 200), 400, 400, None, None),
        ((), 400, 400, None, None),
        ((200, 200), None, 450, "total_rule", None),
    ],
)
def test_first_repair_trigger(
    extractor: VLMExtractor,
    valid_raw: RawExtraction,
    amounts: tuple[int, ...],
    subtotal: int | None,
    total: int,
    expected_rule: str | None,
    expected_index: int | None,
) -> None:
    answer = valid_raw.model_dump(mode="json")

    items = [
        {
            "description": {
                "state": "read",
                "text": "Coffee",
            },
            "quantity": {
                "state": "read",
                "text": "2",
            },
            "unit_price": {
                "state": "read",
                "text": "100",
            },
            "line_discount": {
                "state": "not_printed",
            },
            "line_amount": {
                "state": "read",
                "text": str(amount),
            },
            "is_sub_item": False,
            "is_voided": False,
        }
        for amount in amounts
    ]

    answer["line_items"] = (
        {"state": "read", "items": items}
        if items
        else {"state": "not_printed"}
    )

    answer["subtotal"] = (
        {"state": "read", "text": str(subtotal)}
        if subtotal is not None
        else {"state": "not_printed"}
    )

    answer["total"] = {
        "state": "read",
        "text": str(total),
    }

    raw = RawExtraction.model_validate(answer)

    validated = validate_extraction(
        raw=raw,
        descriptor=extractor.descriptor,
        currency="IDR",
    )

    triggers = proposed_repair_triggers(validated)

    if expected_rule is None:
        assert triggers == ()
        return

    trigger = triggers[0]

    assert isinstance(trigger, ViolatedRule)
    assert trigger.rule == expected_rule
    assert trigger.line_index == expected_index

    if expected_rule == "line_rule":
        prefix = f"line_items[{expected_index}]"

        assert trigger.fields_involved == [
            f"{prefix}.quantity",
            f"{prefix}.unit_price",
            f"{prefix}.line_discount",
            f"{prefix}.line_amount",
        ]

    elif expected_rule == "total_rule":
        assert "total" in trigger.fields_involved
        assert (
            "line_items" if subtotal is None else "subtotal"
        ) in trigger.fields_involved

@pytest.mark.parametrize(
    ("limit", "used", "expected_calls"),
    [
        (0, 0, 0),
        (1, 0, 1),
        (4, 3, 1),
    ],
)
def test_repair_attempt_limit(
    extractor: VLMExtractor,
    valid_raw: RawExtraction,
    monkeypatch: pytest.MonkeyPatch,
    limit: int,
    used: int,
    expected_calls: int,
) -> None:
    lm = StubLM([
        {"raw_extraction": valid_raw.model_dump(mode="json")}
    ])

    monkeypatch.setattr(extractor, "_lm", lm)

    repair_limit = RepairLimit(limit=limit, used=used)

    request = ExtractionRequest(
        image=IMAGE,
        media_type="image/png",
    )

    trigger = UnreadableField(field="total")

    record = run_repair_attempt(
        extractor, request, trigger, "IDR", repair_limit
    )

    if expected_calls == 1:
        assert record is not None
        assert isinstance(record.output, Extracted)
        assert record.validated is not None
        assert record.source == "repair_attempt"
    else:
        assert record is None

    assert run_repair_attempt(
        extractor, request, trigger, "IDR", repair_limit
    ) is None

    assert repair_limit.used == used + expected_calls
    assert repair_limit.remaining == 0
    assert lm.calls == expected_calls

def test_failed_repair_calls_count(
    extractor: VLMExtractor,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    lm = StubLM([
        LMTimeoutError("Repair timed out"),
        {"raw_extraction": {}},
    ])
    monkeypatch.setattr(extractor, "_lm", lm)

    repair_limit = RepairLimit(limit=2)

    request = ExtractionRequest(
        image=IMAGE,
        media_type="image/png",
    )

    trigger = UnreadableField(field="total")

    first = run_repair_attempt(
        extractor, request, trigger, "IDR", repair_limit
    )

    assert first is not None
    assert isinstance(first.output, ExtractorFailure)
    assert first.output.kind == "timeout"
    assert first.validated is None
    assert repair_limit.used == 1

    second = run_repair_attempt(
        extractor, request, trigger, "IDR", repair_limit
    )

    assert second is not None
    assert isinstance(second.output, ExtractorFailure)
    assert second.output.kind == "schema_invalid"
    assert second.validated is None
    assert repair_limit.used == 2

    assert run_repair_attempt(
        extractor, request, trigger, "IDR", repair_limit
    ) is None

    assert lm.calls == 2

@pytest.mark.parametrize(
    ("limit", "used"),
    [
        (-1, 0),
        (2, -1),
        (2, 3),
    ],
)
def test_invalid_repair_limit(
    limit: int,
    used: int,
) -> None:
    with pytest.raises(ValueError):
        RepairLimit(limit=limit, used=used)

def test_shared_repair_limit(
    extractor: VLMExtractor,
    valid_raw: RawExtraction,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    answer = valid_raw.model_dump(mode="json")

    lm = StubLM([
        {"raw_extraction": answer},
        {"raw_extraction": answer},
    ])

    monkeypatch.setattr(extractor, "_lm", lm)

    repair_limit = RepairLimit(limit=2)

    request = ExtractionRequest(
        image=IMAGE,
        media_type="image/png",
    )

    blind = run_blind_extraction(
        extractor, request, "IDR", repair_limit
    )

    assert blind is not None
    assert blind.source == "blind_extraction"
    assert blind.trigger is None
    assert isinstance(blind.output, Extracted)
    assert repair_limit.used == 1

    trigger = UnreadableField(field="total")

    repair = run_repair_attempt(
        extractor, request, trigger, "IDR", repair_limit
    )

    assert repair is not None
    assert repair.source == "repair_attempt"
    assert repair.trigger == trigger
    assert isinstance(repair.output, Extracted)
    assert repair_limit.used == 2

    assert run_blind_extraction(
        extractor, request, "IDR", repair_limit
    ) is None

    assert run_repair_attempt(
        extractor, request, trigger, "IDR", repair_limit
    ) is None

    assert lm.calls == 2

def test_failed_blind_extraction_counts(
    extractor: VLMExtractor,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    lm = StubLM([{"raw_extraction": {}}])
    monkeypatch.setattr(extractor, "_lm", lm)

    repair_limit = RepairLimit(limit=1)

    request = ExtractionRequest(
        image=IMAGE,
        media_type="image/png",
    )

    record = run_blind_extraction(
        extractor, request, "IDR", repair_limit
    )

    assert record is not None
    assert isinstance(record.output, ExtractorFailure)
    assert record.output.kind == "schema_invalid"
    assert record.validated is None
    assert repair_limit.remaining == 0

@pytest.mark.parametrize(
    ("updates", "expected_paths"),
    [
        ({}, ()),
        (
            {"tax": {"state": "read", "text": "10"}},
            ("tax",),
        ),
        (
            {
                "tax": {"state": "read", "text": "10"},
                "total": {"state": "read", "text": "25"},
            },
            ("tax", "total"),
        ),
        (
            {"total": {"state": "not_printed"}},
            ("total",),
        ),
    ],
)
def test_detect_receipt_changes(
    extractor: VLMExtractor,
    valid_raw: RawExtraction,
    updates: dict[str, object],
    expected_paths: tuple[str, ...],
) -> None:
    first = validate_extraction(
        valid_raw, extractor.descriptor, "IDR"
    ).extraction

    repaired_raw = RawExtraction.model_validate(
        valid_raw.model_dump(mode="json") | updates
    )

    repaired = validate_extraction(
        repaired_raw, extractor.descriptor, "IDR"
    ).extraction

    changes = detect_changes(first, repaired)

    assert tuple(change.path for change in changes) == expected_paths

def test_detect_line_item_changes(
    extractor: VLMExtractor,
    valid_raw: RawExtraction,
) -> None:
    line = {
        "description": {"state": "read", "text": "Coffee"},
        "quantity": {"state": "read", "text": "2"},
        "unit_price": {"state": "read", "text": "100"},
        "line_discount": {"state": "not_printed"},
        "line_amount": {"state": "read", "text": "200"},
        "is_sub_item": False,
        "is_voided": False,
    }

    base = valid_raw.model_dump(mode="json")

    first_raw = RawExtraction.model_validate(
        base | {
            "line_items": {
                "state": "read",
                "items": [line, line],
            }
        }
    )

    repaired_line = line | {
        "quantity": {"state": "read", "text": "1"}
    }

    repaired_raw = RawExtraction.model_validate(
        base | {
            "line_items": {
                "state": "read",
                "items": [repaired_line],
            }
        }
    )

    first = validate_extraction(
        first_raw, extractor.descriptor, "IDR"
    ).extraction

    repaired = validate_extraction(
        repaired_raw, extractor.descriptor, "IDR"
    ).extraction

    changes = detect_changes(first, repaired)

    assert tuple(change.path for change in changes) == (
        "line_items[0].quantity",
        "line_items[1]",
    )

    assert changes[1].after is None

def candidate_extraction(
    subtotal: str | None,
) -> ExtractionResult:
    fields: dict[str, object] = {
        name.value: {"state": "not_printed"}
        for name in FieldName
    }

    fields["subtotal"] = (
        {"state": "read", "text": subtotal}
        if subtotal is not None
        else {"state": "unreadable"}
    )

    return ExtractionResult.model_validate(fields)

def test_candidate_with_enough_agreement():
    candidates = collect_candidate_values(
        candidate_extraction("190"),
        [
            candidate_extraction("200"),
            candidate_extraction("200"),
        ],
        min_occurrences=2,
        max_candidates_per_field=5,
    )

    assert candidates == {"subtotal": ("200",)}


def test_candidate_without_enough_agreement():
    candidates = collect_candidate_values(
        candidate_extraction("190"),
        [
            candidate_extraction("200"),
            candidate_extraction("210"),
        ],
        min_occurrences=2,
        max_candidates_per_field=5,
    )

    assert candidates == {}


def test_unreadable_value_is_not_a_candidate():
    candidates = collect_candidate_values(
        candidate_extraction("190"),
        [
            candidate_extraction(None),
            candidate_extraction(None),
        ],
        min_occurrences=2,
        max_candidates_per_field=5,
    )

    assert candidates == {}


def test_unchanged_value_is_not_a_candidate():
    candidates = collect_candidate_values(
        candidate_extraction("200"),
        [
            candidate_extraction("200"),
            candidate_extraction("200"),
        ],
        min_occurrences=2,
        max_candidates_per_field=5,
    )

    assert candidates == {}


def test_candidate_text_is_not_normalised():
    candidates = collect_candidate_values(
        candidate_extraction("190"),
        [
            candidate_extraction("200"),
            candidate_extraction("200.00"),
        ],
        min_occurrences=2,
        max_candidates_per_field=5,
    )

    assert candidates == {}


def test_candidate_limit_is_enforced():
    candidates = collect_candidate_values(
        candidate_extraction("190"),
        [
            candidate_extraction("200"),
            candidate_extraction("200"),
            candidate_extraction("210"),
            candidate_extraction("210"),
        ],
        min_occurrences=2,
        max_candidates_per_field=1,
    )

    assert candidates is None

def candidate_receipt(
    *,
    subtotal: str = "200",
    total: str = "200",
    tax: str | None = None,
    line_amount: str = "200",
    description: str = "Coffee",
) -> ValidatedExtraction:

    def read(text: str) -> dict[str, str]:
        return {"state": "read", "text": text}

    fields: dict[str, object] = {
        name.value: {"state": "not_printed"}
        for name in FieldName
    }

    fields["subtotal"] = read(subtotal)
    fields["total"] = read(total)

    if tax is not None:
        fields["tax"] = read(tax)

    fields["line_items"] = {
        "state": "read",
        "items": [
            {
                "description": read(description),
                "quantity": read("2"),
                "unit_price": read("100"),
                "line_discount": {"state": "not_printed"},
                "line_amount": read(line_amount),
                "is_sub_item": False,
                "is_voided": False,
            }
        ],
    }

    extraction = ExtractionResult.model_validate(fields)
    normalised = normalise(extraction, "IDR")

    return ValidatedExtraction(
        extraction=extraction,
        normalised=normalised,
        arithmetic=validate_arithmetic(normalised),
    )
def test_unique_candidate_repair():
    first = candidate_receipt(subtotal="190")
    blind = candidate_receipt(subtotal="200")

    assert not arithmetic_eligible(first)

    repaired = select_candidate_repair(
        first,
        [blind, blind],
        "IDR",
        min_occurrences=2,
        max_candidates_per_field=5,
    )

    assert repaired is not None
    assert arithmetic_eligible(repaired)
    assert repaired.extraction.subtotal.text == "200"

    # The original extraction remains unchanged.
    assert first.extraction.subtotal.text == "190"
def test_multiple_candidate_repairs_are_rejected():
    first = candidate_receipt(total="220")
    blind = candidate_receipt(total="200", tax="20")

    repaired = select_candidate_repair(
        first,
        [blind, blind],
        "IDR",
        min_occurrences=2,
        max_candidates_per_field=5,
    )

    assert repaired is None

def test_no_valid_candidate_repair():
    first = candidate_receipt(subtotal="190")
    blind = candidate_receipt(subtotal="180")

    repaired = select_candidate_repair(
        first,
        [blind, blind],
        "IDR",
        min_occurrences=2,
        max_candidates_per_field=5,
    )

    assert repaired is None

def test_arithmetically_eligible_receipt_is_not_repaired():
    first = candidate_receipt()
    blind = candidate_receipt(subtotal="190")

    repaired = select_candidate_repair(
        first,
        [blind, blind],
        "IDR",
        min_occurrences=2,
        max_candidates_per_field=5,
    )

    assert repaired is None

def test_unique_line_amount_repair():
    first = candidate_receipt(line_amount="190")
    blind = candidate_receipt(line_amount="200")

    repaired = select_candidate_repair(
        first,
        [blind, blind],
        "IDR",
        min_occurrences=2,
        max_candidates_per_field=5,
    )

    assert repaired is not None
    assert arithmetic_eligible(repaired)
    assert repaired.extraction.line_items.items[0].line_amount.text == "200"

def test_mismatched_line_item_is_not_repaired():
    first = candidate_receipt(
        line_amount="190",
        description="Coffee",
    )

    blind = candidate_receipt(
        line_amount="200",
        description="Tea",
    )

    repaired = select_candidate_repair(
        first,
        [blind, blind],
        "IDR",
        min_occurrences=2,
        max_candidates_per_field=5,
    )

    assert repaired is None


@pytest.mark.parametrize(
    ("first_subtotal", "answers", "limit", "switch_after",
     "expected_subtotal", "expected_calls"),
    [
        ("190", ["200", "200"], 4, None, "200", 2),
        ("190", [None, "200", "200"], 4, None, "200", 3),
        ("190", [None, None], 2, None, "190", 2),
        ("190", ["180", "180"], 2, None, "190", 2),
        ("190", ["200"], 4, 1, "190", 1),
        ("190", [], 0, None, "190", 0),
        ("200", [], 4, None, "200", 0),
    ],
)
def test_blind_phase(
    monkeypatch: pytest.MonkeyPatch,
    first_subtotal: str,
    answers: list[str | None],
    limit: int,
    switch_after: int | None,
    expected_subtotal: str,
    expected_calls: int,
):
    first = candidate_receipt(subtotal=first_subtotal)
    remaining_answers = iter(answers)

    def fake_blind_extraction(
        extractor: Extractor,
        request: ExtractionRequest,
        currency: str,
        repair_limit: RepairLimit,
    ) -> RepairCallRecord | None:

        if not repair_limit.consume():
            return None

        answer = next(remaining_answers)

        provenance = Provenance(
            extractor_id="stub",
            version="test",
        )

        if answer is None:
            return RepairCallRecord(
                attempt_number=repair_limit.used,
                source="blind_extraction",
                trigger=None,
                output=ExtractorFailure(
                    kind="timeout",
                    detail="Simulated timeout",
                    provenance=provenance,
                ),
                validated=None,
            )

        validated = candidate_receipt(subtotal=answer)

        return RepairCallRecord(
            attempt_number=repair_limit.used,
            source="blind_extraction",
            trigger=None,
            output=Extracted(
                raw=RawExtraction.model_validate(
                    validated.extraction.model_dump()
                ),
                provenance=provenance,
            ),
            validated=validated,
        )

    monkeypatch.setattr(
        "receiptlens_ai.repair.run_blind_extraction",
        fake_blind_extraction,
    )

    policy: SwitchPolicy | None = None

    if switch_after is not None:
        threshold = switch_after

        def switch(
            calls: tuple[RepairCallRecord, ...],
            remaining: int,
        ) -> bool:
            return len(calls) >= threshold

        policy = switch

    repair_limit = RepairLimit(limit=limit)

    result = run_blind_phase(
        extractor=Mock(spec=VLMExtractor),
        request=ExtractionRequest(
            image=b"test",
            media_type="image/png",
        ),
        first=first,
        currency="IDR",
        repair_limit=repair_limit,
        min_occurrences=2,
        max_candidates_per_field=5,
        switch_policy=policy,
    )

    assert result.current.extraction.subtotal.text == expected_subtotal
    assert len(result.calls) == expected_calls
    assert repair_limit.used == expected_calls

    # The original extraction was not modified.
    assert first.extraction.subtotal.text == first_subtotal

    if expected_subtotal != first_subtotal:
        assert len(result.calls[-1].applied_changes) == 1
        assert result.calls[-1].applied_changes[0].path == "subtotal"
    else:
        assert all(not call.applied_changes for call in result.calls)


def stub_extracted(
    validated: ValidatedExtraction,
) -> Extracted:
    return Extracted(
        raw=RawExtraction.model_validate(
            validated.extraction.model_dump()
        ),
        provenance=Provenance(
            extractor_id="stub",
            version="test",
        ),
    )


def stub_extractor() -> Mock:
    extractor = Mock(spec=VLMExtractor)

    extractor.descriptor = ExtractorDescriptor(
        extractor_id="stub",
        version="test",
        declared_fields=frozenset(FieldName),
        supports_repair_attempts=True,
    )

    # The Repair Loop uses the calls that keep the failure policy. The tests set the public ones.
    def extract_once(request: ExtractionRequest) -> object:
        return extractor.extract(request)

    def repair_once(request: RepairRequest) -> object:
        return extractor.repair(request)

    extractor.extract_once.side_effect = extract_once
    extractor.repair_once.side_effect = repair_once

    return extractor

@pytest.mark.parametrize(
    (
        "blind_enabled",
        "repair_enabled",
        "expected_blind_calls",
        "expected_repair_calls",
        "expected_source",
    ),
    [
        (False, False, 0, 0, None),
        (True, False, 2, 0, "blind_extraction"),
        (False, True, 0, 1, "repair_attempt"),
        (True, True, 1, 1, "repair_attempt"),
    ],
)
def test_repair_loop_configurations(
    blind_enabled: bool,
    repair_enabled: bool,
    expected_blind_calls: int,
    expected_repair_calls: int,
    expected_source: str | None,
):
    first = candidate_receipt(subtotal="190")
    fixed = candidate_receipt(subtotal="200")

    extractor = stub_extractor()

    extractor.extract.side_effect = [
        stub_extracted(fixed),
        stub_extracted(fixed),
    ]

    extractor.repair.return_value = stub_extracted(fixed)

    repair_limit = RepairLimit(limit=4)

    result = run_repair_loop(
        extractor=extractor,
        request=ExtractionRequest(
            image=b"test",
            media_type="image/png",
        ),
        first=first,
        currency="IDR",
        repair_limit=repair_limit,
        blind_enabled=blind_enabled,
        repair_enabled=repair_enabled,
        min_occurrences=2,
        max_candidates_per_field=5,
        rotate_triggers=False,
        switch_policy=lambda calls, remaining: len(calls) >= 1,
    )

    assert extractor.extract.call_count == expected_blind_calls
    assert extractor.repair.call_count == expected_repair_calls

    assert repair_limit.used == (
        expected_blind_calls + expected_repair_calls
    )

    assert len(result.calls) == repair_limit.used
    assert result.source == expected_source

    if expected_source is None:
        assert result.current == first
        assert result.classification is None
    else:
        assert arithmetic_eligible(result.current)
        assert result.classification is RepairClassification.TWO_RULES
        assert len(result.changes) == 1

    assert first.extraction.subtotal.text == "190"

def test_repair_loop_shared_limit_with_failures():
    first = candidate_receipt(subtotal="190")
    extractor = stub_extractor()

    failure = ExtractorFailure(
        kind="timeout",
        detail="Simulated timeout",
        provenance=Provenance(
            extractor_id="stub",
            version="test",
        ),
    )

    extractor.extract.return_value = failure
    extractor.repair.return_value = failure

    repair_limit = RepairLimit(limit=4)

    result = run_repair_loop(
        extractor=extractor,
        request=ExtractionRequest(
            image=b"test",
            media_type="image/png",
        ),
        first=first,
        currency="IDR",
        repair_limit=repair_limit,
        blind_enabled=True,
        repair_enabled=True,
        min_occurrences=2,
        max_candidates_per_field=5,
        rotate_triggers=False,
        switch_policy=lambda calls, remaining: remaining == 1,
    )

    assert extractor.extract.call_count == 3
    assert extractor.repair.call_count == 1

    assert result.repair_limit_used == 4
    assert repair_limit.remaining == 0
    assert len(result.calls) == 4

    assert result.current == first
    assert result.changes == ()
    assert result.classification is None
    assert result.source is None

    assert all(
        isinstance(call.output, ExtractorFailure)
        for call in result.calls
    )

@pytest.mark.parametrize(
    ("rotate_triggers", "expected_rules"),
    [
        (False, ("subtotal_rule", "subtotal_rule")),
        (True, ("subtotal_rule", "total_rule")),
    ],
)
def test_repeated_trigger_policy(
    rotate_triggers: bool,
    expected_rules: tuple[str, str],
):
    first = candidate_receipt(
        subtotal="190",
        total="210",
    )

    extractor = stub_extractor()

    # The model returns the same unsuccessful extraction.
    extractor.repair.return_value = stub_extracted(first)

    result = run_repair_loop(
        extractor=extractor,
        request=ExtractionRequest(
            image=b"test",
            media_type="image/png",
        ),
        first=first,
        currency="IDR",
        repair_limit=RepairLimit(limit=2),
        blind_enabled=False,
        repair_enabled=True,
        min_occurrences=2,
        max_candidates_per_field=5,
        rotate_triggers=rotate_triggers,
    )

    actual_rules = tuple(
        call.trigger.rule
        for call in result.calls
        if isinstance(call.trigger, ViolatedRule)
    )

    assert actual_rules == expected_rules
    assert result.current == first
    assert result.changes == ()
    assert result.repair_limit_used == 2

def change_test_receipt(
    validated: ValidatedExtraction,
    changes: dict[str, object],
) -> ValidatedExtraction:
    extraction = ExtractionResult.model_validate(
        validated.extraction.model_dump() | changes
    )

    normalised = normalise(extraction, "IDR")

    return ValidatedExtraction(
        extraction=extraction,
        normalised=normalised,
        arithmetic=validate_arithmetic(normalised),
    )

def test_unreadable_field_becomes_repair_trigger():
    first = change_test_receipt(
        candidate_receipt(),
        {"subtotal": {"state": "unreadable"}},
    )

    triggers = proposed_repair_triggers(first)

    assert triggers[0] == UnreadableField(field="subtotal")


def test_repair_without_valid_trigger():
    first = change_test_receipt(
        candidate_receipt(),
        {"line_items": {"state": "not_printed"}},
    )

    assert not arithmetic_eligible(first)
    assert proposed_repair_triggers(first) == ()


def test_partially_successful_repair_is_accepted():
    first = candidate_receipt(subtotal="190", total="210")
    repaired = candidate_receipt(subtotal="200", total="210")

    trigger = proposed_repair_triggers(first)[0]

    assert proposed_accept_repair(first, repaired, trigger)
    assert not arithmetic_eligible(repaired)

    next_trigger = proposed_repair_triggers(repaired)[0]

    assert isinstance(next_trigger, ViolatedRule)
    assert next_trigger.rule == "total_rule"


def test_repair_with_arithmetic_regression_is_rejected():
    first = candidate_receipt(subtotal="190", total="190")
    repaired = candidate_receipt(subtotal="200", total="190")

    trigger = proposed_repair_triggers(first)[0]

    assert not proposed_accept_repair(first, repaired, trigger)


def test_repair_with_information_loss_is_rejected():
    first = change_test_receipt(
        candidate_receipt(subtotal="190"),
        {
            "merchant_name": {
                "state": "read",
                "text": "Coffee Shop",
            }
        },
    )

    repaired = candidate_receipt(subtotal="200")
    trigger = proposed_repair_triggers(first)[0]

    assert not proposed_accept_repair(first, repaired, trigger)

@pytest.mark.parametrize(
    ("before", "after", "expected"),
    [
        (
            {"subtotal": "190"},
            {"subtotal": "200"},
            RepairClassification.TWO_RULES,
        ),
        (
            {"tax": "10", "total": "220"},
            {"tax": "20", "total": "220"},
            RepairClassification.ONE_RULE,
        ),
        (
            {"subtotal": "190", "tax": "10", "total": "220"},
            {"subtotal": "200", "tax": "20", "total": "220"},
            RepairClassification.SEVERAL_FIELDS,
        ),
        (
            {"subtotal": "190", "total": "210"},
            {"subtotal": "200", "total": "200"},
            RepairClassification.RISKY,
        ),
    ],
)
def test_repair_classification(
    before: dict[str, str],
    after: dict[str, str],
    expected: RepairClassification,
):
    first = candidate_receipt(**before)
    repaired = candidate_receipt(**after)

    assert arithmetic_eligible(repaired)

    assert classify_repair(
        first,
        repaired,
        needed_rules_pass=True,
    ) is expected

def test_non_posted_field_classification():
    repaired = candidate_receipt()

    line = repaired.extraction.line_items.items[0].model_dump()
    line["quantity"] = {"state": "read", "text": "3"}

    first = change_test_receipt(
        repaired,
        {
            "line_items": {
                "state": "read",
                "items": [line],
            }
        },
    )

    assert classify_repair(
        first,
        repaired,
        needed_rules_pass=True,
    ) is RepairClassification.NON_POSTED_FIELD

def test_voided_line_has_only_one_rule_evidence():
    base = candidate_receipt()
    line = base.extraction.line_items.items[0].model_dump()

    voided_before = line | {
        "is_voided": True,
        "line_amount": {"state": "read", "text": "190"},
    }

    voided_after = line | {
        "is_voided": True,
    }

    first = change_test_receipt(
        base,
        {
            "subtotal": {"state": "not_printed"},
            "line_items": {
                "state": "read",
                "items": [line, voided_before],
            },
        },
    )

    repaired = change_test_receipt(
        first,
        {
            "line_items": {
                "state": "read",
                "items": [line, voided_after],
            }
        },
    )

    assert arithmetic_eligible(repaired)

    assert classify_repair(
        first,
        repaired,
        needed_rules_pass=True,
    ) is RepairClassification.ONE_RULE

def test_unclassified_repair_is_not_applied():
    first = candidate_receipt(subtotal="190")

    repaired = change_test_receipt(
        candidate_receipt(subtotal="200"),
        {
            "merchant_name": {
                "state": "read",
                "text": "Coffee Shop",
            }
        },
    )

    assert arithmetic_eligible(repaired)

    extractor = stub_extractor()
    extractor.repair.return_value = stub_extracted(repaired)

    result = run_repair_loop(
        extractor=extractor,
        request=ExtractionRequest(
            image=b"test",
            media_type="image/png",
        ),
        first=first,
        currency="IDR",
        repair_limit=RepairLimit(limit=1),
        blind_enabled=False,
        repair_enabled=True,
        min_occurrences=2,
        max_candidates_per_field=5,
        rotate_triggers=False,
    )

    assert result.current == first
    assert result.classification is None
    assert result.changes == ()
    assert result.repair_limit_used == 1
    assert len(result.calls) == 1
    assert result.calls[0].validated == repaired
    assert result.calls[0].applied_changes == ()

REPAIR_CONFIGURATIONS = [
    (False, False),
    (True, False),
    (False, True),
    (True, True),
]


def run_test_loop(
    extractor: Extractor,
    first: ValidatedExtraction,
    repair_limit: RepairLimit,
    *,
    blind_enabled: bool,
    repair_enabled: bool,
) -> RepairLoopResult:
    """Run the production Repair Loop; one Blind Extraction before switching."""
    return run_repair_loop(
        extractor=extractor,
        request=ExtractionRequest(image=IMAGE, media_type="image/png"),
        first=first,
        currency="IDR",
        repair_limit=repair_limit,
        blind_enabled=blind_enabled,
        repair_enabled=repair_enabled,
        min_occurrences=2,
        max_candidates_per_field=5,
        rotate_triggers=False,
        switch_policy=lambda calls, remaining: len(calls) >= 1,
    )


def receipt_with_lines(
    *lines: dict[str, object],
    subtotal: str,
    total: str,
) -> ValidatedExtraction:
    """Lines of 2 x 100 = 200, each with the given changes."""
    base = candidate_receipt(subtotal=subtotal, total=total)
    line = base.extraction.line_items.items[0].model_dump()

    return change_test_receipt(
        base,
        {
            "line_items": {
                "state": "read",
                "items": [line | changes for changes in lines],
            }
        },
    )


def read_value(text: str) -> dict[str, str]:
    return {"state": "read", "text": text}


@pytest.mark.parametrize(
    ("blind_enabled", "expected_calls", "expected_source"),
    [
        (True, 2, "blind_extraction"),
        (False, 1, "repair_attempt"),
    ],
)
def test_line_rule_failure_starts_repair(
    blind_enabled: bool,
    expected_calls: int,
    expected_source: str,
):
    first = receipt_with_lines(
        {"quantity": read_value("3")}, subtotal="200", total="200"
    )
    repaired = candidate_receipt()

    assert first.arithmetic.line_rule is RuleResult.FAIL
    assert first.arithmetic.subtotal_rule is RuleResult.PASS
    assert first.arithmetic.total_rule is RuleResult.PASS
    assert not arithmetic_eligible(first)

    extractor = stub_extractor()
    extractor.extract.return_value = stub_extracted(repaired)
    extractor.repair.return_value = stub_extracted(repaired)
    repair_limit = RepairLimit(limit=4)

    result = run_test_loop(
        extractor,
        first,
        repair_limit,
        blind_enabled=blind_enabled,
        repair_enabled=not blind_enabled,
    )

    assert repair_limit.used == expected_calls
    assert result.source == expected_source
    assert result.current.extraction == repaired.extraction
    assert result.classification is RepairClassification.NON_POSTED_FIELD


@pytest.mark.parametrize(
    ("quantity", "expected"),
    [
        ({"state": "not_printed"}, RuleResult.NOT_APPLICABLE),
        ({"state": "unreadable"}, RuleResult.UNCHECKABLE),
    ],
)
def test_line_rule_that_does_not_fail_needs_no_repair(
    quantity: dict[str, str],
    expected: RuleResult,
):
    first = receipt_with_lines(
        {"quantity": quantity}, subtotal="200", total="200"
    )
    extractor = stub_extractor()
    repair_limit = RepairLimit(limit=4)

    result = run_test_loop(
        extractor,
        first,
        repair_limit,
        blind_enabled=True,
        repair_enabled=True,
    )

    assert first.arithmetic.line_rule is expected
    assert arithmetic_eligible(first)
    assert result.current == first
    assert repair_limit.used == 0


@pytest.mark.parametrize(
    ("second_amount", "expected_amounts", "expected_calls"),
    [
        # 210 + 190 = 400, but 2 x 100 is not 210: no Candidate Value is applied.
        ("190", ("200", "190"), 4),
        # The candidate 200 for the second line is the only one that passes every rule.
        ("200", ("200", "200"), 2),
    ],
)
def test_candidate_that_fails_the_line_rule_is_not_a_solution(
    second_amount: str,
    expected_amounts: tuple[str, str],
    expected_calls: int,
):
    first = receipt_with_lines(
        {}, {"line_amount": read_value("190")}, subtotal="400", total="400"
    )
    blind = receipt_with_lines(
        {"line_amount": read_value("210")},
        {"line_amount": read_value(second_amount)},
        subtotal="400",
        total="400",
    )

    extractor = stub_extractor()
    extractor.extract.return_value = stub_extracted(blind)
    repair_limit = RepairLimit(limit=4)

    result = run_test_loop(
        extractor,
        first,
        repair_limit,
        blind_enabled=True,
        repair_enabled=False,
    )

    assert tuple(
        item.line_amount.text
        for item in result.current.extraction.line_items.items
    ) == expected_amounts
    assert repair_limit.used == expected_calls


@pytest.mark.parametrize(
    ("blind_enabled", "repair_enabled"), REPAIR_CONFIGURATIONS
)
def test_not_applicable_total_rule_makes_no_repair_call(
    blind_enabled: bool,
    repair_enabled: bool,
):
    first = change_test_receipt(
        candidate_receipt(),
        {
            "subtotal": {"state": "not_printed"},
            "line_items": {"state": "not_printed"},
        },
    )
    assert first.arithmetic.total_rule is RuleResult.NOT_APPLICABLE

    extractor = stub_extractor()
    repair_limit = RepairLimit(limit=4)

    result = run_test_loop(
        extractor,
        first,
        repair_limit,
        blind_enabled=blind_enabled,
        repair_enabled=repair_enabled,
    )

    extractor.extract.assert_not_called()
    extractor.repair.assert_not_called()
    assert repair_limit.used == 0
    assert result.calls == ()
    assert result.current == first
    # Not repaired, but still not eligible for Auto-posted.
    assert not arithmetic_eligible(result.current)


class BaselineLikeExtractor:
    """Declares only the total and the date, and offers no `repair`, like the Baseline."""

    descriptor = ExtractorDescriptor(
        extractor_id="baseline:test",
        version="test",
        declared_fields=frozenset({FieldName.TOTAL, FieldName.RECEIPT_DATE}),
        supports_repair_attempts=False,
    )

    def __init__(self) -> None:
        self.calls = 0

    def extract(self, request: ExtractionRequest) -> ExtractorOutput:
        self.calls += 1
        raise AssertionError("no repair call may be made with the Baseline")


@pytest.mark.parametrize(
    ("blind_enabled", "repair_enabled"), REPAIR_CONFIGURATIONS
)
def test_baseline_makes_no_repair_call(
    blind_enabled: bool,
    repair_enabled: bool,
):
    extractor = BaselineLikeExtractor()
    first = validate_extraction(
        RawExtraction.model_validate(
            {
                "total": read_value("200"),
                "receipt_date": read_value("03/04/2026"),
            }
        ),
        extractor.descriptor,
        "IDR",
    )
    assert first.arithmetic.total_rule is RuleResult.UNCHECKABLE

    repair_limit = RepairLimit(limit=4)

    result = run_test_loop(
        extractor,
        first,
        repair_limit,
        blind_enabled=blind_enabled,
        repair_enabled=repair_enabled,
    )

    assert extractor.calls == 0
    assert repair_limit.used == 0
    assert result.calls == ()
    assert result.current == first


def test_repair_calls_send_no_values():
    first = candidate_receipt(subtotal="190")
    extractor = stub_extractor()
    extractor.extract.return_value = stub_extracted(first)
    extractor.repair.return_value = stub_extracted(first)

    run_test_loop(
        extractor,
        first,
        RepairLimit(limit=2),
        blind_enabled=True,
        repair_enabled=True,
    )

    # The Blind Extraction repeats the original request.
    extractor.extract.assert_called_once_with(
        ExtractionRequest(image=IMAGE, media_type="image/png")
    )

    extractor.repair.assert_called_once()
    request = extractor.repair.call_args.args[0]

    assert isinstance(request, RepairRequest)
    assert set(request.model_dump()) == {"image", "media_type", "trigger"}
    assert request.image == IMAGE
    assert request.media_type == "image/png"
    assert isinstance(request.trigger, ViolatedRule)
    assert request.trigger.rule == "subtotal_rule"

    # A Subtotal Rule trigger names no line, so any digit would be a leaked value.
    assert not any(
        character.isdigit()
        for character in request.trigger.model_dump_json()
    )


def test_lowest_failing_line_is_named_first():
    wrong: dict[str, object] = {"line_amount": read_value("250")}
    first = receipt_with_lines(
        {}, wrong, {}, wrong, subtotal="800", total="800"
    )

    assert [
        trigger.line_index
        for trigger in proposed_repair_triggers(first)
        if isinstance(trigger, ViolatedRule) and trigger.rule == "line_rule"
    ] == [1, 3]

    extractor = stub_extractor()
    extractor.repair.return_value = stub_extracted(first)

    run_test_loop(
        extractor,
        first,
        RepairLimit(limit=1),
        blind_enabled=False,
        repair_enabled=True,
    )

    trigger = extractor.repair.call_args.args[0].trigger
    assert trigger.rule == "line_rule"
    assert trigger.line_index == 1


def test_unreadable_amount_of_a_voided_line_is_not_a_trigger():
    unreadable = {"state": "unreadable"}
    first = receipt_with_lines(
        {"line_amount": unreadable, "is_voided": True},
        {},
        subtotal="190",
        total="200",
    )
    repaired = receipt_with_lines(
        {"line_amount": unreadable, "is_voided": True},
        {},
        subtotal="200",
        total="200",
    )

    assert not any(
        isinstance(trigger, UnreadableField)
        for trigger in proposed_repair_triggers(first)
    )

    extractor = stub_extractor()
    extractor.repair.return_value = stub_extracted(repaired)

    result = run_test_loop(
        extractor,
        first,
        RepairLimit(limit=4),
        blind_enabled=False,
        repair_enabled=True,
    )

    assert extractor.repair.call_args.args[0].trigger.rule == "subtotal_rule"
    assert result.repair_limit_used == 1
    assert result.classification is RepairClassification.TWO_RULES
    # The Voided Line Item is kept as it was read.
    assert (
        result.current.extraction.line_items.items[0]
        == first.extraction.line_items.items[0]
    )


def test_violated_line_rule_of_a_voided_line_is_a_trigger():
    first = receipt_with_lines(
        {"line_amount": read_value("190"), "is_voided": True},
        {},
        subtotal="200",
        total="200",
    )

    trigger = proposed_repair_triggers(first)[0]

    assert isinstance(trigger, ViolatedRule)
    assert trigger.rule == "line_rule"
    assert trigger.line_index == 0


@pytest.mark.parametrize("is_blind", [True, False])
def test_unexpected_model_error_is_a_recorded_failure(
    extractor: VLMExtractor,
    monkeypatch: pytest.MonkeyPatch,
    is_blind: bool,
) -> None:
    first = candidate_receipt(subtotal="190")
    repaired = stub_extracted(candidate_receipt(subtotal="200")).raw
    failure = LMUnexpectedError("Unclassified engine failure")
    answer: dict[str, object] = {"raw_extraction": repaired.model_dump(mode="json")}

    lm = StubLM([failure, answer])
    monkeypatch.setattr(extractor, "_lm", lm)

    # With a limit of 1, only the failed call is made.
    failed = run_test_loop(
        extractor,
        first,
        RepairLimit(limit=1),
        blind_enabled=is_blind,
        repair_enabled=not is_blind,
    )

    assert failed.repair_limit_used == 1
    assert len(failed.calls) == 1
    assert isinstance(failed.calls[0].output, ExtractorFailure)
    assert failed.calls[0].output.kind == "error"
    assert failed.calls[0].validated is None
    assert failed.current == first
    assert lm.calls == 1

    # The loop continues after a failure that permits a Retry.
    lm = StubLM([LMServerError("Temporary failure"), answer, answer, answer])
    monkeypatch.setattr(extractor, "_lm", lm)
    result = run_test_loop(
        extractor,
        first,
        RepairLimit(limit=4),
        blind_enabled=is_blind,
        repair_enabled=not is_blind,
    )

    assert isinstance(result.calls[0].output, ExtractorFailure)
    assert result.repair_limit_used == (3 if is_blind else 2)
    assert result.current.extraction.subtotal.text == "200"


@pytest.mark.parametrize(
    "error",
    [
        LMAuthError("Rejected key"),
        LMBillingError("No credit"),
        LMUnsupportedModelError("Unknown model"),  # permits Fallback, but no Retry
        LMUnexpectedError("Unclassified engine failure"),
    ],
    ids=lambda error: type(error).__name__,
)
@pytest.mark.parametrize(
    ("blind_enabled", "repair_enabled"),
    [(True, False), (False, True), (True, True)],
)
def test_rep_13_an_error_without_retry_stops_the_repair_loop(
    extractor: VLMExtractor,
    monkeypatch: pytest.MonkeyPatch,
    error: Exception,
    blind_enabled: bool,
    repair_enabled: bool,
) -> None:
    first = candidate_receipt(subtotal="190")
    repaired = stub_extracted(candidate_receipt(subtotal="200")).raw
    answer: dict[str, object] = {"raw_extraction": repaired.model_dump(mode="json")}

    # A further call would repair the Receipt, so an unchanged result shows that none was made.
    lm = StubLM([error, answer, answer, answer])
    monkeypatch.setattr(extractor, "_lm", lm)

    result = run_test_loop(
        extractor,
        first,
        RepairLimit(limit=4),
        blind_enabled=blind_enabled,
        repair_enabled=repair_enabled,
    )

    assert lm.calls == 1
    assert len(result.calls) == 1
    assert result.repair_limit_used == 1
    assert isinstance(result.calls[0].output, ExtractorFailure)
    assert result.current == first
    assert result.classification is None


def test_configuration_error_is_not_hidden(
    extractor: VLMExtractor,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def fake_forward(self: object, **inputs: object) -> dspy.Prediction:
        raise LMConfigurationError("Wrong configuration")

    monkeypatch.setattr(RepairModule, "forward", fake_forward)

    with pytest.raises(LMConfigurationError):
        run_test_loop(
            extractor,
            candidate_receipt(subtotal="190"),
            RepairLimit(limit=1),
            blind_enabled=False,
            repair_enabled=True,
        )


def test_merchant_names_do_not_use_up_the_candidate_limit():
    def receipt(subtotal: str, merchant: str) -> ValidatedExtraction:
        return change_test_receipt(
            candidate_receipt(subtotal=subtotal),
            {"merchant_name": read_value(merchant)},
        )

    first = receipt("190", "Kopi")

    repaired = select_candidate_repair(
        first,
        [
            receipt("200", "Kopi A"),
            receipt("200", "Kopi A"),
            receipt("200", "Kopi B"),
            receipt("200", "Kopi B"),
        ],
        "IDR",
        min_occurrences=2,
        max_candidates_per_field=1,
    )

    assert repaired is not None
    assert repaired.extraction.subtotal.text == "200"
    assert repaired.extraction.merchant_name.text == "Kopi"


# Provider selection is a configuration change (ADR 9, ADR 17).
# The test models below are invented identifiers. DSPy's transport is replaced
# with the same StubLM used elsewhere in this file; no provider credentials or
# live calls are needed.


def configured_pipeline(
    directory: Path,
    monkeypatch: pytest.MonkeyPatch,
    *,
    primary: str,
    fallback: str | None = None,
    repair_enabled: bool = False,
) -> VLMExtractionPipeline:
    directory.mkdir()
    config_path = directory / "pipeline.json"
    config_path.write_text(
        json.dumps({
            "retry": {
                "max_extraction_tries": 2 if fallback is not None else 1,
                "max_primary_tries": 1,
                "timeout_seconds": 5.0,
                "max_elapsed_seconds": 20.0,
                "initial_backoff_seconds": 0.0,
                "max_backoff_seconds": 0.0,
                "primary_model": primary,
                "fallback_model": fallback,
            },
            "version": "test",
            "currency": "IDR",
            "worker_limit": 2,
            "worker_wait_seconds": 1.0,
            "repair_limit": 1 if repair_enabled else 0,
            "blind_enabled": False,
            "repair_enabled": repair_enabled,
            "min_occurrences": 2,
            "max_candidates_per_field": 3,
            "rotate_triggers": False,
        }),
        encoding="utf-8",
    )
    monkeypatch.setenv("RECEIPTLENS_PIPELINE_CONFIG", str(config_path))
    monkeypatch.setenv("RECEIPTLENS_PIPELINE_AUDIT", str(directory / "calls.jsonl"))
    return create()


@pytest.fixture
def stub_provider_models(
    monkeypatch: pytest.MonkeyPatch,
) -> Callable[[Mapping[str, StubLM]], list[str]]:
    """Keep the real constructor/configuration path; replace only the model."""
    original = VLMExtractor.__init__
    monkeypatch.setattr(vlm_extractor, "_WORKERS", WorkerLimit())

    def install(stubs: Mapping[str, StubLM]) -> list[str]:
        configured: list[str] = []

        def init(
            self: VLMExtractor, model: str, version: str, timeout_seconds: float,
        ) -> None:
            original(self, model=model, version=version, timeout_seconds=timeout_seconds)
            # Check DSPy's actual configured identifier, not just provenance.
            actual = cast(dspy.BaseLM, getattr(self, "_lm"))
            assert actual.model == model
            configured.append(model)
            monkeypatch.setattr(self, "_lm", stubs[model])

        monkeypatch.setattr(VLMExtractor, "__init__", init)
        return configured

    return install


def test_provider_change_requires_only_configuration(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    stub_provider_models: Callable[[Mapping[str, StubLM]], list[str]],
    valid_raw: RawExtraction,
) -> None:
    first_model = "openai/test-model"
    second_model = "anthropic/test-model"
    answer: dict[str, object] = {
    "raw_extraction": valid_raw.model_dump(mode="json")
    }
    stubs = {
        first_model: StubLM([answer]),
        second_model: StubLM([answer]),
    }
    configured = stub_provider_models(stubs)
    request = ExtractionRequest(image=IMAGE, media_type="image/png")
    versions: list[str] = []

    for index, model in enumerate(stubs):
        directory = tmp_path / str(index)
        pipeline = configured_pipeline(directory, monkeypatch, primary=model)
        output = pipeline.extract(request)
        assert isinstance(output, Extracted)
        assert output.raw == valid_raw
        assert output.provenance.model == model
        assert stubs[model].calls == 1
        versions.append(pipeline.descriptor.version)
        record = json.loads((directory / "calls.jsonl").read_text(encoding="utf-8"))
        assert record["configuration"]["retry"]["primary_model"] == model
        assert [entry["model"] for entry in record["first_tries"]] == [model]

    assert set(configured) == {first_model, second_model}
    assert versions[0] != versions[1]


def test_cross_provider_fallback_keeps_the_final_validated_extraction(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    stub_provider_models: Callable[[Mapping[str, StubLM]], list[str]],
) -> None:
    primary = "openai/test-primary"
    fallback = "anthropic/test-fallback"
    first = candidate_receipt(subtotal="190", total="200")
    repaired = candidate_receipt()
    stubs = {
        primary: StubLM([{"raw_extraction": {}}]),
        fallback: StubLM([
            {"raw_extraction": first.extraction.model_dump(mode="json")},
            {"raw_extraction": repaired.extraction.model_dump(mode="json")},
        ]),
    }
    stub_provider_models(stubs)
    pipeline = configured_pipeline(
        tmp_path / "fallback", monkeypatch,
        primary=primary, fallback=fallback, repair_enabled=True,
    )

    result = pipeline.extract_detailed(ExtractionRequest(image=IMAGE, media_type="image/png"))

    assert isinstance(result.output, Extracted)
    assert result.output.provenance.model == fallback
    assert [record.model for record in result.first.tries] == [primary, fallback]
    assert stubs[primary].calls == 1
    assert stubs[fallback].calls == 2
    assert result.repair is not None
    repair = result.repair
    assert repair.first == first
    assert repair.current == repaired
    assert repair.classification is RepairClassification.TWO_RULES
    assert repair.source == "repair_attempt"
    assert repair.repair_limit_used == 1
    # Downstream code must consume the final completed result and its rules,
    # not the First Extraction or a discarded response.
    assert validate_extraction(result.output.raw, pipeline.descriptor, "IDR") == repair.current
    assert repair.current.arithmetic.line_rule is RuleResult.PASS
    assert repair.current.arithmetic.subtotal_rule is RuleResult.PASS
    assert repair.current.arithmetic.total_rule is RuleResult.PASS


@pytest.mark.parametrize("path", ["subtotal", "line_items[0].line_amount"])
def test_replace_candidate_value_is_immutable(path: str) -> None:
    original = candidate_receipt().extraction
    before = original.model_dump(mode="json")
    changed = replace_candidate_value(original, path, "0201")

    assert original.model_dump(mode="json") == before
    assert read_fields(changed)[path] == "0201"
    assert [change.path for change in detect_changes(original, changed)] == [path]


@pytest.mark.parametrize("flag", ["is_voided", "is_sub_item"])
def test_line_matching_rejects_changed_flags(flag: str) -> None:
    first = candidate_receipt()
    changed = receipt_with_lines({flag: True}, subtotal="200", total="200")
    assert not matching_line_items(first.extraction, changed.extraction)
    assert matching_line_items(first.extraction, first.extraction)


def test_arithmetic_field_state_uses_normalised_values() -> None:
    first = candidate_receipt()
    unreadable = change_test_receipt(first, {"subtotal": read_value("not an amount")})
    assert arithmetic_field_state(first, "subtotal") is FieldState.READ
    assert arithmetic_field_state(unreadable, "subtotal") is FieldState.UNREADABLE
    assert arithmetic_field_state(first, "line_items[0].line_discount") is FieldState.NOT_PRINTED
    assert arithmetic_field_state(first, "line_items[1].line_amount") is FieldState.NOT_EXTRACTED
    assert trigger_resolved(UnreadableField(field="subtotal"), first)
    assert not trigger_resolved(UnreadableField(field="subtotal"), unreadable)
    # Losing normalisability is still information loss, even when the raw
    # Field claims to be read.
    assert not no_information_loss(first, unreadable)


def test_previously_passing_line_cannot_regress_or_be_removed() -> None:
    first = candidate_receipt()
    regressed = receipt_with_lines({"quantity": read_value("3")}, subtotal="200", total="200")
    removed = change_test_receipt(first, {"line_items": {"state": "not_printed"}})

    assert first.arithmetic.line_rule is RuleResult.PASS
    assert regressed.arithmetic.line_rule is RuleResult.FAIL
    assert not no_arithmetic_regression(first, regressed)
    assert not no_arithmetic_regression(first, removed)
    assert not no_information_loss(first, removed)
    assert no_arithmetic_regression(first, first)
    assert no_information_loss(first, first)


@pytest.mark.parametrize(
    "min_occurrences,max_candidates",
    [(0, 2), (2, 0)],
)
def test_candidate_values_require_positive_limits(
    min_occurrences: int, max_candidates: int,
) -> None:
    first = candidate_receipt().extraction
    with pytest.raises(ValueError):
        collect_candidate_values(
            first, [], min_occurrences=min_occurrences, max_candidates_per_field=max_candidates,
        )


@pytest.mark.parametrize(
    "values,expected",
    [([], None), ([0], 0), ([0, 4], 4), ([0, None], None)],
)
def test_token_aggregation_distinguishes_zero_from_unknown(
    values: list[int | None], expected: int | None,
) -> None:
    assert sum_tokens(values) == expected


@pytest.mark.parametrize(
    "values,expected",
    [([], None), ([0.0], 0.0), ([0.0, 0.25], 0.25), ([0.0, None], None)],
)
def test_cost_aggregation_distinguishes_zero_from_unknown(
    values: list[float | None], expected: float | None,
) -> None:
    assert sum_cost(values) == expected
