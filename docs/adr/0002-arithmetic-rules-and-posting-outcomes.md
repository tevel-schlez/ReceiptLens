# ADR 2: Arithmetic rules and posting outcomes

*From the M1 decision register, dated 2026-12-02 (proposed by Roni; deciders: whole team). Terms follow [glossary.md](../glossary.md). Status words and the numbered conflicts are explained in [m1-shared-context.md](m1-shared-context.md).*

**Status:** **Accepted** (2026-12-26). The group decided the rules on 2026-12-05 (conflicts 1, 4, 5), and approved the four [additions of 2026-12-25](#additions-of-2026-12-25) in the group chat on 2026-12-26.

> Decided by the whole team on 2026-12-05 ([journal.md](../journal.md)): the rules and Rule Results below, exact comparison (Tolerance 0), and **two outcomes**, Auto-posted and Needs Review. The third outcome this ADR first proposed, Provisionally Posted, was not adopted. The conditions that led to it are Needs Review reasons (`line_rule_failed`, `repaired_amount`, `inconsistent_separators`, `no_category`). The rules were measured before the decision (Measurement, below).

## Context

The brief promises that every posted number satisfies the receipt's arithmetic or was confirmed by a human. Its formula (line items = subtotal; subtotal + tax + service = total) rejects nearly half of correctly labelled CORD validation receipts.

## Decision

**Rules**, with zero tolerance:

| Rule | Content | Domain model |
| --- | --- | --- |
| **A. Line Rule** (per Line Item) | quantity x unit price - line discount, rounded half up to the decimal places of the currency = line amount *(rounding added on 2026-12-25, approved by the group on 2026-12-26, see [Additions](#additions-of-2026-12-25))* | New |
| **B. Subtotal Rule** | Line amounts add up to the printed subtotal, or to subtotal + tax, or to subtotal + tax + service charge | Refines INV-1 |
| **C. Total Rule** | Subtotal - discount + service charge + other charges + printed rounding + tax (unless already included) = printed total | Refines INV-2 |

- Line amounts include priced sub-items and exclude voided items.
- If no subtotal is printed, C uses the sum of the line amounts. B is then `not_applicable`.
- **Tax Treatment** says how tax relates to the printed prices. One treatment must satisfy both B and C:

  | Tax Treatment | B | C |
  | --- | --- | --- |
  | `added` | lines = subtotal | tax is added |
  | `included` | lines = subtotal | tax is not added |
  | `lines_include_tax` | lines = subtotal + tax | tax is added to the subtotal |
  | `lines_include_tax_and_service` | lines = subtotal + tax + service charge | tax and service charge are added to the subtotal |

  Without a subtotal, C adds only what the line prices do not already include. The treatment that matched is recorded. When tax drops out of the equation (`included`, or lines that include it with no subtotal), the tax Amount is marked unverified.
- The total is always the printed value. It is never replaced by a calculated one.

**Rule Results:**

| Result | Meaning | Example |
| --- | --- | --- |
| `pass` | Math done, numbers agree | `2 x 12 = 24` |
| `fail` | Math done, numbers disagree | `3 x 12 = 36`, line says 24 |
| `not_applicable` | The receipt does not print what the rule needs | Line says only `Coffee 24` |
| `uncheckable` | Printed but Unreadable or Not Extracted, or blocked by an earlier failure | Unit price is smudged |

- A receipt-level Line Rule result is `fail` if any line fails, otherwise `uncheckable` if any line is uncheckable. Lines where it does not apply are ignored.
- With no printed subtotal, a Line Rule failure makes the Total Rule `uncheckable`.
- With a printed subtotal but no Line Items, the Subtotal Rule is `uncheckable` *(added on 2026-12-25, approved by the group on 2026-12-26, see [Additions](#additions-of-2026-12-25))*.
- With neither of them printed, the Total Rule is `not_applicable` *(added on 2026-12-25, approved by the group on 2026-12-26, see [Additions](#additions-of-2026-12-25))*.
- A quantity or unit price is never inferred.

**Empty Fields:** Not Printed counts as 0, including a line amount. Unreadable and Not Extracted make the rule that needs them `uncheckable`. A missing total is never 0; the Total Rule is `uncheckable`.

**Arithmetic outcome**, after repair (ADR 3) has been tried:

```
C does not pass                          -> Needs Review
B fails or is uncheckable                -> Needs Review
A line amount is Unreadable or Not Extracted,
  except on a Voided Line Item           -> Needs Review
A fails                                  -> Needs Review
Otherwise                                -> Auto-posted
```

| A | B | C | Outcome |
| --- | --- | --- | --- |
| Pass | Pass | Pass | Auto-posted |
| Pass or not applicable | Not applicable | Pass | Auto-posted |
| Not applicable | Pass | Pass | Auto-posted |
| Only quantity or unit price Unreadable; line amount clearly read | Pass or not applicable | Pass | Auto-posted |
| Fail | Any | Any | Needs Review |
| Any | Fail | Any | Needs Review |
| Line amount Unreadable or Not Extracted, except on a Voided Line Item | Uncheckable or not applicable | Any | Needs Review |
| Any | Subtotal Unreadable | Any | Needs Review |
| Any | Any | Fail, uncheckable or not applicable | Needs Review |

The exception for a Voided Line Item (POL-04) was added on 2026-12-25 and approved by the group on 2026-12-26, see [Additions](#additions-of-2026-12-25).

Arithmetic is one part of the Posting Policy, whose full list of conditions is AP-1 to AP-8 in the glossary. A Receipt with an invalid schema or a Duplicate Needs Review. A missing date does not change the outcome (ADR 4), currency follows ADR 6 and categories follow ADR 8. The Posting Policy only decides; the Receipt Status changes in the same atomic write as the posting Ledger Entry (INV-9). Every Receipt that is not Auto-posted carries at least one review reason.

## Additions of 2026-12-25

**Status:** approved by the group in the group chat on 2026-12-26 ([#17](https://github.com/tevel-schlez/ReceiptLens/issues/17)).

Shay decided these four points on 2026-12-25. They were not part of the group decision of 2026-12-05. The code and the requirements follow them.

| # | Case | Decision | Reason and effect | Approved by the group |
| --- | --- | --- | --- | --- |
| 1 | The calculated line amount has a fraction, such as 0,335 x 10.050 = 3366.75 | It is rounded half up to the decimal places of the currency, and then compared exactly. There is no added Tolerance (VAL-10) | It uses the 0 decimal places of IDR (ADR 6). In `dev` it changes one Line Rule result, and no further receipt passes | 2026-12-26 |
| 2 | The receipt prints a subtotal but no Line Items | The Subtotal Rule gives `uncheckable`, so the Receipt Needs Review with `arithmetic_uncheckable` (VAL-11) | A subtotal and a total that agree are not enough for Auto-posting. All 600 `dev` receipts have Line Items, so no result there changes | 2026-12-26 |
| 3 | The receipt prints neither a subtotal nor Line Items | The Total Rule gives `not_applicable`, so the Receipt Needs Review with the new reason `arithmetic_not_applicable` (VAL-12, POL-04). It stays `uncheckable` when the total is missing, or when another value it needs is Unreadable or Not Extracted | It follows the general wording of VAL-07. No result of the 600 `dev` receipts changes, for the same reason | 2026-12-26 |
| 4 | The line amount of a Voided Line Item is Unreadable or Not Extracted | It does not send the Receipt to Needs Review (POL-04) | The Subtotal Rule and the Total Rule already leave this line out, so its amount changes neither of them. The Line Rule still checks the line | 2026-12-26 |

- **Overrule** (number 3): *The agent proposed `uncheckable`; Shay chose `not_applicable` because, when neither a subtotal nor Line Items are printed, the Total Rule has no applicable comparison to perform.*
- **Rule Result and outcome:** `not_applicable` says only that there is nothing to compare, even when a total is printed. With this result the Receipt is not eligible for Auto-posted: it Needs Review (POL-04), and no repair starts (REP-01).

## Alternatives

| Option | Why not preferred |
| --- | --- |
| Use the brief's formula unchanged | Passes only 53 of 100 correctly labelled receipts |
| Accept only lines = subtotal in B (our earlier version) | Rejects receipts whose line prices include tax: 2 of the 67 with a subtotal *(corrected on 2026-12-25, before: 8 of 66)* |
| Require printed evidence of Tax Treatment | More review; depends on reading the indicator |
| Tolerance of 1 (team documents, Q2) | Adds 2 of 100 receipts on the measured rules; every relaxation also admits more wrong Extractions |
| Treat a rule that cannot be evaluated as violated (team documents) | Rejects normal receipts that print no unit price or subtotal |
| A third outcome, Provisionally Posted: posted and also in the Review Queue (earlier version of this ADR) | Not adopted 2026-12-05: the brief has two routes; Auto-post Precision should count only receipts no human looked at; and rejecting a posted Receipt would need a standalone reversal ([domain-model.md §8](../domain-model.md)) |

## Consequences

- The Review Queue is larger than with a third outcome. In exchange, Auto-post Precision counts only receipts no human looked at.
- C can be weak evidence. With no tax or charges, it only compares subtotal with total.
- Each accepted Tax Treatment gives a wrong Extraction another way to pass. Report precision per treatment.
- The model chooses between Not Printed and Unreadable. Calling a smudged subtotal "not printed" can turn Needs Review into Auto-posted, so smudged-subtotal images belong in the evaluation.
- One Unreadable or Not Extracted line amount, except on a Voided Line Item, blocks posting even if subtotal and total agree.

## Measurement

Measured on 2026-12-05 by extending [cord_contract_check.py](../analysis/cord_contract_check.py) over the labels of the 100 CORD v2 dev receipts (task 1.1, [domain-model.md §10](../domain-model.md)): 90 pass exactly, 8 fail and 2 have no total. A tolerance of 1 would pass 92; the 2 extra receipts miss by 1 rupiah because of rounding, without printing a rounding line. The line price of receipt 2 of `dev_validation` includes tax, and the line prices of receipt 13 do not *(corrected on 2026-12-25, before: both split a tax-inclusive price)*. The group chose exact comparison.

## Open points

- A line discount printed *after* the line amount (2 of 100 receipts) and a Sub-item that repeats its parent's price (1 of 100) make a rule fail. Of the two with the discount, receipt 8 of `dev_validation` fails A and B, and receipt 55 prints no subtotal and fails C. The receipt with the Sub-item fails B *(corrected on 2026-12-26, before: all three fail B)*. Agreed 2026-12-05: such receipts Need Review; the Line Rule and Subtotal Rule may later be extended for line discounts.
- Zero tolerance interacts with conflict 9: if rupiah Amounts are rounded to whole rupiah, a value such as `Rp 5272.73` can cause a difference of 1. Accepted in ADR 6 (2026-12-25).
- A zero or negative printed total Needs Review with `total_out_of_range` (VAL-05, AP-7).

## Effect on other ADRs

Without Provisionally Posted, an ADR 3 repair classified `one_rule` or `several_fields` Needs Review with `repaired_amount`, inconsistent separators (ADR 6) Need Review with `inconsistent_separators`, and a Receipt with no valid category (ADR 8) Needs Review with `no_category`.
