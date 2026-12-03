# ReceiptLens Project Glossary

## Team task

Add a glossary entry for each domain concept introduced or used in your part of the project. Copy the entry template below for each concept and replace the placeholders. Keep the completed entries in alphabetical order by preferred term.

## Writing guidelines

- Use one entry per concept. Choose one preferred term and list alternative names under **Avoid**.
- Define what the concept means in ReceiptLens in one or two sentences. For a status or decision, describe the observable conditions that determine when it applies.
- Use **Not to be confused with** when readers might mix up two distinct concepts. Omit it when there is no likely confusion.
- Under **Code name**, record the corresponding class, table, field, or endpoint. Use `TBD` if the name has not been decided yet.
- Give a concrete example and list any relevant glossary entries under **Related**.
- Under **Source / decision**, link to the relevant project requirement, OpenSpec section, ADR, or GitHub issue. If the team discussed an ambiguous term, link to where the decision was recorded.
- Use the preferred terms consistently in the PRD, specs, code, tests, and UI. Update the glossary in the same pull request that introduces or changes a term in the spec or code.

Make sure `AGENTS.md` or `CLAUDE.md` references this file so coding agents can use the same terminology.

## Glossary entries structure

<!-- Copy the template below for each new term. Replace all placeholders in the copied entry. -->

**Definition:** <Explain what this concept means in ReceiptLens.>

**Not to be confused with:** <Name a related concept that could be confused with this one and explain the difference.>

**Avoid:** <List alternative names the team should avoid for this concept.>

**Code name:** <Enter the class, table, field, or endpoint name.>

**Example:** <Give one concrete example from ReceiptLens.>

**Related:** [[Related Term A]], [[Related Term B]]

**Source / decision:** <Link to the relevant requirement, OpenSpec section, ADR, or GitHub issue.>


## Example Entry — Line Item

**Definition:** A product or service listed on a receipt. A line item can include a description, quantity, unit price, and line amount.

**Not to be confused with:** *Ledger Entry* — a line item represents one purchase line on a receipt. A ledger entry records the expense in the ledger.

**Avoid:** receipt row, product row

**Code name:** `LineItem` (proposed)

**Example:** A receipt lists two coffees at ₪12.00 each as one line item with a quantity of 2 and a line amount of ₪24.00.

**Related:** [[Receipt]], [[Ledger Entry]]

**Source / decision:** [ReceiptLens project description](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm)


## Official Glossary

