# pyright: reportMissingTypeStubs=false, reportUnknownMemberType=false

import base64
from time import perf_counter
from typing import Literal, cast

import dspy

from dspy.utils.exceptions import (
    AdapterParseError,
    LMProviderError,
    LMTimeoutError,
    LMTransportError,
    LMUnexpectedError,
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

from receiptlens_ai.modules import ExtractionModule, RepairModule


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

        self._lm = dspy.LM(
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

    def extract(self, request: ExtractionRequest) -> ExtractorOutput:
        return self._run(request)

    def repair(self, request: RepairRequest) -> ExtractorOutput:
        return self._run(request)

    def _run(
        self,
        request: ExtractionRequest | RepairRequest,
    ) -> ExtractorOutput:
        encoded = base64.b64encode(request.image).decode("ascii")

        image = dspy.Image(
            url=f"data:{request.media_type};base64,{encoded}"
        )

        # A copy has its own history, so the finish reason below is always the one of this call.
        lm = self._lm.copy()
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
    ) -> ExtractorFailure:
        return ExtractorFailure(
            kind=kind,
            detail=str(error),
            provenance=self._provenance(start),
        )