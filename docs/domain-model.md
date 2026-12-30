# ReceiptLens Domain Model

This document describes the concepts ReceiptLens works with, how they relate, and the rules that must always hold. Every term in **bold** is defined in [glossary.md](glossary.md). Specs, ADRs, code, tests and the UI use these terms and no synonyms.

Owner: Roni Ostrovsky ([#20](https://github.com/tevel-schlez/ReceiptLens/issues/20)), since the [handover](m2-ownership.md) of 2026-12-29. Owner until then: Shay Hahiashvili ([#3](https://github.com/tevel-schlez/ReceiptLens/issues/3), [#17](https://github.com/tevel-schlez/ReceiptLens/issues/17)). Status: updated for Milestone 2 on 2026-12-25. It includes the group decisions of 2026-12-05 (one list of Auto-posted conditions, one Expense Category per Receipt, exact arithmetic rules) and of 2026-12-25, and the ADRs accepted on 2026-12-26. Points that only Shay decided are marked as Shay's.

## 1. The model in one paragraph

A user uploads a photo of a **Receipt**. During **Extraction**, a VLM reads the photo and returns the receipt's **Fields**: the **Merchant** name, the date, the **Line Items** and the **Amounts** (subtotal, discount, tax, service charge, total and others). An LLM assigns one **Expense Category** to the whole Receipt. Deterministic code then runs **Arithmetic Validation** against the **Arithmetic Contract** (the **Line Rule**, **Subtotal Rule** and **Total Rule**). If a rule fails, the worker makes a **Repair Attempt**: it re-prompts the VLM with the violated rule, up to the **Repair Limit**. A receipt for which every Auto-posted condition holds (AP-1 to AP-8) is **Auto-posted**: a **Ledger Entry** is appended to the **Ledger**. Otherwise the receipt **Needs Review** and waits in the **Review Queue** for **Human Review**. A **Reviewer** can change extracted values. Each change is recorded as a **Correction**, and the Ledger is never edited in place.

## 2. Class diagram

```mermaid
classDiagram
    direction LR

    class Receipt {
        <<Entity, aggregate root>>
        receipt_id
        image_ref
        content_hash
        status : ReceiptStatus
        duplicate_of [0..1]
        merchant_name [0..1]
        receipt_date [0..1]
        currency_marker [0..1]
        subtotal : Amount [0..1]
        discount : Amount [0..1]
        tax : Amount [0..1]
        service_charge : Amount [0..1]
        other_charge : Amount [0..1]
        printed_rounding : Amount [0..1]
        total : Amount [0..1]
        expense_category [0..1]
        repair_attempts : int
        review_reasons [0..*]
        rejection_reason [0..1]
    }

    class LineItem {
        <<Value object>>
        description
        quantity [0..1]
        unit_price : Amount [0..1]
        line_discount : Amount [0..1]
        line_amount : Amount
        is_sub_item : bool
        is_voided : bool
    }

    class Amount {
        <<Value object>>
        value : integer, smallest currency unit
        currency : ISO 4217 code
    }

    class Ledger {
        <<Aggregate root, append-only>>
    }

    class LedgerEntry {
        <<Entity, immutable event>>
        entry_id
        position
        kind : posting or reversal
        amount : Amount
        expense_category
        receipt_date [0..1]
        posted_at
        posted_by : system or reviewer
        cause
        reverses_entry_id [0..1]
        replaces_entry_id [0..1]
    }

    class Correction {
        <<Entity, immutable event>>
        correction_id
        field_path
        old_value
        new_value
        reviewer
        corrected_at
        reason [0..1]
    }

    Receipt "1" *-- "0..*" LineItem : contains
    Ledger "1" o-- "0..*" LedgerEntry : appends
    LedgerEntry "0..*" --> "1" Receipt : records
    Correction "0..*" --> "1" Receipt : changes a Field of
    Correction "0..*" --> "0..2" LedgerEntry : causes (reversal + new posting)
```

**Reading the diagram:**

- `*--` (filled diamond) means composition. A **Line Item** has no life outside its **Receipt**.
- `[0..1]` means the field can be missing. CORD v2 has no merchant or date labels, and real receipts are often unreadable, so these fields are optional. A Field with no value is in exactly one of three states: **Not Printed** (not on the receipt), **Unreadable** (on the receipt but not readable) or **Not Extracted** (the extractor does not look for it). The rules treat them differently (glossary, Rule Result).
- `expense_category` is one value per Receipt, copied to its posting. Postings are never split by category (group decision 2026-12-05).
- `rejection_reason` is present exactly when the Receipt is `rejected` (group decision 2026-12-25). REV-06 requires it.
- `cause`, `position` and `replaces_entry_id` follow the [Event-Sourced Ledger ADR](adr/0012-event-sourced-ledger.md) (Accepted). `position` is the **Ledger Position** that exports are made from.
- A **Correction** made on an already-posted receipt produces two Ledger Entries, a `reversal` of the active posting and a new `posting`, only when it changes what the posting records: the total, currency, receipt date or Expense Category. A Correction that changes only evidence, such as a quantity, produces none, and so does a Correction made before posting. Several Corrections applied together produce at most one such pair (proposed, [Event-Sourced Ledger ADR](adr/0012-event-sourced-ledger.md)).

## 3. Receipt lifecycle

```mermaid
stateDiagram-v2
    [*] --> received : receipt upload (not a Duplicate)
    [*] --> needs_review : Duplicate upload (reason duplicate, never processed)
    received --> auto_posted : AP-1 to AP-8 all hold and the posting entry is appended
    received --> needs_review : any of AP-1 to AP-8 fails
    received --> needs_review : Delivery Attempts used up (reason processing_failed)
    needs_review --> posted : Reviewer confirms (with or without Corrections)
    needs_review --> rejected : Reviewer rejects with a Rejection Reason (not a receipt, unreadable, Duplicate)
    auto_posted --> auto_posted : Correction (reversal + new posting if the posting changes)
    posted --> posted : Correction (reversal + new posting if the posting changes)
```

`received` covers Extraction, Repair Attempts, Arithmetic Validation and the Ledger write. A receipt becomes `auto_posted` only when its posting Ledger Entry has been appended (INV-9). If the append fails, nothing is written: the receipt stays `received` and posting runs again. Running it again is safe because INV-7 allows only one active posting. The decision is made once, after the last repair call, and has exactly two outcomes: there is no status in which a Receipt is both posted and waiting for review (Provisionally Posted was not adopted). So a receipt never moves from `auto_posted` back to `needs_review`. A posted receipt is fixed with a Correction, not by reopening it.

A **Duplicate** never enters `received`. It is created directly as `needs_review` with reason `duplicate`, linked to the original Receipt, in the same database transaction as the upload. It is never extracted and the Posting Policy never runs for it. Only Receipts that require background processing (every Receipt that is not a Duplicate) have a ProcessingJob.

If processing fails for a technical reason (a stopped worker, a storage error, Ledger writes that keep failing) on every allowed Delivery Attempt, the receipt moves to `needs_review` with reason `processing_failed`, and the underlying error is kept with it. This is distinct from `extraction_failed`, which means the model itself failed. Redelivery never breaks INV-7: the final write only applies while the receipt is still `received` and the worker still owns the job. The mechanism is in the [asynchronous receipt processing ADR](adr/0011-asynchronous-receipt-processing.md).

`auto_posted` and `posted` are kept as separate statuses on purpose. The project hook asks *what precision auto-posted receipts actually reach*. That can only be measured if receipts posted by the system and receipts confirmed by a human stay distinguishable. An `auto_posted` receipt keeps that status after a Correction. A reversal and new posting caused by a Correction are audit evidence that the posted content changed; a Correction to evidence only, such as a quantity, leaves the posting unchanged. Auto-post Precision itself is measured against labelled data, as its glossary entry defines, not from the Ledger alone.

## 4. DDD building blocks

| Concept | Kind | Why |
| --- | --- | --- |
| **Receipt** | Entity, aggregate root | It keeps its identity (`receipt_id`) while its Fields are extracted, repaired and corrected. Its Line Items and Amounts change only through it, so the Arithmetic Contract can be checked in one place. |
| **Line Item** | Value object | It is defined only by its values. Two identical lines on the same receipt are two Line Items with the same values. It has no identity outside its Receipt. |
| **Amount** | Value object | A number and a currency. Two Amounts are equal when both values are equal. |
| **Ledger** | Aggregate root | The only way to change the books is to append to it. This is what makes the ledger event-sourced and auditable. |
| **Ledger Entry** | Entity, immutable event | It has an identity (`entry_id`) so a reversal can point to it. Once written it never changes. |
| **Correction** | Entity, immutable event | A human decision about one Field. It is kept forever: it is the audit trail, and per the project brief it feeds the improvement log. |

## 5. Invariants (rules that always hold)

| ID | Invariant | Where it is enforced |
| --- | --- | --- |
| INV-1 | **Subtotal Rule** (when a subtotal is printed): Σ `line_amount` of the Line Items (priced Sub-items included, Voided Line Items left out) = `subtotal`, or `subtotal` + `tax`, or `subtotal` + `tax` + `service_charge`. With a subtotal but no Line Items, the rule is `uncheckable` | Arithmetic Validation (deterministic) |
| INV-2 | **Total Rule:** `subtotal` − `discount` + `service_charge` + `other_charge` + `printed_rounding` + `tax` (unless already included) = `total`. With no subtotal, the line sum is used. With neither a subtotal nor Line Items, the rule is `not_applicable`, and the Receipt Needs Review. A Not Printed discount, tax, charge or rounding counts as 0. One **Tax Treatment** must satisfy INV-1 and INV-2 together. | Arithmetic Validation (deterministic) |
| INV-3 | A Receipt is `auto_posted` only if every condition AP-1 to AP-8 in the **Auto-posted** glossary entry holds | Posting service (deterministic) |
| INV-4 | A Ledger Entry is never updated or deleted. Changes are new entries. | Ledger persistence (append-only) |
| INV-5 | A `reversal` entry has the same `amount` as the entry it reverses (`reverses_entry_id`) and cancels it | Ledger (deterministic) |
| INV-6 | A Field changed by a person is always a Correction, recorded with the Reviewer and a timestamp. Only a Reviewer can make one, and only in the GUI (group decision 2026-12-25). Changes made by Repair Attempts happen while the receipt is `received`, before the posting decision. They are recorded as Repair Attempts, not as Corrections. After the posting decision, a Field changes only through a Correction. | Review service (deterministic) |
| INV-7 | At most one active (not reversed) `posting` entry exists per Receipt | Ledger (deterministic) |
| INV-8 | All Amounts in one arithmetic rule have the same currency | Arithmetic Validation (deterministic) |
| INV-9 | A Receipt has status `auto_posted` or `posted` if and only if it has exactly one active `posting` entry. The status change and the entry are written in one transaction: both or neither. | Ledger persistence (transaction) |

INV-1 and INV-2, together with the **Line Rule** (quantity × unit price − line discount, rounded half up to the currency's smallest unit, = line amount, where all three are printed), are the **Arithmetic Contract**. All comparisons are exact (Tolerance 0). These are the rules of ADR 2 (OpenSpec VAL-08 to VAL-13), adopted by the group on 2026-12-05. Shay added the rounding, the `uncheckable` result for a subtotal without Line Items, and the `not_applicable` result for a receipt with neither on 2026-12-25 (VAL-10 to VAL-12), and the group approved them on 2026-12-26. The P1 brief's original rules (Σ lines = subtotal; subtotal + tax + service = total) pass only 53 of 100 correctly labelled CORD validation receipts; the adopted rules pass 90 (§10).

## 6. Bounded contexts

ReceiptLens has two bounded contexts. Each has its own language and trust level.

| Context | Uses AI? | Owns | Trust |
| --- | --- | --- | --- |
| **Extraction** | Yes: VLM for Fields, LLM for Expense Category | Raw model output, Repair Attempts | Output is **untrusted**: it is a proposal |
| **Ledger** | No | Receipt status, Ledger Entries, Corrections, Duplicate detection, currency normalisation | Deterministic and auditable |

**ProcessingJob** and **Delivery Attempt** are infrastructure concepts, not domain entities. They belong to neither context and appear in no invariant. They only decide *when* the worker runs. The domain rules (INV-1 to INV-9) hold whatever happens to a ProcessingJob. See the [asynchronous receipt processing ADR](adr/0011-asynchronous-receipt-processing.md).

An **anti-corruption layer** sits between them: schema validation (Pydantic) of the model output, then Arithmetic Validation. Model output reaches the Ledger only through this layer. Inside the Extraction context, labels may follow the VLM's or CORD's names (`menu.nm`, `total.total_price`). The layer maps them to our terms (`LineItem.description`, `Receipt.total`), so names from the dataset and from the model's training data do not leak into the domain. The domain core has no import of an LLM SDK (course requirement 1.3).

## 7. Where AI is and is not used (domain view)

| Step | AI? | Reason |
| --- | --- | --- |
| Reading Fields from the image | Yes (VLM) | Layouts vary too much for rules. This is what the baseline (Tesseract + regex) is compared against; both implement the same Extractor interface ([Shared Extractor Interface ADR](adr/0017-shared-extractor-interface.md), Accepted). |
| Assigning an Expense Category | Yes (LLM) | It needs world knowledge of what shops sell. |
| Arithmetic Validation | **No** | LLMs are unreliable at arithmetic, and a check must not be produced by the system it checks. |
| Currency normalisation (text → Amount) | **No** | Parsing `"45,500"` is a deterministic function and can be fully tested. |
| Duplicate detection | **No** | A content hash is exact and free. |
| Deciding Auto-posted vs. Needs Review | **No** | It is a rule over measurable conditions (see the glossary), so it can be audited. |
| Writing Ledger Entries and Corrections | **No** | The books must be reproducible. |

## 8. Deliberately left out of the model (M1)

Leaving these out is a scope decision. Adding any of them is a spec change.

- **User accounts as an entity.** Each Reviewer has an individual user account (group decision, date not recorded), but the model only refers to the Reviewer. There is one ledger and one role (Reviewer), and no multi-tenant model. How accounts are created and removed is still open.
- **Merchant matching and grouping.** The Merchant name is a Field of the Receipt, kept as printed. There is no Merchant entity and no Merchant ID, two Receipts with the same name are not linked, and expenses are not grouped by Merchant. Why: it is not one of our requirements, we do not evaluate or handle Merchants as a separate concept, and CORD v2 has no Merchant labels *(Shay, 2026-12-25, not confirmed by the group)*. Cost: no report of expenses per Merchant.
- **Payment method** (cash, card, change given). CORD labels it, but the ledger records expenses, not payments.
- **Taxes per line** and tax rates. Only the receipt-level tax Amount is kept.
- **Splitting a Receipt across Expense Categories.** One category per Receipt (group decision 2026-12-05). Why: splitting a total means sharing out tax, service charge and discounts between categories, which is extra deterministic code and a source of rounding errors; and the team labels one category per receipt, so Auto-post Precision (total + category) can be measured against those labels. Cost: a mixed receipt gets one category for all of it, the one with the highest sum of line amounts (CAT-06).
- **A third posting outcome** (Provisionally Posted). A Receipt is either Auto-posted or Needs Review (group decision 2026-12-05). Why: the P1 brief's architecture has two routes ("auto-post or human review queue"); Auto-post Precision stays a measure of receipts no human looked at; and the Ledger avoids extra cases (rejecting a posted receipt with a standalone reversal, and its races). Cost: a larger Review Queue, accepted because the dataset has enough receipts (ADR 2 lists this alternative).
- **Multi-currency conversion.** Every Amount keeps its own currency. Nothing is converted between currencies.
- **Budgets, approvals and reimbursement.**

Voided Line Items and Sub-items are **in** the model: they are extracted as Line Items with flags, kept as evidence, and the Subtotal Rule leaves out the voided ones (OpenSpec EXT-01, VAL-11).

## 9. Open questions

| ID | Question | Proposed answer | Decided in |
| --- | --- | --- | --- |
| Q1 | How should discounts and tax-inclusive prices be handled? | **Decided:** the ADR 2 rules. A receipt-level discount is subtracted in the Total Rule and a line discount in the Line Rule. Other Charge and Printed Rounding are added. One of four Tax Treatments must satisfy the Subtotal and Total Rules together. Priced Sub-items count in the line sum and Voided Line Items do not. | Group decision 2026-12-05; [ADR 2](adr/0002-arithmetic-rules-and-posting-outcomes.md), OpenSpec VAL-08 to VAL-13 |
| Q2 | Is equality exact, or is a tolerance allowed for rounding? | **Decided:** exact (Tolerance 0). Measured in §10: a Tolerance of 1 passes 92 instead of 90 of 100 correct receipts. The 2 extra miss by 1 rupiah because of rounding, and print no rounding line. The line price of receipt 2 includes tax, and the line prices of receipt 13 do not. ADR 2's reason for exact: every relaxation also lets more wrong Extractions pass. Amounts stay integers. | Group decision 2026-12-05; OpenSpec VAL-09 |
| Q3 | What is the Repair Limit? | **Decided:** each Receipt has exactly one shared Repair Limit. Every Repair Attempt, and every Blind Extraction, consumes one call from it. The First Extraction is outside it, and job redelivery does not reset it. There is no separate limit for Blind Extractions. **Open:** the value (proposed default 4, to be measured on `dev`) and the rule for switching from Blind Extractions to Repair Attempts. | [Async ADR](adr/0011-asynchronous-receipt-processing.md) §6 and [proposed defaults](adr/0011-asynchronous-receipt-processing.md#proposed-defaults) |
| Q4 | Should duplicates be detected by a hash of the image bytes or a hash of the extracted Fields? | **Decided:** image bytes (SHA-256), as in the project brief. It only catches re-uploads of the same file. A Duplicate goes straight to `needs_review` and is not processed. Matching different photos of one receipt is deferred. | [Async ADR](adr/0011-asynchronous-receipt-processing.md) §2 |
| Q5 | Which date does the monthly export use when a receipt has no date? | **Decided** (ADR 4, accepted 2026-12-26): none. The posting is **Undated**; monthly exports leave it out and report the number and total of Undated postings, so a Reviewer can add the date. `posted_at` is not used, because it would put an expense in the wrong month. | [ADR 4](adr/0004-missing-or-invalid-dates.md), OpenSpec LED-11 |
| Q6 | What is the closed list of Expense Categories? | **Decided:** one Expense Category per Receipt, never split. The list is `meals`, `groceries`, `household`, `health_personal`, `office`, `electronics`, `clothing`, `transport` and `other`. A mixed Receipt gets the category whose items have the highest sum of line amounts; a tie goes to the one first in the list. Team labellers use the same rule. | Group decision 2026-12-05 (one per Receipt); [ADR 8](adr/0008-expense-categories.md), OpenSpec CAT-01, CAT-06 |
| Q7 | What if the receipt prints no subtotal? | **Decided:** the Subtotal Rule gives `not_applicable` and the Total Rule uses Σ line amounts, adding only what the line prices do not include. 33 of 100 CORD validation receipts have no subtotal. Under the brief's rules all 33 would always Need Review. | Group decision 2026-12-05; OpenSpec VAL-11, VAL-12 |

## 10. Evidence from CORD v2 dev labels

Measured on 2026-12-02 with [analysis/cord_contract_check.py](analysis/cord_contract_check.py), over the ground-truth labels of the 100 receipts in the CORD v2 official `validation` split (`dev_validation` in [ADR 7](adr/0007-dataset-split-and-thresholds.md)). Labels only: no model was run. A receipt that fails here would fail **even with perfect Extraction**, so the pass rate is the **upper bound on how many receipts can be Auto-posted**.

| Contract version | Pass | Fail | Not checkable |
| --- | --- | --- | --- |
| P1 brief as written (subtotal required, exact) | 53 | 44 | 3 |
| Proposed (Q1 + Q7), exact | 88 | 9 | 3 |
| Proposed (Q1 + Q7), tolerance 1 (Q2) | 90 | 7 | 3 |
| Proposed (Q1 + Q7), tolerance 100 | 91 | 6 | 3 |
| **Adopted: ADR 2 rules (VAL-08 to VAL-13), exact** | **90** | **8** | **2** |
| ADR 2 rules, tolerance 1 | 92 | 6 | 2 |

"Not checkable" means no `total_price` (2 receipts), or for the older variants also a line without a price (1 more). Receipts with no total would Need Review with `missing_total`.

On 2026-12-25 the adopted rules ran once on the labels of all 600 open receipts ([run](../eval/runs/gold-dev-2026-12-25/run.json)). The pass rate on `dev_train` is lower than on `dev_validation`, on which the rules were refined:

| Receipts | Pass | Fail | Not checkable | Pass rate (95% interval) |
| --- | --- | --- | --- | --- |
| `dev_validation` (100) | 90 | 8 | 2 | 90.0% (82.6% to 94.5%) |
| `dev_train` (500) | 408 | 57 | 35 | 81.6% (78.0% to 84.8%) |
| All open receipts (600) | 498 | 65 | 37 | 83.0% (79.8% to 85.8%) |

The rest of this section is about `dev_validation` only.

The ADR 2 rows of the first table were measured on 2026-12-05 (OpenSpec task 1.1 input). The 8 receipts that fail the adopted rules, all correctly labelled:

| Receipts | Why they fail | What it means |
| --- | --- | --- |
| 2 | Both miss by 1 rupiah because of rounding, and no rounding line is printed. The line of receipt 2 includes tax: 20,000, printed as 18,181 + 1,818 = 19,999. The lines of receipt 13 do not include tax: they add up to 41,363, and the subtotal is 41,364. | The only ones a Tolerance of 1 would pass (Q2). |
| 2 | A line discount is printed *after* the line amount, so the line sum is too high. Receipt 8 (`3 x 6,500 = 19,500`, then `-7,800`) fails the Line Rule and the Subtotal Rule: the line sum is 19,500 and the subtotal is 11,700. Receipt 55 prints no subtotal and fails the Total Rule: the line sum is 120,000 and the total is 60,000. | The rules (VAL-10 to VAL-12) assume the line amount is after its discount. Agreed with the OpenSpec owner ([#1](https://github.com/tevel-schlez/ReceiptLens/issues/1)) on 2026-12-05: the rules may be extended to handle it; until then such a receipt Needs Review. |
| 1 | A Sub-item repeats its parent's price (`LEMONADE 26,000` with sub-item `26,000`), so the line sum counts it twice. | An odd duplicate, not a real extra charge. Agreed with [#1](https://github.com/tevel-schlez/ReceiptLens/issues/1) on 2026-12-05: no special rule; such a receipt Needs Review. |
| 1 | Tax and a rounding of +25 are labelled only as CORD `etc`, which the script does not read. | A CORD labelling gap, not a rule problem. |
| 1 | The only line prints a unit price but no line amount. | Not Printed line amount counts as 0 (VAL-08), so the Subtotal Rule fails. A CORD labelling gap. |
| 1 | Subtotal 27,272 + tax 2,700 = 29,972, total 30,000. | The receipt itself does not add up. Needs Review is correct. |

Other facts found in the same labels:

- **Fields:** the top-level groups are only `menu` (100), `total` (100) and `sub_total` (67). There is no merchant or date, which confirms that they cannot be Auto-posted conditions.
- **Amount text formats:** the comma and the dot are both thousands separators (`45,500`, `23.000`). Other forms appear too: `154 000`, `Rp 42000.00`, `Rp 5272.73`, `@ 12.000`. Currency normalisation must treat one or two trailing digits after a separator as a decimal part. Simply deleting non-digits would turn `35000.00` into 3,500,000.
- **Payment fields** (`cashprice`, `changeprice`, `creditcardprice`) appear on 64 receipts. They are out of scope (§8), and must not be mistaken for the total.

Risk to keep in mind: every relaxation lets more *wrong* extractions pass by accident. The trade-off between Auto-post Coverage and Auto-post Precision is measured in the verification plan ([#4](https://github.com/tevel-schlez/ReceiptLens/issues/4)), not decided here.
