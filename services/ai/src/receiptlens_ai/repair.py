"""The Repair Loop: bounded repair calls, and the deterministic code that decides what they may change (REP-01 to REP-16)."""

import re
from collections import Counter
from collections.abc import Callable, Sequence
from dataclasses import dataclass, replace
from fractions import Fraction
from typing import Literal, cast

from receiptlens_core.amounts import Amount
from receiptlens_core.arithmetic import (
    ArithmeticResult,
    NoAmount,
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
    LineItems,
    RawExtraction,
    RepairCapableExtractor,
    RepairRequest,
    RepairTrigger,
    UnreadableField,
    ViolatedRule,
    complete,
)
from receiptlens_core.posting_policy import Repair, RepairClassification, RepairSource
from receiptlens_core.receipt_checks import CheckSettings, CurrencyCheck, determine_currency

from receiptlens_ai.retry_fallback import FailedCall, SingleCallResult, call_not_started
from receiptlens_ai.telemetry import CallMetadata, extraction_span
from receiptlens_ai.vlm_extractor import VLMExtractor


# The Fields that take part in Arithmetic Validation. A repair can change only these, and whether a line is voided (REP-16).
LINE_AMOUNTS = ("unit_price", "line_discount", "line_amount")
RECEIPT_AMOUNTS = (
    "subtotal",
    "discount",
    "tax",
    "service_charge",
    "other_charge",
    "printed_rounding",
    "total",
)
ARITHMETIC_FIELDS = frozenset({"quantity", *LINE_AMOUNTS, *RECEIPT_AMOUNTS})


@dataclass(frozen=True)
class ValidatedExtraction:
    extraction: ExtractionResult
    normalised: NormalisedReceipt
    arithmetic: ArithmeticResult
    currency: CurrencyCheck


def validate_result(extraction: ExtractionResult, settings: CheckSettings) -> ValidatedExtraction:
    """Find the currency, normalise and validate, with the same functions as the Posting Policy's `check_receipt`."""
    currency = determine_currency(extraction, settings)
    normalised = normalise(extraction, currency.currency.code if currency.currency else None)

    return ValidatedExtraction(
        extraction=extraction,
        normalised=normalised,
        arithmetic=validate_arithmetic(normalised),
        currency=currency,
    )


def validate_extraction(
    raw: RawExtraction,
    descriptor: ExtractorDescriptor,
    settings: CheckSettings,
) -> ValidatedExtraction:
    """Complete, normalise and validate a schema-valid extraction."""

    return validate_result(complete(raw, descriptor), settings)


def same_currency(first: ValidatedExtraction, other: ValidatedExtraction) -> bool:
    """Whether both have one clear currency, and it is the same one (REP-16). An ambiguous currency equals none."""
    if first.currency.currency is None or other.currency.currency is None:
        return False

    return first.currency.currency.code == other.currency.currency.code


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
    source: RepairSource
    trigger: RepairTrigger | None
    output: ExtractorOutput
    # The complete answer of this call, also the part that was not applied.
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
    settings: CheckSettings,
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
            settings=settings,
        )
        if isinstance(output, Extracted)
        else None
    )

    return RepairCallRecord(
        attempt_number=repair_limit.used,
        source=RepairSource.REPAIR_ATTEMPT,
        trigger=trigger,
        output=output,
        validated=validated,
        retry_allowed=retry_allowed,
    )

