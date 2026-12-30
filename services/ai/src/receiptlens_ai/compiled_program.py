# pyright: reportMissingTypeStubs=false, reportUnknownMemberType=false
"""Read a compiled Extraction program that DSPy saved as JSON."""

import json
from pathlib import Path
from typing import Any, cast

from receiptlens_ai.modules import ExtractionModule


def read_instructions(path: Path) -> str:
    """The instructions of a compiled program.

    Only instructions are accepted. An example ("demo") would put another Receipt into every model request, which EXT-08
    forbids. A program that was compiled for other Fields is refused, because its instructions do not fit them.
    """
    saved = cast(dict[str, Any], json.loads(path.read_text(encoding="utf-8")))
    try:
        predict = saved["predict"]
        demos, signature = predict["demos"], predict["signature"]
        instructions, fields = signature["instructions"], signature["fields"]
    except (KeyError, TypeError) as error:
        raise ValueError(f"{path} is not a saved Extraction program") from error

    if demos:
        raise ValueError(f"{path} holds examples of other Receipts, which EXT-08 forbids")
    if fields != cast(dict[str, Any], ExtractionModule().dump_state())["predict"]["signature"]["fields"]:
        raise ValueError(f"{path} was compiled for another Extraction Signature")
    if not isinstance(instructions, str) or not instructions.strip():
        raise ValueError(f"{path} has no instructions")
    return instructions
