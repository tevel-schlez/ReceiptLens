import re
from collections import Counter
from collections.abc import Callable, Sequence
from dataclasses import dataclass, replace
from enum import StrEnum
from typing import Literal, cast

from receiptlens_core.arithmetic import (
    ArithmeticResult,
    NormalisedReceipt,
    RuleResult,
    normalise,
    validate_arithmetic,
)
from receiptlens_core.extraction import (
    Extracted,
    ExtractionRequest,
    ExtractionResult,
    Extractor,
    ExtractorDescriptor,
    ExtractorOutput,
    FieldName,
    FieldState,
    FieldValue,
    LineItem,
    RawExtraction,
    RepairCapableExtractor,
    RepairRequest,
    RepairTrigger,
    UnreadableField,
    ViolatedRule,
    complete,
)

from receiptlens_ai.retry_fallback import FailedCall, SingleCallResult, call_not_started
from receiptlens_ai.telemetry import CallMetadata, extraction_span
from receiptlens_ai.vlm_extractor import VLMExtractor


# The Fields that take part in Arithmetic Validation, without their Line Item.
ARITHMETIC_FIELDS = frozenset({
    "quantity",
    "unit_price",
    "line_discount",
    "line_amount",
    "subtotal",
    "discount",
    "tax",
    "service_charge",
    "other_charge",
    "printed_rounding",
    "total",
})


class RepairClassification(StrEnum):
    NON_POSTED_FIELD = "non_posted_field"
    TWO_RULES = "two_rules"
    ONE_RULE = "one_rule"
    SEVERAL_FIELDS = "several_fields"
    RISKY = "risky"

@dataclass(frozen=True)
class ValidatedExtraction:
    extraction: ExtractionResult
    normalised: NormalisedReceipt
    arithmetic: ArithmeticResult


def validate_extraction(
    raw: RawExtraction,
    descriptor: ExtractorDescriptor,
    currency: str,
) -> ValidatedExtraction:
    """Complete, normalise and validate a schema-valid extraction."""

    extraction = complete(raw, descriptor)
    normalised = normalise(extraction, currency)
    arithmetic = validate_arithmetic(normalised)

    return ValidatedExtraction(
        extraction=extraction,
        normalised=normalised,
        arithmetic=arithmetic,
    )

@dataclass
class RepairLimit:
    """Shared Repair Limit for Blind Extractions and Repair Attempts."""

    limit: int
    used: int = 0

    def __post_init__(self) -> None:
        if not 0 <= self.used <= self.limit:
            raise ValueError("Invalid Repair Limit")

    @property
    def remaining(self) -> int:
        return self.limit - self.used

    def consume(self) -> bool:
        if self.remaining == 0:
            return False

        self.used += 1
        return True


@dataclass(frozen=True)
class RepairCallRecord:
    attempt_number: int
    source: Literal["blind_extraction", "repair_attempt"]
    trigger: RepairTrigger | None
    output: ExtractorOutput
    validated: ValidatedExtraction | None
    applied_changes: tuple["FieldChange", ...] = ()
    # False after an error that permits no Retry. The Repair Loop then stops (REP-13).
    retry_allowed: bool = True

def read_call_result(result: SingleCallResult | ExtractorOutput) -> tuple[ExtractorOutput, bool]:
    """The output of a repair call, and whether its failure, if any, permits a Retry.

    An extractor without a failure policy does not say, so its failures do not stop the loop.
    """
    if isinstance(result, FailedCall):
        return result.failure, result.policy.retry_allowed

    return result, True

