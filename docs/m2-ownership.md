# M2 ownership and handover

| Member | Area in M1 | Area in M2 |
| --- | --- | --- |
| Roni Ostrovsky | OpenSpec requirements and scope ([#1](https://github.com/tevel-schlez/ReceiptLens/issues/1)) | OpenSpec change, glossary, domain model and judge ([#20](https://github.com/tevel-schlez/ReceiptLens/issues/20)) |
| Tevel Schlezinger | Architecture Decision Records ([#2](https://github.com/tevel-schlez/ReceiptLens/issues/2)) | AI extraction component and the open ADRs ([#18](https://github.com/tevel-schlez/ReceiptLens/issues/18)) |
| Shay Hahiashvili | Domain model and glossary ([#3](https://github.com/tevel-schlez/ReceiptLens/issues/3)) | Deterministic core, Baseline and evaluation harness ([#17](https://github.com/tevel-schlez/ReceiptLens/issues/17)) |
| Aviel Pertsovsky | Verifiability, dataset split and evaluation contract ([#4](https://github.com/tevel-schlez/ReceiptLens/issues/4)) | Evaluation contract, evaluation runs and report ([#19](https://github.com/tevel-schlez/ReceiptLens/issues/19)) |

## What changed hands

The [glossary](glossary.md) and the [domain model](domain-model.md) moved from Shay to Roni.

## Handover talk

- **Date:** 2026-12-29, __:__ to __:__
- **Members:** Shay Hahiashvili, Roni Ostrovsky
- Shay asked and Roni answered. The answers are translated from Hebrew.

**1. An amount that is already posted in the Ledger turns out to be wrong. What happens?**

- **Roni:** We record a correction, do a reversal of the original receipt, and then upload a corrected version of it again.
- **Corrected by Shay:** The reversal is of the Ledger Entry, not of the Receipt, and the Receipt is not uploaded again. A Reviewer makes a Correction, and the system appends a reversal of the old posting and a new posting with the correct amount. Nothing is changed or deleted in the Ledger.
- **Roni, after the correction:** ______

**2. What is the difference between Not Printed, Unreadable and Not Extracted?**

- **Roni:** Not Extracted: the model did not look for the value, so we know nothing about it. Not Printed: the model looked, but the value is not written on the receipt. Unreadable: the model looked and found it, but could not understand what is written.
- **Shay:** Correct.

**3. What can a Reviewer do that an Agent cannot?**

- **Roni:** The Reviewer can reject, confirm and make corrections. The Agent can only propose corrections. It cannot confirm, reject or make them.
- **Shay:** Correct.

## Result

Handover complete: ______ (after Shay reads this file and confirms)
