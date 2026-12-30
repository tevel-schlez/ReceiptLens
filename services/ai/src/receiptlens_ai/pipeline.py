"""Connect extraction, retry, repair and evaluation."""

import hashlib
import json
from dataclasses import asdict, dataclass, replace
from datetime import date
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

from receiptlens_ai.categorizer import (
    Categorization,
    Categorizer,
    LLMCategorizer,
    categorization_request,
)
from receiptlens_ai.compiled_program import read_instructions
from receiptlens_ai.recorded_providers import require_recorded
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
    ModelProvenance,
    VLMExtractor,
    configure_worker_limit,
    run_vlm_first_extraction,
    wait_for_worker,
)
from receiptlens_core.expense_category import ExpenseCategory
from receiptlens_core.extraction import (
    Extracted,
    ExtractionRequest,
    ExtractorDescriptor,
    ExtractorFailure,
    ExtractorOutput,
    FieldName,
    Provenance,
    complete,
    validate_raw,
)
from receiptlens_core.posting_policy import (
    DecisionRecord,
    check_receipt,
    decide_posting,
    record_decision,
)
from receiptlens_core.receipt_checks import (
    INITIAL_SETTINGS,
    CheckSettings,
    CurrencyCheck,
)


@dataclass(frozen=True)
class PipelineConfig:
    retry: RetryFallbackConfig
    settings: CheckSettings
    temperature: float | None
    version: str
    configuration_hash: str
    worker_wait_seconds: float
    repair_limit: int
    blind_enabled: bool
    repair_enabled: bool
    min_occurrences: int
    max_candidates_per_field: int
    switch_policy: SwitchPolicy | None = None
    instructions: str | None = None  # of a compiled program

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
    # None: the run has no categorizer, or the First Extraction failed.
    categorization: Categorization | None = None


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


def currency_record(
    check: CurrencyCheck | None,
) -> dict[str, object] | None:
    return None if check is None else asdict(check)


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


def response_model(output: ExtractorOutput) -> str | None:
    """The model that the provider says answered this call. None means unknown."""
    provenance = output.provenance
    return provenance.response_model if isinstance(provenance, ModelProvenance) else None