def run_repair_attempt(
    extractor: RepairCapableExtractor,
    request: ExtractionRequest,
    trigger: RepairTrigger,
    currency: str,
    repair_limit: RepairLimit,
) -> RepairCallRecord | None:
    """Execute and record one bounded repair call."""

    if not extractor.descriptor.supports_repair_attempts:
        return None

    repair_request = RepairRequest(
        image=request.image,
        media_type=request.media_type,
        trigger=trigger,
    )

    if not repair_limit.consume():
        return None

    with extraction_span(
        CallMetadata("repair_attempt", repair_limit.used),
        not_started=call_not_started,
    ) as record_outcome:
        output, retry_allowed = read_call_result(
            extractor.repair_once(repair_request)
            if isinstance(extractor, VLMExtractor)
            else extractor.repair(repair_request)
        )
        record_outcome(output)

    validated = (
        validate_extraction(
            raw=output.raw,
            descriptor=extractor.descriptor,
            currency=currency,
        )
        if isinstance(output, Extracted)
        else None
    )

    return RepairCallRecord(
        attempt_number=repair_limit.used,
        source="repair_attempt",
        trigger=trigger,
        output=output,
        validated=validated,
        retry_allowed=retry_allowed,
    )

def run_blind_extraction(
    extractor: Extractor,
    request: ExtractionRequest,
    currency: str,
    repair_limit: RepairLimit,
) -> RepairCallRecord | None:
    """Execute one bounded Blind Extraction."""

    if not isinstance(extractor, VLMExtractor):
        return None

    if not repair_limit.consume():
        return None

    with extraction_span(
        CallMetadata("blind_extraction", repair_limit.used),
        not_started=call_not_started,
    ) as record_outcome:
        output, retry_allowed = read_call_result(extractor.extract_once(request))
        record_outcome(output)

    validated = (
        validate_extraction(
            raw=output.raw,
            descriptor=extractor.descriptor,
            currency=currency,
        )
        if isinstance(output, Extracted)
        else None
    )

    return RepairCallRecord(
        attempt_number=repair_limit.used,
        source="blind_extraction",
        trigger=None,
        output=output,
        validated=validated,
        retry_allowed=retry_allowed,
    )

@dataclass(frozen=True)
class FieldChange:
    path: str
    before: FieldValue | FieldState | LineItem | bool | None
    after: FieldValue | FieldState | LineItem | bool | None

def detect_changes(
    first: ExtractionResult,
    repaired: ExtractionResult,
) -> tuple[FieldChange, ...]:
    """Compare a repaired extraction with the First Extraction."""

    changes: list[FieldChange] = []

    # Compare receipt-level fields.
    for field in FieldName:
        if field is FieldName.LINE_ITEMS:
            continue

        before: FieldValue = getattr(first, field.value)
        after: FieldValue = getattr(repaired, field.value)

        if before != after:
            changes.append(
                FieldChange(field.value, before, after)
            )

    # Compare the Line Items state.
    if first.line_items.state != repaired.line_items.state:
        changes.append(
            FieldChange(
                "line_items.state",
                first.line_items.state,
                repaired.line_items.state,
            )
        )

    first_items = first.line_items.items
    repaired_items = repaired.line_items.items

    line_fields = (
        "description",
        "quantity",
        "unit_price",
        "line_discount",
        "line_amount",
        "is_sub_item",
        "is_voided",
    )

    # Compare Line Items in printed order.
    for index in range(max(len(first_items), len(repaired_items))):
        prefix = f"line_items[{index}]"

        if index >= len(repaired_items):
            changes.append(
                FieldChange(prefix, first_items[index], None)
            )
            continue

        if index >= len(first_items):
            changes.append(
                FieldChange(prefix, None, repaired_items[index])
            )
            continue

        for name in line_fields:
            old: FieldValue | bool = getattr(
                first_items[index], name
            )
            new: FieldValue | bool = getattr(
                repaired_items[index], name
            )

            if old != new:
                changes.append(
                    FieldChange(f"{prefix}.{name}", old, new)
                )

    return tuple(changes)

