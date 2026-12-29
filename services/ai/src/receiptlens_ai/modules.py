# pyright: reportMissingTypeStubs=false, reportUnknownMemberType=false

import dspy

from receiptlens_ai.signatures import ExtractionSignature

from receiptlens_core.extraction import RepairTrigger

from receiptlens_ai.signatures import (
    ExtractionSignature,
    RepairSignature,
)


class ExtractionModule(dspy.Module):
    """Run receipt extraction using the Extraction Signature."""

    def __init__(self) -> None:
        super().__init__()
        self.predict = dspy.Predict(ExtractionSignature)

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