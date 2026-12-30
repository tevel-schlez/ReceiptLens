# DSPy ships no type information, so these strict checks cannot pass in this file.
# pyright: reportMissingTypeStubs=false, reportUnknownMemberType=false, reportUnknownVariableType=false
"""The structure of the Signatures, what they send to the model, and the output they accept. A stub answers every call.

These tests do not show that a real model follows the instructions.
"""

import json
import os
import subprocess
import sys
from typing import Any

import dspy
import pytest
from dspy.adapters import JSONAdapter
from dspy.utils import DummyLM
from dspy.utils.exceptions import AdapterParseError
from receiptlens_core.extraction import (
    ExtractorDescriptor,
    FieldName,
    RawExtraction,
    RepairRequest,
    RepairTrigger,
    UnreadableField,
    ViolatedRule,
    validate_raw,
)

from receiptlens_ai.signatures import SHARED_EXTRACTION_RULES, ExtractionSignature, RepairSignature, signature_version

EVERY_FIELD = ExtractorDescriptor(
    extractor_id="stub", version="test", declared_fields=frozenset(FieldName), supports_repair_attempts=True
)
IMAGE = dspy.Image("data:image/png;base64,iVBORw0KGgo=")
NOT_PRINTED = {"state": "not_printed"}

LINE_RULE: dict[str, Any] = {
    "kind": "violated_rule",
    "rule": "line_rule",
    "line_index": 0,
    "fields_involved": ["line_items[0].quantity", "line_items[0].line_amount"],
}
SUBTOTAL_RULE: dict[str, Any] = {
    "kind": "violated_rule",
    "rule": "subtotal_rule",
    "line_index": None,
    "fields_involved": ["line_items", "subtotal"],
}
UNREADABLE: dict[str, Any] = {"kind": "unreadable_field", "field": "subtotal"}
TRIGGERS = [LINE_RULE, SUBTOTAL_RULE, UNREADABLE]


def read(text: str) -> dict[str, str]:
    return {"state": "read", "text": text}


def extraction(**changes: Any) -> dict[str, Any]:
    line = {
        "description": read("Coffee"),
        "quantity": read("2"),
        "unit_price": NOT_PRINTED,
        "line_discount": NOT_PRINTED,
        "line_amount": read("24.000"),
        "is_sub_item": False,
        "is_voided": False,
    }
    fields: dict[str, Any] = {name.value: NOT_PRINTED for name in FieldName}
    return fields | {"line_items": {"state": "read", "items": [line]}, "total": read("Rp 24.000")} | changes


def trigger(data: dict[str, Any]) -> RepairTrigger:
    """Through `RepairRequest`, because DSPy only warns about an input of the wrong type."""
    return RepairRequest.model_validate({"image": b"x", "media_type": "image/png", "trigger": data}).trigger


def call(signature: type[dspy.Signature], answer: dict[str, Any], **inputs: Any) -> tuple[Any, str]:
    """What the Signature returns for the stub's answer, and the user message that the stub received."""
    lm = DummyLM([{"raw_extraction": answer}])
    with dspy.context(lm=lm, adapter=JSONAdapter()):
        prediction = dspy.Predict(signature)(image=IMAGE, **inputs)
    history: list[dict[str, Any]] = lm.history
    assert len(history) == 1
    parts: list[dict[str, Any]] = history[0]["messages"][-1]["content"]
    return prediction.raw_extraction, "".join(part.get("text", "") for part in parts)


def annotations(fields: dict[str, Any]) -> dict[str, Any]:
    return {name: field.annotation for name, field in fields.items()}


def test_extraction_signature_fields():
    assert annotations(ExtractionSignature.input_fields) == {"image": dspy.Image}
    assert annotations(ExtractionSignature.output_fields) == {"raw_extraction": RawExtraction}


def test_rep_06_repair_signature_takes_only_the_image_and_the_trigger():
    """No input has room for an earlier extracted value."""
    assert annotations(RepairSignature.input_fields) == {"image": dspy.Image, "trigger": ViolatedRule | UnreadableField}
    assert annotations(RepairSignature.output_fields) == {"raw_extraction": RawExtraction}