def classify_repair(
    first: ValidatedExtraction,
    repaired: ValidatedExtraction,
    *,
    needed_rules_pass: bool,
) -> RepairClassification | None:
    """Classify the evidence for changes from the First Extraction."""

    if not needed_rules_pass:
        return None

    changes = detect_changes(
        first.extraction,
        repaired.extraction,
    )

    if not changes:
        return None

    # Risky changes take precedence over all other classifications.
    for change in changes:
        if change.path == "total":
            return RepairClassification.RISKY

        if isinstance(change.before, LineItem) and change.after is None:
            return RepairClassification.RISKY

        if change.after is FieldState.NOT_PRINTED:
            return RepairClassification.RISKY

        if (
            isinstance(change.after, FieldValue)
            and change.after.state is FieldState.NOT_PRINTED
        ):
            return RepairClassification.RISKY

    # Count changes to Amount Fields.
    amount_fields = {
        "subtotal",
        "discount",
        "tax",
        "service_charge",
        "other_charge",
        "printed_rounding",
        "total",
    }

    amount_changes = [
        change
        for change in changes
        if change.path in amount_fields
        or change.path.endswith(
            (".unit_price", ".line_discount", ".line_amount")
        )
    ]

    if len(amount_changes) > 1:
        return RepairClassification.SEVERAL_FIELDS

    before = first.arithmetic
    after = repaired.arithmetic

    # Only quantity or unit price changed, without changing B or C.
    if (
        all(
            change.path.endswith((".quantity", ".unit_price"))
            for change in changes
        )
        and before.subtotal_rule == after.subtotal_rule
        and before.total_rule == after.total_rule
    ):
        return RepairClassification.NON_POSTED_FIELD

    # Classify a single, isolated Amount change.
    if len(amount_changes) != 1 or len(changes) != 1:
        return None

    path = amount_changes[0].path
    evidence = 0

    if path == "subtotal":
        evidence = (
            int(after.subtotal_rule is RuleResult.PASS)
            + int(after.total_rule is RuleResult.PASS)
        )

    elif path in {
        "tax",
        "service_charge",
        "discount",
        "other_charge",
        "printed_rounding",
    }:
        evidence = int(after.total_rule is RuleResult.PASS)

    else:
        match = re.fullmatch(
            r"line_items\[(\d+)\]\.(line_amount|line_discount|unit_price)",
            path,
        )

        if match is not None:
            index = int(match.group(1))
            field = match.group(2)

            if index < len(after.line_results):
                evidence = int(
                    after.line_results[index] is RuleResult.PASS
                )

            if (
                field == "line_amount"
                and index < len(repaired.extraction.line_items.items)
                and not repaired.extraction.line_items.items[index].is_voided
            ):
                if (
                    repaired.extraction.subtotal.state
                    is FieldState.NOT_PRINTED
                ):
                    evidence += int(
                        after.total_rule is RuleResult.PASS
                    )
                else:
                    evidence += int(
                        after.subtotal_rule is RuleResult.PASS
                    )

    if evidence >= 2:
        return RepairClassification.TWO_RULES

    if evidence == 1:
        return RepairClassification.ONE_RULE

    return None

def read_fields(result: ExtractionResult) -> dict[str, str]:
    """Return the original text of every readable scalar field."""

    fields: dict[str, str] = {}

    for name in FieldName:
        if name is FieldName.LINE_ITEMS:
            continue

        value = getattr(result, name.value)

        if isinstance(value, FieldValue):
            if value.state is FieldState.READ and value.text is not None:
                fields[name.value] = value.text

    if result.line_items.state is FieldState.READ:
        for index, item in enumerate(result.line_items.items):
            for name in (
                "description",
                "quantity",
                "unit_price",
                "line_discount",
                "line_amount",
            ):
                value = getattr(item, name)

                if isinstance(value, FieldValue):
                    if value.state is FieldState.READ and value.text is not None:
                        fields[f"line_items[{index}].{name}"] = value.text

    return fields

def collect_candidate_values(
    first: ExtractionResult,
    blind_extractions: Sequence[ExtractionResult],
    *,
    min_occurrences: int,
    max_candidates_per_field: int,
) -> dict[str, tuple[str, ...]] | None:
    """Collect observed alternative values that satisfy REP-04."""

    if min_occurrences < 1:
        raise ValueError("min_occurrences must be positive")

    if max_candidates_per_field < 1:
        raise ValueError("max_candidates_per_field must be positive")

    counts: dict[str, Counter[str]] = {}
    original = read_fields(first)

    for result in (first, *blind_extractions):
        lines_match = matching_line_items(first, result)

        for path, text in read_fields(result).items():
            if path.rsplit(".", 1)[-1] not in ARITHMETIC_FIELDS:
                continue

            if path.startswith("line_items[") and not lines_match:
                continue

            counts.setdefault(path, Counter())[text] += 1

    candidates: dict[str, tuple[str, ...]] = {}

    for path, values in sorted(counts.items()):
        eligible = tuple(
            sorted(
                text
                for text, count in values.items()
                if count >= min_occurrences
                and text != original.get(path)
            )
        )

        if len(eligible) > max_candidates_per_field:
            return None

        if eligible:
            candidates[path] = eligible

    return candidates

