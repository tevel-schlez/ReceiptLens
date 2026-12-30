# pyright: reportMissingTypeStubs=false, reportUnknownMemberType=false

import dspy

from receiptlens_core.extraction import RepairTrigger

from receiptlens_ai.signatures import (
    ExtractionSignature,
    RepairSignature,
)


class ExtractionModule(dspy.Module):
    """Run receipt extraction using the Extraction Signature.

    `instructions` replaces the text of the Signature, for a compiled program. The Fields stay the same.
    """

    def __init__(self, instructions: str | None = None) -> None:
        super().__init__()
        self.signature: type[dspy.Signature] = (
            ExtractionSignature if instructions is None else ExtractionSignature.with_instructions(instructions)
        )
        self.predict = dspy.Predict(self.signature)

    def forward(self, image: dspy.Image) -> dspy.Prediction:
        prediction: dspy.Prediction = self.predict(image=image)
        return prediction

class RepairModule(dspy.Module):
    """Run receipt extraction again using a repair trigger."""

    def __init__(self) -> None:
        super().__init__()
        self.predict = dspy.Predict(RepairSignature)

    def forward(
        self,
        image: dspy.Image,
        trigger: RepairTrigger,
    ) -> dspy.Prediction:
        prediction: dspy.Prediction = self.predict(
            image=image,
            trigger=trigger,
        )
        return prediction