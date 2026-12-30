# pyright: reportMissingTypeStubs=false
from concurrent.futures import ThreadPoolExecutor
from threading import Lock, Thread
from time import perf_counter, sleep
from typing import Literal

import pytest
from dspy.utils.exceptions import (
    ContextWindowExceededError,
    LMAuthError,
    LMBillingError,
    LMInvalidRequestError,
    LMRateLimitError,
    LMServerError,
    LMTimeoutError,
    LMTransportError,
    LMUnexpectedError,
    LMUnsupportedModelError,
)
from pydantic import ValidationError

from receiptlens_ai.retry_fallback import (
    CallNotStarted,
    FailedCall,
    FailurePolicy,
    FailureScope,
    RetryFallbackConfig,
    SingleCallResult,
    StartGate,
    WorkerLimit,
    classify_failure,
    next_backoff,
    retry_delay,
    run_first_extraction,
)
from receiptlens_core.extraction import (
    Extracted,
    ExtractionRequest,
    ExtractorFailure,
    FieldName,
    Provenance,
    RawExtraction,
)


def valid_config() -> dict[str, object]:
    return {
        "max_extraction_tries": 4,
        "max_primary_tries": 2,
        "timeout_seconds": 5.0,
        "max_elapsed_seconds": 15.0,
        "initial_backoff_seconds": 0.1,
        "max_backoff_seconds": 1.0,
        "primary_model": "test/primary",
        "fallback_model": "test/fallback",
    }


def test_valid_configuration():
    config = RetryFallbackConfig.model_validate(valid_config())

    assert config.max_extraction_tries == 4
    assert config.max_primary_tries == 2
    assert config.fallback_model == "test/fallback"


def test_configuration_without_fallback():
    config = RetryFallbackConfig.model_validate(
        valid_config() | {
            "fallback_model": None,
            "max_primary_tries": 4,
        }
    )

    assert config.fallback_model is None


@pytest.mark.parametrize(
    "changes",
    [
        {"max_extraction_tries": 0},
        {"max_primary_tries": 0},
        {"max_primary_tries": -1},
        {"max_primary_tries": 5},
        {"max_primary_tries": 4},
        {"max_primary_tries": True},
        {"max_primary_tries": 1.5},
        {"timeout_seconds": 0},
        {"timeout_seconds": float("inf")},
        {"timeout_seconds": float("nan")},
        {"max_elapsed_seconds": 0},
        {"initial_backoff_seconds": -1},
        {"max_backoff_seconds": 0.05},
        {"max_backoff_seconds": float("inf")},
        {"primary_model": ""},
        {"fallback_model": " "},
        {"unknown_parameter": 1},
    ],
)
def test_invalid_configuration(changes: dict[str, object]):
    with pytest.raises(ValidationError):
        RetryFallbackConfig.model_validate(
            valid_config() | changes
        )

@pytest.mark.parametrize(
    "error, expected",
    [
        (LMTimeoutError(), FailurePolicy(True, True, True)),
        (LMTransportError(), FailurePolicy(True, True, True)),
        (LMServerError(), FailurePolicy(True, True, True)),
        (LMUnsupportedModelError(), FailurePolicy(False, True, False)),
        (LMAuthError(), FailurePolicy(False, False, False)),
        (LMBillingError(), FailurePolicy(False, False, False)),
        (LMUnexpectedError(), FailurePolicy(False, False, False)),
        (RuntimeError(), FailurePolicy(False, False, False)),
    ],
)
def test_failure_classification(
    error: Exception,
    expected: FailurePolicy,
):
    assert classify_failure(error, kind="error") == expected


@pytest.mark.parametrize(
    "scope, fallback_allowed",
    [
        ("model_specific", True),
        ("shared", False),
        ("unknown", False),
    ],
)
def test_rate_limit(
    scope: FailureScope,
    fallback_allowed: bool,
):
    assert classify_failure(
        LMRateLimitError(),
        kind="error",
        scope=scope,
    ) == FailurePolicy(True, fallback_allowed, True)


@pytest.mark.parametrize(
    "scope, fallback_allowed",
    [
        ("model_specific", True),
        ("shared", False),
        ("unknown", False),
    ],
)
def test_invalid_request(
    scope: FailureScope,
    fallback_allowed: bool,
):
    assert classify_failure(
        LMInvalidRequestError(),
        kind="error",
        scope=scope,
    ) == FailurePolicy(False, fallback_allowed, False)


def test_schema_failure():
    assert classify_failure(
        ValueError("Invalid schema"),
        kind="schema_invalid",
    ) == FailurePolicy(True, True, False)


