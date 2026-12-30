# pyright: reportMissingTypeStubs=false, reportUnknownMemberType=false

import base64
import json
from concurrent.futures import Future, wait
from threading import Thread
from time import perf_counter
from typing import Any, Literal, cast

import dspy
from dspy.utils.exceptions import (
    AdapterParseError,
    LMConfigurationError,
    LMProviderError,
    LMTimeoutError,
    LMTransportError,
    LMUnexpectedError,
)
from opentelemetry import context as otel_context
from opentelemetry import trace
from opentelemetry.trace import Span, SpanKind, StatusCode

from receiptlens_ai.image_privacy import without_metadata
from receiptlens_ai.modules import ExtractionModule, RepairModule
from receiptlens_ai.recorded_providers import require_recorded
from receiptlens_ai.retry_fallback import (
    CallNotStarted,
    FailedCall,
    FailurePolicy,
    FirstExtractionResult,
    RetryFallbackConfig,
    SingleCallResult,
    StartGate,
    WorkerLimit,
    classify_failure,
    get_retry_after,
    is_setup_failure,
    run_first_extraction,
)
from receiptlens_ai.signatures import RepairSignature, signature_version
from receiptlens_ai.telemetry import (
    MODEL_CALL_SPAN,
    SETUP_FAILED_SPAN,
    read_model_usage,
    read_raw_output,
    read_response_model,
    record_call_metadata,
    record_usage_attributes,
)
from receiptlens_core.extraction import (
    Extracted,
    ExtractionRequest,
    ExtractorDescriptor,
    ExtractorFailure,
    ExtractorOutput,
    FieldName,
    Provenance,
    RepairRequest,
    validate_raw,
)

_TRACER = trace.get_tracer(__name__)


class ModelProvenance(Provenance):
    """Adds the model that the provider says answered, or None if it named none.

    A saved output has only the fields of `Provenance`, so the audit file saves this one on its own.
    """

    response_model: str | None = None


# One limit for the whole process, shared by all First Extractions.
_WORKERS = WorkerLimit()


def configure_worker_limit(limit: int) -> None:
    """Set how many model call workers may be outstanding in this process. Required before use."""
    _WORKERS.configure(limit)


def wait_for_worker(timeout_seconds: float) -> None:
    """Wait until a model call worker is free, for example after an earlier Receipt left one behind.

    The worker is given back at once, because each model call takes its own. Raises CallNotStarted
    if none is free in time.
    """
    if not _WORKERS.acquire(timeout_seconds):
        raise CallNotStarted(
            f"No worker became available within {timeout_seconds} seconds, "
            "so the First Extraction did not start"
        )
    _WORKERS.release()


class _GatedLM(dspy.LM):
    """Passes the start gate immediately before DSPy runs the model call, and traces the operation.

    This is the last public hook. DSPy still resolves the credentials, builds the request and
    connects after it. So a call that starts just before its deadline can reach the network just
    after it, and is counted.

    For the same reason, a span named `receiptlens.model.call` with `receiptlens.call.started` means
    that DSPy ran the call and no setup failure is known. It does not prove that a request was sent.
    """

    gate: StartGate | None = None
    context: str | None = None  # of the only call of this copy

    def __call__(self, *args: Any, **kwargs: Any) -> Any:
        self.context = _sent_context(args[0]) if args else None
        if self.gate is not None:
            self.gate.start()

        start = perf_counter()
        with _TRACER.start_as_current_span(
            MODEL_CALL_SPAN,
            kind=SpanKind.INTERNAL,
            record_exception=False,  # the message can contain receipt text
            set_status_on_exception=False,
        ) as span:
            span.set_attribute("gen_ai.request.model", self.model)
            try:
                result = super().__call__(*args, **kwargs)
            except BaseException as error:
                self._record_failure(span, error, start)
                raise
            span.set_attribute("receiptlens.model.outcome", "ok")
            self._record_call(span, start)
            return result

    def _record_failure(self, span: Span, error: BaseException, start: float) -> None:
        span.set_status(StatusCode.ERROR)
        span.set_attribute("error.type", type(error).__name__)

        # The gate has been passed here, as for every call that reaches DSPy.
        if isinstance(error, Exception) and is_setup_failure(error, call_started=True):
            span.update_name(SETUP_FAILED_SPAN)
            span.set_attribute("receiptlens.call.started", False)
            span.set_attribute("receiptlens.model.outcome", "setup_failed")
            record_call_metadata(span, counted=False)
            return

        timed_out = isinstance(error, LMTimeoutError) or _is_timeout(error)
        span.set_attribute("receiptlens.model.outcome", "timeout" if timed_out else "error")
        self._record_call(span, start)

    def _record_call(self, span: Span, start: float) -> None:
        span.set_attribute("receiptlens.call.started", True)
        record_call_metadata(span, counted=True)

        entry = _last_entry(self)
        record_usage_attributes(span, read_model_usage(entry))
        response_model = read_response_model(entry, self.model)
        if response_model is not None:
            span.set_attribute("gen_ai.response.model", response_model)

        span.set_attribute("receiptlens.model.latency_seconds", perf_counter() - start)


