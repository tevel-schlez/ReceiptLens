"""Connect extraction, retry, repair and evaluation."""

import hashlib
import json
from dataclasses import asdict, dataclass
from math import fsum
from os import (
    O_APPEND,
    O_CREAT,
    O_EXCL,
    O_WRONLY,
    W_OK,
    X_OK,
    access,
    close,
    environ,
    fdopen,
)
from os import open as open_fd
from pathlib import Path
from threading import Lock
from time import perf_counter
from typing import Annotated, Literal, Self

from pydantic import BaseModel, ConfigDict, Field, model_validator

from receiptlens_ai.repair import (
    FieldChange,
    RepairCallRecord,
    RepairLimit,
    RepairLoopResult,
    SwitchPolicy,
    ValidatedExtraction,
    run_repair_loop,
    validate_extraction,
)
from receiptlens_ai.retry_fallback import (
    CallNotStarted,
    FailedCall,
    FirstExtractionResult,
    RetryFallbackConfig,
)
from receiptlens_ai.vlm_extractor import (
    VLMExtractor,
    configure_worker_limit,
    run_vlm_first_extraction,
    wait_for_worker,
)
from receiptlens_core.extraction import (
    Extracted,
    ExtractionRequest,
    ExtractorDescriptor,
    ExtractorFailure,
    ExtractorOutput,
    FieldName,
    Provenance,
    validate_raw,
)


@dataclass(frozen=True)
class PipelineConfig:
    retry: RetryFallbackConfig
    currency: str
    version: str
    configuration_hash: str
    worker_wait_seconds: float
    repair_limit: int
    blind_enabled: bool
    repair_enabled: bool
    min_occurrences: int
    max_candidates_per_field: int
    rotate_triggers: bool
    switch_policy: SwitchPolicy | None = None

    def __post_init__(self) -> None:
        if self.repair_limit < 0:
            raise ValueError("Repair limit cannot be negative")

        if self.min_occurrences < 1:
            raise ValueError("min_occurrences must be positive")

        if self.max_candidates_per_field < 1:
            raise ValueError("max_candidates_per_field must be positive")

        if (
            self.blind_enabled
            and self.repair_enabled
            and self.switch_policy is None
        ):
            raise ValueError("A switching policy is required")


@dataclass(frozen=True)
class PipelineResult:
    output: ExtractorOutput
    first: FirstExtractionResult
    repair: RepairLoopResult | None


def sum_tokens(values: list[int | None]) -> int | None:
    if not values or any(value is None for value in values):
        return None

    return sum(
        value for value in values
        if value is not None
    )


def sum_cost(values: list[float | None]) -> float | None:
    if not values or any(value is None for value in values):
        return None

    return fsum(
        value for value in values
        if value is not None
    )


def collect_provenance(
    first: FirstExtractionResult,
    repair: RepairLoopResult | None,
) -> list[Provenance]:

    records: list[Provenance] = []

    for attempt in first.tries:
        output = attempt.output

        if isinstance(output, FailedCall):
            records.append(output.failure.provenance)
        else:
            records.append(output.provenance)

    if repair is not None:
        records.extend(
            call.output.provenance
            for call in repair.calls
        )

    return records


def rule_results(
    validated: ValidatedExtraction | None,
) -> dict[str, object] | None:
    return None if validated is None else asdict(validated.arithmetic)


def change_record(change: FieldChange) -> dict[str, object]:
    before, after = (
        value.model_dump(mode="json")
        if isinstance(value, BaseModel) else value
        for value in (change.before, change.after)
    )

    return {"path": change.path, "before": before, "after": after}


def not_started_record(
    error: CallNotStarted | None,
) -> dict[str, object] | None:
    """Why a permitted call did not start.

    The text of an underlying error is left out, because it can contain credentials.
    """
    if error is None:
        return None

    cause = error.__cause__

    return {
        "reason": str(error) if cause is None else "Model call setup failed",
        "error_type": None if cause is None else type(cause).__name__,
    }