def test_local_timeout():
    assert classify_failure(
        LMTransportError(),
        kind="timeout",
    ) == FailurePolicy(True, True, True)



@pytest.mark.parametrize(
    "policy, provider_wait, remaining, expected",
    [
        (FailurePolicy(True, True, True), None, 10.0, 1.0),
        (FailurePolicy(True, True, False), None, 10.0, 0.0),
        (FailurePolicy(False, False, False), None, 10.0, None),
        (FailurePolicy(True, True, True), 3.0, 10.0, 3.0),
        (FailurePolicy(True, True, True), 6.0, 10.0, None),
        (FailurePolicy(True, True, True), None, 0.5, None),
        (FailurePolicy(True, True, True), None, 1.0, None),
    ],
)
def test_retry_delay(
    policy: FailurePolicy,
    provider_wait: float | None,
    remaining: float,
    expected: float | None,
):
    failure = FailedCall(
        failure=ExtractorFailure(
            kind="error",
            detail="Test failure",
            provenance=Provenance(
                extractor_id="test",
                version="test",
            ),
        ),
        policy=policy,
        retry_after=provider_wait,
    )

    assert retry_delay(
        failure,
        backoff_seconds=1.0,
        max_backoff_seconds=5.0,
        remaining_seconds=remaining,
    ) == expected


@pytest.mark.parametrize(
    "current, maximum, expected",
    [
        (0.5, 5.0, 1.0),
        (1.0, 5.0, 2.0),
        (2.0, 5.0, 4.0),
        (4.0, 5.0, 5.0),
        (5.0, 5.0, 5.0),
        (0.0, 5.0, 0.0),
    ],
)
def test_next_backoff(
    current: float,
    maximum: float,
    expected: float,
):
    assert next_backoff(current, maximum) == expected

REQUEST = ExtractionRequest(
    image=b"test-image",
    media_type="image/png",
)

PROVENANCE = Provenance(
    extractor_id="stub",
    version="test",
)


def successful_call() -> Extracted:
    return Extracted(
        raw=RawExtraction.model_validate(
            {
                field.value: {"state": "not_printed"}
                for field in FieldName
            }
        ),
        provenance=PROVENANCE,
    )


def failed_call(
    kind: Literal["error", "timeout", "schema_invalid"],
    policy: FailurePolicy,
) -> FailedCall:
    return FailedCall(
        failure=ExtractorFailure(
            kind=kind,
            detail="Test failure",
            provenance=PROVENANCE,
        ),
        policy=policy,
    )


class FakeClock:
    def __init__(self) -> None:
        self.now = 0.0
        self.waits: list[float] = []

    def __call__(self) -> float:
        return self.now

    def wait(self, seconds: float) -> None:
        self.waits.append(seconds)
        self.now += seconds


class StubCall:
    def __init__(
        self,
        answers: list[SingleCallResult],
        clock: FakeClock,
        duration: float = 0.0,
    ) -> None:
        self.answers = answers.copy()
        self.clock = clock
        self.duration = duration
        self.models: list[str] = []
        self.timeouts: list[float] = []

    def __call__(
        self,
        model: str,
        request: ExtractionRequest,
        timeout: float,
    ) -> SingleCallResult:
        assert request == REQUEST

        self.models.append(model)
        self.timeouts.append(timeout)
        self.clock.now += self.duration

        return self.answers.pop(0)

def test_success_stops_immediately():
    clock = FakeClock()
    answer = successful_call()
    stub = StubCall([answer], clock)

    result = run_first_extraction(
        REQUEST,
        RetryFallbackConfig.model_validate(valid_config()),
        stub,
        clock=clock,
        wait=clock.wait,
    )

    assert result.output == answer
    assert len(result.tries) == 1
    assert stub.models == ["test/primary"]
    assert clock.waits == []


def test_retry_after_timeout():
    clock = FakeClock()
    failure = failed_call(
        "timeout", FailurePolicy(True, True, True)
    )
    answer = successful_call()
    stub = StubCall([failure, answer], clock)

    result = run_first_extraction(
        REQUEST,
        RetryFallbackConfig.model_validate(valid_config()),
        stub,
        clock=clock,
        wait=clock.wait,
    )

    assert result.output == answer
    assert stub.models == ["test/primary", "test/primary"]
    assert clock.waits == [0.1]
    assert len(result.tries) == 2


