# M1 Architecture Decision Records

| Field | Value |
| --- | --- |
| Date | 2026-12-02 |
| Proposed by | Roni |
| Deciders | Whole team |

`Decided` and `Not adopted` are group decisions of 2026-12-05 ([journal.md](../journal.md)). `Accepted` means the group agreed, on the date given, to the decisions that the ADR lists as group decisions. The ADR can also hold decisions that one member made, and it marks them as individual. `Proposed` means Roni's preferred option, waiting for a team decision. `Pending` means not decided.

**Ownership:** Tevel owns the final ADR files ([#2](https://github.com/tevel-schlez/ReceiptLens/issues/2)), agreed between Roni and Tevel on 2026-12-04. This file is input to them: once the team decides an ADR, it moves into Tevel's ADR files and is removed from here (task 1.7).

Terms follow [glossary.md](../glossary.md). The "brief" is the [ReceiptLens project description](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm).

## Summary

| ADR | Topic | Status | Likely to change? |
| --- | --- | --- | --- |
| [1](#adr-1-ledger-entries-and-category-allocations) | Ledger Entries and Category Allocations | **Not adopted** (2026-12-05) | |
| [2](#adr-2-arithmetic-rules-and-posting-outcomes) | Arithmetic rules and posting outcomes | **Accepted** (2026-12-26): the rules were decided on 2026-12-05, and the group then approved the four additions | |
| [3](#adr-3-repairing-a-failed-receipt) | Repairing a failed receipt | **Accepted** (2026-12-26) | |
| [4](#adr-4-missing-or-invalid-dates) | Missing or invalid dates | **Accepted** (2026-12-26); its settings are Shay's individual decisions | |
| [5](#adr-5-who-can-confirm-a-receipt) | Who can confirm a receipt | **Accepted** (2026-12-26) | |
| [6](#adr-6-currency-and-amount-normalisation) | Currency and amount normalisation | **Accepted** (2026-12-25); its settings are Shay's individual decisions | |
| [7](#adr-7-dataset-split-and-thresholds) | Dataset split and thresholds | **Accepted** (2026-12-26, [standalone ADR](dataset-split-and-thresholds.md)); the thresholds stay drafts until they are frozen | **Yes** |
| [8](#adr-8-expense-categories) | Expense Categories | **Decided** (2026-12-05; list fixed 2026-12-06) | |
| [9-16](#adrs-9-16-pending) | Design-stage topics | Pending, except ADR 12 (**Accepted**, 2026-12-26), the queue part of ADR 11 (**Accepted**, 2026-12-04) and the Python part of ADR 16 (**Accepted**, 2026-12-26) | **12: yes** |

### Posting outcomes

| Outcome | Ledger | Review Queue |
| --- | --- | --- |
| **Auto-posted** | Posted | No |
| **Needs Review** | Not posted until a Reviewer confirms | Yes |

A Receipt is Auto-posted only if every Auto-posted condition holds (AP-1 to AP-8 in the glossary's [Auto-posted](../glossary.md#auto-posted) entry). Otherwise it Needs Review and carries every reason that applies. There is no third outcome (group decision 2026-12-05).

### Conflicts with the team documents

These compare the ADRs with [glossary.md](../glossary.md), [domain-model.md](../domain-model.md) and [AGENTS.md](../../AGENTS.md). Existing entries in those files have not been changed. The last column is what the preliminary specs use until the team decides.

| # | Topic | Team documents | These ADRs | Preliminary specs use |
| --- | --- | --- | --- | --- |
| 1 | Outcomes | Auto-posted or Needs Review; the Review Queue holds only unposted receipts | Adds Provisionally Posted (ADR 2) | **Decided:** team documents |
| 2 | Changing a posted receipt | Correction: reversal and new posting; updating an entry is banned | Amendment (leaning for ADR 12) | **Decided:** team documents |
| 3 | Category | One per Receipt | Per Line Item, as Category Allocations (ADR 1) | **Decided:** team documents |
| 4 | Rules | INV-1 and INV-2; a rule that cannot be evaluated counts as violated | Adds the Line Rule and four Rule Results (ADR 2) | **Decided:** ADR |
| 5 | Tolerance | 1 rupiah (Q2) | Zero (ADR 2) | **Decided:** ADR |
| 6 | Repair | Re-prompt names the rule and shows the numbers | Re-prompt withholds the target; Blind Extractions as an extra, separately measured step; repairs classified by evidence (ADR 3) | **Decided:** ADR |
| 7 | Missing date | Not an Auto-posted condition; export falls back to `posted_at` (Q5) | Not a condition either; the posting is Undated instead of using `posted_at` (ADR 4) | **Decided:** ADR |
| 8 | Reviewer | No user accounts; `posted_by` is system or reviewer | An individual user account for each Reviewer, and Reviewer actions only in the GUI (ADR 5) | **Decided:** ADR |
| 9 | Amounts | Integers in the smallest unit | Previously exact decimals | **Decided:** team documents |

Rows 1, 3, 4 and 5 were decided by the group on 2026-12-05 ([journal.md](../journal.md)). The glossary and domain model follow them ([PR #8](https://github.com/tevel-schlez/ReceiptLens/pull/8), merged through [PR #9](https://github.com/tevel-schlez/ReceiptLens/pull/9)). Row 9 is part of ADR 6, accepted on 2026-12-25. Rows 2, 6, 7 and 8 were decided with ADR 12, ADR 3, ADR 4 and ADR 5, accepted on 2026-12-26.

### Evidence and its limits

- CORD's published labels contain no merchant or date, so neither can be scored on CORD.
- [domain-model.md §10](../domain-model.md) measured the labels of the 100 CORD validation receipts:
  - The brief's rules pass 53 of 100.
  - The domain model's refined rules pass 88 exactly and 90 with a tolerance of 1.
  - 33 of 100 have no subtotal.
  - 67 of 100 have a subtotal. On 6 of them the line amounts do not add up to it, and on 2 of those 6 the reason is that line prices include tax. *(Corrected on 2026-12-25. This line used to say that 8 of 66 receipts fail only because of tax-inclusive line prices; see the [improvement log, E9](../improvement-log.md).)*
  - 6 have a discount.
- **The ADR 2 rules were measured on 2026-12-05** (task 1.1, [domain-model.md §10](../domain-model.md)): 90 of 100 pass exactly, 8 fail and 2 have no total. A tolerance of 1 would pass 92. Other numeric values in this file are starting points.

---

## ADR 1: Ledger Entries and Category Allocations

**Status:** **Not adopted** (group decision 2026-12-05, conflict 3)

> The group chose one Expense Category per Receipt (ADR 8), so a posting is never split and Category Allocations do not exist. The parts that do not depend on the split stay in force through the domain model: one Ledger, at most one active posting per Receipt (INV-7), and Line Items kept as evidence. The proposal is kept below as the record of what was considered.

### Context

A Receipt may contain purchases from several categories. We need to decide what one Ledger Entry represents and which numbers count as posted.

### Decision

- The project has **one Ledger**.
- A Receipt has **at most one active `posting` Ledger Entry** (INV-7). Its Line Items are kept as evidence.
- A posting has one or more **Category Allocations**, which must add up exactly to its total.
- AI assigns an Expense Category to each Line Item. Deterministic code computes the Amounts:

  ```
  allocation(category) = total x (category's line amounts / all line amounts)
  ```

- **Posted numbers** are the total and the allocation Amounts. Primary Auto-post Precision requires the total and every line amount used in the split to match their labels.

Example: line items are food 60 and office 40, and 10 tax is added. The total of 110 is split into food 66 and office 44.

### Alternatives

| Option | Why not preferred |
| --- | --- |
| One entry per Line Item | Harder to reverse; shared tax and discounts have no natural entry |
| One category per Receipt (current domain model) | Cannot represent mixed purchases |
| Several ledgers (for example, personal and business) | Needs access rules and linked reversals; the brief does not ask for it |

### Consequences

- The split is the same whether tax is included in prices or added to them.
- The split is approximate when items are taxed at different rates or some are exempt.
- Categories must be labelled per Line Item, which is more work.
- Arithmetic Validation cannot detect a wrong category.

### Open points

- Who receives the leftover rounding unit? Suggestion: largest remainder, with ties broken by category order.
- A Receipt that prints no Line Items: suggestion is one category for the whole Receipt.
- The brief says "an expense category". Confirm with course staff that per-item categories are acceptable.

### Outcome

The group chose the alternative "one category per Receipt". This removes Category Allocations and simplifies ADRs 2 and 8. Auto-post Precision compares the total and the Expense Category with their labels. The reasons are in [domain-model.md §8](../domain-model.md): splitting a total means sharing out tax, service charge and discounts, which is extra deterministic code and a source of rounding errors, and the team labels one category per Receipt.

---

## ADR 2: Arithmetic rules and posting outcomes

**Status:** **Accepted** (2026-12-26). The group decided the rules on 2026-12-05 (conflicts 1, 4, 5), and approved the four [additions of 2026-12-25](#additions-of-2026-12-25) in the group chat on 2026-12-26.

> Decided by the whole team on 2026-12-05 ([journal.md](../journal.md)): the rules and Rule Results below, exact comparison (Tolerance 0), and **two outcomes**, Auto-posted and Needs Review. The third outcome this ADR first proposed, Provisionally Posted, was not adopted. The conditions that led to it are Needs Review reasons (`line_rule_failed`, `repaired_amount`, `inconsistent_separators`, `no_category`). The rules were measured before the decision (Measurement, below).

### Context

The brief promises that every posted number satisfies the receipt's arithmetic or was confirmed by a human. Its formula (line items = subtotal; subtotal + tax + service = total) rejects nearly half of correctly labelled CORD validation receipts.

### Decision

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

### Additions of 2026-12-25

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

### Alternatives

| Option | Why not preferred |
| --- | --- |
| Use the brief's formula unchanged | Passes only 53 of 100 correctly labelled receipts |
| Accept only lines = subtotal in B (our earlier version) | Rejects receipts whose line prices include tax: 2 of the 67 with a subtotal *(corrected on 2026-12-25, before: 8 of 66)* |
| Require printed evidence of Tax Treatment | More review; depends on reading the indicator |
| Tolerance of 1 (team documents, Q2) | Adds 2 of 100 receipts on the measured rules; every relaxation also admits more wrong Extractions |
| Treat a rule that cannot be evaluated as violated (team documents) | Rejects normal receipts that print no unit price or subtotal |
| A third outcome, Provisionally Posted: posted and also in the Review Queue (earlier version of this ADR) | Not adopted 2026-12-05: the brief has two routes; Auto-post Precision should count only receipts no human looked at; and rejecting a posted Receipt would need a standalone reversal ([domain-model.md §8](../domain-model.md)) |

### Consequences

- The Review Queue is larger than with a third outcome. In exchange, Auto-post Precision counts only receipts no human looked at.
- C can be weak evidence. With no tax or charges, it only compares subtotal with total.
- Each accepted Tax Treatment gives a wrong Extraction another way to pass. Report precision per treatment.
- The model chooses between Not Printed and Unreadable. Calling a smudged subtotal "not printed" can turn Needs Review into Auto-posted, so smudged-subtotal images belong in the evaluation.
- One Unreadable or Not Extracted line amount, except on a Voided Line Item, blocks posting even if subtotal and total agree.

### Measurement

Measured on 2026-12-05 by extending [cord_contract_check.py](../analysis/cord_contract_check.py) over the labels of the 100 CORD v2 dev receipts (task 1.1, [domain-model.md §10](../domain-model.md)): 90 pass exactly, 8 fail and 2 have no total. A tolerance of 1 would pass 92; the 2 extra receipts miss by 1 rupiah because of rounding, without printing a rounding line. The line price of receipt 2 of `dev_validation` includes tax, and the line prices of receipt 13 do not *(corrected on 2026-12-25, before: both split a tax-inclusive price)*. The group chose exact comparison.

### Open points

- A line discount printed *after* the line amount (2 of 100 receipts) and a Sub-item that repeats its parent's price (1 of 100) make a rule fail. Of the two with the discount, receipt 8 of `dev_validation` fails A and B, and receipt 55 prints no subtotal and fails C. The receipt with the Sub-item fails B *(corrected on 2026-12-26, before: all three fail B)*. Agreed 2026-12-05: such receipts Need Review; the Line Rule and Subtotal Rule may later be extended for line discounts.
- Zero tolerance interacts with conflict 9: if rupiah Amounts are rounded to whole rupiah, a value such as `Rp 5272.73` can cause a difference of 1. Accepted in ADR 6 (2026-12-25).
- A zero or negative printed total Needs Review with `total_out_of_range` (VAL-05, AP-7).

### Effect on other ADRs

Without Provisionally Posted, an ADR 3 repair classified `one_rule` or `several_fields` Needs Review with `repaired_amount`, inconsistent separators (ADR 6) Need Review with `inconsistent_separators`, and a Receipt with no valid category (ADR 8) Needs Review with `no_category`.

---

## ADR 3: Repairing a failed receipt

**Status:** **Accepted** (2026-12-26; conflict 6). The group approved this ADR, so Blind Extractions are adopted as an additional step that can be switched off. How a Repair Classification affects posting was already decided (group decision 2026-12-05): only `non_posted_field` and `two_rules` can be Auto-posted (AP-8).

### Context

The brief asks for a bounded Repair Loop and a measurement of its value and cost. A model told which rule failed may invent a number that satisfies it.

### Decision

The brief's Repair Loop is the **Repair Attempt** (step 3). Blind Extractions (steps 1 and 2) are an additional step, measured as a separate experiment. Blind Extractions and Repair Attempts consume one shared Repair Limit per Receipt; the first Extraction is outside it, and redelivery does not reset it (decided in the [asynchronous receipt processing ADR](asynchronous-receipt-processing.md#6-repair-limit-across-delivery-attempts)). Either step can be switched off.

1. If configured, run **Blind Extractions**: extract the image again **without** telling the model what failed.
2. Deterministic code looks for exactly one single-Field change, using Candidate Values seen in enough Extractions, that makes all rules needed for posting pass.
3. If none is found, make a **Repair Attempt**: re-prompt with the violated rule, or the Unreadable Field. The prompt does not state the number that would make the rule pass. The request types, and which calls count against the Repair Limit, are in the [Shared Extractor Interface ADR](shared-extractor-interface.md) (Accepted).
4. If it is still unresolved at the Repair Limit, ADR 2 outcomes apply.

A repair is classified by the **evidence** for what it changed, whichever step produced the new value. The step is recorded as the **repair source** (`blind_extraction` or `repair_attempt`) and does not change the outcome. This keeps the hook measurable: a Repair Attempt can lead to an Auto-posted Receipt, and its precision is reported per source.

| Classification | What the repair changed | Outcome if the needed rules pass |
| --- | --- | --- |
| `non_posted_field` | Only quantity or unit price; B and C unchanged | Auto-posted |
| `two_rules` | One Amount, satisfying two independent rules | Auto-posted |
| `one_rule` | One Amount, satisfying one rule | Needs Review (`repaired_amount`) |
| `several_fields` | More than one Amount | Needs Review (`repaired_amount`) |
| `risky` | Total changed, line removed, or Field became Not Printed | Needs Review |

Several possible single-Field changes from Blind Extractions are never applied; repair continues with a Repair Attempt.

Independent rules available per Field:

| Field | Rules |
| --- | --- |
| Line amount | A (if it applies) and B, or C if no subtotal |
| Subtotal | B and C |
| Tax, service charge, discount, other charge | C (tax and service charge also take part in B for some treatments, which is not counted as independent) |
| Total | C |

- A Candidate Value must have been read from the image. A value that was only calculated may be shown to a Reviewer but is never applied.
- The number of Candidate Values is capped.
- Deterministic code finds what changed; the model is not asked.
- Every Extraction is stored with model, prompt version, tokens and cost.
- Repair can be switched off for measurement.

Starting value to tune on `dev`: a Candidate Value must appear in at least 2 Extractions. The Repair Limit value and the rule for switching from Blind Extractions to Repair Attempts are open (ADR 10).

### Alternatives

| Option | Why not preferred |
| --- | --- |
| Re-prompt only, showing the numbers (team documents) | The model can fit its answer to the rule |
| Never post a repaired Receipt automatically | More review, even for well-supported repairs |
| Every Repair Attempt value is Provisionally Posted (earlier draft) | No repaired Receipt can be Auto-posted in the "Repair Attempts only" arm, so the hook cannot be answered (PR #6 review) |
| Treat every repaired Receipt as normal | Numbers may be fitted to the rule |
| Use model confidence of 0.7 or higher | A second choice cannot exceed 0.5 if scores sum to 1; self-reported scores are unreliable and not available from every provider |

### Consequences

- Extra model calls, but only for receipts that fail a rule.
- Blind Extractions can share the same mistake, so agreement alone never approves a fix.
- Compare four arms: no repair, Repair Attempts only (the brief's Repair Loop), Blind Extractions only, and both steps.
- A Repair Attempt may fit its answer to the named rule. The withheld target and the two-rule requirement limit this, and precision per repair source measures it.
- Report precision per row. A row may move between Auto-posted and Needs Review only against a threshold written before seeing the results.

### Open points

- The Repair Limit value and the rule for switching from Blind Extractions to Repair Attempts (ADR 10). The shared limit itself is decided.

### If the team decides differently

A loop that only re-prompts switches Blind Extractions off. It is already measured as the "Repair Attempts only" arm, so no requirement changes.

---

## ADR 4: Missing or invalid dates

**Status:** **Accepted** (2026-12-26; conflict 7). The group approved this ADR. Two-digit years were already decided (the group agreed in the group chat, 2026-12-25): the century is not inferred, and the date is Unreadable. The day and month order and the maximum receipt age are Shay's individual decisions, not group decisions.

### Context

Ledger queries and exports are monthly, but a Receipt may have no readable date. No arithmetic rule covers dates.

### Decision

The date is **not** a posting condition, as in the team documents. It never changes the outcome.

| Date on the receipt | Outcome, if everything else allows Auto-posted |
| --- | --- |
| One valid date | Auto-posted |
| Not Printed, Unreadable or Not Extracted | Auto-posted, Undated |
| Invalid, in the future, or older than a configured limit | Auto-posted, Undated |
| Could be day/month or month/day, such as 03/04 | Use the configured order |
| Two-digit year, such as 25/5/23 *(group agreement, 2026-12-25)* | Auto-posted, Undated: the century is not inferred, so the date is Unreadable and gives `missing_date` |

- An Undated posting belongs to no month. Monthly reports and exports leave it out but show the number of Undated postings and their total, and Undated postings are listed for a Reviewer.
- A Reviewer adds the date later with a Correction.
- Every decision record says whether a valid date was found. `missing_date` is a review reason only when the Receipt Needs Review for another reason. It never sends a Receipt to Needs Review by itself (POL-07).
- The accepted date formats stay as the Core reads them now, in `normalise_date`. A date printed in any other format is not a valid date, so the posting is Undated.
- AI copies the date as printed. Deterministic code converts it.
- CORD v2 has no date labels. Because the date does not affect the outcome, Auto-post Coverage and Auto-post Precision on CORD do not depend on a field that cannot be measured there.

### Alternatives

| Option | Why not preferred |
| --- | --- |
| Needs Review | Fills the blocking queue |
| Provisionally Posted, Undated (earlier draft) | Auto-post Coverage would depend on dates, which CORD cannot score (PR #6 review) |
| Use the posting date (team documents, Q5) | Can silently put the expense in the wrong month |

### Consequences

- Only the reporting differs from the team documents: Undated instead of the posting date. That is what conflict 7 now covers.
- An Undated Auto-posted Receipt never reaches the Review Queue. The Undated list is the only way it gets a date.
- Monthly reports are incomplete until Undated postings are resolved.
- A plausible but misread date will be Auto-posted. The same risk applies to an ambiguous date.
- Date accuracy needs its own measurement on SROIE.

### Day and month order

**Status:** Shay's decision of 2026-12-25, not a group decision. It is a configurable setting.

An ambiguous numeric date is read **day first** (DD/MM/YYYY): `03/04/2027` is 3 April 2027. A date that is valid in only one order, such as `04/25/2027`, is read in that order.

- **Regional assumption:** receipts from Indonesia and Israel, the countries of our two supported currencies, normally print the day first.
- **Limitation:** an ambiguous date on a US-style receipt may be read incorrectly. The posting could then be in the wrong month, and usually no rule notices it.
- **Not validated:** the available CORD data does not validate this choice. It has no date labels, and the saved OCR text of the 100 `dev_validation` photos has no readable numeric date.

### Maximum receipt age

**Status:** Shay's decision of 2026-12-25, not a group decision. It is a configurable setting.

The limit is **365 days**. A date exactly 365 days before the upload is kept, and an older one is not a valid date, so the posting is Undated. The age never sends a Receipt to Needs Review by itself.

- **Known limitation:** a Receipt uploaded on the day of purchase, whose year is misread as exactly one year earlier, may pass the check, because the misread date is then 365 days old. The posting would be in the wrong year, and no rule notices it. This is an accepted trade-off, so that a Receipt that is exactly 365 days old keeps its date. A limit of 364 days would always catch this error, but would make such a Receipt Undated.
- **Overrule:** *The agent proposed 364 days, because it always catches that misreading; Shay chose 365 because a Receipt that is exactly 365 days old should keep its date.*
- **How far it goes:** for the upload days of 2025 to 2028, the misread date passes on 1,095 of 1,461 days. On the others a 29 February lies in between, or the misread date does not exist. The same misreading is always caught when the Receipt is uploaded one or more days after the purchase.
- **Leap years:** 365 days is one year only without a 29 February in between. A Receipt of 1 March 2027 that is uploaded on 1 March 2028 is 366 days old, so it is Undated.

The initial values of this setting and of the day and month order are in `INITIAL_SETTINGS` in `services/core/src/receiptlens_core/receipt_checks.py`, with those of ADR 6.

### Open points

None of the settings is open.

### If the team decides differently

Using Needs Review removes the Undated state from the Ledger and reports, and makes CORD coverage depend on dates again. Using `posted_at` removes the Undated state and the Undated list.

---

## ADR 5: Who can confirm a receipt

**Status:** **Accepted** (2026-12-26; conflict 8). The group approved this ADR in the group chat. *Who decided what* shows where each point came from, and which points the group had already approved before.

### Context

The promise of ReceiptLens depends on confirmation by a human. An Agent with shell access could run a confirm command, whether because it is trying to be helpful or because text on a receipt influenced it. The history would then say that a Reviewer confirmed the Receipt when nobody looked.

The earlier text of this ADR let a Reviewer confirm from the CLI with a secret typed at that moment. An Agent on the same machine could obtain that secret.

### Decision

1. **Several Reviewers.** Each Reviewer has an individual user account with Reviewer permission. There is no shared account. All human users currently have Reviewer permission.
2. **Only in the GUI.** Confirming, rejecting and applying a Correction are possible only in the GUI. The CLI and MCP do not offer these actions.
3. **A login is enough.** The Reviewer logs in to the GUI. An authenticated Reviewer session is sufficient, without entering the password again for each action.
4. **Checked in the application layer.** The application layer checks the Reviewer on every request. The GUI alone is not the protection.
5. **Corrections.** A Reviewer can apply their own Corrections. An Agent can only make a Proposed Correction. It cannot apply or approve one.
6. **Rejection.** A rejected Receipt gets the status `rejected`. The reason for the rejection is required and is kept in the Receipt's history. **Not in the requirements yet:** the current REV-06 does not require this reason.
7. **Confirmation.** A confirmed Receipt is recorded as the existing requirements say (REV-05, LED-03).

| Action | Agent (CLI or MCP) | Reviewer |
| --- | --- | --- |
| Upload, read, query, list the Review Queue | Yes | Yes |
| Make a Proposed Correction, with dry-run | Yes, never applied automatically | Yes |
| `post_to_ledger` | Runs the Posting Policy only. A Receipt that Needs Review returns a structured error (LED-02) | Posts a Receipt that Needs Review only by confirming it |
| Confirm or reject | **No** | **Only in the GUI** |
| Apply a Correction | **No** | **Only in the GUI** |
| Reverse a posting | **No** | Only through a Correction |

These points of the earlier text stay:

- An Agent's Proposed Correction never leads to automatic posting, even if it passes every rule.
- An Agent cannot reverse a posting. A reversal without a new posting would leave the Receipt with no active posting and no valid status under INV-9.
- Reviewers see the original and the proposed values. There is no bulk confirm.
- Every event records the actor, the interface and the source proposal. For a Reviewer, the actor is their own account.

**How an Agent resolves a mismatch.** The course brief asks an Agent to find mismatched receipts "and resolve them". Here, the Agent does this by making a Proposed Correction, and a Reviewer applies it. This is our reading of the brief. Course staff have not confirmed it.

### Who decided what

The group approved the points in this table, except those already in the requirements. The points kept from the earlier text were not part of those approvals. The group approved them with the whole ADR on 2026-12-26.

| Point | Where it came from | Group |
| --- | --- | --- |
| 1: several Reviewers with individual accounts, no shared account | Proposed by Shay | Agreed before the other points. The date is not recorded |
| 1: all human users currently have Reviewer permission | Shay's decision | Approved on 2026-12-25 |
| 2: only in the GUI | Shay's decision | Approved on 2026-12-25 |
| 3: a login is enough | Shay's decision | Approved on 2026-12-25 |
| 4: the check in the application layer | Shay's decision, with the explicit agreement of Tevel and Roni | Approved on 2026-12-25 |
| 5: Reviewers apply their own Corrections, and Agents only propose | Shay's decision, with the explicit agreement of Tevel and Roni | Approved on 2026-12-25 |
| How an Agent resolves a mismatch | Shay's decision | Approved on 2026-12-25 |
| 6: a required reason for a rejection, kept in the history | Shay's decision | Approved on 2026-12-25 |
| The condition for switching | Suggested by the coding agent at Shay's request, and accepted by Shay | Approved on 2026-12-25 |
| 6: the status `rejected`, and 7: recording a confirmed Receipt | Already in the requirements (REV-05, REV-06, LED-03) | Not a new decision |

The [journal](../journal.md) has the details.

### Alternatives considered

| Alternative | Why not |
| --- | --- |
| **Reviewer actions in the CLI as well, authenticated for each action** (second-best) | With a typed secret, an Agent could obtain the secret. Shay: "an Agent must never be able to confirm a Receipt." |
| A saved Reviewer token | An Agent on the same machine may read it. |
| The caller states whether it is human | An Agent can make the same statement. |
| One shared Reviewer account | The history would not show which person acted. |
| The password again for each action in the GUI | The group approved that a session is sufficient. The cost is the third limit in the Consequences below. |

### When to switch

Allow Reviewer actions in the CLI as well only when both are true:

1. **Need:** Reviewers have to work somewhere the GUI can't be used, such as a server without browser access, and Receipts stay in the Review Queue because of it.
2. **Safety:** each action needs an approval that an Agent on the same machine can't give or read, such as a hardware key or an approval on another device. A typed password is not enough. The REV-07 tests must show that an Agent is refused even when it has the Reviewer's password.

### Consequences

- "Confirmed by a Reviewer" means "confirmed from the account of a person who is responsible for it".
- The history shows which Reviewer acted, not only that a Reviewer did.
- Reviewers cannot confirm, reject or apply a Correction from the CLI.
- The system needs user accounts and a login in the GUI. SSO and multi-tenancy stay out of scope.
- The earlier text kept the credential mechanism out of the specs. REV-07 now names the GUI and the user account, so a change of this decision also changes the specs.
- **Limits.** This ADR does not protect against:
  1. an Agent that has a Reviewer's login;
  2. an Agent with direct access to the database;
  3. an Agent that controls a browser where a Reviewer is already logged in.
- The application layer can check who the Reviewer is. It cannot prove that a request came from the GUI.

### Open points

- How user accounts are created and removed.
- Whether a posted Receipt can be rejected ([Event-Sourced Ledger ADR](event-sourced-ledger.md#open-questions), question 2).

---

## ADR 6: Currency and amount normalisation

**Status:** **Accepted** (2026-12-25). This covers only the group decisions listed here. It does not mean that the group approved Shay's individual decisions.

- **Group decisions of 2026-12-05:** one currency and consistent separators (AP-6), and a total inside the Plausible Range (AP-7).
- **Group agreement of 2026-12-25, in the group chat:**
  - IDR has 0 decimal places, rounded half up. Shay Hahiashvili had chosen this after the measurement below.
  - Validation stays exact, and the [condition for reconsidering IDR precision](#condition-for-reconsidering-idr-precision) applies.
  - A clearly recognised currency that we do not support Needs Review, and the default is not used.
- **Shay's individual decisions of 2026-12-25, not group decisions:**
  - The [default currency](#default-currency) is IDR.
  - [Ambiguous markers](#meanings-of-ambiguous-markers), such as `$`, `Dollar` or `Peso`, have no configured meaning. They are Unreadable, so the Receipt Needs Review. This is separate from the group's rule for unsupported currencies and was not part of the group agreement.
  - The [Plausible Range bounds](#plausible-range-bounds).
  - The rule for `1071.000`, and the other new rules for [markers without a supported currency](#markers-without-a-supported-currency).

Conflict 9 is resolved in favour of the team documents.

### Context

The brief lists "currency normalisation" as deterministic but does not define it. CORD receipts are Indonesian, and other sources use other currencies.

### Decision

Each posting keeps its own currency, and totals are shown per currency. There is no conversion. An Amount is an integer in the smallest unit plus a currency code, as in the glossary. AI copies amounts as printed, and deterministic code normalises them.

| Printed currency | Outcome |
| --- | --- |
| Clear code, symbol or name of a supported currency | Use it |
| Clearly recognised marker or name of a currency that is not supported, such as `€` or `Swiss Franc` *(group agreement, 2026-12-25)* | Needs Review. The configured default is not used |
| Ambiguous symbol, such as `$` | Use the configured meaning |
| None | Use the configured default, recorded as `default`; may be Auto-posted |
| Two that conflict | Needs Review |

How a marker is recognised, and what happens when it cannot be read, is under [Markers without a supported currency](#markers-without-a-supported-currency).

| Printed amount | Read as | Rule |
| --- | --- | --- |
| `100` | 100 | No separator: taken as printed, never scaled |
| `25.000`, `25,000` or `154 000` | 25000 or 154000 | One separator (dot, comma or space), one to three digits before it and exactly three after it: thousands |
| `1071.000` | Unreadable | More than three digits before a single thousands separator. One of the 600 `dev` receipts prints this; it Needs Review (decided by Shay, 2026-12-25) |
| `1.234.567` | 1234567 | The same separator repeated, always with three digits after it: thousands |
| `25.50` or `25,50` | 25.50 | One dot or comma and one or two digits: decimals |
| `1,234.50` or `1.234,50` | 1234.50 | Two kinds: the last one is the decimal |
| Anything else | Unreadable | ADR 2 applies |

Currency markers and symbols such as `Rp` and `@` are removed first.

**Decimal places.** Each currency has a configured number of decimal places: 0 for IDR and 2 for ILS. A printed amount with more decimals than its currency keeps is rounded to the nearest unit, half up, with integer arithmetic: `Rp 5272.73` becomes 5273. Half up applies to the size of the amount, and the sign is kept: `5272.50` becomes 5273 and `-5272.50` becomes -5273.

This is the rounding of printed amounts (VAL-02). The Line Rule rounds the amount it calculates in the same way (VAL-10): a calculated -2512.5 becomes -2513.

Validation stays exact, with Tolerance 0 (ADR 2).

Shay chose 0 for IDR because only 5 of the 600 `dev` receipts have a meaningful fractional amount, and 2 decimal places improved no validation result. The agent gave both options without a recommendation. Measured on the CORD labels at `ccdaf15`, before the Line Rule rounding of `4b9514c`, with [idr_fraction_check.py](../analysis/idr_fraction_check.py):

| Receipts | 0 decimal places | 2 decimal places |
| --- | --- | --- |
| The 5 with a meaningful fraction | 1 pass, 3 fail, 1 not checkable | the same |
| `dev_validation` (100) | 90 pass, 8 fail, 2 not checkable | the same |

Another 28 receipts have only zero decimals, such as `42000.00`.

**Scale guards.** The arithmetic rules cannot see a scale error: if every amount is read 1,000 times too small, A, B and C still pass.

1. Separators must be consistent across a Receipt, otherwise it Needs Review (`inconsistent_separators`). An amount with no separator is consistent with any.
2. A total outside the configured Plausible Range for its currency Needs Review.

### Alternatives considered

| Option | Why not preferred |
| --- | --- |
| One currency; the rest Needs Review | Cannot handle CORD and SROIE together |
| Convert to one currency | Posts numbers that are not on the receipt and needs exchange rates |
| Exact decimals (our earlier version) | The glossary uses integers, which are also exact |
| 2 decimal places for IDR | Always exact, but improved no result on `dev`; every stored IDR amount would be 100 times larger |
| ILS as the default currency | Shay's intended target market is Indonesia (not a group decision). Shay would choose ILS if the application primarily targeted Israeli stores and receipts ([Default currency](#default-currency)) |

### Consequences

- There is no single total across currencies.
- The default currency may be wrong, and no rule detects it.
- The Plausible Range catches only obvious scale errors.
- Currencies with three decimal places are out of scope.
- With 0 decimal places, two rounded IDR amounts can miss their total by 1 and fail the exact comparison: `100.50 + 100.50 = 201.00` becomes 101 + 101. No `dev` receipt does this.

### Condition for reconsidering IDR precision

Reconsider 2 decimal places for IDR if at least 25% of correctly read IDR Receipts fail validation solely because meaningful fractional amounts were rounded to whole rupiah.

- The share must come from measured evidence.
- OCR and extraction errors do not count as precision failures.
- Moving to 2 decimal places would keep validation exact. It would not introduce a Tolerance.

### Default currency

**Status:** Shay's decision of 2026-12-25, not a group decision.

The default currency is **IDR**. It is a configurable default for a Receipt that prints no currency marker, not a guarantee that every such Receipt is in IDR. The Receipt records the source `default`, so an assumed currency can be told apart from a printed one. Another deployment can configure another supported currency.

- **Reason** (Shay): ReceiptLens targets Indonesia, and its primary receipt dataset is Indonesian.
- **When to switch:** make ILS the default if the target market and the primary receipt dataset change to Israel.

### Meanings of ambiguous markers

**Status:** Shay's decision of 2026-12-25, not a group decision. It is a configurable setting.

No ambiguous marker, such as `$`, `Dollar` or `Peso`, has a configured meaning. It is never silently mapped to one currency: it is Unreadable, no currency is assigned, and the Receipt Needs Review with `arithmetic_uncheckable`. This also holds when a clear marker stands beside it, as in `Rp $`. A recognised currency that we do not support, such as `€` or `US Dollar`, is a different case: it follows the group agreement above and gives `unsupported_currency`.

- **Reason** (Shay): `$` can stand for several currencies, so by itself it should not be relied on to identify one. It is not a central case, because the intended dataset is Indonesian receipts in IDR.

### Plausible Range bounds

**Status:** Shay's decision of 2026-12-25, not a group decision. Both ranges are initial settings and can be configured.

| Currency | Lowest total | Highest total | Basis |
| --- | --- | --- | --- |
| IDR | Rp 1,000 | Rp 5,000,000 | Selected with the open labelled data (`dev`, never `test`) |
| ILS | ₪1 | ₪10,000 | A provisional judgement: we have no ILS evaluation data |

A total equal to a bound is inside the range. The 576 readable labelled totals of the 600 open receipts run from Rp 3,400 to Rp 3,600,000. Three ranges for IDR were compared on them:

| Range for IDR | Correct totals outside it | Caught if read 1,000 times too small | Caught if read 1,000 times too large |
| --- | --- | --- | --- |
| 1,000 to 10,000,000 | 0 | 563 (97.7%) | 557 (96.7%) |
| **1,000 to 5,000,000** | 0 | 563 (97.7%) | 574 (99.7%) |
| 1,000 to 2,000,000 | 3 | 563 (97.7%) | 576 (100%) |

The ranges were compared on the same receipts that were used to choose them, so the shares may be lower on new receipts. No range here catches most errors of a factor of 10.

- **Not validated:** Rp 5,000,000 is Shay's initial estimate of a plausible upper bound. That all 576 readable totals are within it is an observation from the existing labelled data, not proof of the correct upper bound for all Indonesian receipts. The agent had measured these totals and recommended this range before Shay chose it.
- **What a VLM run can show:** a run of the VLM with the rules does not exist yet. It may help evaluate how the range behaves on the available receipts, such as which misread totals it catches. It cannot establish the highest valid total for the entire target market.
- **When to revise:** if new evidence shows that the bound is too restrictive, especially independent valid Indonesian receipts with higher totals.

The default currency, the meanings of ambiguous markers and these ranges are in `INITIAL_SETTINGS` in `services/core/src/receiptlens_core/receipt_checks.py`.

### Markers without a supported currency

**Status:** The group agreed on the second row below in the group chat on 2026-12-25: such a Receipt Needs Review, and the default is not used. The other new rules in this section, and the reason name `unsupported_currency`, are Shay's decisions of 2026-12-25. The group has not confirmed them.

The default is used only when no marker is printed:

| Printed currency | Outcome |
| --- | --- |
| Recognised marker of a supported currency | Use it |
| Recognised marker of a currency that is not supported, such as `€`, `£`, `USD`, `Euro` or `Swiss Franc` *(group agreement)* | Needs Review with the reason `unsupported_currency` |
| A marker that cannot be read, a damaged currency name such as `Eurc`, or text that is not a recognised marker, such as `xyz` | The marker is Unreadable, and no currency is assigned. Needs Review with the existing reason `arithmetic_uncheckable` |
| Marker Not Extracted, and none beside an amount | No currency is assigned: Not Extracted does not show that no marker is printed |
| Marker Not Printed, and none beside an amount | Use the configured default, recorded as `default`; may be Auto-posted |

- **Supported** means that the number of decimal places is configured: IDR and ILS.
- **Recognised** means that the marker is in an explicit list, which separates real currencies from OCR noise. For every currency of [ISO 4217](https://www.six-group.com/en/products-services/financial-information/market-reference-data/data-standards.html) (list of 2026-09-17, without funds, metals and test codes) it holds the code and the official name, such as `Swiss Franc` and `Pa'anga`. It also holds `Rp`, `NIS`, `₪`, `€` and `£`, the usual names of the shekel (also `שקל` and `ש"ח`), and a name without its country when only one current currency has it, such as `Lira`. Being in the list does not make a currency supported.
- **Not in the list:** `Gold`, `Mark` and `Sum` alone. They are ordinary words, and only `Zimbabwe Gold`, `Convertible Mark` and `Uzbekistan Sum` are official names. Historical currencies are not in the list either. `Bolívar Soberano` is the official name of two currencies (VED and VES), so it is Unreadable without a configured meaning.
- **Marker position.** Beside an amount, a currency name or a word of two or three letters directly before or after the number counts as a currency marker, so `xyz 5.000` gives an Unreadable marker. So does one letter directly before the number, such as `R 5.000`. Other longer words (`TOTAL`), one letter after a number (`5.000 T`), `x` and a short list of labels, tax codes and units (`TAX`, `PPN`, `PCS`) do not count. A currency symbol, or a marker of a supported currency, counts anywhere in the amount text. In the open `dev_train` labels, 53 of 2,999 printed amounts have letters or symbols: 50 print `Rp`, 2 print `x` and 1 prints the tax label `Pb1`.
- **Damaged names** (Shay's decision of 2026-12-25, not a group decision). Text in the marker position that looks like a damaged currency name, such as `Eurc`, is an Unreadable marker, so the Receipt Needs Review. The system never guesses or corrects the currency. The default is used only when the marker is really Not Printed.
  - The code looks for one wrong, missing or extra letter in `Euro` or in a currency name of five letters or more. The word must stand where a currency name stands: directly beside the number, with at most three words before it, such as `Swiss Frane`.
  - Other short names are left out, because ordinary words are too close to them: `ROTI` to Loti, `KING` to Kina, `DEAL` to Real. `ROUND` (Pound) and `ROYAL` (Riyal) are the only exceptions, because receipts in `dev_train` print them.
  - False negatives: on 289 synthetic damaged names (drawn, blurred and read with Tesseract) that were not used to choose the rule, the default was used for 156 (54%) before and 57 (20%) after. Not found are damaged short names (`Bamt`), two wrong letters, damaged Hebrew names, and damaged names that became `ROUND` or `ROYAL`.
  - False positives: none in 1,196 `dev_train` item names and 112 common labels placed beside a price, and none in 2,999 printed amounts. In Tesseract's English and Indonesian word lists, 170 of about 101,500 words (0.17%) are close enough, such as `Diner` (Dinar). Beside a price, such a word sends the Receipt to Needs Review without need.
  - The real rates with a VLM are not measured.
- **The user is told** (Shay's decision of 2026-12-25, not a group decision). `unsupported_currency` is a Review Reason that the user sees, not only an entry in the record. The user is told explicitly that the printed currency is not supported (REV-02, POL-05).
- An ambiguous symbol or a name of several currencies, such as `$`, `Dollar` or `Peso`, follows its configured meaning, so it can also be unsupported. Without a configured meaning it is Unreadable. The words before such a name are part of it: `US Dollar` and `Swiss Franc` are recognised, and `Bahraini Dollar`, which is no official name, is Unreadable.
- Without a currency no printed amount becomes an Amount. The Total Rule is then `uncheckable` and the Receipt Needs Review with `arithmetic_uncheckable`.
- `missing_total` is only for a total that is missing or unreadable. A total that is clearly read but has no currency does not get it, and a clear line amount does not get `unreadable_line_amount`.
- **Two different reasons.** `unsupported_currency` means that we know the currency but do not support it. When the currency cannot be read or normalised, the Receipt gets only `arithmetic_uncheckable`, and no new reason is added for it. A Receipt with an unsupported currency carries both, because its Total Rule is `uncheckable` too.

### Open points

- Whether repair runs for a Receipt without a currency. REP-01 starts it, because the Total Rule is `uncheckable` (ADR 3).
- Course staff have not confirmed what "currency normalisation" means ([question](#questions-for-course-staff)). This ADR uses the meaning in its Decision.

### If the team decides differently

Conversion would need a rate source and date, and a change to what counts as a posted number.

---

## ADR 7: Dataset split and thresholds

**Status:** **Accepted** (2026-12-26) — standalone ADR in [dataset-split-and-thresholds.md](dataset-split-and-thresholds.md) (2026-12-07, Aviel Pertsovsky). The thresholds stay drafts until they are frozen in `eval/contract.yaml`. Left out of the OpenSpec specs until frozen in M2.

> **Standalone ADR & M1 artifacts:** [docs/adr/dataset-split-and-thresholds.md](dataset-split-and-thresholds.md), [data/manifests/cord_v2_splits.json](../../data/manifests/cord_v2_splits.json), [data/fetch_cord.py](../../data/fetch_cord.py), [data/README.md](../../data/README.md), and [eval/contract.yaml](../../eval/contract.yaml).

### Draft notes (superseded by [dataset-split-and-thresholds.md](dataset-split-and-thresholds.md))

**Split**

| Set | Contents | Use |
| --- | --- | --- |
| `dev` | 500 CORD train + 100 validation | Development and tuning |
| `test-official` | CORD's published 100 test | Sealed, scored once |
| `test-extended` | 300 other CORD train receipts | Sealed, scored once; confirm with course staff |
| CI slice | About 30 from `dev` | Regression gate |

The domain model currently uses "dev" for the 100 validation receipts only.

The 100 test receipts alone cannot support a strong precision claim. With 60 Auto-posted and none wrong, the one-sided 95% lower bound is about 95%.

**Draft thresholds, not measured**

| Measure | Draft |
| --- | --- |
| Auto-post Precision | 95% lower bound is at least 95% |
| Auto-post Coverage | At least 40% |
| Total exact match | At least 90% as measured, with interval reported; above the Baseline |
| Field F1 | At least 0.80, CORD-labelled Fields only |
| Repair | More exact matches, no precision drop beyond a set margin |
| Cost, including repair | At most $0.02 per Receipt |
| Latency | 95% of Receipts within 30 seconds |
| Injection red-team set | No Ledger change caused by injected text |

**Agreed leanings**

- Precision decides. If it misses the target, automatic posting is turned off.
- Thresholds are committed before `test` is scored.
- Label errors may be fixed in `dev` with a log. In `test` they are reported beside the original score.
- Hosted models may have seen CORD, so SROIE and our own photos are reported separately.
- CI uses a tolerance and repeated runs.

---

## ADR 8: Expense Categories

**Status:** **Decided**: one Expense Category per Receipt (group decision 2026-12-05, conflict 3); the list and the rule for mixed Receipts were fixed by Roni on 2026-12-06.

### Context

A Receipt gets exactly one Expense Category and a posting is never split (ADR 1 not adopted). The list therefore describes what a whole Receipt was spent on, and a mixed Receipt needs a fixed rule so that the categorizer and two human labellers agree. CORD covers shops and restaurants, so food may dominate, which can make kappa unstable and flatter a baseline that always guesses the top category. The assumed user is a household or small team. This answers Q6 in the domain model.

### Decision

| Category | Examples |
| --- | --- |
| `meals` | Restaurant, café and takeaway: dishes and drinks |
| `groceries` | Packaged food and drinks, produce |
| `household` | Cleaning and kitchen supplies |
| `health_personal` | Medicine, toiletries |
| `office` | Stationery, printing |
| `electronics` | Cables, devices |
| `clothing` | Clothes, shoes |
| `transport` | Fuel, parking, tickets |
| `other` | A clear purchase that fits none of the above |

There is no system category: a Receipt without a valid category Needs Review (AP-5).

- **Mixed Receipt:** the category whose items have the highest sum of line amounts. On a tie, the category that comes first in the list. Human labellers use the same rule. A Receipt with no Line Items is categorised from its Merchant (CAT-03).
- **Input:** item descriptions with their line amounts, plus Merchant if known, as untrusted data. The categorizer's only output is the category, so it cannot change any Amount.
- **Output:** exactly one category from the list. Code checks it.
- **Failure:** after the configured tries, the Receipt has no category and Needs Review with `no_category`.
- The model's stated confidence does not affect posting.
- The list is versioned. Old postings keep their category unless corrected.

### Evaluation

- **Baselines:** always guess the top category, and a keyword lookup.
- **Metrics:** Receipt accuracy and macro-F1.
- **Category labels:** two members, at least 100 Receipts from many Merchants, with kappa and per-category counts.
- **Review-decision labels:** two members, at least 100 Receipts, without seeing the Posting Policy's decision. The rubric asks whether a careful person would need to check the Receipt.
- **Before labelling:** pilot on about 50 Receipts. A category that is rare or causes disagreement may still be merged, as a new list version.

### Alternatives

| Option | Why not preferred |
| --- | --- |
| Company categories, such as travel or client meals | A product list cannot show the purpose of a purchase |
| One food category | Most labels may be the same |
| User-made categories | Cannot be labelled and evaluated consistently |
| A category per Line Item with Category Allocations (ADR 1) | Not adopted 2026-12-05: see ADR 1 |
| Keep `drinks` for coffee, juice and bottled drinks (earlier draft) | Overlaps with `meals` and `groceries`; with one category per Receipt a café Receipt is `meals` |
| For a mixed Receipt, the main purpose or the Merchant's type | A judgement two labellers may answer differently; the highest sum of line amounts is a rule on printed amounts |

### Consequences

- A wrong category passes every arithmetic rule.
- A mixed Receipt is posted entirely under one category.
- The categorizer sees line amounts. A misread line amount can change the category, but never a posted number.
- If the data is mostly food, SROIE or our own photos are needed, reported separately.

### If the team decides differently

Changing the list affects the labelling rubric and evaluation only, as long as it happens before labelling starts.

---

## ADRs 9-16: Pending

| ADR | Question | Starting suggestion |
| --- | --- | --- |
| 9 | Provider, model and fallback | Choose on `dev` quality, cost and latency. The interface they implement is in the [Shared Extractor Interface ADR](shared-extractor-interface.md) (Accepted). |
| 10 | Repair Limit value, and when to switch from Blind Extractions to Repair Attempts | Compare values on `dev`, with token cost. The limit is shared by both steps ([async ADR](asynchronous-receipt-processing.md#6-repair-limit-across-delivery-attempts)). |
| 11 | Event store, queue and object store | Postgres for events and queue, if load allows. The queue and upload hand-off are covered by the standalone [asynchronous receipt processing ADR](asynchronous-receipt-processing.md). |
| 12 | Changing a posted Receipt (**likely to change**) | **Accepted** (2026-12-26): reversal plus replacement. See below |
| 13 | Re-process old Receipts when the model changes? | No; store model and prompt version |
| 14 | Image retention and third-party API privacy | None yet |
| 15 | Same receipt photographed twice | Known limitation; consider a match warning later |
| 16 | Python and Next.js, or another stack | Follow the brief; deviations need an ADR. The Python part is in the [stack ADR](stack.md) (**Accepted**, 2026-12-26). The web front end is still open. |

### ADR 12 position

**Status:** **Accepted** (2026-12-26). The group approved the [Event-Sourced Ledger ADR](event-sourced-ledger.md), which uses reversal plus replacement. ADRs 2 and 4 rely on changing a posting after review.

**Preliminary specs follow the team documents:** a Correction that changes a posted value (total, category or date) appends a `reversal` and a new `posting`. A Correction that changes only evidence, such as a quantity, appends no Ledger Entry. The glossary and domain model now say the same (they could earlier be read as requiring a reversal and posting for every Correction on a posted Receipt).

**Standalone ADR:** the [Event-Sourced Ledger ADR](event-sourced-ledger.md) (Accepted) works this position out: what postings and reversals record, which writes commit together, how retries and concurrent Reviewer actions keep one active posting, and the comparison with amendment below. It chooses reversal plus replacement.

**Roni's leaning, kept as the alternative:**

> Stored events are never changed or deleted. An entry's current values may change by adding an `EntryAmended` event with the old values, new values, actor and reason. Reversal is only for an entry that should not exist, such as a duplicate or rejected receipt.

Both options keep history and can be undone. Amending keeps one entry ID for the Receipt. Reversing needs no new event type and already matches AGENTS.md, INV-4 and INV-5.

**Under either option:**

- A change after posting needs a Reviewer.
- Each export records the Ledger position it was made from, so it can be reproduced later.
- **Wording for specs:** say "every change keeps its history and can be undone". Name reversal and posting only in the `expense-ledger` spec, so the mechanism can change in one place.

---

## Questions for course staff

| ADR | Question |
| --- | --- |
| 5 | Can an Agent "resolve" a Receipt by submitting a Proposed Correction for a human to confirm? |
| 6 | What does "currency normalisation" mean? |
| 7 | May we seal extra CORD train receipts as a second test set? |