def run_blind_extraction(
    extractor: Extractor,
    request: ExtractionRequest,
    settings: CheckSettings,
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
            settings=settings,
        )
        if isinstance(output, Extracted)
        else None
    )

    return RepairCallRecord(
        attempt_number=repair_limit.used,
        source=RepairSource.BLIND_EXTRACTION,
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
    """The evidence for what changed since the First Extraction (REP-07, REP-08).

    None only if nothing changed or the needed rules do not pass. Otherwise a repair always gets a classification: the
    strictest that applies, and `risky` if no other one fits.
    """

    changes = detect_changes(first.extraction, repaired.extraction)

    if not needed_rules_pass or not changes:
        return None

    amounts = [change for change in changes if change.path.rsplit(".", 1)[-1] in (*LINE_AMOUNTS, *RECEIPT_AMOUNTS)]
    quantities = [change for change in changes if change.path.endswith(".quantity")]

    if len(amounts) + len(quantities) != len(changes):
        # A voided status, or Line Items that were Unreadable as a whole.
        return RepairClassification.RISKY

    for change in changes:
        if change.path == "total":
            return RepairClassification.RISKY

        if isinstance(change.after, FieldValue) and change.after.state is FieldState.NOT_PRINTED:
            return RepairClassification.RISKY

    # A unit price is an Amount too, so with a quantity it is `several_fields`, the stricter of the two that apply.
    # REP-08 does not name this case: Roni's confirmation is pending (PR #27).
    if len(amounts) > 1 or (amounts and quantities):
        return RepairClassification.SEVERAL_FIELDS

    before = first.arithmetic
    after = repaired.arithmetic

    if (
        all(change.path.endswith((".quantity", ".unit_price")) for change in changes)
        and before.subtotal_rule == after.subtotal_rule
        and before.total_rule == after.total_rule
    ):
        return RepairClassification.NON_POSTED_FIELD

    if not amounts:
        return RepairClassification.RISKY

    evidence = confirming_rules(repaired, amounts[0].path)

    if evidence >= 2:
        return RepairClassification.TWO_RULES

    if evidence == 1:
        return RepairClassification.ONE_RULE

    return RepairClassification.RISKY


def confirming_rules(repaired: ValidatedExtraction, path: str) -> int:
    """How many independent rules confirm this one changed Amount (the table in ADR 3)."""
    after = repaired.arithmetic
    index, field = split_path(path)

    if index is None:
        rules = [after.total_rule]
        if field == "subtotal":
            rules.append(after.subtotal_rule)
    else:
        rules = [after.line_results[index]]
        if field == "line_amount" and not repaired.extraction.line_items.items[index].is_voided:
            no_subtotal = repaired.extraction.subtotal.state is FieldState.NOT_PRINTED
            rules.append(after.total_rule if no_subtotal else after.subtotal_rule)

    return sum(rule is RuleResult.PASS for rule in rules)


def split_path(path: str) -> tuple[int | None, str]:
    """`subtotal` gives (None, "subtotal"), and `line_items[2].quantity` gives (2, "quantity")."""
    match = re.fullmatch(r"line_items\[(\d+)\]\.(\w+)", path)
    return (None, path) if match is None else (int(match[1]), match[2])


def field_value(extraction: ExtractionResult, path: str) -> FieldValue | None:
    """The Field at a path, or None for a line that the extraction does not have."""
    index, field = split_path(path)

    if index is None:
        return getattr(extraction, field)

    items = extraction.line_items.items
    return getattr(items[index], field) if index < len(items) else None


def arithmetic_value(validated: ValidatedExtraction, path: str) -> Amount | Fraction | NoAmount:
    """The normalised value at a path. A line that does not exist is Not Extracted."""
    receipt = validated.normalised
    index, field = split_path(path)

    if index is not None:
        lines = receipt.line_items
        if not isinstance(lines, tuple) or index >= len(lines):
            return FieldState.NOT_EXTRACTED
        return getattr(lines[index], field)

    value = getattr(receipt, field)
    return FieldState.READ if isinstance(value, tuple) else value  # `line_items` as a whole


def merge_repair(
    first: ValidatedExtraction,
    current: ValidatedExtraction,
    repaired: ValidatedExtraction,
) -> ExtractionResult:
    """What the current result becomes if this repair is applied (REP-16).

    Only a Field of Arithmetic Validation with another normalised value changes. An equal value keeps its earlier text,
    of the First Extraction where possible. Text that cannot be normalised is equal only to the same text. All three
    must have the same currency (`same_currency`), so that their Amounts can be compared.
    """

    def merged(path: str, new: FieldValue) -> FieldValue:
        value = arithmetic_value(repaired, path)
        for earlier in (first, current):
            old = field_value(earlier.extraction, path)
            if old is None:
                continue
            if old == new or (isinstance(value, (Amount, Fraction)) and arithmetic_value(earlier, path) == value):
                return old
        return new

    fields: dict[str, FieldValue | LineItems] = {
        name: merged(name, getattr(repaired.extraction, name)) for name in RECEIPT_AMOUNTS
    }
    before, after = current.extraction.line_items, repaired.extraction.line_items

    if before.state is FieldState.READ and len(before.items) == len(after.items):
        fields["line_items"] = LineItems(
            state=FieldState.READ,
            items=[
                old.model_copy(
                    update={"is_voided": new.is_voided}
                    | {name: merged(f"line_items[{index}].{name}", getattr(new, name)) for name in ("quantity", *LINE_AMOUNTS)}
                )
                for index, (old, new) in enumerate(zip(before.items, after.items, strict=True))
            ],
        )
    else:
        fields["line_items"] = after  # read for the first time, or lines were added or removed, which is not accepted

    return current.extraction.model_copy(update=fields)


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
    first: ValidatedExtraction,
    blind_extractions: Sequence[ValidatedExtraction],
    *,
    min_occurrences: int,
    max_candidates_per_field: int,
) -> dict[str, tuple[str, ...]] | None:
    """The values that enough Blind Extractions read and that differ from the First Extraction (REP-04, REP-16).

    Values are compared after normalisation. Each one is returned as the text that was printed most often, and the
    earliest of several.
    """

    if min_occurrences < 1:
        raise ValueError("min_occurrences must be positive")

    if max_candidates_per_field < 1:
        raise ValueError("max_candidates_per_field must be positive")

    found: dict[str, dict[Amount | Fraction, Counter[str]]] = {}

    for result in blind_extractions:
        if not same_currency(first, result):
            continue

        lines_match = matching_line_items(first.extraction, result.extraction)

        for path, text in read_fields(result.extraction).items():
            index, field = split_path(path)

            if field not in ARITHMETIC_FIELDS or (index is not None and not lines_match):
                continue

            value = arithmetic_value(result, path)

            # The First Extraction's own value is never a change, however it is written.
            if isinstance(value, (Amount, Fraction)) and value != arithmetic_value(first, path):
                found.setdefault(path, {}).setdefault(value, Counter())[text] += 1

    candidates: dict[str, tuple[str, ...]] = {}

    for path, values in sorted(found.items()):
        eligible = sorted(
            texts.most_common(1)[0][0]
            for texts in values.values()
            if texts.total() >= min_occurrences
        )

        if len(eligible) > max_candidates_per_field:
            return None

        if eligible:
            candidates[path] = tuple(eligible)

    return candidates