def matching_line_items(
    first: ExtractionResult,
    other: ExtractionResult,
) -> bool:
    if first.line_items.state is not FieldState.READ:
        return False

    if other.line_items.state is not FieldState.READ:
        return False

    if len(first.line_items.items) != len(other.line_items.items):
        return False

    return all(
        a.description == b.description
        and a.is_sub_item == b.is_sub_item
        and a.is_voided == b.is_voided
        for a, b in zip(
            first.line_items.items,
            other.line_items.items,
        )
    )

def arithmetic_eligible(
    validated: ValidatedExtraction,
) -> bool:
    """Whether the arithmetic results allow Auto-posted (AP-3, POL-04, POL-06)."""

    arithmetic = validated.arithmetic

    if arithmetic.line_rule is RuleResult.FAIL:
        return False

    if arithmetic.total_rule is not RuleResult.PASS:
        return False

    if arithmetic.subtotal_rule not in (
        RuleResult.PASS,
        RuleResult.NOT_APPLICABLE,
    ):
        return False

    lines = validated.normalised.line_items

    if isinstance(lines, tuple):
        for line in lines:
            if not line.is_voided and line.line_amount in (
                FieldState.UNREADABLE,
                FieldState.NOT_EXTRACTED,
            ):
                return False

    return True

def repair_eligible(
    validated: ValidatedExtraction,
) -> bool:
    """Whether repair may start or continue (REP-01).

    A `not_applicable` Total Rule is not arithmetically eligible, but it has nothing to repair.
    """

    return (
        validated.arithmetic.total_rule is not RuleResult.NOT_APPLICABLE
        and not arithmetic_eligible(validated)
    )

def replace_candidate_value(
    extraction: ExtractionResult,
    path: str,
    text: str,
) -> ExtractionResult:
    data = extraction.model_dump()

    value = {
        "state": "read",
        "text": text,
    }

    if path.startswith("line_items["):
        index_text, field = path.removeprefix(
            "line_items["
        ).split("].")

        index = int(index_text)

        data["line_items"]["items"][index][field] = value

    else:
        data[path] = value

    return ExtractionResult.model_validate(data)

def select_candidate_repair(
    first: ValidatedExtraction,
    blind_extractions: Sequence[ValidatedExtraction],
    currency: str,
    *,
    min_occurrences: int,
    max_candidates_per_field: int,
) -> ValidatedExtraction | None:

    if arithmetic_eligible(first):
        return None

    candidates = collect_candidate_values(
        first.extraction,
        [result.extraction for result in blind_extractions],
        min_occurrences=min_occurrences,
        max_candidates_per_field=max_candidates_per_field,
    )

    if not candidates:
        return None

    solution: ValidatedExtraction | None = None

    for path, values in candidates.items():
        for text in values:
            extraction = replace_candidate_value(
                first.extraction,
                path,
                text,
            )

            normalised = normalise(extraction, currency)
            arithmetic = validate_arithmetic(normalised)

            repaired = ValidatedExtraction(
                extraction=extraction,
                normalised=normalised,
                arithmetic=arithmetic,
            )

            if arithmetic_eligible(repaired):
                if solution is not None:
                    return None

                solution = repaired

    return solution

@dataclass(frozen=True)
class BlindPhaseResult:
    current: ValidatedExtraction
    calls: tuple[RepairCallRecord, ...]

SwitchPolicy = Callable[
    [tuple[RepairCallRecord, ...], int],
    bool,
]


