"""Spans and usage metadata of model calls.

Spans never hold prompts, images, raw output or error messages: those can contain receipt text or
credentials. Raw output belongs in `Provenance`.
"""

from collections.abc import Callable, Generator, Mapping
from contextlib import contextmanager
from dataclasses import dataclass
from math import isfinite
from typing import Literal, cast

from opentelemetry import context as otel_context
from opentelemetry import trace
from opentelemetry.trace import Span, SpanKind, StatusCode

from receiptlens_core.extraction import Extracted, ExtractorOutput

_TRACER = trace.get_tracer(__name__)

EXTRACTION_SPAN = "receiptlens.extraction"
MODEL_CALL_SPAN = "receiptlens.model.call"
SETUP_FAILED_SPAN = "receiptlens.model.setup_failed"


@dataclass(frozen=True)
class ModelUsage:
    input_tokens: int | None = None
    output_tokens: int | None = None
    cost_usd: float | None = None


def _token_count(value: object) -> int | None:
    if isinstance(value, int) and not isinstance(value, bool):
        if value >= 0:
            return value

    return None


def _cost(value: object) -> float | None:
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        if isfinite(value) and value >= 0:
            return float(value)

    return None


def read_model_usage(
    history_entry: Mapping[str, object],
) -> ModelUsage:
    raw_usage = history_entry.get("usage")

    usage: Mapping[str, object] = (
        cast(Mapping[str, object], raw_usage)
        if isinstance(raw_usage, Mapping)
        else {}
    )

    return ModelUsage(
        input_tokens=_token_count(
            usage.get("input_tokens", usage.get("prompt_tokens"))
        ),
        output_tokens=_token_count(
            usage.get("output_tokens", usage.get("completion_tokens"))
        ),
        cost_usd=_cost(history_entry.get("cost")),
    )


def read_raw_output(history_entry: Mapping[str, object]) -> str | None:
    """The answer text as the model returned it, before DSPy repairs or parses its JSON."""
    text = cast(object, getattr(history_entry.get("response"), "text", None))
    return text if isinstance(text, str) else None


def read_response_model(history_entry: Mapping[str, object], requested_model: str) -> str | None:
    """The model that the provider says answered.

    DSPy fills in the requested model if the provider names none. So a name equal to the requested
    one counts only if the provider's own data has it.
    """
    model = history_entry.get("response_model")
    if not isinstance(model, str) or not model:
        return None

    if model not in (requested_model, requested_model.partition("/")[2]):
        return model

    data = cast(object, getattr(history_entry.get("response"), "provider_data", None))
    if not isinstance(data, Mapping):
        return None
    reported = cast(Mapping[str, object], data)
    return model if model in (reported.get("model"), reported.get("modelVersion")) else None


def record_usage_attributes(
    span: Span,
    usage: ModelUsage,
) -> None:
    if usage.input_tokens is not None:
        span.set_attribute(
            "gen_ai.usage.input_tokens",
            usage.input_tokens,
        )

    if usage.output_tokens is not None:
        span.set_attribute(
            "gen_ai.usage.output_tokens",
            usage.output_tokens,
        )

    if usage.cost_usd is not None:
        span.set_attribute(
            "receiptlens.model.cost_usd",
            usage.cost_usd,
        )


@dataclass(frozen=True)
class CallMetadata:
    """What the Retry or Repair component knows about one extraction call."""

    attempt_type: Literal["first_extraction", "blind_extraction", "repair_attempt"]
    # The try of the First Extraction, or the call of the Repair Limit. Both count from 1.
    attempt_index: int
    # Only the Retry and Fallback Policy assigns a role.
    model_role: Literal["primary", "fallback"] | None = None


_METADATA_KEY = otel_context.create_key("receiptlens-call-metadata")


def record_call_metadata(span: Span, *, counted: bool) -> None:
    """Copy the metadata of the current extraction call, if any, to the span.

    A call that was not started gets no index, because it is not a try.
    """
    metadata = otel_context.get_value(_METADATA_KEY)
    if not isinstance(metadata, CallMetadata):
        return

    span.set_attribute("receiptlens.attempt_type", metadata.attempt_type)
    if metadata.model_role is not None:
        span.set_attribute("receiptlens.model_role", metadata.model_role)
    if counted:
        span.set_attribute("receiptlens.attempt_index", metadata.attempt_index)


@contextmanager
def extraction_span(
    metadata: CallMetadata,
    *,
    not_started: Callable[[Exception], bool],
) -> Generator[Callable[[ExtractorOutput], None]]:
    """Trace one extraction call and the outcome that its caller uses.

    The operation span inside it says how the model call itself ended. The two differ if the answer
    is schema-invalid, or if it arrives after the caller stopped waiting.
    """
    with _TRACER.start_as_current_span(
        EXTRACTION_SPAN,
        kind=SpanKind.INTERNAL,
        record_exception=False,
        set_status_on_exception=False,
    ) as span:
        token = otel_context.attach(otel_context.set_value(_METADATA_KEY, metadata))

        def record(output: ExtractorOutput) -> None:
            outcome = "ok" if isinstance(output, Extracted) else output.kind
            span.set_attribute("receiptlens.outcome", outcome)
            if outcome != "ok":
                span.set_status(StatusCode.ERROR)

        counted = True
        try:
            yield record
        except BaseException as error:
            counted = not (isinstance(error, Exception) and not_started(error))
            span.set_status(StatusCode.ERROR)
            span.set_attribute("receiptlens.outcome", "error" if counted else "not_started")
            span.set_attribute("error.type", type(error if counted else error.__cause__ or error).__name__)
            raise
        finally:
            record_call_metadata(span, counted=counted)
            otel_context.detach(token)