def _sent_context(request: Any) -> str:
    """What the model is sent, with its sampling parameters (`Provenance.context`). The image is left out.

    A parameter that is None is not sent, so the provider uses its own default.
    """
    messages = [
        {"role": message.role, "content": [getattr(part, "text", None) or f"<{part.type}>" for part in message.parts]}
        for message in request.messages
    ]
    sampling = {name: getattr(request.config, name) for name in ("temperature", "top_p", "top_k", "seed", "max_tokens")}
    return json.dumps({"system": request.system, "messages": messages, "sampling": sampling}, ensure_ascii=False, default=str)


def _last_entry(lm: dspy.BaseLM) -> dict[str, object]:
    """The history of the only call of this LM copy, or nothing if no response arrived."""
    history = cast(list[dict[str, object]], lm.history)
    return history[-1] if history else {}


def _is_timeout(error: BaseException) -> bool:
    """DSPy reports our own time limit as a transport error caused by a TimeoutError."""
    cause: BaseException | None = error
    while cause is not None:
        if isinstance(cause, TimeoutError):
            return True
        cause = cause.__cause__
    return False


class VLMExtractor:
    """DSPy-based implementation of the shared Extractor interface."""

    def __init__(
        self,
        model: str,
        version: str,
        timeout_seconds: float,
        temperature: float | None = None,
        instructions: str | None = None,
    ) -> None:
        """Refuses a model that is not recorded (EXT-09). Without a temperature, the provider uses its own default.

        `instructions` are those of a compiled program, for the First Extraction and for Blind Extractions. A Repair
        Attempt keeps the Repair Signature, which is not compiled.
        """
        recorded = require_recorded(model)
        self._model = model

        self._descriptor = ExtractorDescriptor(
            extractor_id="vlm:dspy",
            version=version,
            declared_fields=frozenset(FieldName),
            supports_repair_attempts=True,
        )

        self._lm = _GatedLM(
            model=model,
            num_retries=0,
            cache=False,
            timeout=timeout_seconds,
            n=1,
            temperature=temperature,
            api_base=recorded.endpoint,
            store=False,  # OpenAI would otherwise keep the response for 30 days. Other providers do not get it.
        )

        self._adapter = dspy.JSONAdapter()
        self._extraction_module = ExtractionModule(instructions)
        self._repair_module = RepairModule()
        self._extraction_prompt_version = signature_version(self._extraction_module.signature)
        self._repair_prompt_version = signature_version(RepairSignature)

    @property
    def descriptor(self) -> ExtractorDescriptor:
        return self._descriptor

    @property
    def model(self) -> str:
        return self._model

    def prompt_version(self, request: ExtractionRequest | RepairRequest) -> str:
        """The version of the prompt for this kind of request. It does not depend on its contents."""
        if isinstance(request, RepairRequest):
            return self._repair_prompt_version
        return self._extraction_prompt_version

    def extract(self, request: ExtractionRequest) -> ExtractorOutput:
        result = self.extract_once(request)
        return result.failure if isinstance(result, FailedCall) else result

    def repair(self, request: RepairRequest) -> ExtractorOutput:
        result = self.repair_once(request)
        return result.failure if isinstance(result, FailedCall) else result

    def extract_once(
        self,
        request: ExtractionRequest,
        gate: StartGate | None = None,
    ) -> SingleCallResult:
        return self._run(request, gate)

    def repair_once(self, request: RepairRequest) -> SingleCallResult:
        """Like `repair`, but a failure also says whether it permits a Retry (REP-13)."""
        return self._run(request)

    def _run(
        self,
        request: ExtractionRequest | RepairRequest,
        gate: StartGate | None = None,
    ) -> SingleCallResult:
        sent_image = without_metadata(request.image, request.media_type)
        encoded = base64.b64encode(sent_image).decode("ascii")

        image = dspy.Image(
            url=f"data:{request.media_type};base64,{encoded}"
        )

        # A copy has its own history, so the finish reason below is always the one of this call.
        lm = self._lm.copy()
        if isinstance(lm, _GatedLM):
            lm.gate = gate
        elif gate is not None:
            gate.start()  # a replaced LM has no gate of its own
        start = perf_counter()

        try:
            with dspy.context(
                lm=lm,
                adapter=self._adapter,
                disable_history=False,
                max_history_size=1,
            ):
                if isinstance(request, RepairRequest):
                    prediction: dspy.Prediction = self._repair_module(
                        image=image,
                        trigger=request.trigger,
                    )
                else:
                    prediction = self._extraction_module(
                        image=image,
                    )

        except LMTimeoutError as error:
            return self._failure("timeout", error, start, lm, request)

        except AdapterParseError as error:
            return self._failure("schema_invalid", error, start, lm, request)

        except LMTransportError as error:
            kind = "timeout" if _is_timeout(error) else "error"
            return self._failure(kind, error, start, lm, request)

        except (LMProviderError, LMUnexpectedError) as error:
            return self._failure("error", error, start, lm, request)

        # DSPy completes the JSON of a cut-off answer, so a shortened value would look valid (EXT-04).
        finish_reason = cast(str, lm.history[-1]["response"].finish_reason)
        if finish_reason != "stop":
            return self._failure(
                "schema_invalid",
                ValueError(f"incomplete model answer, finish reason: {finish_reason}"),
                start,
                lm,
                request,
            )

        try:
            raw = validate_raw(
                cast(object, prediction.raw_extraction),
                self.descriptor,
            )
        except ValueError as error:
            return self._failure("schema_invalid", error, start, lm, request)

        return Extracted(
            raw=raw,
            provenance=self._provenance(start, lm, request),
        )

    def _provenance(
        self,
        start: float,
        lm: dspy.BaseLM,
        request: ExtractionRequest | RepairRequest,
    ) -> Provenance:
        entry = _last_entry(lm)
        usage = read_model_usage(entry)

        return ModelProvenance(
            response_model=read_response_model(entry, self._model),
            extractor_id=self.descriptor.extractor_id,
            version=self.descriptor.version,
            model=self._model,
            prompt_version=self.prompt_version(request),
            context=lm.context if isinstance(lm, _GatedLM) else None,
            raw_output=read_raw_output(entry),
            input_tokens=usage.input_tokens,
            output_tokens=usage.output_tokens,
            cost_usd=usage.cost_usd,
            latency_seconds=perf_counter() - start,
        )

    def _failure(
        self,
        kind: Literal["error", "timeout", "schema_invalid"],
        error: Exception,
        start: float,
        lm: dspy.BaseLM,
        request: ExtractionRequest | RepairRequest,
    ) -> FailedCall:
        return FailedCall(
            failure=ExtractorFailure(
                kind=kind,
                detail=_failure_detail(kind, error),
                provenance=self._provenance(start, lm, request),
            ),
            policy=classify_failure(error, kind=kind),
            retry_after=get_retry_after(error),
        )