class PipelineAudit:
    """Save detailed call records for an evaluation run."""

    def __init__(
        self,
        path: Path,
        configuration: dict[str, object],
    ) -> None:
        if path.exists():
            raise FileExistsError(path)

        # The Evaluation Harness creates its run folder later, so the folder may still be missing.
        folder = next(parent for parent in path.parents if parent.exists())

        if not folder.is_dir():
            raise NotADirectoryError(folder)

        if not access(folder, W_OK | X_OK):
            raise PermissionError(folder)

        self.path = path
        self.configuration = configuration
        self._created = False
        self._written = 0
        self._lock = Lock()

    def prepare(self) -> None:
        """Create the audit file before the first model call. An existing file is refused."""
        with self._lock:
            if not self._created:
                close(open_fd(
                    self.path, O_WRONLY | O_CREAT | O_EXCL, 0o600
                ))
                self._created = True

    def write(
        self,
        request: ExtractionRequest,
        result: PipelineResult,
    ) -> None:

        first_tries: list[dict[str, object]] = []

        for attempt in result.first.tries:
            outcome = attempt.output

            output = (
                outcome.failure
                if isinstance(outcome, FailedCall)
                else outcome
            )

            first_tries.append({
                "number": attempt.number,
                "model": attempt.model,
                "role": attempt.role,
                "output": output.model_dump(mode="json"),
            })

        repair_calls: list[dict[str, object]] = []
        repair = result.repair

        if repair is not None:
            for call in repair.calls:
                repair_calls.append({
                    "number": call.attempt_number,
                    "source": call.source,
                    "trigger": (
                        call.trigger.model_dump(mode="json")
                        if call.trigger is not None
                        else None
                    ),
                    "output": call.output.model_dump(mode="json"),
                    "rule_results": rule_results(call.validated),
                    "applied_fields": [
                        change.path
                        for change in call.applied_changes
                    ],
                    "applied_changes": [
                        change_record(change)
                        for change in call.applied_changes
                    ],
                })

        with self._lock:
            record = {
                "receipt_index": self._written,
                "image_sha256": hashlib.sha256(
                    request.image
                ).hexdigest(),
                "media_type": request.media_type,
                "configuration": self.configuration,
                "first_tries": first_tries,
                "first_elapsed_seconds": (
                    result.first.elapsed_seconds
                ),
                "first_not_started": not_started_record(
                    result.first.not_started
                ),
                "first_rule_results": rule_results(
                    repair.first if repair is not None else None
                ),
                "repair_calls": repair_calls,
                "repair_limit_used": (
                    repair.repair_limit_used
                    if repair is not None else 0
                ),
                "repair_source": (
                    repair.source
                    if repair is not None else None
                ),
                "repair_classification": (
                    repair.classification
                    if repair is not None else None
                ),
                "final_output": result.output.model_dump(
                    mode="json"
                ),
                "final_rule_results": rule_results(
                    repair.current if repair is not None else None
                ),
            }

            descriptor = open_fd(self.path, O_WRONLY | O_APPEND)

            with fdopen(
                descriptor,
                "a",
                encoding="utf-8",
            ) as file:
                file.write(
                    json.dumps(record, ensure_ascii=False) + "\n"
                )

            self._written += 1


class VLMExtractionPipeline:
    """Expose the complete AI pipeline through the Extractor interface."""

    def __init__(
        self,
        config: PipelineConfig,
        audit: PipelineAudit | None = None,
    ) -> None:
        self.config = config
        self._audit = audit

        self._descriptor = ExtractorDescriptor(
            extractor_id="vlm:dspy-pipeline",
            version=f"{config.version}+{config.configuration_hash}",
            declared_fields=frozenset(FieldName),
            supports_repair_attempts=False,
        )

    @property
    def descriptor(self) -> ExtractorDescriptor:
        return self._descriptor

    def extract(
        self,
        request: ExtractionRequest,
    ) -> ExtractorOutput:

        if self._audit is not None:
            self._audit.prepare()

        result = self.extract_detailed(request)

        if self._audit is not None:
            self._audit.write(request, result)

        return result.output

    def extract_detailed(
        self,
        request: ExtractionRequest,
    ) -> PipelineResult:

        start = perf_counter()

        wait_for_worker(self.config.worker_wait_seconds)

        first = run_vlm_first_extraction(
            request=request,
            config=self.config.retry,
            version=self.config.version,
        )

        repair: RepairLoopResult | None = None
        output = first.output

        if isinstance(output, Extracted):
            model = first.tries[-1].model

            extractor = VLMExtractor(
                model=model,
                version=self.config.version,
                timeout_seconds=self.config.retry.timeout_seconds,
            )

            validated = validate_extraction(
                output.raw,
                extractor.descriptor,
                self.config.currency,
            )

            repair = run_repair_loop(
                extractor=extractor,
                request=request,
                first=validated,
                currency=self.config.currency,
                repair_limit=RepairLimit(
                    self.config.repair_limit
                ),
                blind_enabled=self.config.blind_enabled,
                repair_enabled=self.config.repair_enabled,
                min_occurrences=self.config.min_occurrences,
                max_candidates_per_field=(
                    self.config.max_candidates_per_field
                ),
                rotate_triggers=self.config.rotate_triggers,
                switch_policy=self.config.switch_policy,
            )

            final_raw = validate_raw(
                repair.current.extraction.model_dump(mode="json"),
                self.descriptor,
            )

            output = Extracted(
                raw=final_raw,
                provenance=output.provenance,
            )

        records = collect_provenance(first, repair)

        changed = repair is not None and bool(repair.changes)

        provenance = Provenance(
            extractor_id=self.descriptor.extractor_id,
            version=self.descriptor.version,
            model=output.provenance.model,
            prompt_version=(
                None if changed else output.provenance.prompt_version
            ),
            raw_output=(
                None if changed else output.provenance.raw_output
            ),
            input_tokens=sum_tokens(
                [record.input_tokens for record in records]
            ),
            output_tokens=sum_tokens(
                [record.output_tokens for record in records]
            ),
            cost_usd=sum_cost(
                [record.cost_usd for record in records]
            ),
            latency_seconds=perf_counter() - start,
        )

        if isinstance(output, ExtractorFailure):
            final_output: ExtractorOutput = output.model_copy(
                update={"provenance": provenance}
            )
        else:
            final_output = Extracted(
                raw=output.raw,
                provenance=provenance,
            )

        return PipelineResult(
            output=final_output,
            first=first,
            repair=repair,
        )


