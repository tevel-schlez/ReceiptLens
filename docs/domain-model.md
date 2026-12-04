# ReceiptLens Domain Model

This document describes the concepts ReceiptLens works with, how they relate, and the rules that must always hold. Every term in **bold** is defined in [glossary.md](glossary.md). Specs, ADRs, code, tests and the UI use these terms and no synonyms.

Owner: Shay Hahiashvili ([#3](https://github.com/tevel-schlez/ReceiptLens/issues/3)). Status: M1 draft.

## 1. The model in one paragraph

A user uploads a photo of a **Receipt**. During **Extraction**, a VLM reads the photo and returns the receipt's **Fields**: the **Merchant**, the date, the **Line Items** and the **Amounts** (subtotal, tax, service charge, total). An LLM assigns an **Expense Category**. Deterministic code then runs **Arithmetic Validation** against the **Arithmetic Contract**. If a rule fails, the worker makes a **Repair Attempt**: it re-prompts the VLM with the violated rule, up to the **Repair Limit**. A receipt that passes every check is **Auto-posted**: a **Ledger Entry** is appended to the **Ledger**. Otherwise the receipt **Needs Review** and waits in the **Review Queue** for **Human Review**. A **Reviewer** can change extracted values. Each change is recorded as a **Correction**, and the Ledger is never edited in place.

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
        receipt_date [0..1]
        subtotal : Amount [0..1]
        tax : Amount [0..1]
        service_charge : Amount [0..1]
        total : Amount [0..1]
        expense_category [0..1]
        repair_attempts : int
        review_reasons [0..*]
    }

    class LineItem {
        <<Value object>>
        description
        quantity [0..1]
        unit_price : Amount [0..1]
        line_amount : Amount
    }

    class Merchant {
        <<Entity>>
        merchant_id
        name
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
        kind : posting or reversal
        amount : Amount
        expense_category
        receipt_date [0..1]
        posted_at
        posted_by : system or reviewer
        reverses_entry_id [0..1]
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
    Receipt "0..*" --> "0..1" Merchant : issued by
    Ledger "1" o-- "0..*" LedgerEntry : appends
    LedgerEntry "0..*" --> "1" Receipt : records
    Correction "0..*" --> "1" Receipt : changes a Field of
    Correction "0..*" --> "0..2" LedgerEntry : causes (reversal + new posting)
```

**Reading the diagram:**

- `*--` (filled diamond) means composition. A **Line Item** has no life outside its **Receipt**.
- `[0..1]` means the field can be missing. CORD v2 has no merchant or date labels, and real receipts are often unreadable, so these fields are optional.
- A **Correction** made on an already-posted receipt produces two Ledger Entries, a `reversal` of the active posting and a new `posting`, only when it changes what the posting records: the total, currency, receipt date or category. A Correction that changes only evidence, such as a quantity, produces none, and so does a Correction made before posting. Several Corrections applied together produce at most one such pair (proposed, [Event-Sourced Ledger ADR](adr/event-sourced-ledger.md)).

## 3. Receipt lifecycle

```mermaid
stateDiagram-v2
    [*] --> received : receipt upload (not a Duplicate)
    [*] --> needs_review : Duplicate upload (reason duplicate, never processed)
    received --> auto_posted : all Auto-posted conditions hold and the posting entry is appended
    received --> needs_review : any condition fails
    received --> needs_review : Delivery Attempts used up (reason processing_failed)
    needs_review --> posted : Reviewer confirms (with or without Corrections)
    needs_review --> rejected : Reviewer rejects (not a receipt, unreadable, Duplicate)
    auto_posted --> auto_posted : Correction (reversal + new posting if the posting changes)
    posted --> posted : Correction (reversal + new posting if the posting changes)
```

`received` covers Extraction, Repair Attempts, Arithmetic Validation and the Ledger write. A receipt becomes `auto_posted` only when its posting Ledger Entry has been appended (INV-9). If the append fails, nothing is written: the receipt stays `received` and posting runs again. Running it again is safe because INV-7 allows only one active posting. The decision is made once, after the last Repair Attempt, so a receipt never moves from `auto_posted` back to `needs_review`. A posted receipt is fixed with a Correction, not by reopening it.

A **Duplicate** never enters `received`. It is created directly as `needs_review` with reason `duplicate`, linked to the original Receipt, in the same database transaction as the upload. It is never extracted and the Posting Policy never runs for it. Only Receipts that require background processing (every Receipt that is not a Duplicate) have a ProcessingJob.

If processing fails for a technical reason (a stopped worker, a storage error, Ledger writes that keep failing) on every allowed Delivery Attempt, the receipt moves to `needs_review` with reason `processing_failed`, and the underlying error is kept with it. This is distinct from `extraction_failed`, which means the model itself failed. Redelivery never breaks INV-7: the final write only applies while the receipt is still `received` and the worker still owns the job. The mechanism is in the [asynchronous receipt processing ADR](adr/asynchronous-receipt-processing.md).

`auto_posted` and `posted` are kept as separate statuses on purpose. The project hook asks *what precision auto-posted receipts actually reach*. That can only be measured if receipts posted by the system and receipts confirmed by a human stay distinguishable. An `auto_posted` receipt keeps that status after a Correction. A reversal and new posting caused by a Correction are audit evidence that the posted content changed; a Correction to evidence only, such as a quantity, leaves the posting unchanged. Auto-post Precision itself is measured against labelled data, as its glossary entry defines, not from the Ledger alone.

## 4. DDD building blocks

| Concept | Kind | Why |
| --- | --- | --- |
| **Receipt** | Entity, aggregate root | It keeps its identity (`receipt_id`) while its Fields are extracted, repaired and corrected. Its Line Items and Amounts change only through it, so the Arithmetic Contract can be checked in one place. |
| **Line Item** | Value object | It is defined only by its values. Two identical lines on the same receipt are two Line Items with the same values. It has no identity outside its Receipt. |
| **Amount** | Value object | A number and a currency. Two Amounts are equal when both values are equal. |
| **Merchant** | Entity | The same shop issues many receipts, and we want to group expenses by shop. It is optional because CORD v2 removed store information from its labels. |
| **Ledger** | Aggregate root | The only way to change the books is to append to it. This is what makes the ledger event-sourced and auditable. |
| **Ledger Entry** | Entity, immutable event | It has an identity (`entry_id`) so a reversal can point to it. Once written it never changes. |
| **Correction** | Entity, immutable event | A human decision about one Field. It is kept forever: it is the audit trail, and per the project brief it feeds the improvement log. |

## 5. Invariants (rules that always hold)

| ID | Invariant | Where it is enforced |
| --- | --- | --- |
| INV-1 | Σ `line_amount` of all Line Items = `subtotal` | Arithmetic Validation (deterministic) |
| INV-2 | `subtotal` + `tax` + `service_charge` = `total` (a missing tax or service charge counts as 0) | Arithmetic Validation (deterministic) |
| INV-3 | A Receipt is `auto_posted` only if every condition in the **Auto-posted** glossary entry holds | Posting service (deterministic) |
| INV-4 | A Ledger Entry is never updated or deleted. Changes are new entries. | Ledger persistence (append-only) |
| INV-5 | A `reversal` entry has the same `amount` as the entry it reverses (`reverses_entry_id`) and cancels it | Ledger (deterministic) |
| INV-6 | A Field changed by a person is always a Correction, recorded with the Reviewer and a timestamp. Only a Reviewer can make one. Changes made by Repair Attempts happen while the receipt is `received`, before the posting decision. They are recorded as Repair Attempts, not as Corrections. After the posting decision, a Field changes only through a Correction. | Review service (deterministic) |
| INV-7 | At most one active (not reversed) `posting` entry exists per Receipt | Ledger (deterministic) |
| INV-8 | All Amounts in one arithmetic rule have the same currency | Arithmetic Validation (deterministic) |
| INV-9 | A Receipt has status `auto_posted` or `posted` if and only if it has exactly one active `posting` entry. The status change and the entry are written in one transaction: both or neither. | Ledger persistence (transaction) |

INV-1 and INV-2 together are the **Arithmetic Contract**. As written above, they are the rules in the P1 project brief. On CORD v2 dev labels, only 53 of 100 correctly labelled receipts satisfy them (§10). The refinements proposed in §10 (Q1, Q2, Q7) are decided in the OpenSpec requirements ([#1](https://github.com/tevel-schlez/ReceiptLens/issues/1)).

## 6. Bounded contexts

ReceiptLens has two bounded contexts. Each has its own language and trust level.

| Context | Uses AI? | Owns | Trust |
| --- | --- | --- | --- |
| **Extraction** | Yes: VLM for Fields, LLM for Expense Category | Raw model output, Repair Attempts | Output is **untrusted**: it is a proposal |
| **Ledger** | No | Receipt status, Ledger Entries, Corrections, Duplicate detection, currency normalisation | Deterministic and auditable |

**ProcessingJob** and **Delivery Attempt** are infrastructure concepts, not domain entities. They belong to neither context and appear in no invariant. They only decide *when* the worker runs. The domain rules (INV-1 to INV-9) hold whatever happens to a ProcessingJob. See the [asynchronous receipt processing ADR](adr/asynchronous-receipt-processing.md).

An **anti-corruption layer** sits between them: schema validation (Pydantic) of the model output, then Arithmetic Validation. Model output reaches the Ledger only through this layer. Inside the Extraction context, labels may follow the VLM's or CORD's names (`menu.nm`, `total.total_price`). The layer maps them to our terms (`LineItem.description`, `Receipt.total`), so names from the dataset and from the model's training data do not leak into the domain. The domain core has no import of an LLM SDK (course requirement 1.3).

## 7. Where AI is and is not used (domain view)

| Step | AI? | Reason |
| --- | --- | --- |
| Reading Fields from the image | Yes (VLM) | Layouts vary too much for rules. This is what the baseline (Tesseract + regex) is compared against; both implement the same Extractor interface ([Shared Extractor Interface ADR](adr/shared-extractor-interface.md), Proposed). |
| Assigning an Expense Category | Yes (LLM) | It needs world knowledge of what shops sell. |
| Arithmetic Validation | **No** | LLMs are unreliable at arithmetic, and a check must not be produced by the system it checks. |
| Currency normalisation (text → Amount) | **No** | Parsing `"45,500"` is a deterministic function and can be fully tested. |
| Duplicate detection | **No** | A content hash is exact and free. |
| Deciding Auto-posted vs. Needs Review | **No** | It is a rule over measurable conditions (see the glossary), so it can be audited. |
| Writing Ledger Entries and Corrections | **No** | The books must be reproducible. |

## 8. Deliberately left out of the model (M1)

Leaving these out is a scope decision. Adding any of them is a spec change.

- **Users and accounts.** One ledger and one role (Reviewer). No multi-tenant model.
- **Payment method** (cash, card, change given). CORD labels it, but the ledger records expenses, not payments.
- **Void lines** (`void_menu` in CORD). They are excluded from Line Items. How they affect the Arithmetic Contract is part of Q1.
- **Taxes per line** and tax rates. Only the receipt-level tax Amount is kept.
- **Multi-currency conversion.** Every Amount keeps its own currency. Nothing is converted between currencies.
- **Budgets, approvals and reimbursement.**

## 9. Open questions

| ID | Question | Proposed answer | Decided in |
| --- | --- | --- | --- |
| Q1 | How should discounts and tax-inclusive prices be handled? | Add an optional `discount` Amount and subtract it. Also accept receipts whose line prices already include tax and service (Σ lines = subtotal + tax). Evidence in §10: 8 of 66 correctly labelled receipts with a subtotal fail INV-1 only because of tax-inclusive prices, and 6 of 100 have a discount. Void lines: none in the dev split. | OpenSpec [#1](https://github.com/tevel-schlez/ReceiptLens/issues/1) |
| Q2 | Is equality exact, or is a tolerance allowed for rounding? | Allow a tolerance of 1 (rupiah) in the arithmetic rules. Amounts like `Rp 5272.73` exist, and a tolerance of 1 adds 2 passing receipts over exact equality (§10). Amounts themselves stay integers. | OpenSpec [#1](https://github.com/tevel-schlez/ReceiptLens/issues/1) |
| Q3 | What is the Repair Limit? | **Decided:** each Receipt has exactly one shared Repair Limit. Every Repair Attempt, and every Blind Extraction if Blind Extraction is adopted, consumes one call from it. The first Extraction is outside it, and job redelivery does not reset it. There is no separate limit for Blind Extractions. **Open:** the value (proposed default 4, to be measured on `dev`), whether to adopt Blind Extraction (ADR 3), and if so the rule for switching from Blind Extractions to Repair Attempts. | [Async ADR](adr/asynchronous-receipt-processing.md) §6 and [proposed defaults](adr/asynchronous-receipt-processing.md#proposed-defaults) |
| Q4 | Should duplicates be detected by a hash of the image bytes or a hash of the extracted Fields? | **Decided:** image bytes (SHA-256), as in the project brief. It only catches re-uploads of the same file. A Duplicate goes straight to `needs_review` and is not processed. Matching different photos of one receipt is deferred. | [Async ADR](adr/asynchronous-receipt-processing.md) §2 |
| Q5 | Which date does the monthly export use when a receipt has no date? | `receipt_date` if present, else `posted_at` | OpenSpec [#1](https://github.com/tevel-schlez/ReceiptLens/issues/1) |
| Q6 | What is the closed list of Expense Categories? | A short closed list, including `other`. It is labelled by the team (team-labelled dimension). | OpenSpec [#1](https://github.com/tevel-schlez/ReceiptLens/issues/1) |
| Q7 | What if the receipt prints no subtotal? | Use Σ line amounts as the subtotal. 33 of 100 dev receipts have no subtotal, and 32 of those satisfy Σ lines + tax + service = total. Under the brief's rules, all 33 would always Need Review. | OpenSpec [#1](https://github.com/tevel-schlez/ReceiptLens/issues/1) |

## 10. Evidence from CORD v2 dev labels

Measured on 2026-12-02 with [analysis/cord_contract_check.py](analysis/cord_contract_check.py), over the ground-truth labels of the 100 receipts in the CORD v2 dev ("validation") split. Labels only: no model was run. A receipt that fails here would fail **even with perfect Extraction**, so the pass rate is the **upper bound on how many receipts can be Auto-posted**.

| Contract version | Pass | Fail | Not checkable |
| --- | --- | --- | --- |
| P1 brief as written (subtotal required, exact) | 53 | 44 | 3 |
| Proposed (Q1 + Q7), exact | 88 | 9 | 3 |
| Proposed (Q1 + Q7), tolerance 1 (Q2) | 90 | 7 | 3 |
| Proposed (Q1 + Q7), tolerance 100 | 91 | 6 | 3 |

"Not checkable" means no `total_price` or a line without a price (3 receipts). These would Need Review with `missing_total`.

Other facts found in the same labels:

- **Fields:** the top-level groups are only `menu` (100), `total` (100) and `sub_total` (67). There is no merchant or date, which confirms that they cannot be Auto-posted conditions.
- **Amount text formats:** the comma and the dot are both thousands separators (`45,500`, `23.000`). Other forms appear too: `154 000`, `Rp 42000.00`, `Rp 5272.73`, `@ 12.000`. Currency normalisation must treat one or two trailing digits after a separator as a decimal part. Simply deleting non-digits would turn `35000.00` into 3,500,000.
- **Payment fields** (`cashprice`, `changeprice`, `creditcardprice`) appear on 64 receipts. They are out of scope (§8), and must not be mistaken for the total.

Risk to keep in mind: every relaxation lets more *wrong* extractions pass by accident. The trade-off between auto-post rate and auto-post precision is measured in the verification plan ([#4](https://github.com/tevel-schlez/ReceiptLens/issues/4)), not decided here.
