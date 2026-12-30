# pyright: reportMissingTypeStubs=false
"""Retry and Fallback policy for the First Extraction."""

from collections.abc import Callable
from dataclasses import dataclass
from math import isfinite
from threading import Condition, Lock
from time import perf_counter, sleep
from typing import Annotated, Literal, Self, cast

from dspy.utils.exceptions import (
    AdapterParseError,
    ContextWindowExceededError,
    LMAuthError,
    LMBillingError,
    LMConfigurationError,
    LMInvalidRequestError,
    LMLockTimeoutError,
    LMRateLimitError,
    LMServerError,
    LMTimeoutError,
    LMTransportError,
    LMUnsupportedFeatureError,
    LMUnsupportedModelError,
)
from pydantic import BaseModel, ConfigDict, Field, model_validator

from receiptlens_ai.telemetry import CallMetadata, extraction_span
from receiptlens_core.extraction import (
    Extracted,
    ExtractionRequest,
    ExtractorFailure,
    ExtractorOutput,
)


class CallNotStarted(RuntimeError):
    """No model call was made. The cause, if any, is the setup failure that prevented it."""


def is_setup_failure(error: Exception, *, call_started: bool) -> bool:
    """Whether the error proves that no model call was made."""
    if isinstance(error, (LMConfigurationError, LMLockTimeoutError)):
        return True
    if isinstance(error, LMUnsupportedFeatureError):
        return error.status is None  # with a status, a provider may have answered
    # DSPy reports a model without an installed backend as an ImportError.
    return isinstance(error, ImportError) and not call_started


def call_not_started(error: Exception) -> bool:
    """The same, for a caller that does not know how far the call got."""
    return isinstance(error, CallNotStarted) or is_setup_failure(error, call_started=True)


class StartGate:
    """Decides once whether a model call starts or its deadline expires first."""

    def __init__(self, deadline: float, clock: Callable[[], float] = perf_counter) -> None:
        self._deadline = deadline
        self._clock = clock
        self._lock = Lock()
        self._state: Literal["waiting", "started", "expired"] = "waiting"

    @property
    def started(self) -> bool:
        with self._lock:
            return self._state == "started"

    def start(self) -> None:
        """Claim the call, or raise CallNotStarted if the deadline has passed."""
        with self._lock:
            if self._state == "expired" or self._clock() >= self._deadline:
                self._state = "expired"
                raise CallNotStarted("Deadline expired before the model call started")
            self._state = "started"

    def expire(self) -> bool:
        """Forbid the call. Returns False if it has already started."""
        with self._lock:
            if self._state == "started":
                return False
            self._state = "expired"
            return True


class WorkerLimit:
    """Limits the outstanding model call workers, including those abandoned after a timeout."""

    def __init__(self) -> None:
        self._limit: int | None = None
        self._outstanding = 0
        self._changed = Condition()

    @property
    def outstanding(self) -> int:
        with self._changed:
            return self._outstanding

    def configure(self, limit: int) -> None:
        """Set the limit. It cannot change while workers are outstanding."""
        if isinstance(limit, bool) or limit < 1:
            raise ValueError("The worker limit must be a positive integer")
        with self._changed:
            if self._outstanding and limit != self._limit:
                raise RuntimeError("The worker limit cannot change while workers are outstanding")
            self._limit = limit

    def require_configured(self) -> None:
        with self._changed:
            if self._limit is None:
                raise RuntimeError("The worker limit is not configured")

    def acquire(self, timeout_seconds: float) -> bool:
        """Wait for a free worker. Returns False if none is free in time."""
        self.require_configured()
        with self._changed:
            if not self._changed.wait_for(self._has_capacity, timeout_seconds):
                return False
            self._outstanding += 1
            return True

    def release(self) -> None:
        with self._changed:
            self._outstanding -= 1
            self._changed.notify()

    def _has_capacity(self) -> bool:
        return self._limit is not None and self._outstanding < self._limit