def test_schema_retry_does_not_wait():
    clock = FakeClock()
    failure = failed_call(
        "schema_invalid", FailurePolicy(True, True, False)
    )
    stub = StubCall([failure, successful_call()], clock)

    result = run_first_extraction(
        REQUEST,
        RetryFallbackConfig.model_validate(valid_config()),
        stub,
        clock=clock,
        wait=clock.wait,
    )

    assert isinstance(result.output, Extracted)
    assert len(result.tries) == 2
    assert clock.waits == []


def test_fallback_after_primary_limit():
    clock = FakeClock()
    failure = failed_call(
        "timeout", FailurePolicy(True, True, True)
    )
    stub = StubCall(
        [failure, failure, successful_call()],
        clock,
    )

    result = run_first_extraction(
        REQUEST,
        RetryFallbackConfig.model_validate(valid_config()),
        stub,
        clock=clock,
        wait=clock.wait,
    )

    assert isinstance(result.output, Extracted)
    assert stub.models == [
        "test/primary",
        "test/primary",
        "test/fallback",
    ]
    assert [record.role for record in result.tries] == [
        "primary", "primary", "fallback"
    ]
    assert clock.waits == [0.1]


def test_permanent_failure_stops_execution():
    clock = FakeClock()
    failure = failed_call(
        "error", FailurePolicy(False, False, False)
    )
    stub = StubCall([failure], clock)

    result = run_first_extraction(
        REQUEST,
        RetryFallbackConfig.model_validate(valid_config()),
        stub,
        clock=clock,
        wait=clock.wait,
    )

    assert result.output == failure.failure
    assert len(result.tries) == 1
    assert clock.waits == []


def test_shared_limit_and_last_failure():
    clock = FakeClock()

    timeout = failed_call(
        "timeout", FailurePolicy(True, True, True)
    )
    schema_failure = failed_call(
        "schema_invalid", FailurePolicy(True, True, False)
    )

    stub = StubCall(
        [timeout, timeout, timeout, schema_failure],
        clock,
    )

    result = run_first_extraction(
        REQUEST,
        RetryFallbackConfig.model_validate(valid_config()),
        stub,
        clock=clock,
        wait=clock.wait,
    )

    assert result.output == schema_failure.failure
    assert len(result.tries) == 4
    assert stub.models == [
        "test/primary",
        "test/primary",
        "test/fallback",
        "test/fallback",
    ]
    assert clock.waits == [0.1, 0.1]

def test_without_fallback():
    clock = FakeClock()
    failure = failed_call(
        "error", FailurePolicy(True, True, True)
    )
    stub = StubCall([failure, failure], clock)

    config = RetryFallbackConfig.model_validate(
        valid_config() | {"fallback_model": None}
    )

    result = run_first_extraction(
        REQUEST, config, stub,
        clock=clock, wait=clock.wait,
    )

    assert len(result.tries) == 2
    assert result.output == failure.failure


def test_immediate_fallback():
    clock = FakeClock()
    failure = failed_call(
        "error", FailurePolicy(False, True, False)
    )
    stub = StubCall([failure, successful_call()], clock)

    result = run_first_extraction(
        REQUEST,
        RetryFallbackConfig.model_validate(valid_config()),
        stub,
        clock=clock,
        wait=clock.wait,
    )

    assert isinstance(result.output, Extracted)
    assert stub.models == ["test/primary", "test/fallback"]
    assert clock.waits == []


def test_provider_wait_exceeds_limit():
    clock = FakeClock()

    failure = FailedCall(
        failure=ExtractorFailure(
            kind="error",
            detail="Rate limit",
            provenance=PROVENANCE,
        ),
        policy=FailurePolicy(True, True, True),
        retry_after=10.0,
    )

    stub = StubCall([failure, successful_call()], clock)

    result = run_first_extraction(
        REQUEST,
        RetryFallbackConfig.model_validate(valid_config()),
        stub,
        clock=clock,
        wait=clock.wait,
    )

    assert isinstance(result.output, Extracted)
    assert stub.models == ["test/primary", "test/fallback"]
    assert clock.waits == []


def test_remaining_time_limits_call_timeout():
    clock = FakeClock()
    failure = failed_call(
        "schema_invalid",
        FailurePolicy(True, True, False),
    )
    stub = StubCall(
        [failure, successful_call()],
        clock,
        duration=2.0,
    )

    config = RetryFallbackConfig.model_validate(
        valid_config() | {"max_elapsed_seconds": 3.0}
    )

    result = run_first_extraction(
        REQUEST, config, stub,
        clock=clock, wait=clock.wait,
    )

    assert stub.timeouts == [3.0, 1.0]
    assert isinstance(result.output, ExtractorFailure)
    assert result.output.kind == "timeout"


