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

### Agent

**Status:** Proposed, pending team decision.

**Definition:** A software agent that uses ReceiptLens through MCP, or through the CLI with an Agent token. It can make a Proposed Correction but can never confirm or reject a Receipt.

**Not to be confused with:** *Reviewer* — a Reviewer is a person and can confirm. An Agent cannot.

**Avoid:** bot, assistant, AI user

**Code name:** `agent` (actor value, proposed)

**Example:** Claude Code lists the Review Queue and makes a Proposed Correction for receipt R-0042.

**Related:** [[Reviewer]], [[Proposed Correction]]

**Source / decision:** [ADR 5](adr/m1-decisions.md)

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

### Auto-post Coverage

**Status:** Proposed, pending team decision.

**Definition:** The share of evaluated Receipts that are Auto-posted. Provisionally Posted Receipts are not counted.

**Not to be confused with:** *Auto-post Precision* — coverage is how many Receipts are Auto-posted. Precision is how many of those are right.

**Avoid:** auto-post rate, automation rate

**Code name:** `auto_post_coverage` (proposed)

**Example:** 60 of 100 Receipts are Auto-posted, so coverage is 60%.

**Related:** [[Auto-posted]], [[Auto-post Precision]]

**Source / decision:** [ADR 7](adr/m1-decisions.md)

### Auto-post Precision

**Status:** Proposed, pending team decision.

**Definition:** The share of Auto-posted Receipts whose total, and every line amount used in the Category Allocations, match their labels. Provisionally Posted Receipts are reported separately.

**Not to be confused with:** *Total exact match* — total exact match is measured over all evaluated Receipts and looks only at the total.

**Avoid:** auto-post accuracy

**Code name:** `auto_post_precision` (proposed)

**Example:** 57 of 60 Auto-posted Receipts match their labels, so precision is 95%.

**Related:** [[Auto-posted]], [[Auto-post Coverage]]

**Source / decision:** [ADR 1](adr/m1-decisions.md)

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

### Baseline

**Status:** Proposed, pending team decision.

**Definition:** The simplest credible implementation that the AI must beat. For Extraction it is Tesseract OCR with regular expressions, behind the same Extractor interface. It declares only the total and the receipt date, so every other Field is Not Extracted. It does not support Repair Attempts.

**Not to be confused with:** *Regression gate* — the gate compares a new version with an earlier one. The Baseline is a different approach.

**Avoid:** benchmark, reference model

**Code name:** baseline extractor (proposed)

**Example:** The Baseline finds the total on an image with one regular expression.

**Related:** [[Extraction]], [[Not Extracted]]

**Source / decision:** Course brief (P1: "Tesseract OCR + regex for total and date"), [Shared Extractor Interface ADR](adr/shared-extractor-interface.md) (Proposed)

### Blind Extraction

**Status:** Proposed, pending team decision.

**Definition:** An additional Extraction of the same image, made after a rule fails, where the model is not told which rule failed or what it returned before. It uses the same extraction request as the first Extraction: the image only. If enabled, each Blind Extraction consumes one attempt from the approved shared Repair Limit, also when it times out or fails schema validation. Whether to adopt Blind Extraction at all is still open (ADR 3).

**Not to be confused with:** *Repair Attempt* — a Repair Attempt tells the model which rule was violated. A Blind Extraction does not.

**Avoid:** blind re-read, retry, second reading

**Code name:** `BlindExtraction` (proposed)

**Example:** The Subtotal Rule fails, so the image is extracted three more times with the original prompt.

**Related:** [[Extraction]], [[Candidate Value]], [[Repair Attempt]]

**Source / decision:** [ADR 3](adr/m1-decisions.md)

### Candidate Value

**Status:** Proposed, pending team decision.

**Definition:** A value for one Field that appeared in the first Extraction or in a Blind Extraction and may replace the current value. It must have been read from the image.

**Not to be confused with:** *Calculated value* — a number that was only computed to satisfy a rule is never a Candidate Value.

**Avoid:** guess, alternative, suggestion

**Code name:** `CandidateValue` (proposed)

**Example:** A line amount is Rp 29,000 in two Extractions and Rp 24,000 in two. Both are Candidate Values.

**Related:** [[Blind Extraction]], [[Field]]

**Source / decision:** [ADR 3](adr/m1-decisions.md)

### Category Allocation

