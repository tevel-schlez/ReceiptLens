# M1 Architecture Decision Records

| Field | Value |
| --- | --- |
| Date | 2026-12-02 |
| Proposed by | Roni |
| Deciders | Whole team |

No decision here is final. `Proposed` means Roni's preferred option, waiting for a team decision. `Needs group decision` means the option is disputed and the whole team decides it together. `Pending` means not decided.

**Ownership:** Tevel owns the final ADR files ([#2](https://github.com/tevel-schlez/ReceiptLens/issues/2)), agreed between Roni and Tevel on 2026-12-04. This file is input to them: once the team decides an ADR, it moves into Tevel's ADR files and is removed from here (task 1.7).

Terms follow [glossary.md](../glossary.md). The "brief" is the [ReceiptLens project description](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm).

## Summary

| ADR | Topic | Status | Likely to change? |
| --- | --- | --- | --- |
| [1](#adr-1-ledger-entries-and-category-allocations) | Ledger Entries and Category Allocations | Proposed | |
| [2](#adr-2-arithmetic-rules-and-posting-outcomes) | Arithmetic rules and posting outcomes | **Needs group decision** | **Yes** |
| [3](#adr-3-repairing-a-failed-receipt) | Repairing a failed receipt | Proposed | |
| [4](#adr-4-missing-or-invalid-dates) | Missing or invalid dates | Proposed | |
| [5](#adr-5-who-can-confirm-a-receipt) | Who can confirm a receipt | Proposed | **Yes** |
| [6](#adr-6-currency-and-amount-normalisation) | Currency and amount normalisation | Proposed | |
| [7](#adr-7-dataset-split-and-thresholds) | Dataset split and thresholds | Pending | **Yes** |
| [8](#adr-8-expense-categories) | Expense Categories | Proposed (`drinks` unsure) | `drinks` |
| [9-16](#adrs-9-16-pending) | Design-stage topics | Pending | **12: yes** |

### Posting outcomes

| Outcome | Ledger | Review Queue |
| --- | --- | --- |
| **Auto-posted** | Posted | No |
| **Provisionally Posted** (new) | Posted | Yes, non-blocking |
| **Needs Review** | Not posted until a Reviewer confirms | Yes, blocking |

When several rules apply to one Receipt, the strictest outcome wins: Needs Review, then Provisionally Posted, then Auto-posted.

### Conflicts with the team documents

These compare the ADRs with [glossary.md](../glossary.md), [domain-model.md](../domain-model.md) and [AGENTS.md](../../AGENTS.md). Existing entries in those files have not been changed. The last column is what the preliminary specs use until the team decides.

| # | Topic | Team documents | These ADRs | Preliminary specs use |
| --- | --- | --- | --- | --- |
| 1 | Outcomes | Auto-posted or Needs Review; the Review Queue holds only unposted receipts | Adds Provisionally Posted (ADR 2) | ADR |
| 2 | Changing a posted receipt | Correction: reversal and new posting; updating an entry is banned | Amendment (leaning for ADR 12) | **Team documents** |
| 3 | Category | One per Receipt | Per Line Item, as Category Allocations (ADR 1) | ADR |
| 4 | Rules | INV-1 and INV-2; a rule that cannot be evaluated counts as violated | Adds the Line Rule and four Rule Results (ADR 2) | ADR |
| 5 | Tolerance | 1 rupiah (Q2) | Zero (ADR 2) | ADR |
| 6 | Repair | Re-prompt names the rule and shows the numbers | Re-prompt withholds the target; Blind Extractions as an extra, separately measured step; repairs classified by evidence (ADR 3) | ADR |
| 7 | Missing date | Not an Auto-posted condition; export falls back to `posted_at` (Q5) | Not a condition either; the posting is Undated instead of using `posted_at` (ADR 4) | ADR |
| 8 | Reviewer | No user accounts; `posted_by` is system or reviewer | Human secret at confirmation, Agent recorded (ADR 5) | ADR |
| 9 | Amounts | Integers in the smallest unit | Previously exact decimals | **Team documents** |

Rows 1, 3 and 4 should be decided together, because they change the core of the domain model. Rows 1, 4 and 5 are ADR 2, which needs a group decision.

### Evidence and its limits

- CORD's published labels contain no merchant or date, so neither can be scored on CORD.
- [domain-model.md §10](../domain-model.md) measured the labels of the 100 CORD validation receipts:
  - The brief's rules pass 53 of 100.
  - The domain model's refined rules pass 88 exactly and 90 with a tolerance of 1.
  - 33 of 100 have no subtotal.
  - 8 of 66 receipts with a subtotal fail line amounts = subtotal only because line prices already include tax.
  - 6 have a discount.
- **The rules in ADR 2 differ from the ones measured, so they still need their own measurement.** Other numeric values in this file are starting points.

---

## ADR 1: Ledger Entries and Category Allocations

**Status:** Proposed (conflict 3)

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

### If the team decides differently

One category per Receipt removes Category Allocations and simplifies ADRs 2 and 8. One entry per Line Item changes the domain model, reversal and the precision metric.

---

## ADR 2: Arithmetic rules and posting outcomes

**Status:** **Needs group decision** (conflicts 1, 4, 5)

> This ADR is disputed and must be decided by the whole team together, not approved in review. It changes the core of the domain model: the posting outcomes, the arithmetic rules and the tolerance. The specs mark every requirement that depends on it with **Open decision: ADR 2**. The list is in the "Decisions still open" table of the [proposal](../../openspec/changes/receiptlens-core-flow/proposal.md). Measure the rules first (Open points).

### Context

The brief promises that every posted number satisfies the receipt's arithmetic or was confirmed by a human. Its formula (line items = subtotal; subtotal + tax + service = total) rejects nearly half of correctly labelled CORD validation receipts.

### Decision

**Rules**, with zero tolerance:

| Rule | Content | Domain model |
| --- | --- | --- |
| **A. Line Rule** (per Line Item) | quantity x unit price - line discount = line amount | New |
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
- A quantity or unit price is never inferred.

**Empty Fields:** Not Printed counts as 0, including a line amount. Unreadable and Not Extracted make the rule that needs them `uncheckable`. A missing total is never 0; the Total Rule is `uncheckable`.

**Arithmetic outcome**, after repair (ADR 3) has been tried:

```
C does not pass                          -> Needs Review
B fails or is uncheckable                -> Needs Review
A line amount is Unreadable              -> Needs Review
A fails, but B and C pass                -> Provisionally Posted
Otherwise                                -> Auto-posted
```

| A | B | C | Outcome |
| --- | --- | --- | --- |
| Pass | Pass | Pass | Auto-posted |
| Pass or not applicable | Not applicable | Pass | Auto-posted |
| Not applicable | Pass | Pass | Auto-posted |
| Only quantity or unit price Unreadable; line amount clearly read | Pass or not applicable | Pass | Auto-posted |
| Fail | Pass | Pass | Provisionally Posted |
| Fail | Not applicable | Uncheckable | Needs Review |
| Any | Fail | Any | Needs Review |
| Line amount Unreadable | Uncheckable or not applicable | Any | Needs Review |
| Any | Subtotal Unreadable | Any | Needs Review |
| Any | Any | Fail or uncheckable | Needs Review |

A mixed-category Receipt needs B to pass, or C to pass on the line sum when no subtotal is printed.

Arithmetic is one part of the Posting Policy. A Receipt with an invalid schema or a Duplicate Needs Review. A missing date does not change the outcome (ADR 4), currency follows ADR 6 and categories follow ADR 8. The Posting Policy only decides; the Receipt Status changes in the same atomic write as the posting Ledger Entry (INV-9). Every Receipt that is not Auto-posted carries at least one review reason.

### Alternatives

| Option | Why not preferred |
| --- | --- |
| Use the brief's formula unchanged | Passes only 53 of 100 correctly labelled receipts |
| Accept only lines = subtotal in B (our earlier version) | Rejects receipts whose line prices include tax: 8 of 66 |
| Require printed evidence of Tax Treatment | More review; depends on reading the indicator |
| Tolerance of 1 (team documents, Q2) | Adds 2 of 100 receipts on the measured rules; every relaxation also admits more wrong Extractions |
| Treat a rule that cannot be evaluated as violated (team documents) | Rejects normal receipts that print no unit price or subtotal |
| Only Auto-posted or Needs Review (team documents) | Larger blocking queue |
| Post the total as unallocated when B fails | Rejected: a Receipt whose B fails is not posted |

### Consequences

- Provisionally Posted reduces the blocking queue, not the number of receipts to review.
- Precision and coverage must be reported separately for Auto-posted and Provisionally Posted.
- C can be weak evidence. With no tax or charges, it only compares subtotal with total.
- Each accepted Tax Treatment gives a wrong Extraction another way to pass. Report precision per treatment.
- The model chooses between Not Printed and Unreadable. Calling a smudged subtotal "not printed" can turn Needs Review into Auto-posted, so smudged-subtotal images belong in the evaluation.
- One Unreadable line amount blocks posting even if subtotal and total agree.

### Open points

- Measure these rules on `dev` by extending [cord_contract_check.py](../analysis/cord_contract_check.py), with zero tolerance and with a tolerance of 1, **before** the group decides (task 1.1). No pass rate is cited for these rules until then.
- Zero tolerance interacts with conflict 9: if rupiah Amounts are rounded to whole rupiah, a value such as `Rp 5272.73` can cause a difference of 1. See ADR 6.
- Outcome for a zero or negative printed total. Suggestion: Needs Review.

### If the team decides differently

Dropping Provisionally Posted also affects ADRs 3 and 8, which use it.

---

## ADR 3: Repairing a failed receipt

**Status:** Proposed (conflict 6)

### Context

The brief asks for a bounded Repair Loop and a measurement of its value and cost. A model told which rule failed may invent a number that satisfies it.

### Decision

The brief's Repair Loop is the **Repair Attempt** (step 3). Blind Extractions (steps 1 and 2) are an additional step, measured as a separate experiment. Blind Extractions and Repair Attempts consume one shared Repair Limit per Receipt; the first Extraction is outside it, and redelivery does not reset it (decided in the [asynchronous receipt processing ADR](asynchronous-receipt-processing.md#6-repair-limit-across-delivery-attempts)). Either step can be switched off.

1. If configured, run **Blind Extractions**: extract the image again **without** telling the model what failed.
2. Deterministic code looks for exactly one single-Field change, using Candidate Values seen in enough Extractions, that makes all rules needed for posting pass.
3. If none is found, make a **Repair Attempt**: re-prompt with the violated rule, or the Unreadable Field. The prompt does not state the number that would make the rule pass. The request types, and which calls count against the Repair Limit, are in the [Shared Extractor Interface ADR](shared-extractor-interface.md) (Proposed).
4. If it is still unresolved at the Repair Limit, ADR 2 outcomes apply.

A repair is classified by the **evidence** for what it changed, whichever step produced the new value. The step is recorded as the **repair source** (`blind_extraction` or `repair_attempt`) and does not change the outcome. This keeps the hook measurable: a Repair Attempt can lead to an Auto-posted Receipt, and its precision is reported per source.

| Classification | What the repair changed | Outcome if the needed rules pass |
| --- | --- | --- |
| `non_posted_field` | Only quantity or unit price; B and C unchanged | Auto-posted |
| `two_rules` | One Amount, satisfying two independent rules | Auto-posted |
| `one_rule` | One Amount, satisfying one rule | Provisionally Posted |
| `several_fields` | More than one Amount | Provisionally Posted |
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
- Report precision per row. A row may move between Auto-posted and Provisionally Posted only against a threshold written before seeing the results.

### Open points

- The Repair Limit value and the rule for switching from Blind Extractions to Repair Attempts (ADR 10). The shared limit itself is decided.

### If the team decides differently

A loop that only re-prompts switches Blind Extractions off. It is already measured as the "Repair Attempts only" arm, so no requirement changes.

---

## ADR 4: Missing or invalid dates

**Status:** Proposed (conflict 7)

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

- An Undated posting belongs to no month. Monthly reports and exports leave it out but show the number of Undated postings and their total, and Undated postings are listed for a Reviewer.
- A Reviewer adds the date later with a Correction.
- `missing_date` is stored in every decision record. It is shown as a review reason only when the Receipt is in the Review Queue for another reason.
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

### Open points

- Default day/month order and the maximum age of a receipt.

### If the team decides differently

Using Needs Review removes the Undated state from the Ledger and reports, and makes CORD coverage depend on dates again. Using `posted_at` removes the Undated state and the Undated list.

---

## ADR 5: Who can confirm a receipt

**Status:** Proposed (conflict 8). **Likely to change.**

### Context

The promise depends on confirmation by a human. An Agent with shell access could run the confirm command, whether because it is trying to be helpful or because text on a receipt influenced it. The audit trail would then say a Reviewer confirmed it when nobody looked.

### Decision

Human and Agent credentials are separate. Confirming needs a human secret, such as a PIN or password, **typed at that moment**. It is never saved in a file, environment variable or flag.

| Credential | Used by | Can confirm? |
| --- | --- | --- |
| Agent token | MCP, and CLI by default | No |
| Human secret, typed | CLI confirm, GUI login | Yes |

| Action | Agent token | Reviewer |
| --- | --- | --- |
| Upload, read, query, list the Review Queue | Yes | Yes |
| Make a Proposed Correction, with dry-run | Yes, never applied automatically | Yes |
| `post_to_ledger` | Runs the Posting Policy only; a Receipt that Needs Review returns a structured error | Yes, through confirmation |
| Confirm or reject | **No** | **Yes** |
| Make a Correction | Propose only | Yes |
| Reverse a posting | **No** | Only through a Correction or by rejecting a Provisionally Posted Receipt |

- An Agent's Proposed Correction never leads to automatic posting, even if it passes every rule.
- An Agent cannot reverse a posting. A reversal without a new posting would leave the Receipt with no active posting and no valid status under INV-9 (PR #6 review). An Agent that finds a wrong posting makes a Proposed Correction instead.
- Reviewers see original and proposed values. There is no bulk confirm.
- Every event records the actor, interface and source proposal.
- The application layer enforces the rules, so interfaces contain no business logic. CLI and MCP behave the same with the same credential.

**Wording for specs:** say "confirmed by a Reviewer". Keep the credential mechanism out of the specs so this ADR can change.

### Alternatives

| Option | Why not preferred |
| --- | --- |
| Caller states whether it is human | An Agent can make the same statement |
| Separate tokens, with the human token saved | An Agent on the same machine may read it |
| Confirm only in the GUI | People could not confirm from the CLI; considered stricter than needed |

### Consequences

- The claim means "confirmed using a human's credential, for which that person is responsible".
- Not protected: an Agent that has the human's secret or direct database access.
- Adds a simple login. SSO and multi-tenancy stay out of scope.

### Open points

- The domain model has no user accounts. Decide whether one Reviewer credential is enough, given that a Correction records who made it.
- The brief's agent task says to find mismatched receipts "and resolve them". Here, an Agent resolves one by submitting a valid Proposed Correction. Confirm with course staff.

### If the team decides differently

The specs should not change if they use the wording above. The login, CLI and agent task suite would.

---

## ADR 6: Currency and amount normalisation

**Status:** Proposed (conflict 9 resolved in favour of the team documents)

### Context

The brief lists "currency normalisation" as deterministic but does not define it. CORD receipts are Indonesian, and other sources use other currencies.

### Decision

Each posting keeps its own currency, and totals are shown per currency. There is no conversion. An Amount is an integer in the smallest unit plus a currency code, as in the glossary. AI copies amounts as printed, and deterministic code normalises them.

| Printed currency | Outcome |
| --- | --- |
| Clear code or symbol | Use it |
| Ambiguous symbol, such as `$` | Use the configured meaning |
| None | Use the configured default, recorded as `default`; may be Auto-posted |
| Two that conflict | Needs Review |

| Printed amount | Read as | Rule |
| --- | --- | --- |
| `100` | 100 | No separator: taken as printed, never scaled |
| `25.000`, `25,000` or `154 000` | 25000 or 154000 | One separator (dot, comma or space) and three digits: thousands |
| `1.234.567` | 1234567 | The same separator repeated, always with three digits after it: thousands |
| `25.50` or `25,50` | 25.50 | One dot or comma and one or two digits: decimals |
| `1,234.50` or `1.234,50` | 1234.50 | Two kinds: the last one is the decimal |
| Anything else | Unreadable | ADR 2 applies |

Currency markers and symbols such as `Rp` and `@` are removed first.

**Scale guards.** The arithmetic rules cannot see a scale error: if every amount is read 1,000 times too small, A, B and C still pass.

1. Separators must be consistent across a Receipt, otherwise Provisionally Posted. An amount with no separator is consistent with any.
2. A total outside the configured Plausible Range for its currency Needs Review.

### Alternatives

| Option | Why not preferred |
| --- | --- |
| One currency; the rest Needs Review | Cannot handle CORD and SROIE together |
| Convert to one currency | Posts numbers that are not on the receipt and needs exchange rates |
| Exact decimals (our earlier version) | The glossary uses integers, which are also exact |

### Consequences

- There is no single total across currencies.
- The default currency may be wrong, and no rule detects it.
- The Plausible Range catches only obvious scale errors.
- Currencies with three decimal places are out of scope.

### Open points

- **What is the smallest unit for rupiah?** The glossary stores whole rupiah (`45,500` becomes 45500), which forces rounding of values such as `Rp 5272.73`. Storing two decimal places would be exact and avoid the need for a tolerance, but it changes the glossary's examples. Decide together with conflict 5.
- Confirm the meaning of "currency normalisation" with course staff.
- Default currency, symbol meanings and Plausible Ranges. Ranges come from `dev`, never `test`.

### If the team decides differently

Conversion would need a rate source and date, and a change to what counts as a posted number.

---

## ADR 7: Dataset split and thresholds

**Status:** Pending. **Likely to change.** Left out of the spec for now.

> The brief lists the dataset snapshot and split, and draft thresholds, as **M1 deliverables**. Someone on the team still needs to own them.

### Draft notes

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
| Provisionally Posted precision | Report only |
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

**Status:** Proposed (conflict 3), except `drinks`, which is **unsure**

### Context

Categories apply to Line Items (ADR 1), so the list describes products. CORD covers shops and restaurants, so food may dominate, which can make kappa unstable and flatter a baseline that always guesses the top category. The assumed user is a household or small team. This answers Q6 in the domain model.

### Decision

| Category | Examples |
| --- | --- |
| `meals` | Restaurant and takeaway dishes, and drinks bought with them |
| `drinks` (**unsure**) | Coffee, juice or bottled drinks not bought with a meal |
| `groceries` | Packaged food, produce |
| `household` | Cleaning and kitchen supplies |
| `health_personal` | Medicine, toiletries |
| `office` | Stationery, printing |
| `electronics` | Cables, devices |
| `clothing` | Clothes, shoes |
| `transport` | Fuel, parking, tickets |
| `other` | Clear item that fits none of the above |
| `uncategorized` | System value only; AI cannot choose it |

The glossary's example value `food_and_drink` is not on this list.

- **Input:** item descriptions, plus Merchant if known, as untrusted data. No Amounts.
- **Output:** one category per Line Item. Code checks that every item appears exactly once and every category is on the list.
- **Failure:** after retries, missing or invalid items become `uncategorized` and the Receipt is Provisionally Posted.
- The model's stated confidence does not affect posting.
- The list is versioned. Old postings keep their categories unless corrected.

**Draft `drinks` rule:** if any item on the Receipt is `meals`, code changes its `drinks` items to `meals`. Both values are stored. Human labellers use the same rule.

### Evaluation

- **Baselines:** always guess the top category, and a keyword lookup.
- **Metrics:** item accuracy, macro-F1 and share of money in the right category.
- **Category labels:** two members, at least 100 items from many Receipts, with kappa and per-category counts.
- **Review-decision labels:** two members, at least 100 Receipts, without seeing the Posting Policy's decision. The rubric asks whether a careful person would need to check the Receipt.
- **Before fixing the list:** pilot on about 50 items and merge categories that are rare or cause disagreement.

### Alternatives

| Option | Why not preferred |
| --- | --- |
| Company categories, such as travel or client meals | A product list cannot show the purpose of a purchase |
| One food category | Most labels may be the same |
| User-made categories | Cannot be labelled and evaluated consistently |

### Consequences

- A wrong category passes every arithmetic rule.
- If the data is mostly food, SROIE or our own photos are needed, reported separately.

### Open points

- **Should `drinks` exist?** It overlaps with both `meals` and `groceries` and may be unnecessary. The sandwich plus six-pack of cola case becomes all `meals` under the draft rule. Use the pilot's disagreement to decide. Removing it means splitting its items between `meals` and `groceries`.

### If the team decides differently

Changing the list affects the labelling rubric and evaluation only, as long as it happens before labelling starts.

---

## ADRs 9-16: Pending

| ADR | Question | Starting suggestion |
| --- | --- | --- |
| 9 | Provider, model and fallback | Choose on `dev` quality, cost and latency. The interface they implement is in the [Shared Extractor Interface ADR](shared-extractor-interface.md) (Proposed). |
| 10 | Repair Limit value, and when to switch from Blind Extractions to Repair Attempts | Compare values on `dev`, with token cost. The limit is shared by both steps ([async ADR](asynchronous-receipt-processing.md#6-repair-limit-across-delivery-attempts)). |
| 11 | Event store, queue and object store | Postgres for events and queue, if load allows. The queue and upload hand-off are covered by the standalone [asynchronous receipt processing ADR](asynchronous-receipt-processing.md). |
| 12 | Changing a posted Receipt (**likely to change**) | See below |
| 13 | Re-process old Receipts when the model changes? | No; store model and prompt version |
| 14 | Image retention and third-party API privacy | None yet |
| 15 | Same receipt photographed twice | Known limitation; consider a match warning later |
| 16 | Python and Next.js, or another stack | Follow the brief; deviations need an ADR |

### ADR 12 position

ADRs 1, 2 and 4 rely on changing a posting after review, so this should be decided early.

**Preliminary specs follow the team documents:** a Correction that changes a posted value (total, allocation, category or date) appends a `reversal` and a new `posting`. A Correction that changes only evidence, such as a quantity, appends no Ledger Entry. The glossary and domain model now say the same (they could earlier be read as requiring a reversal and posting for every Correction on a posted Receipt).

**Standalone ADR:** the [Event-Sourced Ledger ADR](event-sourced-ledger.md) (Proposed) works this position out: what postings and reversals record, which writes commit together, how retries and concurrent Reviewer actions keep one active posting, and the comparison with amendment below. It proposes reversal plus replacement. The choice between the two stays a team decision.

**Roni's leaning, kept as the alternative:**

> Stored events are never changed or deleted. An entry's current values may change by adding an `EntryAmended` event with the old values, new values, actor and reason. Reversal is only for an entry that should not exist, such as a duplicate or rejected receipt.

Both options keep history and can be undone. Amending keeps one entry ID for the Receipt. Reversing needs no new event type and already matches AGENTS.md, INV-4 and INV-5.

**Under either option:**

- A change after posting needs a Reviewer. Allocations must still add up exactly to the total.
- Each export records the Ledger position it was made from, so it can be reproduced later.
- **Wording for specs:** say "every change keeps its history and can be undone". Name reversal and posting only in the `expense-ledger` spec, so the mechanism can change in one place.

---

## Questions for course staff

| ADR | Question |
| --- | --- |
| 1, 8 | Are per-item categories acceptable, given "an expense category"? |
| 5 | Can an Agent "resolve" a Receipt by submitting a Proposed Correction for a human to confirm? |
| 6 | What does "currency normalisation" mean? |
| 7 | May we seal extra CORD train receipts as a second test set? |