def run_blind_phase(
    extractor: Extractor,
    request: ExtractionRequest,
    first: ValidatedExtraction,
    currency: str,
    repair_limit: RepairLimit,
    *,
    min_occurrences: int,
    max_candidates_per_field: int,
    switch_policy: SwitchPolicy | None = None,
) -> BlindPhaseResult:

    calls: list[RepairCallRecord] = []
    observations: list[ValidatedExtraction] = []

    if not repair_eligible(first):
        return BlindPhaseResult(
            current=first,
            calls=(),
        )

    while repair_limit.remaining > 0:
        record = run_blind_extraction(
            extractor,
            request,
            currency,
            repair_limit,
        )

        if record is None:
            break

        calls.append(record)

        if not record.retry_allowed:
            break

        if record.validated is not None:
            observations.append(record.validated)

            repaired = select_candidate_repair(
                first,
                observations,
                currency,
                min_occurrences=min_occurrences,
                max_candidates_per_field=max_candidates_per_field,
            )

            if (
                repaired is not None
                and can_apply_final_repair(first, repaired)
            ):
                calls[-1] = replace(
                    record,
                    applied_changes=detect_changes(
                        first.extraction,
                        repaired.extraction,
                    ),
                )

                return BlindPhaseResult(
                    current=repaired,
                    calls=tuple(calls),
                )

        if switch_policy is not None:
            if switch_policy(tuple(calls), repair_limit.remaining):
                break

    return BlindPhaseResult(
        current=first,
        calls=tuple(calls),
    )

def arithmetic_field_state(
    validated: ValidatedExtraction,
    path: str,
) -> FieldState:
    receipt = validated.normalised

    if path.startswith("line_items["):
        index_text, field = path.removeprefix(
            "line_items["
        ).split("].")

        index = int(index_text)
        lines = receipt.line_items

        if not isinstance(lines, tuple) or index >= len(lines):
            return FieldState.NOT_EXTRACTED

        value = getattr(lines[index], field)

    else:
        value = getattr(receipt, path)

    if isinstance(value, FieldState):
        return value

    return FieldState.READ

def proposed_repair_triggers(
    validated: ValidatedExtraction,
) -> tuple[RepairTrigger, ...]:
    """Proposed trigger ordering from ADR 17, Q3."""

    if arithmetic_eligible(validated):
        return ()

    triggers: list[RepairTrigger] = []
    arithmetic = validated.arithmetic
    receipt = validated.normalised

    def add_triggers(
        rule: Literal["line_rule", "subtotal_rule", "total_rule"],
        result: RuleResult,
        fields: list[str],
        unreadable_fields: list[str],
        line_index: int | None = None,
    ) -> None:
        if result is RuleResult.FAIL:
            triggers.append(
                ViolatedRule(
                    rule=rule,
                    line_index=line_index,
                    fields_involved=fields,
                )
            )

        elif result is RuleResult.UNCHECKABLE:
            for path in unreadable_fields:
                if arithmetic_field_state(
                    validated, path
                ) is FieldState.UNREADABLE:

                    trigger = UnreadableField(field=path)

                    if trigger not in triggers:
                        triggers.append(trigger)

    # 1. Line Rules
    for index, result in enumerate(arithmetic.line_results):
        prefix = f"line_items[{index}]"

        fields = [
            f"{prefix}.quantity",
            f"{prefix}.unit_price",
            f"{prefix}.line_discount",
            f"{prefix}.line_amount",
        ]

        # No needed rule depends on the amount of a Voided Line Item (POL-04).
        is_voided = validated.extraction.line_items.items[index].is_voided

        add_triggers(
            "line_rule",
            result,
            fields,
            [] if is_voided else [f"{prefix}.line_amount"],
            line_index=index,
        )

    # Line amounts relevant to the receipt totals.
    line_amounts: list[str] = []

    if isinstance(receipt.line_items, tuple):
        line_amounts = [
            f"line_items[{index}].line_amount"
            for index, line in enumerate(receipt.line_items)
            if not line.is_voided
        ]

    # 2. Subtotal Rule
    subtotal_fields = [
        "line_items",
        "subtotal",
        "tax",
        "service_charge",
    ]

    add_triggers(
        "subtotal_rule",
        arithmetic.subtotal_rule,
        subtotal_fields,
        ["line_items", *line_amounts,
         "subtotal", "tax", "service_charge"],
    )

    # 3. Total Rule
    base = (
        "line_items"
        if validated.extraction.subtotal.state
        is FieldState.NOT_PRINTED
        else "subtotal"
    )

    total_fields = [
        base,
        "discount",
        "tax",
        "service_charge",
        "other_charge",
        "printed_rounding",
        "total",
    ]

    unreadable_total_fields = (
        ["line_items", *line_amounts, *total_fields[1:]]
        if base == "line_items"
        else total_fields
    )

    add_triggers(
        "total_rule",
        arithmetic.total_rule,
        total_fields,
        unreadable_total_fields,
    )

    return tuple(triggers)

