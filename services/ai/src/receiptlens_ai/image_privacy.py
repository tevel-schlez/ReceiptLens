"""The image as a model provider gets it: its pixels, without metadata (EXT-08, ADR 14). The stored image is not changed."""

from functools import lru_cache
from io import BytesIO
from typing import Literal

from PIL import Image, ImageOps

from receiptlens_ai.retry_fallback import CallNotStarted

_JPEG_QUALITY = 95


@lru_cache(maxsize=4)  # the tries and repair calls of one Receipt send the same image
def without_metadata(image: bytes, media_type: Literal["image/jpeg", "image/png"]) -> bytes:
    """Re-encode the image in its own format.

    The EXIF orientation is applied to the pixels first, because a photo would otherwise arrive turned. The pixels are
    then copied into a new image, so nothing else of the file can be written: no EXIF, GPS, comment, text, colour
    profile, or data behind the image. Raises CallNotStarted if the file cannot be read, so it is never sent as it is.
    """
    expected = "JPEG" if media_type == "image/jpeg" else "PNG"
    try:
        with Image.open(BytesIO(image), formats=[expected]) as opened:
            upright = ImageOps.exif_transpose(opened)
            if upright.mode.startswith("I"):  # 16 bits per pixel, which convert() would cut off instead of scaling
                scaled = upright.convert("I").point(lambda value: value / 256)  # pyright: ignore[reportUnknownMemberType]
                upright = scaled.convert("L")
            if upright.has_transparency_data:
                # A transparent background is shown as white, as a viewer shows it.
                layer = upright.convert("RGBA")
                upright = Image.new("RGBA", layer.size, "white")
                upright.alpha_composite(layer)
            pixels = upright.convert("L" if upright.mode in ("1", "L") else "RGB")
            clean = Image.new(pixels.mode, pixels.size)
            clean.paste(pixels)
    except (OSError, SyntaxError, ValueError, Image.DecompressionBombError) as error:
        raise CallNotStarted("The image could not be read, so it was not sent") from error

    output = BytesIO()
    if expected == "JPEG":
        clean.save(output, "JPEG", quality=_JPEG_QUALITY, subsampling=0)
    else:
        clean.save(output, "PNG")
    return output.getvalue()