**Status:** Proposed, pending team decision.

**Definition:** The part of a posting that belongs to one Expense Category. The Category Allocations of a posting add up exactly to its total and are computed by deterministic code. *Conflicts with the current domain model, where a Ledger Entry has one category.*

**Not to be confused with:** *Line Item* — a Line Item is printed on the receipt. A Category Allocation is calculated and includes a share of tax, service charge and discounts.

**Avoid:** split, share, category amount

**Code name:** `CategoryAllocation` (proposed)

**Example:** A total of 110 with line amounts food 60 and office 40 becomes food 66 and office 44.

**Related:** [[Ledger Entry]], [[Expense Category]], [[Line Item]]

**Source / decision:** [ADR 1](adr/m1-decisions.md)

### Correction

**Definition:** A recorded change by a Reviewer to one extracted Field of a Receipt, storing the old value, the new value, who changed it and when. It is never edited or deleted. If the Receipt is already posted and the Correction changes what its active posting records (the total, currency, receipt date, a category, or a Category Allocation if Category Allocations are adopted; still open, ADR 1), it causes a reversal Ledger Entry and a new posting Ledger Entry, written together with the Correction. A Correction that changes only evidence, such as a quantity, causes no Ledger Entry.

**Not to be confused with:** *Repair Attempt* — a Repair Attempt is the system asking the VLM again. A Correction is a human's decision.

**Avoid:** edit, fix, update, override, amendment

**Code name:** `Correction` (proposed), `corrections` table

**Example:** A Reviewer changes `total` from Rp 54,500 to Rp 45,500 on an Auto-posted receipt. The system appends a reversal of the Rp 54,500 entry and a new Rp 45,500 posting.

**Related:** [[Ledger Entry]], [[Reviewer]], [[Field]]

