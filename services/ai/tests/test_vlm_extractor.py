# pyright: reportMissingTypeStubs=false, reportUnknownMemberType=false

import base64

import dspy
import pytest

from receiptlens_ai.modules import ExtractionModule, RepairModule
from receiptlens_ai.vlm_extractor import VLMExtractor

from receiptlens_core.extraction import (
    Extracted,
    ExtractionRequest,
    ExtractorFailure,
    FieldName,
    RawExtraction,
    RepairRequest,
    RepairTrigger,
    UnreadableField,
)

from dspy.utils.exceptions import (
    AdapterParseError,
    LMTimeoutError,
    LMTransportError,
)

from receiptlens_ai.signatures import ExtractionSignature


IMAGE = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk"
    "+A8AAQUBAScY42YAAAAASUVORK5CYII="
)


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


def test_successful_extraction(
    extractor: VLMExtractor,
    valid_raw: RawExtraction,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def fake_forward(
        self: ExtractionModule,
        image: dspy.Image,
    ) -> dspy.Prediction:
        return dspy.Prediction(raw_extraction=valid_raw)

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

    assert isinstance(result, Extracted)
    assert result.raw == valid_raw
    assert result.provenance.model == "openai/test-model"
    assert result.provenance.latency_seconds is not None


def test_invalid_extraction(
    extractor: VLMExtractor,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def fake_forward(
        self: ExtractionModule,
        image: dspy.Image,
    ) -> dspy.Prediction:
        return dspy.Prediction(raw_extraction={})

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
    assert result.kind == "schema_invalid"


def test_successful_repair(
    extractor: VLMExtractor,
    valid_raw: RawExtraction,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    expected_trigger = UnreadableField(field="total")

    def fake_forward(
        self: RepairModule,
        image: dspy.Image,
        trigger: RepairTrigger,
    ) -> dspy.Prediction:
        assert trigger == expected_trigger
        return dspy.Prediction(raw_extraction=valid_raw)

    monkeypatch.setattr(
        RepairModule,
        "forward",
        fake_forward,
    )

    result = extractor.repair(
        RepairRequest(
            image=IMAGE,
            media_type="image/png",
            trigger=expected_trigger,
        )
    )

    assert isinstance(result, Extracted)
    assert result.raw == valid_raw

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