def test_late_response_is_discarded():
    clock = FakeClock()
    stub = StubCall(
        [successful_call()],
        clock,
        duration=6.0,
    )

    config = RetryFallbackConfig.model_validate(
        valid_config() | {"max_elapsed_seconds": 5.0}
    )

    result = run_first_extraction(
        REQUEST, config, stub,
        clock=clock, wait=clock.wait,
    )

    assert isinstance(result.output, ExtractorFailure)
    assert result.output.kind == "timeout"
    assert len(result.tries) == 1


def test_no_budget_remaining_after_failure():
    clock = FakeClock()
    failure = failed_call(
        "timeout", FailurePolicy(True, True, True)
    )
    stub = StubCall([failure], clock, duration=5.0)

    config = RetryFallbackConfig.model_validate(
        valid_config() | {"max_elapsed_seconds": 5.0}
    )

    result = run_first_extraction(
        REQUEST, config, stub,
        clock=clock, wait=clock.wait,
    )

    assert result.output == failure.failure
    assert len(result.tries) == 1
    assert clock.waits == []

def test_deadline_before_first_call():
    clock = FakeClock()

    def call(
        model: str,
        request: ExtractionRequest,
        timeout: float,
    ) -> SingleCallResult:
        raise CallNotStarted("Deadline expired")

    with pytest.raises(CallNotStarted):
        run_first_extraction(
            REQUEST,
            RetryFallbackConfig.model_validate(valid_config()),
            call,
            clock=clock,
            wait=clock.wait,
        )


def test_deadline_after_previous_failure():
    clock = FakeClock()

    failure = failed_call(
        "schema_invalid",
        FailurePolicy(True, True, False),
    )

    started = False

    def call(
        model: str,
        request: ExtractionRequest,
        timeout: float,
    ) -> SingleCallResult:
        nonlocal started

        if started:
            raise CallNotStarted("Deadline expired")

        started = True
        return failure

    result = run_first_extraction(
        REQUEST,
        RetryFallbackConfig.model_validate(valid_config()),
        call,
        clock=clock,
        wait=clock.wait,
    )

    assert result.output == failure.failure
    assert len(result.tries) == 1


@pytest.mark.parametrize("fallback", ["test/primary", " test/primary "])
def test_fallback_must_differ_from_primary(fallback: str):
    with pytest.raises(ValidationError, match="must differ"):
        RetryFallbackConfig.model_validate(valid_config() | {"fallback_model": fallback})


@pytest.mark.parametrize(
    "scope, fallback_allowed",
    [("model_specific", True), ("unknown", True), ("shared", False)],
)
def test_context_window_is_model_specific(scope: FailureScope, fallback_allowed: bool):
    assert classify_failure(
        ContextWindowExceededError(),
        kind="error",
        scope=scope,
    ) == FailurePolicy(False, fallback_allowed, False)


def test_late_permanent_failure_keeps_its_classification():
    clock = FakeClock()
    failure = failed_call("error", FailurePolicy(False, False, False))
    stub = StubCall([failure, successful_call()], clock, duration=6.0)

    result = run_first_extraction(
        REQUEST,
        RetryFallbackConfig.model_validate(valid_config()),
        stub,
        clock=clock,
        wait=clock.wait,
    )

    assert result.output == failure.failure
    assert stub.models == ["test/primary"]
    assert result.tries[0].output == failure


def test_backoff_grows_is_capped_and_resets_on_fallback():
    clock = FakeClock()
    failure = failed_call("timeout", FailurePolicy(True, True, True))
    stub = StubCall([failure] * 8, clock)
    config = RetryFallbackConfig.model_validate(
        valid_config()
        | {"max_extraction_tries": 8, "max_primary_tries": 5, "max_backoff_seconds": 0.5}
    )

    result = run_first_extraction(REQUEST, config, stub, clock=clock, wait=clock.wait)

    assert clock.waits == pytest.approx([0.1, 0.2, 0.4, 0.5, 0.1, 0.2])
    assert stub.models == ["test/primary"] * 5 + ["test/fallback"] * 3
    assert len(result.tries) == 8