def _failure_detail(kind: Literal["error", "timeout", "schema_invalid"], error: Exception) -> str:
    """What is saved about a failure.

    The text of a provider error is left out, because it can contain credentials. A schema failure
    describes the model's answer, which `Provenance` holds anyway.
    """
    if kind == "schema_invalid":
        return str(error)

    name = type(error).__name__
    status = cast(object, getattr(error, "status", None))
    return f"{name} (status {status})" if isinstance(status, int) else name


def _has_no_model_id(model: str) -> bool:
    """A provider prefix without a model id, such as `openai/`. DSPy rejects it with a ValueError."""
    _, separator, model_id = model.partition("/")
    return bool(separator) and not model_id


def extract_with_deadline(
    extractor: VLMExtractor,
    request: ExtractionRequest,
    timeout_seconds: float,
) -> SingleCallResult:
    """Make one model call and stop waiting for it at the deadline.

    Raises CallNotStarted if no model call was made. A call that outlives its deadline keeps its
    worker until it ends, and its result is dropped.
    """
    start = perf_counter()
    gate = StartGate(deadline=start + timeout_seconds)
    future: Future[SingleCallResult] = Future()

    parent_context = otel_context.get_current()  # a new thread starts without one

    def execute() -> None:
        token = None
        try:
            token = otel_context.attach(parent_context)
            future.set_result(extractor.extract_once(request, gate))
        except BaseException as error:
            if isinstance(error, Exception) and is_setup_failure(error, call_started=gate.started):
                not_started = CallNotStarted(f"Model call setup failed: {error}")
                not_started.__cause__ = error
                future.set_exception(not_started)
            else:
                future.set_exception(error)
        finally:
            try:
                if token is not None:
                    otel_context.detach(token)
            finally:
                _WORKERS.release()

    if not _WORKERS.acquire(timeout_seconds):
        raise CallNotStarted("No worker became available before the deadline")

    try:
        Thread(target=execute, daemon=True).start()
    except Exception as error:
        # The thread did not start, so it cannot release its worker itself.
        _WORKERS.release()
        if isinstance(error, RuntimeError):  # the system has no thread available
            raise CallNotStarted(f"Worker thread could not start: {error}") from error
        raise

    wait([future], timeout=max(0.0, start + timeout_seconds - perf_counter()))

    if not future.done():
        if gate.expire():
            raise CallNotStarted("Deadline expired before the model call started")
        return _deadline_failure(extractor, request, start)

    return future.result()


