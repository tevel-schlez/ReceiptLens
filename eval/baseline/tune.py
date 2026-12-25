"""Compare Tesseract settings on the development photos, by the totals the whole Baseline gets right.

    uv run python eval/baseline/tune.py

The true totals in development_images.json were read from the photos. The CORD labels are not opened.
"""

import json
import sys
from collections.abc import Sequence
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

from receiptlens_core.extraction import ExtractionRequest  # noqa: E402

from baseline.extractor import PASSES, create  # noqa: E402
from harness import RAW_DIR, outcome  # noqa: E402

LANGUAGES = ("-l", "eng+ind")


def photo_threshold(mode: int, method: int) -> tuple[str, ...]:
    return (*LANGUAGES, "--psm", str(mode), "-c", f"thresholding_method={method}")


CANDIDATES: dict[str, Sequence[Sequence[str]]] = {
    "Tesseract defaults": [LANGUAGES],
    **{
        f"page mode {mode}, {name}": [photo_threshold(mode, method)]
        for mode in (4, 6, 11)
        for method, name in ((0, "global threshold"), (1, "adaptive Otsu"), (2, "Sauvola"))
    },
    "chosen, first pass only": PASSES[:1],
    "chosen, second pass only": PASSES[1:],
    "chosen, both passes": PASSES,
}


def compare(photos: dict[str, str], passes: Sequence[Sequence[str]]) -> dict[str, list[str]]:
    extractor = create(passes)

    def one(photo: str) -> str:
        image = (RAW_DIR / "images" / f"{photo}.jpg").read_bytes()
        return outcome(extractor.extract(ExtractionRequest(image=image, media_type="image/jpeg")), photos[photo])

    with ThreadPoolExecutor() as pool:
        found = dict(zip(photos, pool.map(one, photos), strict=True))
    return {name: [p for p in photos if found[p] == name] for name in ("correct", "wrong", "not_found", "failed")}


def main() -> None:
    development = json.loads((HERE / "development_images.json").read_text(encoding="utf-8"))
    for name, passes in CANDIDATES.items():
        print(f"tuning  {name:32}", {k: len(v) for k, v in compare(development["tuning"], passes).items()})
    result = compare(development["check"], PASSES)
    print(f"check   {'chosen, both passes':32}", {k: len(v) for k, v in result.items()})
    print("        wrong:", result["wrong"], "not found:", result["not_found"])


if __name__ == "__main__":
    main()