def trigger_resolved(
    trigger: RepairTrigger,
    repaired: ValidatedExtraction,
) -> bool:
    if isinstance(trigger, UnreadableField):
        return (
            arithmetic_field_state(repaired, trigger.field)
            is FieldState.READ
        )

    arithmetic = repaired.arithmetic

    if trigger.rule == "line_rule":
        index = trigger.line_index

        return (
            index is not None
            and index < len(arithmetic.line_results)
            and arithmetic.line_results[index] is RuleResult.PASS
        )

    if trigger.rule == "subtotal_rule":
        return arithmetic.subtotal_rule is RuleResult.PASS

    return arithmetic.total_rule is RuleResult.PASS

def no_arithmetic_regression(
    current: ValidatedExtraction,
    repaired: ValidatedExtraction,
) -> bool:
    before = current.arithmetic
    after = repaired.arithmetic

    for index, result in enumerate(before.line_results):
        if result is RuleResult.PASS:
            if index >= len(after.line_results):
                return False

            if after.line_results[index] is not RuleResult.PASS:
                return False

    if before.subtotal_rule is RuleResult.PASS:
        if after.subtotal_rule is not RuleResult.PASS:
            return False

    if before.total_rule is RuleResult.PASS:
        if after.total_rule is not RuleResult.PASS:
            return False

    return True

def no_information_loss(
    current: ValidatedExtraction,
    repaired: ValidatedExtraction,
) -> bool:
    before = current.extraction
    after = repaired.extraction

    if before.line_items.state is FieldState.READ:
        if after.line_items.state is not FieldState.READ:
            return False

        if len(before.line_items.items) != len(after.line_items.items):
            return False

    before_fields = read_fields(before)
    after_fields = read_fields(after)

    if not before_fields.keys() <= after_fields.keys():
        return False

    for path in before_fields:
        name = path.rsplit(".", 1)[-1]

        if name not in ARITHMETIC_FIELDS:
            continue

        if arithmetic_field_state(
            current, path
        ) is FieldState.READ:

            if arithmetic_field_state(
                repaired, path
            ) is not FieldState.READ:
                return False

    return True

def proposed_accept_repair(
    current: ValidatedExtraction,
    repaired: ValidatedExtraction,
    trigger: RepairTrigger,
) -> bool:
    """Proposed repair acceptance policy from ADR 17, Q3."""

    return (
        trigger_resolved(trigger, repaired)
        and no_arithmetic_regression(current, repaired)
        and no_information_loss(current, repaired)
    )

@dataclass(frozen=True)
class RepairPhaseResult:
    current: ValidatedExtraction
    calls: tuple[RepairCallRecord, ...]


