# pyright: reportMissingTypeStubs=false, reportUnknownMemberType=false

import base64

import dspy
import pytest

from receiptlens_ai.modules import ExtractionModule
from receiptlens_ai.vlm_extractor import VLMExtractor

from receiptlens_core.extraction import (
    ExtractionRequest,
    ExtractorFailure,
    FieldName,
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