def matching_line_items(
    first: ExtractionResult,
    other: ExtractionResult,
) -> bool:
    """Whether a line index means the same Line Item in both. A different description does not matter (REP-16)."""
    if first.line_items.state is not FieldState.READ:
        return False

    return [item.is_voided for item in first.line_items.items] == [
        item.is_voided for item in other.line_items.items
    ]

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

    A `not_applicable` Total Rule is not arithmetically eligible, but it has nothing to repair. A receipt without a
    marker has the Default Currency and can be repaired. Only if the core finds no currency (ambiguous, Unreadable,
    unsupported or in conflict) is no call made, because no value of it could be applied (REP-16).
    """

    return (
        validated.currency.currency is not None
        and validated.arithmetic.total_rule is not RuleResult.NOT_APPLICABLE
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
    settings: CheckSettings,
    *,
    min_occurrences: int,
    max_candidates_per_field: int,
) -> ValidatedExtraction | None:

    if arithmetic_eligible(first):
        return None

    candidates = collect_candidate_values(
        first,
        blind_extractions,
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

            repaired = validate_result(extraction, settings)

            if same_currency(first, repaired) and arithmetic_eligible(repaired):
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
    settings: CheckSettings,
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
            settings,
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
                settings,
                min_occurrences=min_occurrences,
                max_candidates_per_field=max_candidates_per_field,
            )

            if repaired is not None:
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
    value = arithmetic_value(validated, path)
    return value if isinstance(value, FieldState) else FieldState.READ

def repair_triggers(
    validated: ValidatedExtraction,
) -> tuple[RepairTrigger, ...]:
    """What a round of Repair Attempts names, in order (REP-06, REP-14).

    An Unreadable Field takes the place of the rule it blocks. A quantity, unit price or line discount is never named.
    """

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

    # Line Items that were Unreadable as a whole may be read, but none may be added or removed (REP-15).
    if before.line_items.state is FieldState.NOT_PRINTED:
        if after.line_items.state is FieldState.READ:
            return False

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

def accept_repair(
    current: ValidatedExtraction,
    repaired: ValidatedExtraction,
    trigger: RepairTrigger,
) -> bool:
    """Whether a Repair Attempt replaces the current result (REP-15). `repaired` is the merged result (REP-16)."""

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
    settings: CheckSettings,
    repair_limit: RepairLimit,
    *,
    first: ValidatedExtraction,
) -> RepairPhaseResult:

    calls: list[RepairCallRecord] = []
    attempted: list[RepairTrigger] = []

    while repair_limit.remaining > 0:
        if not repair_eligible(current):
            break

        triggers = repair_triggers(current)

        if not triggers:
            break

        # A round names each trigger once. Then a new round starts (REP-06).
        remaining = [trigger for trigger in triggers if trigger not in attempted]

        if not remaining:
            attempted.clear()
            remaining = list(triggers)

        trigger = remaining[0]

        record = run_repair_attempt(
            extractor,
            request,
            trigger,
            settings,
            repair_limit,
        )

        if record is None:
            break

        applied = applied_result(first, current, record, trigger, settings)

        if applied is None:
            attempted.append(trigger)

        else:
            record = replace(
                record,
                applied_changes=detect_changes(
                    current.extraction,
                    applied.extraction,
                ),
            )

            current = applied
            attempted.clear()

        calls.append(record)

        if not record.retry_allowed:
            break

    return RepairPhaseResult(
        current=current,
        calls=tuple(calls),
    )

def applied_result(
    first: ValidatedExtraction,
    current: ValidatedExtraction,
    record: RepairCallRecord,
    trigger: RepairTrigger,
    settings: CheckSettings,
) -> ValidatedExtraction | None:
    """The new current result, or None if the Repair Attempt is not accepted."""
    if record.validated is None or not same_currency(first, record.validated):
        return None

    merged = validate_result(merge_repair(first, current, record.validated), settings)

    if same_currency(first, merged) and accept_repair(current, merged, trigger):
        return merged

    return None

@dataclass(frozen=True)
class RepairLoopResult:
    first: ValidatedExtraction
    current: ValidatedExtraction
    calls: tuple[RepairCallRecord, ...]
    changes: tuple[FieldChange, ...]
    classification: RepairClassification | None
    source: RepairSource | None
    repair_limit_used: int

    @property
    def repair(self) -> Repair | None:
        """What the Posting Policy gets. None if no repair made the needed rules pass (REP-08)."""
        if self.classification is None or self.source is None:
            return None

        return Repair(self.classification, self.source)

def run_repair_loop(
    extractor: Extractor,
    request: ExtractionRequest,
    first: ValidatedExtraction,
    settings: CheckSettings,
    repair_limit: RepairLimit,
    *,
    blind_enabled: bool,
    repair_enabled: bool,
    min_occurrences: int,
    max_candidates_per_field: int,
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
            settings,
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
                settings,
                repair_limit,
                first=first,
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

    source: RepairSource | None = None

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
