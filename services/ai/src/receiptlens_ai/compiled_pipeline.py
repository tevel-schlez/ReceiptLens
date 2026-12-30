"""The pipeline with a compiled program, as a second entry point for the Evaluation Harness.

It is a separate module because of `SEEN`: the optimizer saw these receipts, so the harness has to leave them out of the
held-out results (ADR 7). The program that is not compiled has seen none.
"""

from receiptlens_ai.pipeline import VLMExtractionPipeline, create_pipeline

# The receipts of eval/optimizer_slice.json. A test compares the two lists.
_OPTIMIZER_SLICE = (
    4, 5, 7, 12, 14, 25, 27, 28, 51, 57, 75, 76, 87, 91, 99, 108, 110, 114, 126, 142,
    147, 182, 192, 202, 204, 207, 228, 236, 256, 263, 264, 266, 271, 274, 275, 292, 295, 303, 314, 335,
    338, 357, 363, 367, 370, 383, 384, 388, 392, 395, 398, 405, 407, 417, 419, 424, 439, 463, 473, 475,
    480, 487, 490, 491, 504, 507, 514, 517, 518, 519, 524, 539, 548, 556, 559, 573, 590, 606, 611, 630,
    633, 645, 646, 648, 653, 657, 659, 680, 683, 694, 698, 706, 721, 724, 765, 766, 773, 786, 790, 791,
)

SEEN = frozenset(f"dev_train/{index}" for index in _OPTIMIZER_SLICE)


def create() -> VLMExtractionPipeline:
    return create_pipeline(compiled=True)
