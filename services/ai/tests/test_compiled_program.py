# pyright: reportMissingTypeStubs=false, reportUnknownMemberType=false
"""Reading a compiled program. The run with a fake server is in test_vlm_extractor_server.py."""

import json
from pathlib import Path
from typing import Any

import pytest
from receiptlens_ai import compiled_pipeline
from receiptlens_ai.compiled_program import read_instructions
from receiptlens_ai.modules import ExtractionModule

ROOT = Path(__file__).resolve().parents[3]


def saved(tmp_path: Path, instructions: str = "Read the receipt.", **changes: Any) -> Path:
    path = tmp_path / "program.json"
    ExtractionModule(instructions).save(str(path))  # the format that eval/optimize.py writes
    program = json.loads(path.read_text(encoding="utf-8"))
    program["predict"] |= changes
    path.write_text(json.dumps(program), encoding="utf-8")
    return path


def test_the_instructions_of_a_saved_program(tmp_path: Path) -> None:
    assert read_instructions(saved(tmp_path)) == "Read the receipt."


@pytest.mark.parametrize(
    "changes, message",
    [
        ({"demos": [{"image": "another receipt"}]}, "EXT-08"),
        ({"signature": {"instructions": "x", "fields": []}}, "another Extraction Signature"),
        ({"signature": {}}, "not a saved"),
    ],
)
def test_an_unsuitable_program_is_refused(tmp_path: Path, changes: dict[str, Any], message: str) -> None:
    with pytest.raises(ValueError, match=message):
        read_instructions(saved(tmp_path, **changes))


def test_empty_instructions_are_refused(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="no instructions"):
        read_instructions(saved(tmp_path, instructions=" "))


def test_seen_is_the_optimizer_slice() -> None:
    indices = json.loads((ROOT / "eval/optimizer_slice.json").read_text(encoding="utf-8"))["indices"]

    assert compiled_pipeline.SEEN == {f"dev_train/{index}" for index in indices}