PositiveSeconds = Annotated[
    float,
    Field(gt=0, allow_inf_nan=False),
]

NonNegativeSeconds = Annotated[
    float,
    Field(ge=0, allow_inf_nan=False),
]

PositiveTries = Annotated[int, Field(gt=0)]


class RetryFallbackConfig(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        frozen=True,
        strict=True,
    )

    max_extraction_tries: PositiveTries
    max_primary_tries: PositiveTries

    timeout_seconds: PositiveSeconds
    max_elapsed_seconds: PositiveSeconds

    initial_backoff_seconds: NonNegativeSeconds
    max_backoff_seconds: NonNegativeSeconds

    primary_model: str
    fallback_model: str | None = None

    @model_validator(mode="after")
    def validate_configuration(self) -> Self:
        if self.max_primary_tries > self.max_extraction_tries:
            raise ValueError(
                "max_primary_tries cannot exceed "
                "max_extraction_tries"
            )

        if self.max_backoff_seconds < self.initial_backoff_seconds:
            raise ValueError(
                "max_backoff_seconds cannot be smaller than "
                "initial_backoff_seconds"
            )

        if not self.primary_model.strip():
            raise ValueError("primary_model is required")

        if self.fallback_model is not None:
            if not self.fallback_model.strip():
                raise ValueError("fallback_model cannot be blank")

            if self.max_primary_tries >= self.max_extraction_tries:
                raise ValueError(
                    "A configured fallback must have at least "
                    "one available extraction try"
                )

            if self.fallback_model.strip() == self.primary_model.strip():
                raise ValueError("fallback_model must differ from primary_model")

        return self


@dataclass(frozen=True)
class FailurePolicy:
    retry_allowed: bool
    fallback_allowed: bool
    requires_backoff: bool


FailureScope = Literal[
    "model_specific",
    "shared",
    "unknown",
]


def classify_failure(
    error: Exception,
    *,
    kind: Literal["error", "timeout", "schema_invalid"],
    scope: FailureScope = "unknown",
) -> FailurePolicy:

    if isinstance(error, (LMAuthError, LMBillingError)):
        return FailurePolicy(False, False, False)

    if isinstance(error, LMUnsupportedModelError):
        return FailurePolicy(False, True, False)

    # Each model has its own context window, so this restriction is model-specific.
    if isinstance(error, ContextWindowExceededError):
        return FailurePolicy(False, scope != "shared", False)

    # An unknown restriction may also apply to the fallback, so it does not permit one.
    if isinstance(error, LMInvalidRequestError):
        return FailurePolicy(
            False, scope == "model_specific", False
        )

    if isinstance(error, LMRateLimitError):
        return FailurePolicy(
            True, scope == "model_specific", True
        )

    if kind == "schema_invalid" or isinstance(
        error, AdapterParseError
    ):
        return FailurePolicy(True, True, False)

    if kind == "timeout" or isinstance(
        error,
        (LMTimeoutError, LMTransportError, LMServerError),
    ):
        return FailurePolicy(True, True, True)

    return FailurePolicy(False, False, False)


@dataclass(frozen=True)
class FailedCall:
    failure: ExtractorFailure
    policy: FailurePolicy
    retry_after: float | None = None


SingleCallResult = Extracted | FailedCall


def get_retry_after(error: Exception) -> float | None:
    value = cast(object, getattr(error, "retry_after", None))

    if isinstance(value, bool):
        return None

    if isinstance(value, (int, float)):
        if isfinite(value) and value >= 0:
            return float(value)

    return None


def retry_delay(
    failure: FailedCall,
    backoff_seconds: float,
    max_backoff_seconds: float,
    remaining_seconds: float,
) -> float | None:
    if not failure.policy.retry_allowed:
        return None

    delay = (
        backoff_seconds
        if failure.policy.requires_backoff
        else 0.0
    )

    if failure.retry_after is not None:
        delay = max(delay, failure.retry_after)

    if delay > max_backoff_seconds:
        return None

    if delay >= remaining_seconds:
        return None

    return delay