@pytest.mark.parametrize("signature", [ExtractionSignature, RepairSignature])
def test_both_signatures_hold_the_shared_rules_once(signature: type[dspy.Signature]):
    assert signature.instructions.count(SHARED_EXTRACTION_RULES) == 1


def test_only_the_repair_signature_mentions_a_trigger():
    """REP-03: a first or Blind Extraction is not told about a failed rule."""
    assert "trigger" not in ExtractionSignature.instructions.lower()
    for name in ("violated_rule", "unreadable_field", "line_rule", "subtotal_rule", "total_rule", "line_index"):
        assert name in RepairSignature.instructions


@pytest.mark.parametrize("data", TRIGGERS)
def test_rep_06_the_model_receives_exactly_the_trigger(data: dict[str, Any]):
    _, message = call(RepairSignature, extraction(), trigger=trigger(data))
    sent = message.split("[[ ## trigger ## ]]\n")[1].split("\n")[0]
    assert json.loads(sent) == data


@pytest.mark.parametrize("data", TRIGGERS)
def test_repair_returns_a_complete_valid_extraction(data: dict[str, Any]):
    raw, _ = call(RepairSignature, extraction(), trigger=trigger(data))
    assert raw == validate_raw(extraction(), EVERY_FIELD)
    assert validate_raw(raw.model_dump(mode="json"), EVERY_FIELD) == raw


def test_extraction_returns_a_complete_valid_extraction():
    raw, _ = call(ExtractionSignature, extraction())
    assert raw == validate_raw(extraction(), EVERY_FIELD)


@pytest.mark.parametrize(
    "tax", [{"state": "not_extracted"}, {"state": "read"}, {"state": "not_printed", "text": "0"}]
)
def test_ext_03_an_invalid_state_is_rejected(tax: dict[str, str]):
    with pytest.raises(AdapterParseError):
        call(RepairSignature, extraction(tax=tax), trigger=trigger(UNREADABLE))


def test_ext_03_dspy_accepts_a_null_field_that_validate_raw_rejects():
    """So the extractor must still call `validate_raw` on what DSPy returns."""
    raw, _ = call(RepairSignature, extraction(tax=None), trigger=trigger(UNREADABLE))
    with pytest.raises(ValueError, match="declared Fields missing"):
        validate_raw(raw.model_dump(mode="json"), EVERY_FIELD)


def test_prompt_version_is_the_same_in_another_process():
    code = (
        "from receiptlens_ai.signatures import *;"
        "print(signature_version(ExtractionSignature), signature_version(RepairSignature))"
    )
    other = subprocess.run(
        [sys.executable, "-c", code],
        env=os.environ | {"PYTHONHASHSEED": "1"}, capture_output=True, text=True, check=True, timeout=60,
    )
    extraction_version, repair_version = other.stdout.split()
    assert extraction_version == signature_version(ExtractionSignature)
    assert repair_version == signature_version(RepairSignature)
    assert extraction_version != repair_version
    assert len(extraction_version) == 64


def test_prompt_version_changes_with_the_signature():
    base = ExtractionSignature
    changed: list[type[dspy.Signature]] = [
        base.with_instructions(base.instructions + " Changed."),
        base.with_updated_fields(
            "image",
            desc="Another description",  # pyright: ignore[reportArgumentType]  # DSPy annotates a dict
        ),
        base.with_updated_fields("raw_extraction", type_=str),
        base.append("note", dspy.InputField(desc="An input"), type_=str),
        base.append("note", dspy.OutputField(desc="An output"), type_=str),
        base.append("a", dspy.InputField(), type_=str).append("b", dspy.InputField(), type_=str),
        base.append("b", dspy.InputField(), type_=str).append("a", dspy.InputField(), type_=str),
    ]
    versions = [signature_version(signature) for signature in (base, *changed)]
    assert len(set(versions)) == len(versions)
    assert signature_version(base.with_instructions(base.instructions)) == versions[0]