class PipelineAudit:
    """Save detailed call records for an evaluation run.

    With the name `audit.jsonl` in the run folder, eval/metrics.py finds the repair and the Expense Category of every
    Receipt there.
    """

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
                "response_model": response_model(output),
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
                    "response_model": response_model(call.output),
                    "output": call.output.model_dump(mode="json"),
                    "currency": currency_record(
                        call.validated.currency
                        if call.validated is not None else None
                    ),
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
                "currency": currency_record(
                    repair.first.currency
                    if repair is not None else None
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
                "categorization": (
                    result.categorization.model_dump(mode="json")
                    if result.categorization is not None else None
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
        categorizer: Categorizer | None = None,
    ) -> None:
        self.config = config
        self._audit = audit
        self._categorizer = categorizer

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

    def decide(
        self,
        result: PipelineResult,
        today: date,
        expense_category: ExpenseCategory | None,
    ) -> DecisionRecord:
        """Run the receipt checks and the Posting Policy on a result. This posts nothing.

        The Repair Classification and Repair Source go with it (REP-08, REP-09). None means that there is no valid
        Expense Category, so the Receipt Needs Review (CAT-05).
        """
        if isinstance(result.output, ExtractorFailure):
            return record_decision(
                result.output, decide_posting(result.output)
            )

        receipt = check_receipt(
            complete(result.output.raw, self.descriptor),
            today,
            self.config.settings,
            expense_category,
            result.repair.repair if result.repair is not None else None,
        )

        return record_decision(receipt, decide_posting(receipt))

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
            temperature=self.config.temperature,
            instructions=self.config.instructions,
        )

        repair: RepairLoopResult | None = None
        categorization: Categorization | None = None
        output = first.output

        if isinstance(output, Extracted):
            model = first.tries[-1].model

            extractor = VLMExtractor(
                model=model,
                version=self.config.version,
                timeout_seconds=self.config.retry.timeout_seconds,
                temperature=self.config.temperature,
                instructions=self.config.instructions,
            )

            validated = validate_extraction(
                output.raw,
                extractor.descriptor,
                self.config.settings,
            )

            repair = run_repair_loop(
                extractor=extractor,
                request=request,
                first=validated,
                settings=self.config.settings,
                repair_limit=RepairLimit(
                    self.config.repair_limit
                ),
                blind_enabled=self.config.blind_enabled,
                repair_enabled=self.config.repair_enabled,
                min_occurrences=self.config.min_occurrences,
                max_candidates_per_field=(
                    self.config.max_candidates_per_field
                ),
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

            if self._categorizer is not None:
                categorization = self._categorizer.categorize(
                    categorization_request(repair.current.extraction, repair.current.normalised)
                )

        # Every model call made for the Receipt (EXT-10).
        records = [
            *collect_provenance(first, repair),
            *(categorization.calls if categorization is not None else ()),
        ]

        changed = repair is not None and bool(repair.changes)

        provenance = Provenance(
            extractor_id=self.descriptor.extractor_id,
            version=self.descriptor.version,
            model=output.provenance.model,
            prompt_version=(
                None if changed else output.provenance.prompt_version
            ),
            context=(
                None if changed else output.provenance.context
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
            categorization=categorization,
        )


class CategorizationConfig(BaseModel):
    """The settings of the categorizer, which checks their values. Its temperature is the one of the run."""

    model_config = ConfigDict(extra="forbid", strict=True)

    model: str
    max_tries: int
    timeout_seconds: float
    initial_backoff_seconds: float
    max_backoff_seconds: float


class EvaluationConfig(BaseModel):
    """Explicit configuration for a CORD evaluation run."""

    model_config = ConfigDict(extra="forbid", strict=True)

    retry: RetryFallbackConfig
    version: str
    # The Default Currency, for a Receipt without a Currency Marker (VAL-03).
    currency: Literal["IDR"]
    # Of every model call. null leaves it to the provider. It has no default, so that every run states it.
    temperature: Annotated[
        float, Field(ge=0, allow_inf_nan=False)
    ] | None

    worker_limit: Annotated[int, Field(gt=0)]
    worker_wait_seconds: Annotated[
        float, Field(ge=0, allow_inf_nan=False)
    ]
    repair_limit: Annotated[int, Field(ge=0)]

    blind_enabled: bool
    repair_enabled: bool

    min_occurrences: Annotated[int, Field(gt=0)]
    max_candidates_per_field: Annotated[int, Field(gt=0)]

    blind_tries_before_repair: Annotated[
        int, Field(gt=0)
    ] | None = None

    # The file of a compiled program, relative to the working directory. Only `compiled_pipeline` accepts one.
    compiled_program: str | None = None

    # null runs without the categorizer, so the run has no Expense Categories. It has no default, like the temperature.
    categorization: CategorizationConfig | None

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


def configuration_hash(config: EvaluationConfig, instructions: str | None = None) -> str:
    """Identify a configuration and its compiled instructions. `EvaluationConfig` has no field for credentials."""
    text = json.dumps(config.model_dump(mode="json") | {"instructions": instructions}, sort_keys=True)
    return hashlib.sha256(text.encode()).hexdigest()[:12]


def check_settings(config: EvaluationConfig) -> CheckSettings:
    return replace(INITIAL_SETTINGS, default_currency=config.currency)


def switch_policy(config: EvaluationConfig) -> SwitchPolicy | None:
    """Switch to Repair Attempts after a fixed number of Blind Extractions. None if only one step is enabled."""
    switch_after = config.blind_tries_before_repair

    if switch_after is None:
        return None

    def should_switch(
        calls: tuple[RepairCallRecord, ...],
        _remaining: int,
    ) -> bool:
        return len(calls) >= switch_after

    return should_switch


def create() -> VLMExtractionPipeline:
    """Entry point used by the Evaluation Harness, for the program that is not compiled."""
    return create_pipeline(compiled=False)


def create_pipeline(*, compiled: bool) -> VLMExtractionPipeline:

    config_path = environ.get("RECEIPTLENS_PIPELINE_CONFIG")

    if not config_path:
        raise ValueError(
            "RECEIPTLENS_PIPELINE_CONFIG must identify a configuration file"
        )

    config = EvaluationConfig.model_validate_json(
        Path(config_path).read_text(encoding="utf-8")
    )

    if compiled != (config.compiled_program is not None):
        raise ValueError(
            "Use receiptlens_ai.compiled_pipeline if, and only if, the configuration names a compiled_program"
        )

    instructions = (
        None if config.compiled_program is None
        else read_instructions(Path(config.compiled_program))
    )

    # EXT-09: refused at start-up, before an image is read.
    require_recorded(config.retry.primary_model)
    if config.retry.fallback_model is not None:
        require_recorded(config.retry.fallback_model)

    categorizer: Categorizer | None = None
    if config.categorization is not None:
        categorizer = LLMCategorizer(
            **config.categorization.model_dump(),
            temperature=config.temperature,
        )

    pipeline_config = PipelineConfig(
        retry=config.retry,
        settings=check_settings(config),
        temperature=config.temperature,
        version=config.version,
        configuration_hash=configuration_hash(config, instructions),
        worker_wait_seconds=config.worker_wait_seconds,
        repair_limit=config.repair_limit,
        blind_enabled=config.blind_enabled,
        repair_enabled=config.repair_enabled,
        min_occurrences=config.min_occurrences,
        max_candidates_per_field=config.max_candidates_per_field,
        switch_policy=switch_policy(config),
        instructions=instructions,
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
        categorizer=categorizer,
    )