Owner: Shay Hahiashvili ([#3](https://github.com/tevel-schlez/ReceiptLens/issues/3)). The diagrams, invariants (INV-n) and open questions (Q-n) referred to below are in [domain-model.md](domain-model.md).

Terms already used in the team's issues are kept as written: *arithmetic validation*, *arithmetic contract*, *repair loop*, *repair attempt*, *repair limit*, *automatic posting*, *human review*. Where two issues use different words for one concept, the glossary picks one and lists the other under **Avoid**.

Code names marked *(proposed)* are not final. Whoever first writes the code confirms them in that PR and updates this file.

### Amount

**Definition:** A sum of money: an integer in the smallest unit of its currency, plus an ISO 4217 currency code. Deterministic code converts receipt text such as `"45,500"` into an Amount (currency normalisation). AI is not used for this.

**Not to be confused with:** *Total* — a Total is one specific Amount on a Receipt. Every money value in ReceiptLens is an Amount.

**Avoid:** price (alone), value, sum, number

**Code name:** `Amount` (value object, proposed): `Amount.value: int`, `Amount.currency: str`

**Example:** `"Rp 45,500"`, `"45.500"` and `"45 500"` all become `Amount(value=45500, currency="IDR")`. `"Rp 42000.00"` becomes 42000, not 4200000: one or two digits after the last separator are a decimal part. All these formats appear in CORD v2 (domain-model.md §10).

**Related:** [[Arithmetic Contract]], [[Receipt]]

**Source / decision:** domain-model.md §4, §7. Integers avoid floating-point rounding in exact comparisons (Q2).

### Arithmetic Contract

**Definition:** The set of rules a Receipt's own numbers must satisfy, checked at runtime: (INV-1) the Line Item amounts add up to the subtotal; (INV-2) subtotal + tax + service charge = total. It is the project's architectural hook. Refinements for a missing subtotal, discounts, tax-inclusive prices and rounding are proposed with CORD evidence in domain-model.md §10 (Q1, Q2, Q7).

**Not to be confused with:** *Arithmetic Validation* — the contract is the rules. Arithmetic Validation is the step that checks them.

**Avoid:** arithmetic invariants (as a separate term), math check, sum check, consistency rules

**Code name:** `ArithmeticContract` (proposed)

**Example:** Lines of Rp 20,000 and Rp 25,500 with subtotal Rp 45,500 satisfy INV-1.

**Related:** [[Arithmetic Validation]], [[Repair Loop]], [[Amount]]

**Source / decision:** [P1 project brief](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm) (hook), domain-model.md §5, §10. The final rules are decided in the OpenSpec requirements ([#1](https://github.com/tevel-schlez/ReceiptLens/issues/1)). The brief's rules as written pass only 53 of 100 correctly labelled dev receipts.

### Arithmetic Validation

**Definition:** The deterministic step that checks an extracted Receipt against every rule of the Arithmetic Contract and reports which rules failed. It never uses AI.

**Not to be confused with:** *Schema validation* — schema validation checks that the model output has the right shape and types. Arithmetic Validation checks whether the numbers agree.

**Avoid:** verification (alone), check (alone), arithmetic check

**Code name:** `validate_arithmetic()` returning a list of violated rules (proposed)

**Example:** On a receipt with subtotal Rp 45,500 and line amounts adding up to Rp 54,500, Arithmetic Validation reports `INV-1 violated: lines 54,500 ≠ subtotal 45,500`.

**Related:** [[Arithmetic Contract]], [[Repair Attempt]], [[Needs Review]]

**Source / decision:** [#1](https://github.com/tevel-schlez/ReceiptLens/issues/1), [#2](https://github.com/tevel-schlez/ReceiptLens/issues/2), domain-model.md §7

### Auto-posted

**Definition:** The status of a Receipt that the system posted to the Ledger with no human involved. The status is set only in the same transaction that appends the posting Ledger Entry. If that write fails, the Receipt stays `received` and posting is retried (INV-9). A Receipt is eligible to be Auto-posted **if and only if** all of these conditions hold after the last Repair Attempt:

| ID | Condition (each one is true or false and computed by deterministic code) |
| --- | --- |
| AP-1 | Extraction returned output, and that output passes schema validation. |
| AP-2 | `total` is present. |
| AP-3 | Arithmetic Validation reports no violated rule, within the Repair Limit. A missing tax, service charge or discount counts as 0. A missing subtotal is replaced by the sum of Line Item amounts (Q7). A rule that still cannot be evaluated counts as violated. |
| AP-4 | The Receipt is not a Duplicate. |
| AP-5 | `expense_category` is one value from the closed Expense Category list. |

Merchant and date are **not** conditions. CORD v2 does not label them, so a requirement on them could not be measured.

**Not to be confused with:** *Posted* — a receipt that a Reviewer confirmed during Human Review. Both create a Ledger Entry. Only Auto-posted entries are counted when measuring auto-post precision.

**Avoid:** auto-approved, accepted, validated, confirmed, verified

**Code name:** `ReceiptStatus.AUTO_POSTED` (proposed)

**Example:** A receipt passes INV-1 and INV-2 after one Repair Attempt (Repair Limit not reached), has a total, is new, and is categorised `food_and_drink`. It is Auto-posted.

**Related:** [[Needs Review]], [[Posting]], [[Receipt Status]], [[Repair Limit]]

**Source / decision:** [#3](https://github.com/tevel-schlez/ReceiptLens/issues/3), domain-model.md INV-3. Each AP-n condition is meant to become one verifiable claim in `docs/verifiability.md` ([#4](https://github.com/tevel-schlez/ReceiptLens/issues/4)).

### Correction

**Definition:** A recorded change by a Reviewer to one extracted Field of a Receipt, storing the old value, the new value, who changed it and when. It is never edited or deleted. If the Receipt is already posted, the Correction causes a reversal Ledger Entry and a new posting Ledger Entry.

**Not to be confused with:** *Repair Attempt* — a Repair Attempt is the system asking the VLM again. A Correction is a human's decision.

**Avoid:** edit, fix, update, override, amendment

**Code name:** `Correction` (proposed), `corrections` table

**Example:** A Reviewer changes `total` from Rp 54,500 to Rp 45,500 on an Auto-posted receipt. The system appends a reversal of the Rp 54,500 entry and a new Rp 45,500 posting.

**Related:** [[Ledger Entry]], [[Reviewer]], [[Field]]

**Source / decision:** [P1 project brief](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm) ("corrections are events"), domain-model.md INV-6. Storage is decided in the ADR ([#2](https://github.com/tevel-schlez/ReceiptLens/issues/2)).

### Duplicate

**Definition:** A Receipt whose content hash (SHA-256 of the uploaded image bytes) equals the content hash of a Receipt uploaded earlier. Detection is deterministic.

**Not to be confused with:** *Two purchases from the same shop* — two different photos are never Duplicates, even if every Field matches.

**Avoid:** copy, repeat, double

**Code name:** `Receipt.content_hash` (proposed), review reason `duplicate`

**Example:** The same file `IMG_0042.jpg` is uploaded twice. The second upload is a Duplicate and Needs Review.

**Related:** [[Receipt]], [[Needs Review]]

**Source / decision:** [P1 project brief](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm) ("duplicate detection (content hash)"). Hashing the image bytes vs. the Fields is open (Q4, [#2](https://github.com/tevel-schlez/ReceiptLens/issues/2)).

### Expense Category

**Definition:** The kind of spending a Receipt represents, chosen by an LLM from a closed list. It is one of the dimensions the team labels itself, because CORD v2 does not label it.

**Not to be confused with:** *Merchant* — the Merchant is who was paid. The Expense Category is what the money was spent on.

**Avoid:** type, tag, label, class

**Code name:** `ExpenseCategory` (enum, proposed), `Receipt.expense_category`

**Example:** A café receipt gets `food_and_drink`.

**Related:** [[Receipt]], [[Auto-posted]]

**Source / decision:** [P1 project brief](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm). The list itself is open (Q6, [#1](https://github.com/tevel-schlez/ReceiptLens/issues/1)).

### Extraction

**Definition:** The AI step in which a VLM reads a Receipt image and returns its Fields as structured, typed output. The output is untrusted until it passes schema validation and Arithmetic Validation.

**Not to be confused with:** *OCR* — OCR returns text only. Extraction returns typed Fields. The Tesseract + regex baseline is a second implementation of the same Extraction interface.

**Avoid:** parsing, reading, scanning, recognition

**Code name:** `Extractor` interface (proposed). Implementations: VLM extractor and baseline extractor.

**Example:** For one image, Extraction returns 3 Line Items, a subtotal, a tax and a total.

**Related:** [[Field]], [[Repair Attempt]], [[Arithmetic Validation]]

**Source / decision:** [#1](https://github.com/tevel-schlez/ReceiptLens/issues/1) ("field extraction"), domain-model.md §6

### Field

**Definition:** One named value on a Receipt that Extraction produces and evaluation scores: Merchant name, receipt date, each Line Item's description, quantity, unit price and line amount, and the receipt Amounts (subtotal, tax, service charge, total).

**Not to be confused with:** *Line Item* — a Line Item is a group of Fields for one purchase line.

**Avoid:** attribute, key, entity (in the NER sense)

**Code name:** a field path such as `total` or `line_items[2].unit_price` (proposed)

**Example:** `total = Rp 45,500` is one Field.

**Related:** [[Extraction]], [[Correction]]

**Source / decision:** [#1](https://github.com/tevel-schlez/ReceiptLens/issues/1), [#4](https://github.com/tevel-schlez/ReceiptLens/issues/4) ("field-level F1")

### Human Review

**Definition:** The activity in which a Reviewer looks at a Receipt that Needs Review, makes any Corrections, and then either confirms it (status `posted`) or rejects it (status `rejected`).

**Not to be confused with:** *Needs Review* — Needs Review is the receipt's status. Human Review is what the Reviewer does about it.

**Avoid:** manual mode, escalation, moderation, approval

**Code name:** review service and GUI review screen (proposed)

**Example:** A Reviewer opens a receipt flagged `arithmetic_failed`, corrects one line amount, and confirms it.

**Related:** [[Needs Review]], [[Review Queue]], [[Reviewer]], [[Correction]]

**Source / decision:** [#1](https://github.com/tevel-schlez/ReceiptLens/issues/1) ("human review")

### Ledger

**Definition:** The append-only record of all expenses. It is the ordered list of all Ledger Entries. A Ledger Entry is never changed or deleted, so the current books are computed from the full history (event-sourced).

**Not to be confused with:** *Review Queue* — the Ledger holds posted expenses. The Review Queue holds receipts that are not posted yet.

**Avoid:** books, journal (the team journal is something else), database, register

**Code name:** `Ledger` (proposed), `ledger_entries` table

**Example:** The March export lists all non-reversed posting entries whose receipt date is in March.

**Related:** [[Ledger Entry]], [[Correction]], [[Posting]]

**Source / decision:** [P1 project brief](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm) ("the ledger is event-sourced"), domain-model.md INV-4. Storage design is in the ADR ([#2](https://github.com/tevel-schlez/ReceiptLens/issues/2)).

### Ledger Entry

**Definition:** One immutable record in the Ledger. It is either a `posting` (records a Receipt's total as an expense) or a `reversal` (cancels an earlier posting).

**Not to be confused with:** *Line Item* — a Line Item is one line printed on a receipt. A Ledger Entry is one record in our books for a whole Receipt.

**Avoid:** transaction, record (alone), row, booking

**Code name:** `LedgerEntry` (proposed), `LedgerEntry.kind = posting | reversal`

**Example:** Entry #17 posts Rp 45,500 for receipt R-0042 with `posted_by = system`.

**Related:** [[Ledger]], [[Posting]], [[Correction]]

**Source / decision:** [#2](https://github.com/tevel-schlez/ReceiptLens/issues/2) ("ledger entries"), domain-model.md INV-4, INV-5, INV-7

### Line Item

**Definition:** A product or service listed on a receipt. A Line Item can include a description, quantity, unit price, and line amount. Only `line_amount` is required. It is the value used in INV-1.

**Not to be confused with:** *Ledger Entry* — a Line Item represents one purchase line on a receipt. A Ledger Entry records the expense in the Ledger.

**Avoid:** receipt row, product row, menu item (CORD's name for it: `menu`)

**Code name:** `LineItem` (proposed)

**Example:** A receipt lists two coffees at Rp 18,000 each as one Line Item with quantity 2 and line amount Rp 36,000.

**Related:** [[Receipt]], [[Ledger Entry]], [[Arithmetic Contract]]

**Source / decision:** Team template example entry, extended. [P1 project brief](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm)

### Merchant

**Definition:** The business that issued a Receipt. It is optional because CORD v2 removed store information from its published labels, and many receipts have no readable name.

**Not to be confused with:** *Expense Category* — see that entry.

**Avoid:** store, shop, vendor, seller, supplier

**Code name:** `Merchant` (proposed), `Receipt.merchant_id` (nullable)

**Example:** Receipts from "Kopi Kenangan" share one Merchant.

**Related:** [[Receipt]], [[Expense Category]]

**Source / decision:** [CORD README](https://github.com/clovaai/cord) (store_info removed from the published labels), domain-model.md §4

### Needs Review

**Definition:** The status of a Receipt where at least one Auto-posted condition (AP-1 to AP-5) is false. The Receipt waits in the Review Queue, and every failed condition is stored as a review reason.

| Review reason | Failed condition |
| --- | --- |
| `extraction_failed` | AP-1: no output (error or timeout) |
| `schema_invalid` | AP-1: output does not pass schema validation |
| `missing_total` | AP-2 |
| `arithmetic_failed` | AP-3: a rule is still violated when the Repair Limit is reached |
| `duplicate` | AP-4 |
| `no_category` | AP-5 |

**Not to be confused with:** *Human Review* — see that entry.

**Avoid:** flagged, rejected, failed, pending, escalated, manual

**Code name:** `ReceiptStatus.NEEDS_REVIEW`, `Receipt.review_reasons` (proposed)

**Example:** INV-2 still fails after the Repair Limit is reached. The receipt Needs Review with reason `arithmetic_failed`.

**Related:** [[Auto-posted]], [[Review Queue]], [[Human Review]]

**Source / decision:** [#3](https://github.com/tevel-schlez/ReceiptLens/issues/3). Storing the reasons makes the routing decision auditable and lets evaluation count failures by cause.

### Posting

**Definition:** Appending a `posting` Ledger Entry for a Receipt. The system does it for Auto-posted receipts (automatic posting). A Reviewer does it when confirming a receipt in Human Review. The entry and the new Receipt status are written in one transaction (INV-9).

**Not to be confused with:** *Upload* — uploading creates a Receipt. Posting records it in the Ledger.

**Avoid:** booking, committing, saving, recording

**Code name:** `post_to_ledger` (agent tool name from the project brief)

**Example:** Receipt R-0042 is posted by `system` at 10:02.

**Related:** [[Ledger Entry]], [[Auto-posted]]

**Source / decision:** [#1](https://github.com/tevel-schlez/ReceiptLens/issues/1) ("automatic posting"), [P1 project brief](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm)

### Receipt

**Definition:** One uploaded receipt image together with everything ReceiptLens derives from it: its Fields, Line Items, Expense Category, status and history. It is the aggregate root that owns its Line Items.

**Not to be confused with:** *Ledger Entry* — a Receipt is the source document. A Ledger Entry is what is recorded in the books.

**Avoid:** invoice, bill, document, ticket, image (alone)

**Code name:** `Receipt` (proposed), `receipts` table

**Example:** Receipt R-0042: image `IMG_0042.jpg`, 3 Line Items, total Rp 45,500, status `auto_posted`.

**Related:** [[Line Item]], [[Merchant]], [[Receipt Status]]

**Source / decision:** [P1 project brief](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm), domain-model.md §2

### Receipt Amounts

These short terms are the Amounts printed on a Receipt.

| Term | Definition | Avoid | Code name (proposed) | Related |
| ---- | ---------- | ----- | --------- | ------- |
| Subtotal | Sum of Line Item amounts before tax and service charge. Missing on 33 of 100 CORD dev receipts. Then the sum of Line Item amounts is used (Q7). | sub total, net | `Receipt.subtotal` (CORD: `subtotal_price`) | INV-1, INV-2 |
| Tax | Tax Amount for the whole receipt. Counts as 0 when absent. | VAT, PPN (use Tax in specs and code) | `Receipt.tax` (CORD: `tax_price`) | INV-2 |
| Service Charge | Service Amount for the whole receipt. Counts as 0 when absent. | service, tip, gratuity | `Receipt.service_charge` (CORD: `service_price`) | INV-2 |
| Total | The final Amount the customer paid. This is the Amount posted to the Ledger and scored by total exact match. | grand total, amount due, price | `Receipt.total` (CORD: `total_price`) | INV-2, AP-2 |
| Discount | *Proposed (Q1).* An Amount subtracted before the total. Present on 6 of 100 CORD dev receipts. Counts as 0 when absent. | promo, reduction | `Receipt.discount` (CORD: `discount_price`) | INV-2 |

### Receipt Status

**Definition:** Where a Receipt is in its lifecycle. It is exactly one of `received`, `auto_posted`, `needs_review`, `posted` or `rejected`. `received` lasts until the posting decision is made and, for a posted receipt, its Ledger Entry is written. The diagram is in domain-model.md §3.

**Avoid:** state, stage, phase

**Code name:** `ReceiptStatus` (enum, proposed)

**Example:** After upload and Extraction a Receipt is `received`, then becomes `auto_posted` or `needs_review`.

**Related:** [[Auto-posted]], [[Needs Review]], [[Human Review]]

**Source / decision:** domain-model.md §3

### Repair Attempt

**Definition:** One retry of Extraction after Arithmetic Validation fails. The worker re-prompts the VLM with the same image and the violated rule, and runs Arithmetic Validation again on the new output. Each attempt is counted, and its tokens are recorded.

**Not to be confused with:** *Correction* — see that entry. A retry after a network error is also not a Repair Attempt, because no rule was violated.

**Avoid:** retry (alone), re-extraction, self-correction, fix

**Code name:** `RepairAttempt` (proposed), `Receipt.repair_attempts`

**Example:** Attempt 1: "Line amounts add up to Rp 54,500 but you gave subtotal Rp 45,500. Re-read the line items and the subtotal."

**Related:** [[Repair Loop]], [[Repair Limit]], [[Arithmetic Validation]]

**Source / decision:** [#2](https://github.com/tevel-schlez/ReceiptLens/issues/2) ("repair attempt"), [#4](https://github.com/tevel-schlez/ReceiptLens/issues/4) ("re-prompting")

### Repair Limit

**Definition:** The maximum number of Repair Attempts for one Receipt. When it is reached and a rule is still violated, the Receipt Needs Review with reason `arithmetic_failed`.

**Not to be confused with:** *Token budget* — the Repair Limit counts attempts. Token cost is measured separately for the hook evaluation.

**Avoid:** retry limit, max retries, repair budget

**Code name:** `REPAIR_LIMIT` config value (proposed)

**Example:** With a Repair Limit of 2, a receipt gets at most 3 Extraction calls: the first one and 2 repairs.

**Related:** [[Repair Attempt]], [[Repair Loop]], [[Needs Review]]

**Source / decision:** [#1](https://github.com/tevel-schlez/ReceiptLens/issues/1) ("repair limit"). The value is set in the repair-loop ADR ([#2](https://github.com/tevel-schlez/ReceiptLens/issues/2)) (Q3).

### Repair Loop

**Definition:** The bounded cycle of Extraction → Arithmetic Validation → Repair Attempt. It ends when no rule is violated or the Repair Limit is reached. The hook measures how much total exact match it gains against how many tokens it costs.

**Avoid:** retry loop, self-healing, agent loop

**Code name:** part of the extraction worker (proposed)

**Example:** Run with the loop off (Repair Limit 0) and on, then compare total exact match and tokens per receipt on the dev split.

**Related:** [[Repair Attempt]], [[Repair Limit]], [[Arithmetic Contract]]

**Source / decision:** [#2](https://github.com/tevel-schlez/ReceiptLens/issues/2), [#4](https://github.com/tevel-schlez/ReceiptLens/issues/4) ("bounded repair loop")

### Review Queue

**Definition:** The list of all Receipts with status `needs_review`, oldest first.

**Avoid:** inbox, backlog, human queue

**Code name:** `list_review_queue` (agent tool), `receipts review list` (CLI). Both names come from the project brief.

**Example:** `receipts review list` shows 4 receipts, 3 with reason `arithmetic_failed`.

**Related:** [[Needs Review]], [[Human Review]]

**Source / decision:** [P1 project brief](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm)

### Reviewer

**Definition:** The person who does Human Review. In M1 this is the only human role.

**Avoid:** admin, operator, user (alone), auditor

**Code name:** `Correction.reviewer`, `LedgerEntry.posted_by = reviewer` (proposed)

**Related:** [[Human Review]], [[Correction]]

**Source / decision:** domain-model.md §8 (no user accounts in M1)