def test_call_that_never_started_is_not_a_try_and_keeps_its_cause():
    clock = FakeClock()
    failure = failed_call("schema_invalid", FailurePolicy(True, True, False))
    cause = ValueError("setup")
    stub = StubCall([failure, failure], clock)

    def call(model: str, request: ExtractionRequest, timeout: float) -> SingleCallResult:
        if model == "test/fallback":
            raise CallNotStarted("Setup failed") from cause
        return stub(model, request, timeout)

    result = run_first_extraction(
        REQUEST,
        RetryFallbackConfig.model_validate(valid_config()),
        call,
        clock=clock,
        wait=clock.wait,
    )

    assert result.output == failure.failure
    assert [record.model for record in result.tries] == ["test/primary", "test/primary"]
    assert result.not_started is not None
    assert result.not_started.__cause__ is cause


def test_programming_error_is_not_hidden():
    clock = FakeClock()
    failure = failed_call("schema_invalid", FailurePolicy(True, True, False))
    stub = StubCall([failure], clock)

    def call(model: str, request: ExtractionRequest, timeout: float) -> SingleCallResult:
        if stub.models:
            raise TypeError("defect")
        return stub(model, request, timeout)

    with pytest.raises(TypeError, match="defect"):
        run_first_extraction(
            REQUEST,
            RetryFallbackConfig.model_validate(valid_config()),
            call,
            clock=clock,
            wait=clock.wait,
        )


def test_gate_has_one_winner():
    clock = FakeClock()

    started = StartGate(deadline=1.0, clock=clock)
    started.start()
    assert started.started
    assert not started.expire()

    expired = StartGate(deadline=1.0, clock=clock)
    assert expired.expire()
    with pytest.raises(CallNotStarted):
        expired.start()
    assert not expired.started


def test_gate_refuses_a_start_at_the_deadline():
    clock = FakeClock()
    gate = StartGate(deadline=1.0, clock=clock)
    clock.now = 1.0

    with pytest.raises(CallNotStarted):
        gate.start()
    assert gate.expire()


def test_gate_race_between_threads():
    for _ in range(200):
        gate = StartGate(deadline=1.0, clock=lambda: 0.0)
        starts: list[bool] = []

        def start(gate: StartGate = gate, starts: list[bool] = starts) -> None:
            try:
                gate.start()
                starts.append(True)
            except CallNotStarted:
                starts.append(False)

        thread = Thread(target=start)
        thread.start()
        expired = gate.expire()
        thread.join()

        assert starts == [not expired]


@pytest.mark.parametrize("limit", [0, -1, True])
def test_invalid_worker_limit(limit: int):
    with pytest.raises(ValueError):
        WorkerLimit().configure(limit)


def test_worker_limit_must_be_configured():
    with pytest.raises(RuntimeError, match="not configured"):
        WorkerLimit().acquire(0.0)


def test_worker_limit_waits_for_a_release():
    workers = WorkerLimit()
    workers.configure(1)
    assert workers.acquire(0.0)

    start = perf_counter()
    assert not workers.acquire(0.05)
    assert perf_counter() - start >= 0.04

    waiting: list[bool] = []
    thread = Thread(target=lambda: waiting.append(workers.acquire(5.0)))
    thread.start()
    workers.release()
    thread.join()

    assert waiting == [True]
    assert workers.outstanding == 1


@pytest.mark.parametrize("new_limit", [1, 3])
def test_worker_limit_cannot_change_while_workers_are_active(new_limit: int):
    workers = WorkerLimit()
    workers.configure(2)
    assert workers.acquire(0.0)
    assert workers.acquire(0.0)

    with pytest.raises(RuntimeError, match="cannot change"):
        workers.configure(new_limit)
    workers.configure(2)  # the same limit is accepted, and does not reset the count
    assert workers.outstanding == 2
    assert not workers.acquire(0.0)

    workers.release()
    with pytest.raises(RuntimeError, match="cannot change"):
        workers.configure(new_limit)

    workers.release()
    workers.configure(new_limit)
    assert [workers.acquire(0.0) for _ in range(new_limit + 1)] == [True] * new_limit + [False]


def test_worker_limit_holds_under_concurrent_configuration():
    workers = WorkerLimit()
    workers.configure(2)
    lock = Lock()
    active = 0
    highest = 0

    def work() -> None:
        nonlocal active, highest
        for _ in range(20):
            assert workers.acquire(10.0)
            with lock:
                active += 1
                highest = max(highest, active)
            with pytest.raises(RuntimeError, match="cannot change"):
                workers.configure(50)
            sleep(0.0005)
            with lock:
                active -= 1
            workers.release()

    with ThreadPoolExecutor(max_workers=8) as pool:
        for future in [pool.submit(work) for _ in range(8)]:
            future.result()

    assert highest <= 2
    assert workers.outstanding == 0