def run_repair_phase(
    extractor: RepairCapableExtractor,
    request: ExtractionRequest,
    current: ValidatedExtraction,
    currency: str,
    repair_limit: RepairLimit,
    *,
    first: ValidatedExtraction,
    rotate_triggers: bool,
) -> RepairPhaseResult:

    calls: list[RepairCallRecord] = []
    attempted: list[RepairTrigger] = []

    while repair_limit.remaining > 0:
        if not repair_eligible(current):
            break

        triggers = proposed_repair_triggers(current)

        if not triggers:
            break

        if rotate_triggers:
            remaining = [
                trigger
                for trigger in triggers
                if trigger not in attempted
            ]

            if not remaining:
                attempted.clear()
                remaining = list(triggers)

            trigger = remaining[0]

        else:
            trigger = triggers[0]

        record = run_repair_attempt(
            extractor,
            request,
            trigger,
            currency,
            repair_limit,
        )

        if record is None:
            break

        validated = record.validated

        if validated is not None:
            if (
                proposed_accept_repair(
                    current,
                    validated,
                    trigger,
                )
                and can_apply_final_repair(first, validated)
            ):
                record = replace(
                    record,
                    applied_changes=detect_changes(
                        current.extraction,
                        validated.extraction,
                    ),
                )

                current = validated
                attempted.clear()

            else:
                attempted.append(trigger)

        else:
            attempted.append(trigger)

        calls.append(record)

        if not record.retry_allowed:
            break

    return RepairPhaseResult(
        current=current,
        calls=tuple(calls),
    )

@dataclass(frozen=True)
class RepairLoopResult:
    first: ValidatedExtraction
    current: ValidatedExtraction
    calls: tuple[RepairCallRecord, ...]
    changes: tuple[FieldChange, ...]
    classification: RepairClassification | None
    source: Literal["blind_extraction", "repair_attempt"] | None
    repair_limit_used: int

def run_repair_loop(
    extractor: Extractor,
    request: ExtractionRequest,
    first: ValidatedExtraction,
    currency: str,
    repair_limit: RepairLimit,
    *,
    blind_enabled: bool,
    repair_enabled: bool,
    min_occurrences: int,
    max_candidates_per_field: int,
    rotate_triggers: bool,
    switch_policy: SwitchPolicy | None = None,
) -> RepairLoopResult:

    current = first
    calls: list[RepairCallRecord] = []

    supports_repair = (
        repair_enabled
        and extractor.descriptor.supports_repair_attempts
    )

    if blind_enabled and supports_repair:
        if switch_policy is None:
            raise ValueError(
                "A switching policy is required when both steps are enabled"
            )

    # Phase 1: Blind Extractions
    if blind_enabled and repair_eligible(current):
        blind_result = run_blind_phase(
            extractor,
            request,
            first,
            currency,
            repair_limit,
            min_occurrences=min_occurrences,
            max_candidates_per_field=max_candidates_per_field,
            switch_policy=(
                switch_policy if supports_repair else None
            ),
        )

        current = blind_result.current
        calls.extend(blind_result.calls)

    # A Blind Extraction that permits no Retry also rules out Repair Attempts (REP-13).
    stopped = any(not call.retry_allowed for call in calls)

    # Phase 2: Repair Attempts
    if supports_repair and not stopped and repair_eligible(current):
        if repair_limit.remaining > 0:
            if not callable(getattr(extractor, "repair", None)):
                raise TypeError(
                    "Extractor declares repair support but has no repair method"
                )

            repair_result = run_repair_phase(
                cast(RepairCapableExtractor, extractor),
                request,
                current,
                currency,
                repair_limit,
                first=first,
                rotate_triggers=rotate_triggers,
            )

            current = repair_result.current
            calls.extend(repair_result.calls)

    # Final comparison against the First Extraction (REP-07).
    changes = detect_changes(
        first.extraction,
        current.extraction,
    )

    classification = classify_repair(
        first,
        current,
        needed_rules_pass=arithmetic_eligible(current),
    )

    source: Literal[
        "blind_extraction", "repair_attempt"
    ] | None = None

    for call in reversed(calls):
        if call.applied_changes:
            source = call.source
            break

    return RepairLoopResult(
        first=first,
        current=current,
        calls=tuple(calls),
        changes=changes,
        classification=classification,
        source=source,
        repair_limit_used=repair_limit.used,
    )

def can_apply_final_repair(
    first: ValidatedExtraction,
    repaired: ValidatedExtraction,
) -> bool:
    if not arithmetic_eligible(repaired):
        return True

    return classify_repair(
        first,
        repaired,
        needed_rules_pass=True,
    ) is not None