class EvaluationConfig(BaseModel):
    """Explicit configuration for a CORD evaluation run."""

    model_config = ConfigDict(extra="forbid", strict=True)

    retry: RetryFallbackConfig
    version: str
    currency: Literal["IDR"]

    worker_limit: Annotated[int, Field(gt=0)]
    worker_wait_seconds: Annotated[
        float, Field(ge=0, allow_inf_nan=False)
    ]
    repair_limit: Annotated[int, Field(ge=0)]

    blind_enabled: bool
    repair_enabled: bool

    min_occurrences: Annotated[int, Field(gt=0)]
    max_candidates_per_field: Annotated[int, Field(gt=0)]
    rotate_triggers: bool

    blind_tries_before_repair: Annotated[
        int, Field(gt=0)
    ] | None = None

    @model_validator(mode="after")
    def validate_repair_steps(self) -> Self:
        switch_after = self.blind_tries_before_repair
        blind_extractions = self.repair_limit

        if self.blind_enabled and self.repair_enabled:
            if switch_after is None:
                raise ValueError(
                    "A switching threshold is required when both repair steps are enabled"
                )

            if switch_after >= self.repair_limit:
                raise ValueError(
                    "The threshold must leave budget for Repair Attempts"
                )

            blind_extractions = switch_after

        elif switch_after is not None:
            raise ValueError(
                "blind_tries_before_repair requires both repair steps to be enabled"
            )

        # A Repair Limit of 0 turns repair off (REP-02), so there is nothing to satisfy.
        if (
            self.blind_enabled
            and self.repair_limit > 0
            and blind_extractions < self.min_occurrences
        ):
            raise ValueError(
                "The available Blind Extractions cannot satisfy min_occurrences"
            )

        return self


def configuration_hash(config: EvaluationConfig) -> str:
    """Identify a configuration. `EvaluationConfig` has no field for credentials."""
    text = json.dumps(config.model_dump(mode="json"), sort_keys=True)
    return hashlib.sha256(text.encode()).hexdigest()[:12]


def create() -> VLMExtractionPipeline:
    """Entry point used by the Evaluation Harness."""

    config_path = environ.get("RECEIPTLENS_PIPELINE_CONFIG")

    if not config_path:
        raise ValueError(
            "RECEIPTLENS_PIPELINE_CONFIG must identify a configuration file"
        )

    config = EvaluationConfig.model_validate_json(
        Path(config_path).read_text(encoding="utf-8")
    )

    switch_after = config.blind_tries_before_repair
    switch_policy: SwitchPolicy | None = None

    if switch_after is not None:
        def should_switch(
            calls: tuple[RepairCallRecord, ...],
            _remaining: int,
        ) -> bool:
            return len(calls) >= switch_after

        switch_policy = should_switch

    pipeline_config = PipelineConfig(
        retry=config.retry,
        currency=config.currency,
        version=config.version,
        configuration_hash=configuration_hash(config),
        worker_wait_seconds=config.worker_wait_seconds,
        repair_limit=config.repair_limit,
        blind_enabled=config.blind_enabled,
        repair_enabled=config.repair_enabled,
        min_occurrences=config.min_occurrences,
        max_candidates_per_field=config.max_candidates_per_field,
        rotate_triggers=config.rotate_triggers,
        switch_policy=switch_policy,
    )

    audit_path = environ.get("RECEIPTLENS_PIPELINE_AUDIT")

    if not audit_path:
        raise ValueError(
            "RECEIPTLENS_PIPELINE_AUDIT must identify an audit file"
        )

    audit = PipelineAudit(
        path=Path(audit_path),
        configuration=config.model_dump(mode="json"),
    )

    configure_worker_limit(config.worker_limit)

    return VLMExtractionPipeline(
        pipeline_config,
        audit=audit,
    )
