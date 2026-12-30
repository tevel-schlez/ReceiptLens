# pyright: reportUnknownMemberType=false
"""What reaches a model provider: no image metadata (EXT-08), and only recorded providers (EXT-09)."""

import re
from io import BytesIO
from pathlib import Path

import pytest
from PIL import Image, PngImagePlugin
from receiptlens_ai import recorded_providers
from receiptlens_ai.image_privacy import without_metadata
from receiptlens_ai.recorded_providers import ProviderNotRecorded, RecordedProvider, require_recorded
from receiptlens_ai.retry_fallback import CallNotStarted
from receiptlens_ai.vlm_extractor import VLMExtractor

ROOT = Path(__file__).resolve().parents[3]
# The real list, before the fixture of conftest.py replaces it.
RECORDED = recorded_providers.RECORDED_PROVIDERS

SECRET = "SECRET-CAMERA"
ORIENTATION, MODEL, GPS = 0x0112, 0x0110, 0x8825


def photo(orientation: int = 1) -> bytes:
    """A 40 x 20 JPEG, black on the left and white on the right, with EXIF, GPS, a comment, XMP and a colour profile."""
    image = Image.new("RGB", (40, 20), "white")
    image.paste("black", (0, 0, 20, 20))
    exif = Image.Exif()
    exif[ORIENTATION], exif[MODEL] = orientation, SECRET
    exif[GPS] = {1: "N", 2: (32.0, 5.0, 7.0), 29: SECRET}
    file = BytesIO()
    image.save(
        file, "JPEG", exif=exif, comment=SECRET.encode(), icc_profile=SECRET.encode(), xmp=SECRET.encode(), dpi=(300, 300)
    )
    return file.getvalue() + SECRET.encode()  # some phones append data behind the image


def test_ext_08_a_photo_with_location_data_is_sent_without_metadata() -> None:
    original = photo()
    assert original.count(SECRET.encode()) >= 5

    sent = without_metadata(original, "image/jpeg")

    assert SECRET.encode() not in sent
    assert b"Exif" not in sent
    with Image.open(BytesIO(sent)) as image:
        assert image.format == "JPEG"
        assert not image.getexif()
        assert not {"exif", "comment", "icc_profile", "xmp", "dpi"} & image.info.keys()
    assert original == photo()  # the stored bytes, and so the content hash, stay the same


def test_ext_08_png_text_and_exif_are_removed() -> None:
    texts = PngImagePlugin.PngInfo()
    texts.add_text("Comment", SECRET)
    texts.add_itxt("XML:com.adobe.xmp", SECRET)
    exif = Image.Exif()
    exif[MODEL] = SECRET
    file = BytesIO()
    Image.new("RGB", (4, 4), "red").save(file, "PNG", pnginfo=texts, exif=exif, icc_profile=SECRET.encode(), dpi=(300, 300))
    original = file.getvalue()
    assert original.count(SECRET.encode()) >= 3

    sent = without_metadata(original, "image/png")

    assert set(re.findall(rb"IHDR|IDAT|IEND|tEXt|iTXt|zTXt|eXIf|iCCP|pHYs|tIME", sent)) == {b"IHDR", b"IDAT", b"IEND"}
    with Image.open(BytesIO(sent)) as image:
        assert image.getpixel((0, 0)) == (255, 0, 0)  # PNG keeps the exact pixels


def test_a_turned_photo_is_sent_upright() -> None:
    # Orientation 6: a viewer turns the pixels by 90 degrees clockwise, so the black left half comes to the top.
    with Image.open(BytesIO(without_metadata(photo(orientation=6), "image/jpeg"))) as image:
        assert image.size == (20, 40)
        grey = image.convert("L")
        assert grey.getpixel((10, 5)) == pytest.approx(0, abs=5)
        assert grey.getpixel((10, 35)) == pytest.approx(255, abs=5)


@pytest.mark.parametrize(
    ("mode", "colour", "expected"),
    [
        ("L", 128, 128),
        ("1", 1, 255),
        ("RGBA", (0, 0, 0, 0), (255, 255, 255)),  # a transparent background is white, not black
        ("RGBA", (10, 20, 30, 255), (10, 20, 30)),
        ("LA", (0, 0), (255, 255, 255)),
        ("P", 0, (0, 0, 0)),
        ("I;16", 32768, 128),  # scaled to 8 bits, not cut off to white
    ],
)
def test_every_png_mode_keeps_what_is_visible(mode: str, colour: int | tuple[int, ...], expected: object) -> None:
    file = BytesIO()
    Image.new(mode, (4, 4), colour).save(file, "PNG")

    with Image.open(BytesIO(without_metadata(file.getvalue(), "image/png"))) as image:
        assert image.getpixel((1, 1)) == expected


@pytest.mark.parametrize("image", [b"", b"not an image", photo()[:300], photo()], ids=["empty", "text", "cut", "jpeg"])
def test_an_image_that_cannot_be_read_is_never_sent(image: bytes) -> None:
    with pytest.raises(CallNotStarted, match="was not sent"):
        without_metadata(image, "image/png")


def test_ext_09_the_list_is_the_table_of_adr_14() -> None:
    adr = (ROOT / "docs/adr/0014-image-retention-and-privacy.md").read_text(encoding="utf-8")
    table = adr.split("### Recorded providers", 1)[1].split("\n\n", 2)[1].splitlines()[2:]
    rows = [[cell.strip().strip("`") for cell in line.strip("|").split("|")] for line in table]
    assert rows, "the table was not found"

    listed = [(row[0], row[1]) for row in rows if row[0] != "None yet"]
    assert listed == [(entry.provider, entry.model) for entry in RECORDED]


def test_ext_09_no_provider_is_recorded_yet(monkeypatch: pytest.MonkeyPatch) -> None:
    """Until ADR 9 is decided, no model at all can be used. Change this test together with ADR 14."""
    monkeypatch.setattr(recorded_providers, "RECORDED_PROVIDERS", RECORDED)
    assert RECORDED == ()
    with pytest.raises(ProviderNotRecorded):
        VLMExtractor(model="openai/test-model", version="test", timeout_seconds=1)


@pytest.mark.parametrize(
    "model", ["openai/other", "openai/test-model-latest", "OpenAI/test-model", " openai/test-model", "test-model", ""]
)
def test_ext_09_only_the_exact_model_is_accepted(model: str) -> None:
    require_recorded("openai/test-model")
    with pytest.raises(ProviderNotRecorded):
        require_recorded(model)


@pytest.mark.parametrize(("trains", "retention"), [(True, "30 days"), (False, " ")])
def test_ext_09_terms_that_train_or_state_no_retention_cannot_be_recorded(trains: bool, retention: str) -> None:
    with pytest.raises(ValueError):
        RecordedProvider("Test", "test/model", "https://example.invalid", trains, retention, "https://example.invalid")
