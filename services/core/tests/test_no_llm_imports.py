"""The deterministic core never calls a model, so it may not import or depend on an LLM library."""

import ast
import re
import tomllib
from pathlib import Path

CORE = Path(__file__).resolve().parents[1]
FORBIDDEN = {"anthropic", "dspy", "google", "litellm", "openai", "receiptlens_ai"}


def imported_packages(source: str) -> set[str]:
    names: set[str] = set()
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            names |= {alias.name.split(".")[0] for alias in node.names}
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            names.add(node.module.split(".")[0])
    return names


def test_detects_every_import_form():
    source = "import dspy.x\ndef f():\n    from google.genai import Client\n"
    assert imported_packages(source) == {"dspy", "google"}


def test_core_imports_no_llm_library():
    files = list((CORE / "src").rglob("*.py"))
    assert files
    for file in files:
        assert not imported_packages(file.read_text(encoding="utf-8")) & FORBIDDEN, file


def test_core_depends_on_no_llm_library():
    project = tomllib.loads((CORE / "pyproject.toml").read_text(encoding="utf-8"))["project"]
    names = {re.split(r"[^A-Za-z0-9]", d)[0].lower() for d in project["dependencies"]}
    assert not names & (FORBIDDEN | {"receiptlens"})