def next_backoff(
    current_seconds: float,
    max_backoff_seconds: float,
) -> float:
    return min(current_seconds * 2, max_backoff_seconds)


SingleCall = Callable[
    [str, ExtractionRequest, float],
    SingleCallResult,
]


@dataclass(frozen=True)
class ExtractionTry:
    number: int
    model: str
    role: Literal["primary", "fallback"]
    output: SingleCallResult


@dataclass(frozen=True)
class FirstExtractionResult:
    output: ExtractorOutput
    tries: tuple[ExtractionTry, ...]
    elapsed_seconds: float
    # Set when a further call was permitted but could not start.
    not_started: CallNotStarted | None = None


def run_first_extraction(
    request: ExtractionRequest,
    config: RetryFallbackConfig,
    call: SingleCall,
    *,
    clock: Callable[[], float] = perf_counter,
    wait: Callable[[float], None] = sleep,
) -> FirstExtractionResult:

    start = clock()
    records: list[ExtractionTry] = []

    model = config.primary_model
    role: Literal["primary", "fallback"] = "primary"

    primary_tries = 0
    backoff = config.initial_backoff_seconds
    last_failure: ExtractorFailure | None = None
    not_started: CallNotStarted | None = None

    while len(records) < config.max_extraction_tries:

        remaining = config.max_elapsed_seconds - (clock() - start)

        if remaining <= 0:
            break

        timeout = min(config.timeout_seconds, remaining)
        call_start = clock()

        try:
            with extraction_span(
                CallMetadata("first_extraction", len(records) + 1, role),
                not_started=call_not_started,
            ) as record_outcome:
                result = call(model, request, timeout)

                # Never use a late answer. A late failure keeps its own classification.
                if isinstance(result, Extracted) and clock() - call_start > timeout:
                    result = FailedCall(
                        failure=ExtractorFailure(
                            kind="timeout",
                            detail="Model call exceeded its time limit",
                            provenance=result.provenance,
                        ),
                        policy=FailurePolicy(True, True, True),
                    )

                record_outcome(result.failure if isinstance(result, FailedCall) else result)
        except CallNotStarted as error:
            if last_failure is None:
                raise
            not_started = error
            break

        records.append(
            ExtractionTry(
                number=len(records) + 1,
                model=model,
                role=role,
                output=result,
            )
        )

        if role == "primary":
            primary_tries += 1

        # Stop immediately on schema-valid output.
        if isinstance(result, Extracted):
            return FirstExtractionResult(
                output=result,
                tries=tuple(records),
                elapsed_seconds=clock() - start,
            )

        last_failure = result.failure

        if len(records) >= config.max_extraction_tries:
            break

        remaining = config.max_elapsed_seconds - (clock() - start)

        if remaining <= 0:
            break

        model_has_tries = (
            role == "fallback"
            or primary_tries < config.max_primary_tries
        )

        # Retry the current model.
        if model_has_tries:
            delay = retry_delay(
                result,
                backoff,
                config.max_backoff_seconds,
                remaining,
            )

            if delay is not None:
                if delay > 0:
                    wait(delay)

                if result.policy.requires_backoff:
                    backoff = next_backoff(
                        backoff,
                        config.max_backoff_seconds,
                    )

                continue

        # Switch to the fallback only once.
        if (
            role == "primary"
            and config.fallback_model is not None
            and result.policy.fallback_allowed
        ):
            model = config.fallback_model
            role = "fallback"
            backoff = config.initial_backoff_seconds
            continue

        break

    if last_failure is None:
        raise RuntimeError(
            "First Extraction ended before any model failure"
        )

    return FirstExtractionResult(
        output=last_failure,
        tries=tuple(records),
        elapsed_seconds=clock() - start,
        not_started=not_started,
    )
