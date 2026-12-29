import dspy
from receiptlens_core.extraction import ExtractionRequest, RawExtraction

class ExtractionSignature(dspy.Signature):
    """Extract information from a receipt.
    
    Copy the text exactly as it appears in the image, even if its wrong arithmetically.
    
    Do not infer or invent missing information.
    Do not exchange the currency of the receipt.
    Do not guess any unreadable information.
    Do not change the format of the date if it apprears in the receipt.
    If some information is unreadable, mark it as unreadable.
    If some information is missing from the receipt, mark it as not printed.
    """

    image: dspy.Image = dspy.InputField(
        desc="The image of the receipt "
    )

    raw_extraction: RawExtraction = dspy.OutputField(
        desc="The information just as it appears in the reciept"
    )