def _deadline_failure(extractor: VLMExtractor, request: ExtractionRequest, start: float) -> FailedCall:
    return FailedCall(
        failure=ExtractorFailure(
            kind="timeout",
            detail="Model call exceeded its execution deadline",
            provenance=Provenance(
                extractor_id=extractor.descriptor.extractor_id,
                version=extractor.descriptor.version,
                model=extractor.model,
                prompt_version=extractor.prompt_version(request),
                latency_seconds=perf_counter() - start,
            ),
        ),
        policy=FailurePolicy(True, True, True),
    )


def run_vlm_first_extraction(
    request: ExtractionRequest,
    config: RetryFallbackConfig,
    version: str,
    temperature: float | None = None,
    instructions: str | None = None,
) -> FirstExtractionResult:
    _WORKERS.require_configured()

    # Both before the first call, so that no image is sent under a configuration that is refused later (EXT-09).
    for model in (config.primary_model, config.fallback_model):
        if model is not None:
            require_recorded(model)

    def call(
        model: str,
        request: ExtractionRequest,
        timeout_seconds: float,
    ) -> SingleCallResult:
        start = perf_counter()

        try:
            extractor = VLMExtractor(
                model=model,
                version=version,
                timeout_seconds=timeout_seconds,
                temperature=temperature,
                instructions=instructions,
            )
        except (LMConfigurationError, ValueError) as error:
            if isinstance(error, ValueError) and not _has_no_model_id(model):
                raise
            raise CallNotStarted(f"Extractor setup failed: {error}") from error

        remaining = timeout_seconds - (perf_counter() - start)

        if remaining <= 0:
            raise CallNotStarted("Deadline expired while preparing the extractor")

        return extract_with_deadline(
            extractor=extractor,
            request=request,
            timeout_seconds=remaining,
        )

    return run_first_extraction(
        request=request,
        config=config,
        call=call,
    )
