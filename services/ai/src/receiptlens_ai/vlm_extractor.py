# pyright: reportMissingTypeStubs=false, reportUnknownMemberType=false

import base64
from concurrent.futures import Future, wait
from threading import Thread
from time import perf_counter
from typing import Any, Literal, cast

import dspy
from dspy.utils.exceptions import (
    AdapterParseError,
    LMConfigurationError,
    LMLockTimeoutError,
    LMProviderError,
    LMTimeoutError,
    LMTransportError,
    LMUnexpectedError,
    LMUnsupportedFeatureError,
)

from receiptlens_ai.modules import ExtractionModule, RepairModule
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
    run_first_extraction,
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

# One limit for the whole process, shared by all First Extractions.
_WORKERS = WorkerLimit()


def configure_worker_limit(limit: int) -> None:
    """Set how many model call workers may be outstanding in this process. Required before use."""
    _WORKERS.configure(limit)


class _GatedLM(dspy.LM):
    """Passes the start gate immediately before DSPy runs the model call.

    This is the last public hook. DSPy still resolves the credentials, builds the request and
    connects after it. So a call that starts just before its deadline can reach the network just
    after it, and is counted.
    """

    gate: StartGate | None = None

    def __call__(self, *args: Any, **kwargs: Any) -> Any:
        if self.gate is not None:
            self.gate.start()
        return super().__call__(*args, **kwargs)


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
    ) -> None:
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
        )

        self._adapter = dspy.JSONAdapter()
        self._extraction_module = ExtractionModule()
        self._repair_module = RepairModule()

    @property
    def descriptor(self) -> ExtractorDescriptor:
        return self._descriptor

    @property
    def model(self) -> str:
        return self._model

    def extract(self, request: ExtractionRequest) -> ExtractorOutput:
        result = self.extract_once(request)
        return result.failure if isinstance(result, FailedCall) else result

    def repair(self, request: RepairRequest) -> ExtractorOutput:
        result = self._run(request)
        return result.failure if isinstance(result, FailedCall) else result

    def extract_once(
        self,
        request: ExtractionRequest,
        gate: StartGate | None = None,
    ) -> SingleCallResult:
        return self._run(request, gate)

    def _run(
        self,
        request: ExtractionRequest | RepairRequest,
        gate: StartGate | None = None,
    ) -> SingleCallResult:
        encoded = base64.b64encode(request.image).decode("ascii")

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
            return self._failure("timeout", error, start)

        except AdapterParseError as error:
            return self._failure("schema_invalid", error, start)

        except LMTransportError as error:
            kind = "timeout" if _is_timeout(error) else "error"
            return self._failure(kind, error, start)

        except (LMProviderError, LMUnexpectedError) as error:
            return self._failure("error", error, start)

        # DSPy completes the JSON of a cut-off answer, so a shortened value would look valid (EXT-04).
        finish_reason = cast(str, lm.history[-1]["response"].finish_reason)
        if finish_reason != "stop":
            return self._failure(
                "schema_invalid",
                ValueError(f"incomplete model answer, finish reason: {finish_reason}"),
                start,
            )

        try:
            raw = validate_raw(
                cast(object, prediction.raw_extraction),
                self.descriptor,
            )
        except ValueError as error:
            return self._failure("schema_invalid", error, start)

        return Extracted(
            raw=raw,
            provenance=self._provenance(start),
        )

    def _provenance(self, start: float) -> Provenance:
        return Provenance(
            extractor_id=self.descriptor.extractor_id,
            version=self.descriptor.version,
            model=self._model,
            latency_seconds=perf_counter() - start,
        )

    def _failure(
        self,
        kind: Literal["error", "timeout", "schema_invalid"],
        error: Exception,
        start: float,
    ) -> FailedCall:
        return FailedCall(
            failure=ExtractorFailure(
                kind=kind,
                detail=str(error),
                provenance=self._provenance(start),
            ),
            policy=classify_failure(error, kind=kind),
            retry_after=get_retry_after(error),
        )


def _has_no_model_id(model: str) -> bool:
    """A provider prefix without a model id, such as `openai/`. DSPy rejects it with a ValueError."""
    _, separator, model_id = model.partition("/")
    return bool(separator) and not model_id


def _is_setup_failure(error: Exception, gate: StartGate) -> bool:
    """Whether the error proves that no model call was made."""
    if isinstance(error, (LMConfigurationError, LMLockTimeoutError)):
        return True
    if isinstance(error, LMUnsupportedFeatureError):
        return error.status is None  # with a status, a provider may have answered
    # DSPy reports a model without an installed backend as an ImportError.
    return isinstance(error, ImportError) and not gate.started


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

    def execute() -> None:
        try:
            future.set_result(extractor.extract_once(request, gate))
        except BaseException as error:
            if isinstance(error, Exception) and _is_setup_failure(error, gate):
                not_started = CallNotStarted(f"Model call setup failed: {error}")
                not_started.__cause__ = error
                future.set_exception(not_started)
            else:
                future.set_exception(error)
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
        return _deadline_failure(extractor, start)

    return future.result()


def _deadline_failure(extractor: VLMExtractor, start: float) -> FailedCall:
    return FailedCall(
        failure=ExtractorFailure(
            kind="timeout",
            detail="Model call exceeded its execution deadline",
            provenance=Provenance(
                extractor_id=extractor.descriptor.extractor_id,
                version=extractor.descriptor.version,
                model=extractor.model,
                latency_seconds=perf_counter() - start,
            ),
        ),
        policy=FailurePolicy(True, True, True),
    )


def run_vlm_first_extraction(
    request: ExtractionRequest,
    config: RetryFallbackConfig,
    version: str,
) -> FirstExtractionResult:
    _WORKERS.require_configured()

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