**Source / decision:** [P1 project brief](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm) ("corrections are events"), domain-model.md INV-6, OpenSpec LED-09. Storage is proposed in the [Event-Sourced Ledger ADR](adr/event-sourced-ledger.md) (Proposed, [#2](https://github.com/tevel-schlez/ReceiptLens/issues/2)).

### Delivery Attempt

**Definition:** *Technical term.* One claim of a ProcessingJob by a worker. A claim that ends in a crash or a technical error still counts. When the configured number of Delivery Attempts is used up, the Receipt Needs Review with reason `processing_failed`.

**Not to be confused with:** *Repair Attempt* — a Repair Attempt is a model call because a rule failed, and counts against the Repair Limit. A Delivery Attempt is the worker running the whole job again because processing failed. Neither counts against the other.

**Avoid:** retry (alone), re-run, redelivery count

**Code name:** `processing_jobs.attempt_count`, `processing_jobs.max_attempts` (proposed)

**Example:** The worker stops during Extraction. The claim expires, another worker claims the job, and that is Delivery Attempt 2.

**Related:** [[ProcessingJob]], [[Needs Review]], [[Repair Attempt]]

**Source / decision:** [Asynchronous receipt processing ADR](adr/asynchronous-receipt-processing.md) §3–§5

### Duplicate

**Definition:** A Receipt whose content hash (SHA-256 of the uploaded image bytes) equals the content hash of an earlier Receipt, the original. Detection is deterministic and happens at upload. A Duplicate is created directly with status `needs_review` and review reason `duplicate`, refers to the original, and is never processed: it has no ProcessingJob, no Extraction and no Posting Policy decision. Of several identical uploads, even simultaneous ones, exactly one is the original.

**Not to be confused with:** *Two purchases from the same shop* — two different photos are never Duplicates, even if every Field matches. Matching different photos of one paper receipt is deferred.

**Avoid:** copy, repeat, double

**Code name:** `Receipt.content_hash`, `Receipt.duplicate_of` (proposed), review reason `duplicate`

**Example:** The same file `IMG_0042.jpg` is uploaded twice. The second upload returns a new receipt id with status `needs_review`, reason `duplicate`, and refers to the first.

**Related:** [[Receipt]], [[Needs Review]], [[ProcessingJob]]

**Source / decision:** [P1 project brief](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm) ("duplicate detection (content hash)"). Image bytes, not Fields (Q4), and immediate review: [asynchronous receipt processing ADR](adr/asynchronous-receipt-processing.md) §2.

### Expense Category

**Definition:** The kind of spending a Receipt represents, chosen by an LLM from a closed list. It is one of the dimensions the team labels itself, because CORD v2 does not label it.

**Not to be confused with:** *Merchant* — the Merchant is who was paid. The Expense Category is what the money was spent on.

**Avoid:** type, tag, label, class

**Code name:** `ExpenseCategory` (enum, proposed), `Receipt.expense_category`

**Example:** A café receipt gets `food_and_drink`.

**Related:** [[Receipt]], [[Auto-posted]]

**Source / decision:** [P1 project brief](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm). The list itself is open (Q6, [#1](https://github.com/tevel-schlez/ReceiptLens/issues/1)).

### Extraction

**Definition:** The step in which an extractor reads a Receipt image and returns its Fields as structured, typed output. In production the extractor is a VLM; the Baseline is a second implementation of the same Extractor interface. The output is untrusted until it passes schema validation and Arithmetic Validation. Further tries of the first Extraction after an error, a timeout or a schema failure belong to it and do not count against the Repair Limit.

**Not to be confused with:** *OCR* — OCR returns text only. Extraction returns typed Fields. *Expense Category assignment* — a separate LLM step outside the extractor.

**Avoid:** parsing, reading, scanning, recognition

**Code name:** `Extractor` interface (proposed). Implementations: VLM extractor and baseline extractor.

**Example:** For one image, Extraction returns 3 Line Items, a subtotal, a tax and a total.

**Related:** [[Field]], [[Repair Attempt]], [[Arithmetic Validation]]

**Source / decision:** [#1](https://github.com/tevel-schlez/ReceiptLens/issues/1) ("field extraction"), domain-model.md §6, [Shared Extractor Interface ADR](adr/shared-extractor-interface.md) (Proposed)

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

**Source / decision:** [P1 project brief](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm) ("the ledger is event-sourced"), domain-model.md INV-4. Storage design is proposed in the [Event-Sourced Ledger ADR](adr/event-sourced-ledger.md) (Proposed, [#2](https://github.com/tevel-schlez/ReceiptLens/issues/2)).

### Ledger Entry

**Definition:** One immutable record in the Ledger. It is either a `posting` (records a Receipt's total as an expense) or a `reversal` (cancels an earlier posting, which it references). A posting is active until a reversal cancels it; a Receipt has at most one active posting. *Proposed ([Event-Sourced Ledger ADR](adr/event-sourced-ledger.md)): a posting appended with a reversal after a Correction is a replacement posting and references the posting it replaces.*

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

### Line Rule

**Status:** Proposed, pending team decision.

**Definition:** The arithmetic rule that quantity x unit price - line discount equals the line amount. It is applied per Line Item. *Not in the current Arithmetic Contract.*

**Not to be confused with:** *Subtotal Rule* — the Line Rule looks inside one Line Item. The Subtotal Rule adds Line Items up.

**Avoid:** check A, line check

**Code name:** `LINE_RULE` (proposed)

**Example:** `Coffee 2 x 12,000 24,000` passes.

**Related:** [[Line Item]], [[Arithmetic Contract]], [[Rule Result]]

**Source / decision:** [ADR 2](adr/m1-decisions.md)

### Merchant

**Definition:** The business that issued a Receipt. It is optional because CORD v2 removed store information from its published labels, and many receipts have no readable name.

**Not to be confused with:** *Expense Category* — see that entry.

**Avoid:** store, shop, vendor, seller, supplier

**Code name:** `Merchant` (proposed), `Receipt.merchant_id` (nullable)

**Example:** Receipts from "Kopi Kenangan" share one Merchant.

**Related:** [[Receipt]], [[Expense Category]]

**Source / decision:** [CORD README](https://github.com/clovaai/cord) (store_info removed from the published labels), domain-model.md §4

### Needs Review

**Definition:** The status of a Receipt where at least one Auto-posted condition (AP-1 to AP-5) is false, or could not be evaluated because processing failed. The Receipt waits in the Review Queue, and every reason is stored as a review reason.

| Review reason | Failed condition | Set by |
| --- | --- | --- |
| `extraction_failed` | AP-1: the model returned no output (error or timeout) after the configured tries and fallback | Posting Policy |
| `schema_invalid` | AP-1: output does not pass schema validation | Posting Policy |
| `missing_total` | AP-2 | Posting Policy |
| `arithmetic_failed` | AP-3: a rule is still violated when the Repair Limit is reached | Posting Policy |
| `duplicate` | AP-4: set at upload. The Receipt is never processed. | Ingestion |
| `no_category` | AP-5 | Posting Policy |
| `processing_failed` | None could be evaluated: every Delivery Attempt failed for a technical reason (stopped worker, storage error, Ledger writes that keep failing). The underlying error is stored with the Receipt. | Processing, after the last Delivery Attempt |

`extraction_failed` is only for a failure of the model. A technical failure of the processing itself is always `processing_failed`.

**Not to be confused with:** *Human Review* — see that entry.

**Avoid:** flagged, rejected, failed, pending, escalated, manual

**Code name:** `ReceiptStatus.NEEDS_REVIEW`, `Receipt.review_reasons` (proposed)

**Example:** INV-2 still fails after the Repair Limit is reached. The receipt Needs Review with reason `arithmetic_failed`.

**Related:** [[Auto-posted]], [[Review Queue]], [[Human Review]]

**Source / decision:** [#3](https://github.com/tevel-schlez/ReceiptLens/issues/3). Storing the reasons makes the routing decision auditable and lets evaluation count failures by cause.

### Not Extracted

**Status:** Proposed, pending team decision.

**Definition:** The state of a Field that the extractor does not extract at all, so nothing is known about it. Each extractor declares the Fields it extracts, and deterministic code marks every other Field Not Extracted. The extractor never sets this state: output that sets it fails schema validation. Line Items that are Not Extracted are never an empty list. In arithmetic rules a Not Extracted Field is treated like an Unreadable one, and field-level F1 counts it as a miss.

**Not to be confused with:** *Not Printed* — a Not Printed Field is known to be absent from the receipt. *Unreadable* — an Unreadable Field is on the receipt, and the extractor tried to read it.

**Avoid:** skipped, not read, unknown (alone)

**Code name:** `not_extracted` (proposed)

**Example:** The Baseline extracts only the total and the date, so the Line Items and the subtotal of every receipt it processes are Not Extracted.

**Related:** [[Not Printed]], [[Unreadable]], [[Baseline]], [[Field]]

**Source / decision:** PR [#6](https://github.com/tevel-schlez/ReceiptLens/pull/6) review, [ADR 2](adr/m1-decisions.md), [Shared Extractor Interface ADR](adr/shared-extractor-interface.md) (Proposed)

### Not Printed

**Status:** Proposed, pending team decision.

**Definition:** The state of a Field that does not appear on the receipt. In arithmetic rules it counts as 0 only for a discount, tax, service charge, other charge, printed rounding or line amount (VAL-08). A Not Printed subtotal, date or total follows its own rule; the total never counts as 0.

**Not to be confused with:** *Unreadable* — an Unreadable Field is on the receipt but cannot be read. *Not Extracted* — the extractor did not look for the Field.

**Avoid:** missing (alone), empty, null

**Code name:** `not_printed` (proposed)

**Example:** A receipt with no tax line has tax Not Printed.

**Related:** [[Unreadable]], [[Field]]

**Source / decision:** [ADR 2](adr/m1-decisions.md)

### Other Charge

**Status:** Proposed, pending team decision.

**Definition:** An Amount added to a receipt that is neither tax nor service charge. Counts as 0 when Not Printed.

**Not to be confused with:** *Service Charge* — see Receipt Amounts.

**Avoid:** extra, fee (alone)

**Code name:** `Receipt.other_charge` (proposed; CORD: `othersvc_price`)

**Example:** A packaging charge of Rp 2,000.

**Related:** [[Total Rule]], [[Receipt Amounts]]

**Source / decision:** [ADR 2](adr/m1-decisions.md)

### Plausible Range

**Status:** Proposed, pending team decision.

**Definition:** The configured lowest and highest believable total for a currency. A Receipt whose total is outside it Needs Review, because arithmetic rules cannot see a scale error.

**Not to be confused with:** *Tolerance* — a tolerance compares two numbers. A Plausible Range looks at one total.

**Avoid:** amount cap, limit (alone)

**Code name:** `PLAUSIBLE_RANGE` config value (proposed)

**Example:** A total of Rp 25 is below the range for IDR, so the Receipt Needs Review.

**Related:** [[Amount]], [[Needs Review]]

**Source / decision:** [ADR 6](adr/m1-decisions.md)

### Posting

**Definition:** Appending a `posting` Ledger Entry for a Receipt. The system does it for Auto-posted receipts (automatic posting). A Reviewer does it when confirming a receipt in Human Review, and when a Correction changes what the active posting records (together with a reversal). The entry and the new Receipt status are written in one transaction (INV-9).

**Not to be confused with:** *Upload* — uploading creates a Receipt. Posting records it in the Ledger.

**Avoid:** booking, committing, saving, recording

**Code name:** `post_to_ledger` (agent tool name from the project brief)

**Example:** Receipt R-0042 is posted by `system` at 10:02.

**Related:** [[Ledger Entry]], [[Auto-posted]]

**Source / decision:** [#1](https://github.com/tevel-schlez/ReceiptLens/issues/1) ("automatic posting"), [P1 project brief](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm)

### Posting Policy

**Status:** Proposed, pending team decision.

**Definition:** The deterministic set of conditions that decides whether a Receipt is Auto-posted, Provisionally Posted or Needs Review, and records the review reasons.

**Not to be confused with:** *Arithmetic Validation* — Arithmetic Validation reports Rule Results. The Posting Policy decides what happens.

**Avoid:** gate, router, decision engine

**Code name:** `decide_posting()` (proposed)

**Example:** A Receipt with a Line Rule failure and passing subtotal and total rules is Provisionally Posted.

**Related:** [[Auto-posted]], [[Provisionally Posted]], [[Needs Review]]

**Source / decision:** [ADR 2](adr/m1-decisions.md)

### Printed Rounding

**Status:** Proposed, pending team decision.

**Definition:** A rounding Amount shown on its own line of a receipt. It can be negative. Counts as 0 when Not Printed.

**Not to be confused with:** *Tolerance* — Printed Rounding is on the receipt. A tolerance is a rule setting.

**Avoid:** rounding error, adjustment

**Code name:** `Receipt.printed_rounding` (proposed)

**Example:** A line `Rounding -50`.

**Related:** [[Total Rule]], [[Receipt Amounts]]

**Source / decision:** [ADR 2](adr/m1-decisions.md)

### ProcessingJob

**Definition:** *Technical term.* The durable record of background work for one Receipt that requires processing. It is saved in the same database transaction as the Receipt, before the upload is acknowledged. Only Receipts that are not Duplicates have one. Its state is `queued`, `running`, `done` (the Receipt was decided) or `dead` (every Delivery Attempt failed). It is an infrastructure concept, not a domain entity.

**Not to be confused with:** *Receipt Status* — the ProcessingJob's state describes the job. The Receipt Status describes the Receipt.

**Avoid:** task, message

**Code name:** `processing_jobs` table (proposed)

**Example:** An upload of a new image commits a Receipt `received` and a ProcessingJob `queued`, then returns `202 Accepted`. A worker claims the job and the job ends `done`.

**Related:** [[Delivery Attempt]], [[Receipt Status]], [[Duplicate]]

**Source / decision:** [Asynchronous receipt processing ADR](adr/asynchronous-receipt-processing.md) §2–§3

### Proposed Correction

**Status:** Proposed, pending team decision.

**Definition:** A change to a Field suggested by an Agent or a Reviewer that has not been applied. It changes nothing until a Reviewer makes it a Correction.

**Not to be confused with:** *Correction* — a Correction has been made by a Reviewer.

**Avoid:** draft, suggestion, pending edit

**Code name:** `propose_correction` (agent tool name from the project brief)

**Example:** An Agent proposes changing `line_items[2].line_amount` to Rp 24,000.

**Related:** [[Correction]], [[Agent]], [[Reviewer]]

**Source / decision:** [ADR 5](adr/m1-decisions.md)

### Provisionally Posted

**Status:** Proposed, pending team decision.

**Definition:** The status of a Receipt that the system posted to the Ledger and that also waits in the Review Queue, because its posted Amounts are supported but something else needs a human. *Not in the current domain model, where queued Receipts are not posted.*

**Not to be confused with:** *Needs Review* — a Receipt that Needs Review is not in the Ledger. A Provisionally Posted Receipt is.

**Avoid:** provisional (alone), soft-posted, pending

**Code name:** `ReceiptStatus.PROVISIONALLY_POSTED` (proposed)

**Example:** Subtotal and total rules pass, but one quantity does not match its line amount.

**Related:** [[Auto-posted]], [[Needs Review]], [[Review Queue]]

**Source / decision:** [ADR 2](adr/m1-decisions.md)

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

**Definition:** Where a Receipt is in its lifecycle. It is exactly one of `received`, `auto_posted`, `needs_review`, `posted` or `rejected`. `received` lasts until the posting decision is made and, for a posted receipt, its Ledger Entry is written. A Duplicate skips `received` and starts as `needs_review`. A Receipt whose Delivery Attempts are all used up moves from `received` to `needs_review` with reason `processing_failed`. The diagram is in domain-model.md §3.

**Not to be confused with:** *ProcessingJob state* — `queued`, `running`, `done` and `dead` describe the background job, not the Receipt.

**Avoid:** state, stage, phase

**Code name:** `ReceiptStatus` (enum, proposed)

**Example:** After upload a Receipt is `received`, then becomes `auto_posted` or `needs_review`. A Duplicate upload is `needs_review` from the start.

**Related:** [[Auto-posted]], [[Needs Review]], [[Human Review]]

**Source / decision:** domain-model.md §3

### Repair Attempt

**Definition:** One feedback-guided model call after Arithmetic Validation fails. The worker re-prompts the VLM with the same image and the violated rule, or the Unreadable Field, and runs Arithmetic Validation again on the new output. Each attempt consumes one call from the Repair Limit, also when it times out or fails schema validation; repeating it is another Repair Attempt. Its tokens are recorded. If the proposed rule REP-06 is adopted (still open, ADR 3), the prompt does not state the value that would make the rule pass.

**Not to be confused with:** *Correction* — see that entry. A further try of the first Extraction after an error is also not a Repair Attempt, because no rule was violated. Nor is a *Delivery Attempt* — see that entry. Repair Attempts and Blind Extractions share the Repair Limit.

**Avoid:** retry (alone), re-extraction, self-correction, fix

**Code name:** `RepairAttempt` (proposed), `Receipt.repair_attempts`

**Example:** Attempt 1: "The line amounts do not add up to the subtotal. Re-read the line items and the subtotal." Under the proposed REP-06, the prompt states no amount, because the sum of the line amounts would give away the value the rule needs (REP-06).

**Related:** [[Repair Loop]], [[Repair Limit]], [[Arithmetic Validation]]

**Source / decision:** [#2](https://github.com/tevel-schlez/ReceiptLens/issues/2) ("repair attempt"), [#4](https://github.com/tevel-schlez/ReceiptLens/issues/4) ("re-prompting")

### Repair Limit

**Definition:** The maximum number of Blind Extractions and Repair Attempts together for one Receipt: one shared limit. The first Extraction does not count. Every Repair Attempt counts against it, and so does every Blind Extraction if Blind Extraction is adopted (still open, ADR 3); there is no separate limit for Blind Extractions. The count holds for the Receipt as a whole: a repair call that was started counts even if the worker stopped before saving it, and a new Delivery Attempt does not reset it. When the limit is reached and a rule is still violated, the Receipt Needs Review with reason `arithmetic_failed`.

**Not to be confused with:** *Token budget* — the Repair Limit counts model calls. Token cost is measured separately for the hook evaluation. *Delivery Attempts* — those count how often the whole job ran, not repair calls.

**Avoid:** retry limit, max retries, repair budget, Blind Extraction limit

**Code name:** `REPAIR_LIMIT` config value (proposed)

**Example:** With a Repair Limit of 4, a failing receipt gets at most 4 repair calls after its first Extraction, in any mix of Blind Extractions and Repair Attempts. A repair call that times out still counts; further tries of the first Extraction do not. If the worker stops after the third repair call, the next Delivery Attempt may make only 1 more.

**Related:** [[Repair Attempt]], [[Blind Extraction]], [[Repair Loop]], [[Needs Review]], [[Delivery Attempt]]

**Source / decision:** [#1](https://github.com/tevel-schlez/ReceiptLens/issues/1) ("repair limit"). Shared limit and persistence across redelivery: [asynchronous receipt processing ADR](adr/asynchronous-receipt-processing.md) §6. The proposed default is 4 ([proposed defaults](adr/asynchronous-receipt-processing.md#proposed-defaults)), to be measured on `dev` (Q3). Whether to adopt Blind Extraction, and if so the rule for switching from Blind Extractions to Repair Attempts, are open.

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

### Rule Result

**Status:** Proposed, pending team decision.

**Definition:** The result of one arithmetic rule: `pass`, `fail`, `not_applicable` or `uncheckable`. *The current glossary treats a rule that cannot be evaluated as violated.*

**Not to be confused with:** *Posting outcome* — a Rule Result concerns one rule. The Posting Policy combines them.

**Avoid:** check status

**Code name:** `RuleResult` (enum, proposed)

**Example:** A line with no printed unit price gives `not_applicable` for the Line Rule.

**Related:** [[Arithmetic Validation]], [[Not Printed]], [[Unreadable]]

**Source / decision:** [ADR 2](adr/m1-decisions.md)

### Subtotal Rule

**Status:** Proposed, pending team decision.

**Definition:** The arithmetic rule that line amounts add up to the printed subtotal, or to subtotal + tax, or to subtotal + tax + service charge. Refines INV-1.

**Not to be confused with:** *Total Rule* — see that entry.

**Avoid:** check B

**Code name:** `SUBTOTAL_RULE` (proposed)

**Example:** Lines of 10,000 and 14,000 with subtotal 24,000 pass.

**Related:** [[Arithmetic Contract]], [[Tax Treatment]], [[Total Rule]]

**Source / decision:** [ADR 2](adr/m1-decisions.md)

### Tax Treatment

**Status:** Proposed, pending team decision.

**Definition:** How tax relates to the printed prices: `added`, `included`, `lines_include_tax` or `lines_include_tax_and_service`. Arithmetic Validation records the one that satisfies the rules.

**Not to be confused with:** *Tax* — Tax is an Amount. Tax Treatment says how it takes part in the rules.

**Avoid:** tax mode, tax type

**Code name:** `TaxTreatment` (enum, proposed)

**Example:** Subtotal 24,000, tax 2,400 and total 26,400 match `added`.

**Related:** [[Subtotal Rule]], [[Total Rule]]

**Source / decision:** [ADR 2](adr/m1-decisions.md)

### Total Rule

**Status:** Proposed, pending team decision.

**Definition:** The arithmetic rule that subtotal - discount + service charge + other charge + printed rounding + tax (unless already included) equals the printed total. Refines INV-2.

**Not to be confused with:** *Subtotal Rule* — the Subtotal Rule compares Line Items with the subtotal.

**Avoid:** check C

**Code name:** `TOTAL_RULE` (proposed)

**Example:** Subtotal 24,000 + tax 2,400 = total 26,400.

**Related:** [[Arithmetic Contract]], [[Tax Treatment]], [[Subtotal Rule]]

**Source / decision:** [ADR 2](adr/m1-decisions.md)

### Uncategorized

**Status:** Proposed, pending team decision.

**Definition:** The system value for a Line Item that received no valid Expense Category. AI cannot choose it. *The current glossary sends such Receipts to Needs Review (AP-5).*

**Not to be confused with:** *`other`* — `other` is a valid category chosen by AI.

**Avoid:** unknown, none

**Code name:** `uncategorized` (proposed)

**Example:** The categorizer skips one Line Item on every try, so it becomes Uncategorized.

**Related:** [[Expense Category]], [[Provisionally Posted]]

**Source / decision:** [ADR 8](adr/m1-decisions.md)

### Undated

**Status:** Proposed, pending team decision.

**Definition:** The state of a posting whose Receipt has no valid date. It belongs to no month until a Reviewer adds the date.

**Not to be confused with:** *Posting time* — `posted_at` is when the system posted it, not the receipt date.

**Avoid:** dateless, no-date

**Code name:** `receipt_date = null` (proposed)

**Example:** A posted Receipt with a torn-off date appears in the Undated count of the monthly report.

**Related:** [[Auto-posted]], [[Ledger]]

**Source / decision:** [ADR 4](adr/m1-decisions.md)

### Unreadable

**Status:** Proposed, pending team decision.

**Definition:** The state of a Field that is printed on the receipt but cannot be read or normalised. A rule that needs it is `uncheckable`.

**Not to be confused with:** *Not Printed* and *Not Extracted* — see those entries.

**Avoid:** missing (alone), illegible

**Code name:** `unreadable` (proposed)

**Example:** A smudged subtotal.

**Related:** [[Not Printed]], [[Rule Result]]

**Source / decision:** [ADR 2](adr/m1-decisions.md)
