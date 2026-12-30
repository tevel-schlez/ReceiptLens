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

<details>
<summary>Glossary entry template &amp; example (click to expand)</summary>

### Glossary entries structure

<!-- Copy the template below for each new term. Replace all placeholders in the copied entry. -->

**Definition:** <Explain what this concept means in ReceiptLens.>

**Not to be confused with:** <Name a related concept that could be confused with this one and explain the difference.>

**Avoid:** <List alternative names the team should avoid for this concept.>

**Code name:** <Enter the class, table, field, or endpoint name.>

**Example:** <Give one concrete example from ReceiptLens.>

**Related:** [[Related Term A]], [[Related Term B]]

**Source / decision:** <Link to the relevant requirement, OpenSpec section, ADR, or GitHub issue.>

### Example Entry — Line Item

**Definition:** A product or service listed on a receipt. A line item can include a description, quantity, unit price, and line amount.

**Not to be confused with:** *Ledger Entry* — a line item represents one purchase line on a receipt. A ledger entry records the expense in the ledger.

**Avoid:** receipt row, product row

**Code name:** `LineItem` (proposed)

**Example:** A receipt lists two coffees at ₪12.00 each as one line item with a quantity of 2 and a line amount of ₪24.00.

**Related:** [[Receipt]], [[Ledger Entry]]

**Source / decision:** [ReceiptLens project description](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm)

</details>


## Official Glossary

Owner: Roni Ostrovsky ([#20](https://github.com/tevel-schlez/ReceiptLens/issues/20)), since the [handover](m2-ownership.md) of 2026-12-29. Owner until then: Shay Hahiashvili ([#3](https://github.com/tevel-schlez/ReceiptLens/issues/3)). The diagrams, invariants (INV-n) and open questions (Q-n) referred to below are in [domain-model.md](domain-model.md).

Terms already used in the team's issues are kept as written: *arithmetic validation*, *arithmetic contract*, *repair loop*, *repair attempt*, *repair limit*, *automatic posting*, *human review*. Where two issues use different words for one concept, the glossary picks one and lists the other under **Avoid**.

Code names marked *(proposed)* are not final. Whoever first writes the code confirms them in that PR and updates this file.

**Status** lines: *Decided* means the group agreed on it (date and place given). *Proposed* means it still needs a team decision. *Not adopted* means the group rejected it; the entry stays so that nobody brings the word back with another meaning. The group decisions of 2026-12-05 are in [journal.md](journal.md): one list of Auto-posted conditions (AP-1 to AP-8), every one must hold, so there is no Provisionally Posted outcome; one Expense Category per Receipt; exact comparison in the arithmetic rules (ADR 2).

### Active Posting

**Status:** Decided (domain-model.md INV-7, INV-9).

**Definition:** A `posting` Ledger Entry that no `reversal` cancels. A Receipt has at most one. It is what queries, reports and exports count.

**Not to be confused with:** *Posting* — Posting is the act of appending the entry. An Active Posting is an entry that is still in force.

**Avoid:** current entry, live entry, valid posting

**Code name:** derived from `ledger_entries` (proposed)

**Example:** After a Correction of the total, the Rp 54,500 posting is reversed and the new Rp 45,500 posting is the Active Posting.

**Related:** [[Ledger Entry]], [[Posting]], [[Correction]]

**Source / decision:** domain-model.md INV-7, INV-9, OpenSpec LED-03, LED-06

### Agent

**Status:** Term proposed. What an Agent may do was decided by the group on 2026-12-25 ([journal](journal.md)). [ADR 5](adr/0005-reviewer-authorization.md) was accepted on 2026-12-26.

**Definition:** A software agent that uses ReceiptLens through MCP, or through the CLI, with an [[Agent Token]]. It can make a Proposed Correction, but it can never confirm or reject a Receipt or apply a Correction. MCP and the CLI do not offer these actions.

**Not to be confused with:** *Reviewer* — a Reviewer is a person and can confirm. An Agent cannot.

**Avoid:** bot, assistant, AI user

**Code name:** `agent` (actor value, proposed)

**Example:** Claude Code lists the Review Queue and makes a Proposed Correction for receipt R-0042.

**Related:** [[Agent Token]], [[Reviewer]], [[Proposed Correction]]

**Source / decision:** [ADR 5](adr/0005-reviewer-authorization.md)

### Agent Token

**Status:** Proposed by Roni on 2026-12-28 (#20).

**Definition:** The credential that an Agent sends through the CLI or MCP. It carries the permissions of an Agent and nothing more, and every action made with it is recorded with actor Agent.

**Not to be confused with:** *Personal CLI Token* — it belongs to a Reviewer, and actions made with it are recorded in that Reviewer's name.

**Avoid:** API key, bot token, access token

**Code name:** `RECEIPTLENS_AGENT_TOKEN`, `agent_token` (proposed)

**Example:** Claude Code runs `receipts ingest` with an Agent Token, and the upload is recorded with actor Agent and interface `cli`.

**Related:** [[Agent]], [[Personal CLI Token]]

**Source / decision:** OpenSpec CLI-01, CLI-15, REV-07

### Agent Tool

**Status:** Proposed by Tevel on 2026-12-30 (#18), and approved by Roni on the same day ([PR #28](https://github.com/tevel-schlez/ReceiptLens/pull/28#issuecomment-8232941318)).

**Definition:** One operation that ReceiptLens offers to an Agent through MCP. There are six: `ingest_receipt`, `get_receipt`, `list_review_queue`, `propose_correction`, `post_to_ledger` and `query_ledger`. Each has a CLI command that gives the same data. The CLI commands of `get_receipt`, `propose_correction`, `post_to_ledger` and `query_ledger` are called Agent commands.

**Not to be confused with:** *Agent* — the Agent is the software that calls an Agent Tool. An Agent Tool never decides a Receipt.

**Avoid:** plugin

**Code name:** the six names above (from the project brief)

**Example:** Claude Code calls `get_receipt` for R-0042 and then `propose_correction` with `dry_run`.

**Related:** [[Agent]], [[Agent Token]], [[Proposed Correction]]

**Source / decision:** course brief (§1.4 and P1), OpenSpec AGT-01

### Amount

**Definition:** A sum of money: an integer in the smallest unit of its currency, plus an ISO 4217 currency code. Deterministic code converts receipt text such as `"45,500"` into an Amount (currency normalisation). AI is not used for this.

**Not to be confused with:** *Total* — a Total is one specific Amount on a Receipt. Every money value in ReceiptLens is an Amount.

**Avoid:** price (alone), value, sum, number

**Code name:** `Amount` (value object): `Amount.value: int`, `Amount.currency: str`

**Example:** `"Rp 45,500"`, `"45.500"` and `"45 500"` all become `Amount(value=45500, currency="IDR")`. `"Rp 42000.00"` becomes 42000, not 4200000: one or two digits after the last separator are a decimal part. IDR has 0 decimal places, so `"Rp 5272.73"` is rounded half up to 5273 (ADR 6). All these formats appear in CORD v2 (domain-model.md §10).

**Related:** [[Arithmetic Contract]], [[Receipt]]

**Source / decision:** domain-model.md §4, §7. Integers avoid floating-point rounding in exact comparisons (Q2).

### Arithmetic Contract

**Definition:** The set of rules a Receipt's own numbers must satisfy, checked at runtime: the Line Rule, the Subtotal Rule (INV-1) and the Total Rule (INV-2). One Tax Treatment must satisfy the Subtotal and Total Rules together. Amounts are compared exactly, with no Tolerance. It is the project's architectural hook.

**Not to be confused with:** *Arithmetic Validation* — the contract is the rules. Arithmetic Validation is the step that checks them.

**Avoid:** arithmetic invariants (as a separate term), math check, sum check, consistency rules

**Code name:** none of its own. The rules are in the module `receiptlens_core.arithmetic`

**Example:** Lines of Rp 20,000 and Rp 25,500 with subtotal Rp 45,500 satisfy the Subtotal Rule.

**Related:** [[Arithmetic Validation]], [[Line Rule]], [[Subtotal Rule]], [[Total Rule]], [[Tax Treatment]], [[Repair Loop]]

**Source / decision:** [P1 project brief](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm) (hook). Rules: [ADR 2](adr/0002-arithmetic-rules-and-posting-outcomes.md), OpenSpec VAL-08 to VAL-13, group decision 2026-12-05. On the 100 CORD validation labels, the brief's rules as written pass 53; ADR 2's rules pass 90 (domain-model.md §10).

### Arithmetic Validation

**Definition:** The deterministic step that checks an extracted Receipt against every rule of the Arithmetic Contract. It reports one Rule Result per rule and the Tax Treatment used. It never uses AI.

**Not to be confused with:** *Schema validation* — schema validation checks that the model output has the right shape and types. Arithmetic Validation checks whether the numbers agree.

**Avoid:** verification (alone), check (alone), arithmetic check

**Code name:** `validate_arithmetic()`, returning the Rule Results as an `ArithmeticResult`

**Example:** On a receipt with subtotal Rp 45,500 and line amounts adding up to Rp 54,500, Arithmetic Validation reports the Subtotal Rule as `fail`.

**Related:** [[Arithmetic Contract]], [[Rule Result]], [[Repair Attempt]], [[Needs Review]]

**Source / decision:** [#1](https://github.com/tevel-schlez/ReceiptLens/issues/1), [#2](https://github.com/tevel-schlez/ReceiptLens/issues/2), domain-model.md §7

### Auto-post Coverage

**Status:** Decided with [ADR 7](adr/0007-dataset-split-and-thresholds.md), accepted on 2026-12-26. Its thresholds stay drafts until they are frozen.

**Definition:** The share of evaluated Receipts that are Auto-posted.

**Not to be confused with:** *Auto-post Precision* — coverage is how many Receipts are Auto-posted. Precision is how many of those are right.

**Avoid:** auto-post rate, automation rate

**Code name:** `auto_post_coverage` (proposed)

**Example:** 60 of 100 Receipts are Auto-posted, so coverage is 60%.

**Related:** [[Auto-posted]], [[Auto-post Precision]]

**Source / decision:** [ADR 7](adr/0007-dataset-split-and-thresholds.md)

### Auto-post Precision

**Status:** Decided with [ADR 7](adr/0007-dataset-split-and-thresholds.md), accepted on 2026-12-26. Its thresholds stay drafts until they are frozen.

**Definition:** The share of Auto-posted Receipts whose total matches its label and, where the team labelled the category, whose Expense Category matches that label. Receipts confirmed by a Reviewer (`posted`) are not counted. The total-only share is reported beside it.

**Not to be confused with:** *Total Exact Match* — measured over all evaluated Receipts and looks only at the total. *Production Replacement Rate* — measured on live Receipts from later Corrections, not against labels.

**Avoid:** auto-post accuracy

**Code name:** `auto_post_precision` (proposed)

**Example:** 57 of 60 Auto-posted Receipts match their labels, so precision is 95%.

**Related:** [[Auto-posted]], [[Auto-post Coverage]], [[Total Exact Match]], [[Dataset Split]]

**Source / decision:** proposed in [ADR 1](adr/0001-ledger-entries-and-category-allocations.md) with Category Allocations; changed to total + Expense Category after the group decision of 2026-12-05 (one category per Receipt). The category is checked only where the team labelled it, as the safety gate in [ADR 7](adr/0007-dataset-split-and-thresholds.md) and `docs/verifiability.md` measures it.

### Auto-posted

**Definition:** The status of a Receipt that the system posted to the Ledger with no human involved. The status is set only in the same transaction that appends the posting Ledger Entry. If that write fails, the Receipt stays `received` and posting is retried (INV-9). A Receipt is eligible to be Auto-posted **if and only if** every one of these conditions holds after the last repair call. If any one fails, the Receipt Needs Review with the reason shown. There is no third outcome.

| ID | Condition (each one is true or false and computed by deterministic code) | Review reason when false |
| --- | --- | --- |
| AP-1 | Extraction returned output, and that output passes schema validation. | `extraction_failed`, `schema_invalid` |
| AP-2 | `total` is printed and read. | `missing_total` |
| AP-3 | Within the Repair Limit: the Total Rule gives `pass`; the Subtotal Rule gives `pass` or `not_applicable`; the Line Rule does not give `fail`; no line amount is Unreadable or Not Extracted, except on a Voided Line Item *(added by Shay on 2026-12-25, approved by the group on 2026-12-26)*. | `arithmetic_failed` (the Subtotal or Total Rule gives `fail`), `arithmetic_uncheckable` (the Total or Subtotal Rule gives `uncheckable`), `arithmetic_not_applicable` (the Total Rule gives `not_applicable`), `unreadable_line_amount`, `line_rule_failed` |
| AP-4 | The Receipt is not a Duplicate. | `duplicate` (set at upload) |
| AP-5 | `expense_category` is one value from the closed Expense Category list. | `no_category` |
| AP-6 | All Amounts have one currency, it is a Supported Currency, and the amount separators are used consistently. | `currency_conflict`, `unsupported_currency`, `inconsistent_separators` |
| AP-7 | The total is inside the Plausible Range for its currency. | `total_out_of_range` |
| AP-8 | No repair was needed, or the repair is classified `non_posted_field` or `two_rules`. | `risky_repair` (`risky`), `repaired_amount` (`one_rule` or `several_fields`) |

Merchant and date are **not** conditions. CORD v2 does not label them, so a requirement on them could not be measured. A Receipt with no valid date can be Auto-posted and its posting is Undated; `missing_date` is added as a review reason only when the Receipt Needs Review for another reason (OpenSpec POL-07). The group has confirmed that a missing date alone does not block Auto-posted (reported by Shay on 2026-12-25).

**Not to be confused with:** *Posted* — a receipt that a Reviewer confirmed during Human Review. Both create a Ledger Entry. Only Auto-posted Receipts are counted in Auto-post Precision.

**Avoid:** auto-approved, accepted, validated, confirmed, verified

**Code name:** `ReceiptStatus.AUTO_POSTED` (proposed)

**Example:** The First Extraction misreads the subtotal. A Repair Attempt changes only the subtotal, and the Subtotal and Total Rules now both pass (repair classified `two_rules`). The receipt has a total in the Plausible Range, one currency, is new, and is categorised `meals`. It is Auto-posted.

**Related:** [[Needs Review]], [[Posting]], [[Posting Policy]], [[Receipt Status]], [[Repair Classification]], [[Review Reason]]

**Source / decision:** [#3](https://github.com/tevel-schlez/ReceiptLens/issues/3), domain-model.md INV-3. AP-1 to AP-5 are the original list; AP-6 to AP-8 and the arithmetic details of AP-3 come from [ADR 2](adr/0002-arithmetic-rules-and-posting-outcomes.md) and OpenSpec POL-03 to POL-05. One list, all conditions required: group decision 2026-12-05 ([journal.md](journal.md)). The Supported Currency in AP-6 follows the group's agreement of 2026-12-25 ([ADR 6](adr/0006-currency-and-amount-normalisation.md#markers-without-a-supported-currency)). Each AP-n condition is meant to become one verifiable claim in `docs/verifiability.md` ([#4](https://github.com/tevel-schlez/ReceiptLens/issues/4)).

### Baseline

**Status:** Decided with the [Shared Extractor Interface ADR](adr/0017-shared-extractor-interface.md), accepted on 2026-12-26.

**Definition:** The simplest credible implementation that the AI must beat. For Extraction it is Tesseract OCR with regular expressions, behind the same Extractor interface. It declares only the total and the receipt date, so every other Field is Not Extracted. It does not support Repair Attempts, and no Blind Extraction is made with it, because it is deterministic (ADR 17, question 5, approved by the whole team on 2026-12-30).

**Not to be confused with:** *Regression gate* — the gate compares a new version with an earlier one. The Baseline is a different approach.

**Avoid:** benchmark, reference model

**Code name:** `TesseractRegexExtractor` (`eval/baseline/extractor.py`), `extractor_id` `baseline:tesseract-regex`

**Example:** The Baseline finds the total on an image with regular expressions.

**Related:** [[Extraction]], [[Not Extracted]]

**Source / decision:** Course brief (P1: "Tesseract OCR + regex for total and date"), [Shared Extractor Interface ADR](adr/0017-shared-extractor-interface.md) (Accepted)

### Blind Extraction

**Status:** Decided with [ADR 3](adr/0003-repairing-a-failed-receipt.md), accepted on 2026-12-26.

**Definition:** An additional Extraction of the same image, made after a rule fails, where the model is not told which rule failed or what it returned before. It uses the same extraction request as the First Extraction: the image only. If enabled, each Blind Extraction consumes one attempt from the approved shared Repair Limit, also when it times out or fails schema validation. It is an additional step that can be switched off (ADR 3). It is not used with the Baseline (REP-03).

**Not to be confused with:** *Repair Attempt* — a Repair Attempt tells the model which rule was violated. A Blind Extraction does not. *Retry* — a separate term: a Retry follows a failed call of the First Extraction, not a failed rule.

**Avoid:** blind re-read, retry (as a synonym; [[Retry]] is a different term), second reading

**Code name:** `BlindExtraction` (proposed)

**Example:** The Subtotal Rule fails, so the image is extracted three more times with the original prompt.

**Related:** [[Extraction]], [[Candidate Value]], [[Repair Attempt]]

**Source / decision:** [ADR 3](adr/0003-repairing-a-failed-receipt.md)

### Candidate Value

**Status:** Decided with [ADR 3](adr/0003-repairing-a-failed-receipt.md), accepted on 2026-12-26.

**Definition:** A value for one Field that appeared in the First Extraction or in a Blind Extraction and may replace the current value. It must have been read from the image.

**Not to be confused with:** *Calculated value* — a number that was only computed to satisfy a rule is never a Candidate Value.

**Avoid:** guess, alternative, suggestion

**Code name:** `CandidateValue` (proposed)

**Example:** A line amount is Rp 29,000 in two Extractions and Rp 24,000 in two. Both are Candidate Values.

**Related:** [[Blind Extraction]], [[Field]]

**Source / decision:** [ADR 3](adr/0003-repairing-a-failed-receipt.md)

### Category Allocation

**Status:** Not adopted. Group decision 2026-12-05: one Expense Category per Receipt, so a posting is never split.

**Definition:** *(Not adopted.)* The part of a posting that would belong to one Expense Category, if a posting were split by category.

**Not to be confused with:** *Line Item* — a Line Item is printed on the receipt. A Category Allocation is calculated and includes a share of tax, service charge and discounts.

**Avoid:** split, share, category amount

**Code name:** none (not adopted; was `CategoryAllocation`)

**Example:** A total of 110 with line amounts food 60 and office 40 becomes food 66 and office 44.

**Related:** [[Ledger Entry]], [[Expense Category]], [[Line Item]]

**Source / decision:** proposed in [ADR 1](adr/0001-ledger-entries-and-category-allocations.md); not adopted by the group on 2026-12-05 ([journal.md](journal.md)).

### Correction

**Status:** That a Correction can also change the Expense Category was already in LED-09. The wording was approved by Tevel and Roni on 2026-12-30 ([PR #28](https://github.com/tevel-schlez/ReceiptLens/pull/28#issuecomment-8232941318)).

**Definition:** A recorded change by a Reviewer to one extracted Field of a Receipt, or to its Expense Category, storing the old value, the new value, who changed it and when. It is never edited or deleted. If the Receipt is already posted and the Correction changes what its Active Posting records (the total, currency, receipt date or Expense Category), it causes a reversal Ledger Entry and a new posting Ledger Entry, written together with the Correction. A Correction that changes only evidence, such as a quantity, causes no Ledger Entry.

**Not to be confused with:** *Repair Attempt* — a Repair Attempt is the system asking the VLM again. A Correction is a human's decision.

**Avoid:** edit, fix, update, override, amendment

**Code name:** `Correction` (proposed), `corrections` table

**Example:** A Reviewer changes `total` from Rp 54,500 to Rp 45,500 on an Auto-posted receipt. The system appends a reversal of the Rp 54,500 entry and a new Rp 45,500 posting.

**Related:** [[Ledger Entry]], [[Reviewer]], [[Field]]

**Source / decision:** [P1 project brief](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm) ("corrections are events"), domain-model.md INV-6, OpenSpec LED-09. Storage is decided in the [Event-Sourced Ledger ADR](adr/0012-event-sourced-ledger.md) (Accepted, [#2](https://github.com/tevel-schlez/ReceiptLens/issues/2)).

### Currency Marker

**Status:** Proposed, pending team decision.

**Definition:** The currency text or symbol printed on a receipt, such as `Rp` or `₪`, as Extraction read it. Deterministic currency normalisation turns it into the ISO 4217 code of each Amount. Two different markers on one Receipt are a `currency_conflict` (AP-6). The markers we recognise are an explicit list: the ISO 4217 codes and official names, such as `Swiss Franc`, the symbols `Rp`, `NIS`, `₪`, `€` and `£`, and other names that only one currency has, such as `Lira`. Beside an amount, a currency name or a word of two or three letters directly before or after the number is in the marker position, and so is one letter directly before it. Other longer words, one letter after a number, and listed labels, tax codes and units are not markers. An ambiguous marker, such as `$` or `Dollar`, follows its configured meaning. None is configured, so it is Unreadable, also beside a clear marker (`Rp $`). A recognised marker of a currency that is not a [[Supported Currency]] gives `unsupported_currency`. A marker that cannot be read or is not in the list is Unreadable, and so is a damaged currency name such as `Eurc`: the currency is never guessed. The default currency is used only when no marker is printed, never when the marker is Unreadable or Not Extracted.

**Not to be confused with:** *Currency code* — the code (`IDR`) is part of an Amount. The marker is the printed text it came from.

**Avoid:** currency symbol (alone), currency sign

**Code name:** `Receipt.currency_marker` (proposed); the list of recognised markers is `CURRENCY_MARKERS`

**Example:** `Rp 45.500` gives currency marker `Rp` and the Amount `45500 IDR`.

**Related:** [[Amount]], [[Auto-posted]], [[Supported Currency]]

**Source / decision:** OpenSpec EXT-01, VAL-03. The group agreed on 2026-12-25 that a recognised currency we do not support Needs Review and never gets the default. The list, the marker position, the rules for damaged, Unreadable and Not Extracted markers, and leaving ambiguous markers without a meaning are Shay's decisions of the same date, approved by the group later (exact date not recorded, [ADR 6](adr/0006-currency-and-amount-normalisation.md#markers-without-a-supported-currency)).

### Dataset Split

**Status:** Decided. The group decided the use of `dev_validation` and `dev_train` on 2026-12-24. The precision gate uses only `test_official`, and `test_extended` is not used in Milestone 2 ([ADR 7](adr/0007-dataset-split-and-thresholds.md), updated on 2026-12-29).

**Definition:** The fixed division of the 1,000 CORD v2 receipts by receipt ID, listed in `data/manifests/cord_v2_splits.json`. Dev is `dev_validation` (CORD's 100 validation receipts). The optimizer trains on a fixed slice of 100 receipts of `dev_train` (500 train receipts), listed in `eval/optimizer_slice.json`; the other 400 stay in reserve, and are added only by a recorded amendment if a result is inconclusive. `ci_slice` is 30 receipts of `dev_validation` for the CI regression gate. `test_official` (CORD's 100 test receipts) and `test_extended` (300 other train receipts) are **sealed**: the fetch script refuses them without an explicit CLI option. `test_official` is scored once. `test_extended` stays sealed and is not scored in Milestone 2.

**Not to be confused with:** *CORD's own splits* — CORD ships `train` / `validation` / `test`. Our `dev_validation` is CORD `validation`, and our `dev_train` is 500 of CORD's 800 `train` receipts. *`dev` in the manifest, the fetch script and the contract draft* — there it still means both open splits together (600).

**Avoid:** holdout, validation set (for `dev`), eval set

**Code name:** `data/manifests/cord_v2_splits.json`, `data/fetch_cord.py`

**Example:** The upper bound in domain-model.md §10 was measured on `dev_validation`; the contract draft gates Auto-post Precision on `test_official` only.

**Related:** [[Auto-post Precision]], [[Total Exact Match]], [[Baseline]]

**Source / decision:** group decision of 2026-12-24 ([journal](journal.md)), [ADR 7](adr/0007-dataset-split-and-thresholds.md), course brief §1.2 (fixed `dev` / `test` split, `test` sealed until W6)

### Decision Record

**Status:** Proposed, pending team decision.

**Definition:** The stored result of one Posting Policy decision: the outcome, every Review Reason, the Rule Results, the Tax Treatment, the Repair Classification and Repair Source, whether a valid date was found, and the policy version. It lets anyone see why a Receipt was Auto-posted or Needs Review.

**Not to be confused with:** *Ledger Entry* — the Decision Record explains a decision. A Ledger Entry records money.

**Avoid:** decision log, audit row

**Code name:** `DecisionRecord`

**Example:** Receipt R-0042: Auto-posted; Subtotal Rule `pass`, Total Rule `pass`, Line Rule `not_applicable`; Tax Treatment `added`; no repair; policy v1.

**Related:** [[Posting Policy]], [[Review Reason]], [[Rule Result]]

**Source / decision:** OpenSpec POL-08

### Declared Fields

**Status:** Decided with the [Shared Extractor Interface ADR](adr/0017-shared-extractor-interface.md), accepted on 2026-12-26.

**Definition:** The list of Fields an extractor says it extracts. Its output must contain exactly those Fields, each read, Not Printed or Unreadable. Deterministic code marks every other Field Not Extracted.

**Not to be confused with:** *Fields* — all Fields exist for every Receipt. The Declared Fields are the ones one extractor is responsible for.

**Avoid:** supported fields, capabilities

**Code name:** `ExtractorDescriptor.declared_fields`

**Example:** The Baseline's Declared Fields are `total` and `receipt_date`.

**Related:** [[Extraction]], [[Baseline]], [[Not Extracted]]

**Source / decision:** OpenSpec EXT-03, [Shared Extractor Interface ADR](adr/0017-shared-extractor-interface.md) (Accepted)

### Default Currency

**Status:** Term proposed. The value IDR is Shay's decision of 2026-12-25, approved by the group later (exact date not recorded).

**Definition:** The configured currency that a Receipt gets when it prints no Currency Marker. It is an assumption, not a fact about the Receipt, so its source is recorded as `default`. It is never used when a marker is printed but is unsupported or Unreadable, or when the marker is Not Extracted.

**Not to be confused with:** *Supported Currency* — a currency whose number of decimal places is configured. The Default Currency is one of them.

**Avoid:** base currency, home currency

**Code name:** `CheckSettings.default_currency`, `CurrencySource.DEFAULT`

**Example:** A receipt prints `TOTAL 45.500` and no marker. Its total is `45500 IDR`, with the source `default`.

**Related:** [[Currency Marker]], [[Supported Currency]], [[Amount]]

**Source / decision:** [ADR 6](adr/0006-currency-and-amount-normalisation.md#default-currency), OpenSpec VAL-03

### Delivery Attempt

**Definition:** *Technical term.* One claim of a ProcessingJob by a worker. A claim that ends in a crash or a technical error still counts. When the configured number of Delivery Attempts is used up, the Receipt Needs Review with reason `processing_failed`.

**Not to be confused with:** *Repair Attempt* — a Repair Attempt is a model call because a rule failed, and counts against the Repair Limit. A Delivery Attempt is the worker running the whole job again because processing failed. Neither counts against the other. *Retry* — a separate term: a Retry repeats one model call of the First Extraction, not the whole job.

**Avoid:** retry (as a synonym; [[Retry]] is a different term), re-run, redelivery count

**Code name:** `processing_jobs.attempt_count`, `processing_jobs.max_attempts` (proposed)

**Example:** The worker stops during Extraction. The claim expires, another worker claims the job, and that is Delivery Attempt 2.

**Related:** [[ProcessingJob]], [[Needs Review]], [[Repair Attempt]]

**Source / decision:** [Asynchronous receipt processing ADR](adr/0011-asynchronous-receipt-processing.md) §3–§5

### Duplicate

**Definition:** A Receipt whose content hash (SHA-256 of the uploaded image bytes) equals the content hash of an earlier Receipt, the original. Detection is deterministic and happens at upload. A Duplicate is created directly with status `needs_review` and review reason `duplicate`, refers to the original, and is never processed: it has no ProcessingJob, no Extraction and no Posting Policy decision. Of several identical uploads, even simultaneous ones, exactly one is the original.

**Not to be confused with:** *Two purchases from the same shop* — two different photos are never Duplicates, even if every Field matches. Matching different photos of one paper receipt is deferred.

**Avoid:** copy, repeat, double

**Code name:** `Receipt.content_hash`, `Receipt.duplicate_of` (proposed), review reason `duplicate`

**Example:** The same file `IMG_0042.jpg` is uploaded twice. The second upload returns a new receipt id with status `needs_review`, reason `duplicate`, and refers to the first.

**Related:** [[Receipt]], [[Needs Review]], [[ProcessingJob]]

**Source / decision:** [P1 project brief](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm) ("duplicate detection (content hash)"). Image bytes, not Fields (Q4), and immediate review: [asynchronous receipt processing ADR](adr/0011-asynchronous-receipt-processing.md) §2.

### Expense Category

**Status:** Decided. One per Receipt: group decision 2026-12-05. The list and the mixed-Receipt rule: [ADR 8](adr/0008-expense-categories.md), OpenSpec CAT-01, CAT-06.

**Definition:** The kind of spending a Receipt represents, chosen by an LLM from a closed list: `meals`, `groceries`, `household`, `health_personal`, `office`, `electronics`, `clothing`, `transport` and `other`. A Receipt has exactly one, also when it mixes kinds of spending; a posting is never split by category. On a mixed Receipt it is the category whose items have the highest sum of line amounts; on a tie, the one that comes first in the list. Team labellers use the same rule. It is one of the dimensions the team labels itself, because CORD v2 does not label it.

**Not to be confused with:** *Merchant* — the Merchant is who was paid. The Expense Category is what the money was spent on.

**Avoid:** type, tag, label, class, `drinks` and `food_and_drink` (not on the list)

**Code name:** `ExpenseCategory` (enum), `Receipt.expense_category`

**Example:** A restaurant receipt with two dishes and two drinks gets `meals`: one category for the whole Receipt.

**Related:** [[Receipt]], [[Auto-posted]], [[Category Allocation]]

**Source / decision:** [P1 project brief](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm). One per Receipt: group decision 2026-12-05 ([journal.md](journal.md)). List and mixed-Receipt rule: [ADR 8](adr/0008-expense-categories.md), OpenSpec CAT-01, CAT-06 ([#1](https://github.com/tevel-schlez/ReceiptLens/issues/1)).

### Extraction

**Definition:** The step in which an extractor reads a Receipt image and returns its Fields as structured, typed output. In production the extractor is a VLM; the Baseline is a second implementation of the same Extractor interface. The output is untrusted until it passes schema validation and Arithmetic Validation. Further tries of the First Extraction after an error, a timeout or a schema failure, and any Fallback, belong to it and do not count against the Repair Limit.

**Not to be confused with:** *OCR* — OCR returns text only. Extraction returns typed Fields. *Expense Category assignment* — a separate LLM step outside the extractor.

**Avoid:** parsing, reading, scanning, recognition

**Code name:** `Extractor` interface. Implementations: VLM extractor and baseline extractor.

**Example:** For one image, Extraction returns 3 Line Items, a subtotal, a tax and a total.

**Related:** [[Field]], [[Repair Attempt]], [[Arithmetic Validation]]

**Source / decision:** [#1](https://github.com/tevel-schlez/ReceiptLens/issues/1) ("field extraction"), domain-model.md §6, [Shared Extractor Interface ADR](adr/0017-shared-extractor-interface.md) (Accepted)

### Fallback

**Status:** Proposed, pending team decision.

**Definition:** The configured alternative that the First Extraction may use after its tries fail (error, timeout, schema failure), for example another model. It is part of the First Extraction, not a repair call, so it does not count against the Repair Limit. Which alternative is used is not specified yet.

**Not to be confused with:** *Repair Attempt* — a Repair Attempt is triggered by a violated rule or an Unreadable Field. A Fallback follows a failed model call.

**Avoid:** backup model, failover (alone)

**Code name:** TBD (configuration)

**Example:** The main VLM times out three times, so the Fallback model reads the image. If that also fails, the Receipt Needs Review with `extraction_failed`.

**Related:** [[First Extraction]], [[Extraction]], [[Repair Limit]]

**Source / decision:** OpenSpec EXT-04. Not the same as a categorizer falling back to `uncategorized`, which is not adopted (one Expense Category per Receipt).

### Field

**Definition:** One named value on a Receipt that Extraction produces and evaluation scores: Merchant name, receipt date, Currency Marker, each Line Item's description, quantity, unit price, line discount, line amount and its sub-item and voided flags, and the receipt Amounts (subtotal, discount, tax, service charge, Other Charge, Printed Rounding, total). A Field with no value is in exactly one of three states: Not Printed, Unreadable or Not Extracted.

**Not to be confused with:** *Line Item* — a Line Item is a group of Fields for one purchase line.

**Avoid:** attribute, key, entity (in the NER sense)

**Code name:** a field path (`FieldPath`) such as `total` or `line_items[2].unit_price`

**Example:** `total = Rp 45,500` is one Field.

**Related:** [[Extraction]], [[Correction]], [[Not Printed]], [[Unreadable]], [[Not Extracted]]

**Source / decision:** [#1](https://github.com/tevel-schlez/ReceiptLens/issues/1), [#4](https://github.com/tevel-schlez/ReceiptLens/issues/4) ("field-level F1"), OpenSpec EXT-01, EXT-03

### Field-level F1

**Status:** Proposed. The definition is in the [verification plan, §6.2](verifiability.md).

**Definition:** The share of agreement between the extracted and the labelled values, over all Fields that CORD labels: 2 x matches / (extracted values + labelled values). A value matches when its Field and its normalised value both equal a labelled value of the same Receipt. A wrong value counts against it twice, as an error and as a miss. A Field that is Not Extracted or Unreadable, and every Field of a failed Extraction, is a miss.

**Not to be confused with:** *Total Exact Match* — it looks only at the total, once per Receipt.

**Avoid:** F1 (alone), field accuracy

**Code name:** `field_level_f1` (`eval/contract.yaml`, `eval/field_f1.py`)

**Example:** A Receipt has 11 labelled values. The extractor returns only the total, and it is right: 2 x 1 / (1 + 11) = 0.17.

**Related:** [[Field]], [[Not Extracted]], [[Total Exact Match]], [[Baseline]]

**Source / decision:** `docs/verifiability.md` §6.2, [#17](https://github.com/tevel-schlez/ReceiptLens/issues/17)

### First Extraction

**Status:** Proposed, pending team decision.

**Definition:** The first Extraction of a Receipt's image, including its further tries after an error, timeout or schema failure and any Fallback. Everything after it that is caused by a failed rule is a repair call and counts against the Repair Limit.

**Not to be confused with:** *Blind Extraction* — a Blind Extraction is another Extraction made after a rule fails, and counts against the Repair Limit.

**Avoid:** initial read, first pass

**Code name:** TBD

**Example:** The First Extraction times out once and succeeds on its second try. Neither try counts against the Repair Limit.

**Related:** [[Extraction]], [[Fallback]], [[Repair Limit]], [[Blind Extraction]]

**Source / decision:** OpenSpec EXT-04, REP-02

### Held-out Set

**Status:** Proposed, pending team decision.

**Definition:** The portion of an evaluation split that excludes every receipt the specific extractor has already seen during development. The extractor's module lists those receipts in `SEEN`. Without a `SEEN` list the Held-out Set is unknown, so its result is `null`. An empty `SEEN` list is different: it states that nothing was seen, so the Held-out Set is the whole split.

**Not to be confused with:** *Sealed split* — `test_official` and `test_extended` are closed to every extractor (see [[Dataset Split]]). A Held-out Set is part of an open split, and each extractor has its own.

**Avoid:** holdout, unseen set

**Code name:** `held_out` in `run.json`, `SEEN` in the extractor's module

**Example:** An extractor lists 20 of the 100 receipts of `dev_validation` in `SEEN`. Its Held-out Set is the other 80.

**Related:** [[Dataset Split]], [[Total Exact Match]], [[Baseline]]

**Source / decision:** [Evaluation harness guide](../eval/README.md), [#17](https://github.com/tevel-schlez/ReceiptLens/issues/17)

### Human Review

**Definition:** The activity in which a Reviewer looks at a Receipt that Needs Review, makes any Corrections, and then either confirms it (status `posted`) or rejects it with a Rejection Reason (status `rejected`). It is possible only in the GUI.

**Not to be confused with:** *Needs Review* — Needs Review is the receipt's status. Human Review is what the Reviewer does about it.

**Avoid:** manual mode, escalation, moderation, approval

**Code name:** review service and GUI review screen (proposed)

**Example:** A Reviewer opens a receipt with review reason `arithmetic_failed`, corrects one line amount, and confirms it.

**Related:** [[Needs Review]], [[Review Queue]], [[Reviewer]], [[Correction]], [[Rejection Reason]]

**Source / decision:** [#1](https://github.com/tevel-schlez/ReceiptLens/issues/1) ("human review"); only in the GUI: group decision of 2026-12-25 ([journal](journal.md))

### Ledger

**Definition:** The append-only record of all expenses. It is the ordered list of all Ledger Entries. A Ledger Entry is never changed or deleted, so the current books are computed from the full history (event-sourced).

**Not to be confused with:** *Review Queue* — the Ledger holds posted expenses. The Review Queue holds receipts that are not posted yet.

**Avoid:** books, journal (the team journal is something else), database, register

**Code name:** `Ledger` (proposed), `ledger_entries` table

**Example:** The March export lists all Active Postings whose receipt date is in March, and counts the Undated ones separately.

**Related:** [[Ledger Entry]], [[Correction]], [[Posting]]

**Source / decision:** [P1 project brief](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm) ("the ledger is event-sourced"), domain-model.md INV-4. Storage design is decided in the [Event-Sourced Ledger ADR](adr/0012-event-sourced-ledger.md) (Accepted, [#2](https://github.com/tevel-schlez/ReceiptLens/issues/2)).

### Ledger Entry

**Definition:** One immutable record in the Ledger. It is either a `posting` (records a Receipt's total, currency, receipt date and its one Expense Category as an expense) or a `reversal` (cancels an earlier posting, which it references). A posting is an Active Posting until a reversal cancels it; a Receipt has at most one. A posting appended with a reversal after a Correction is a replacement posting and references the posting it replaces ([Event-Sourced Ledger ADR](adr/0012-event-sourced-ledger.md), Accepted).

**Not to be confused with:** *Line Item* — a Line Item is one line printed on a receipt. A Ledger Entry is one record in our books for a whole Receipt.

**Avoid:** transaction, record (alone), row, booking

**Code name:** `LedgerEntry` (proposed), `LedgerEntry.kind = posting | reversal`

**Example:** Entry #17 posts Rp 45,500 for receipt R-0042 with `posted_by = system`.

**Related:** [[Ledger]], [[Posting]], [[Correction]]

**Source / decision:** [#2](https://github.com/tevel-schlez/ReceiptLens/issues/2) ("ledger entries"), domain-model.md INV-4, INV-5, INV-7

### Ledger Export

**Status:** Proposed, pending team decision.

**Definition:** A file or report made from the Active Postings at one Ledger Position, such as the monthly report. A monthly export includes Active Postings by receipt date, leaves out Undated postings, and states how many Undated postings there are and their total. Made again from the same Ledger Position, it gives the same result.

**Not to be confused with:** *Ledger* — the Ledger is the full history. An export is one view of it at one moment.

**Avoid:** dump, backup, statement

**Code name:** TBD

**Example:** The March export lists every Active Posting dated in March and ends with "2 Undated postings, Rp 61,000".

**Related:** [[Ledger]], [[Active Posting]], [[Ledger Position]], [[Undated]]

**Source / decision:** OpenSpec LED-11, LED-14, LED-15

### Ledger Position

**Status:** Proposed, pending team decision.

**Definition:** A point in the Ledger's history: the last Ledger Entry included. Because the Ledger is append-only, the state at a Ledger Position never changes.

**Avoid:** snapshot, version, checkpoint

**Code name:** TBD (for example the last `entry_id`)

**Example:** An export made at position 1,204 still gives the same totals after later Corrections, which are entries 1,205 and onward.

**Related:** [[Ledger]], [[Ledger Export]]

**Source / decision:** OpenSpec LED-14

### Line Item

**Definition:** A product or service listed on a receipt. A Line Item can include a description, quantity, unit price, line discount and line amount, and records whether it is a Sub-item or a Voided Line Item. Only `line_amount` is required. Line amounts are the values the Subtotal Rule adds up.

**Not to be confused with:** *Ledger Entry* — a Line Item represents one purchase line on a receipt. A Ledger Entry records the expense in the Ledger.

**Avoid:** receipt row, product row, menu item (CORD's name for it: `menu`)

**Code name:** `LineItem`

**Example:** A receipt lists two coffees at Rp 18,000 each as one Line Item with quantity 2 and line amount Rp 36,000.

**Related:** [[Receipt]], [[Ledger Entry]], [[Sub-item]], [[Voided Line Item]], [[Line Rule]]

**Source / decision:** Team template example entry, extended with OpenSpec EXT-01. [P1 project brief](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm)

### Line Rule

**Status:** Decided by the group on 2026-12-05 (ADR 2, AP-3).

**Definition:** The arithmetic rule that quantity x unit price - line discount, rounded half up to the smallest unit of the currency, equals the line amount. The comparison itself is exact. It is applied to each Line Item that prints all three; a line missing any of them gives `not_applicable`. For the Receipt it gives `fail` if any line fails, otherwise `uncheckable` if any line is uncheckable, otherwise `pass` if any line passes, otherwise `not_applicable`.

**Not to be confused with:** *Subtotal Rule* — the Line Rule looks inside one Line Item. The Subtotal Rule adds Line Items up.

**Avoid:** check A, line check

**Code name:** `line_rule`, as in `ArithmeticResult.line_rule`

**Example:** `Coffee 2 x 12,000 24,000` passes. A weighed item, 0.335 x 10,050 = 3366.75, passes with line amount 3,367 and fails with 3,366.

**Related:** [[Line Item]], [[Arithmetic Contract]], [[Rule Result]]

**Source / decision:** [ADR 2](adr/0002-arithmetic-rules-and-posting-outcomes.md), OpenSpec VAL-10. Rounding added by Shay on 2026-12-25, approved by the group on 2026-12-26. On the CORD validation labels, one correct receipt fails it because its line discount is printed after the line amount; it Needs Review unless the rules are extended (agreed with #1 on 2026-12-05, domain-model.md §10).

### Merchant

**Definition:** The business that issued a Receipt. We keep only its name, as printed, as an optional Field of the Receipt. It is optional because CORD v2 removed store information from its published labels, and many receipts have no readable name. Merchants are not matched, and expenses are not grouped by Merchant.

**Not to be confused with:** *Expense Category* — see that entry.

**Avoid:** store, shop, vendor, seller, supplier

**Code name:** `merchant_name`

**Example:** Two Receipts print "Kopi Kenangan". Each keeps the name in its own `merchant_name` Field, and nothing links them.

**Related:** [[Receipt]], [[Expense Category]]

**Source / decision:** [CORD README](https://github.com/clovaai/cord) (store_info removed from the published labels), domain-model.md §8 (matching and grouping out of scope: Shay, 2026-12-25, not confirmed by the group)

### Monthly Dashboard

**Status:** Proposed by Roni on 2026-12-28 (#20).

**Definition:** The GUI screen that shows, for one month, the total of Active Postings for each currency separately, and the number and total of Undated postings with a list of them. A Reviewer downloads the month's Ledger Export from it.

**Not to be confused with:** *Ledger Export* — the export is a file made at one Ledger Position. The Monthly Dashboard is a screen that shows the current state.

**Avoid:** report page, summary screen, statistics

**Code name:** TBD

**Example:** The Monthly Dashboard for January 2027 shows one total for IDR, one for ILS, and "2 Undated postings".

**Related:** [[Active Posting]], [[Ledger Export]], [[Undated]]

**Source / decision:** course brief (P1: "monthly dashboard"), OpenSpec GUI-12, GUI-13

### Needs Review

**Definition:** The status of a Receipt where at least one Auto-posted condition (AP-1 to AP-8) is false, or could not be evaluated because processing failed. The Receipt waits in the Review Queue, and every reason that applies is stored as a Review Reason.

| Review reason | Failed condition | Set by |
| --- | --- | --- |
| `extraction_failed` | AP-1: the model returned no output (error or timeout) after the configured tries and Fallback | Posting Policy |
| `schema_invalid` | AP-1: output does not pass schema validation | Posting Policy |
| `missing_total` | AP-2: the total is Not Printed, Unreadable or Not Extracted. Not when the total is clearly read and only its currency is unknown *(Shay, 2026-12-25, approved by the group later)* | Posting Policy |
| `arithmetic_failed` | AP-3: the Subtotal or Total Rule still gives `fail` when the Repair Limit is reached | Posting Policy |
| `arithmetic_uncheckable` | AP-3: the Subtotal or Total Rule gives `uncheckable`. An Unreadable line amount gives it only through one of these two rules. Also when the currency cannot be read or normalised, which gets no reason of its own *(Shay, 2026-12-25, approved by the group later)* | Posting Policy |
| `arithmetic_not_applicable` | AP-3: the Total Rule gives `not_applicable`, because the receipt prints neither a subtotal nor Line Items. The same result of the Subtotal Rule or the Line Rule adds no reason *(added by Shay on 2026-12-25, approved by the group on 2026-12-26)* | Posting Policy |
| `unreadable_line_amount` | AP-3: a line amount is Unreadable or Not Extracted, or the Line Items are Unreadable as a whole. Not for a Voided Line Item *(added by Shay on 2026-12-25, approved by the group on 2026-12-26)*, and not when the Line Items are Not Extracted as a whole, as with the Baseline. The two rules for Line Items as a whole are Shay's decision of 2026-12-25, *not confirmed by the group* | Posting Policy |
| `line_rule_failed` | AP-3: the Line Rule gives `fail` | Posting Policy |
| `duplicate` | AP-4: set at upload. The Receipt is never processed. | Ingestion |
| `no_category` | AP-5 | Posting Policy |
| `currency_conflict` | AP-6: Amounts with different currencies | Posting Policy |
| `unsupported_currency` | AP-6: a recognised Currency Marker of a currency that is not a Supported Currency. Never for a marker that cannot be recognised. The user is told that the printed currency is not supported *(Shay, 2026-12-25, approved by the group later)* | Posting Policy |
| `inconsistent_separators` | AP-6: separators used with different meanings on one Receipt | Posting Policy |
| `total_out_of_range` | AP-7 | Posting Policy |
| `risky_repair` | AP-8: repair classified `risky` | Posting Policy |
| `repaired_amount` | AP-8: repair classified `one_rule` or `several_fields` | Posting Policy |
| `processing_failed` | None could be evaluated: every Delivery Attempt failed for a technical reason (stopped worker, storage error, Ledger writes that keep failing). The underlying error is stored with the Receipt. | Processing, after the last Delivery Attempt |
| `missing_date` | No condition. Added only when the Receipt Needs Review for another reason, so the Reviewer adds the date. Never after a failed Extraction *(Shay, 2026-12-25, not confirmed by the group)*. | Posting Policy |

`extraction_failed` is only for a failure of the model. A technical failure of the processing itself is always `processing_failed`.

After a failed Extraction the Receipt carries only `extraction_failed` or `schema_invalid`, and not `missing_total`, `no_category` or `missing_date`. After a repair that does not solve the problem it carries only the reasons that remain in the final result. The repair itself adds none. *(Shay, 2026-12-25, not confirmed by the group)*

**Not to be confused with:** *Human Review* — see that entry.

**Avoid:** flagged, rejected, failed, pending, escalated, manual

**Code name:** `ReceiptStatus.NEEDS_REVIEW`, `Receipt.review_reasons` (proposed)

**Example:** The Total Rule still fails after the Repair Limit is reached. The receipt Needs Review with reason `arithmetic_failed`.

**Related:** [[Auto-posted]], [[Review Reason]], [[Review Queue]], [[Human Review]]

**Source / decision:** [#3](https://github.com/tevel-schlez/ReceiptLens/issues/3). The reasons added for AP-3 and AP-6 to AP-8 come from OpenSpec POL-04, POL-05 and the change's design.md; the conditions that ADR 2 proposed for Provisionally Posted became Needs Review reasons by the group decision of 2026-12-05. The group agreed on 2026-12-25 that a recognised currency we do not support Needs Review; Shay named the reason `unsupported_currency`, and added `arithmetic_not_applicable` on the same day. Storing the reasons makes the routing decision auditable and lets evaluation count failures by cause.

### Not Extracted

**Status:** Decided by the group on 2026-12-05 (ADR 2).

**Definition:** The state of a Field that the extractor does not extract at all, so nothing is known about it. Each extractor declares the Fields it extracts, and deterministic code marks every other Field Not Extracted. The extractor never sets this state: output that sets it fails schema validation. Line Items that are Not Extracted are never an empty list. In arithmetic rules a Not Extracted Field is treated like an Unreadable one, and field-level F1 counts it as a miss.

**Not to be confused with:** *Not Printed* — a Not Printed Field is known to be absent from the receipt. *Unreadable* — an Unreadable Field is on the receipt, and the extractor tried to read it.

**Avoid:** skipped, not read, unknown (alone)

**Code name:** `not_extracted` (`FieldState.NOT_EXTRACTED`)

**Example:** The Baseline extracts only the total and the date, so the Line Items and the subtotal of every receipt it processes are Not Extracted.

**Related:** [[Not Printed]], [[Unreadable]], [[Baseline]], [[Field]]

**Source / decision:** PR [#6](https://github.com/tevel-schlez/ReceiptLens/pull/6) review, [ADR 2](adr/0002-arithmetic-rules-and-posting-outcomes.md), [Shared Extractor Interface ADR](adr/0017-shared-extractor-interface.md) (Accepted)

### Not Printed

**Status:** Decided by the group on 2026-12-05 (ADR 2).

**Definition:** The state of a Field that does not appear on the receipt. In arithmetic rules it counts as 0 only for a discount, tax, service charge, other charge, printed rounding or line amount (VAL-08). A Not Printed subtotal, date or total follows its own rule; the total never counts as 0.

**Not to be confused with:** *Unreadable* — an Unreadable Field is on the receipt but cannot be read. *Not Extracted* — the extractor did not look for the Field.

**Avoid:** missing (alone), empty, null

**Code name:** `not_printed` (`FieldState.NOT_PRINTED`)

**Example:** A receipt with no tax line has tax Not Printed.

**Related:** [[Unreadable]], [[Field]]

**Source / decision:** [ADR 2](adr/0002-arithmetic-rules-and-posting-outcomes.md)

### Other Charge

**Status:** Decided by the group on 2026-12-05 (ADR 2).

**Definition:** An Amount added to a receipt that is neither tax nor service charge. Counts as 0 when Not Printed.

**Not to be confused with:** *Service Charge* — see Receipt Amounts.

**Avoid:** extra, fee (alone)

**Code name:** `Receipt.other_charge` (proposed; CORD: `othersvc_price`)

**Example:** A packaging charge of Rp 2,000.

**Related:** [[Total Rule]], [[Receipt Amounts]]

**Source / decision:** [ADR 2](adr/0002-arithmetic-rules-and-posting-outcomes.md)

### Personal CLI Token

**Status:** Proposed by Roni on 2026-12-28 (#20).

**Definition:** The credential of one Reviewer in the CLI, linked to their user account. Actions made with it are recorded in that Reviewer's name with interface `cli`. It allows uploading, reading the Review Queue and Receipt Status, exporting, and the Agent commands of the CLI, such as making a Proposed Correction, under the same limits as an Agent. It never allows confirming, rejecting or applying a Correction.

**Not to be confused with:** *Agent Token* — it records the action as an Agent's. A login session in the GUI is also different: only that session allows Reviewer actions.

**Avoid:** Reviewer token, user token, access token

**Code name:** `RECEIPTLENS_PERSONAL_TOKEN`, `personal_token` (proposed)

**Example:** A Reviewer runs `receipts ingest march/` with their Personal CLI Token, and the uploads are recorded in their name. To confirm one of the Receipts, they log in to the GUI.

**Related:** [[Reviewer]], [[Agent Token]]

**Source / decision:** OpenSpec CLI-01, CLI-02, CLI-15, REV-07; limit 4 of [ADR 5](adr/0005-reviewer-authorization.md)

### Plausible Range

**Status:** Decided by the group on 2026-12-05 (ADR 6, AP-7). The bounds are Shay's decision of 2026-12-25, approved by the group later (exact date not recorded).

**Definition:** The configured lowest and highest believable total for a currency. The initial settings are Rp 1,000 to 5,000,000 and ₪1 to ₪10,000. A Receipt whose total is outside it Needs Review, because arithmetic rules cannot see a scale error.

**Not to be confused with:** *Tolerance* — a tolerance compares two numbers. A Plausible Range looks at one total.

**Avoid:** amount cap, limit (alone)

**Code name:** `CheckSettings.plausible_ranges`

**Example:** A total of Rp 25 is below the range for IDR, so the Receipt Needs Review.

**Related:** [[Amount]], [[Needs Review]]

**Source / decision:** [ADR 6](adr/0006-currency-and-amount-normalisation.md)

### Posting

**Definition:** Appending a `posting` Ledger Entry for a Receipt. The system does it for Auto-posted receipts (automatic posting). A Reviewer does it when confirming a receipt in Human Review, and when a Correction changes what the Active Posting records (together with a reversal). The entry and the new Receipt status are written in one transaction (INV-9).

**Not to be confused with:** *Upload* — uploading creates a Receipt. Posting records it in the Ledger.

**Avoid:** booking, committing, saving, recording

**Code name:** `LedgerEntry.kind = posting` (proposed)

**Example:** Receipt R-0042 is posted by `system` at 10:02.

**Related:** [[Ledger Entry]], [[Auto-posted]]

**Source / decision:** [#1](https://github.com/tevel-schlez/ReceiptLens/issues/1) ("automatic posting"), [P1 project brief](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm)

### Posting Policy

**Status:** Decided by the group on 2026-12-05 (one list AP-1 to AP-8; two outcomes).

**Definition:** The deterministic set of conditions AP-1 to AP-8 that decides whether a Receipt is Auto-posted or Needs Review, and stores the outcome in a Decision Record.

**Not to be confused with:** *Arithmetic Validation* — Arithmetic Validation reports Rule Results. The Posting Policy decides what happens.

**Avoid:** gate, router, decision engine

**Code name:** `decide_posting()`, from a `CheckedReceipt` to a `PostingDecision`

**Example:** A Receipt whose Subtotal and Total Rules pass but whose Line Rule fails Needs Review with `line_rule_failed`.

**Related:** [[Auto-posted]], [[Needs Review]], [[Decision Record]], [[Review Reason]]

**Source / decision:** [ADR 2](adr/0002-arithmetic-rules-and-posting-outcomes.md), OpenSpec POL-01 to POL-08; group decision 2026-12-05 ([journal.md](journal.md))

### Printed Rounding

**Status:** Decided by the group on 2026-12-05 (ADR 2).

**Definition:** A rounding Amount shown on its own line of a receipt. It can be negative. Counts as 0 when Not Printed.

**Not to be confused with:** *Tolerance* — Printed Rounding is on the receipt. A tolerance is a rule setting.

**Avoid:** rounding error, adjustment

**Code name:** `Receipt.printed_rounding` (proposed)

**Example:** A line `Rounding -50`.

**Related:** [[Total Rule]], [[Receipt Amounts]]

**Source / decision:** [ADR 2](adr/0002-arithmetic-rules-and-posting-outcomes.md)

### ProcessingJob

**Definition:** *Technical term.* The durable record of background work for one Receipt that requires processing. It is saved in the same database transaction as the Receipt, before the upload is acknowledged. Only Receipts that are not Duplicates have one. Its state is `queued`, `running`, `done` (the Receipt was decided) or `dead` (every Delivery Attempt failed). It is an infrastructure concept, not a domain entity.

**Not to be confused with:** *Receipt Status* — the ProcessingJob's state describes the job. The Receipt Status describes the Receipt.

**Avoid:** task, message

**Code name:** `processing_jobs` table (proposed)

**Example:** An upload of a new image commits a Receipt `received` and a ProcessingJob `queued`, then returns `202 Accepted`. A worker claims the job and the job ends `done`.

**Related:** [[Delivery Attempt]], [[Receipt Status]], [[Duplicate]]

**Source / decision:** [Asynchronous receipt processing ADR](adr/0011-asynchronous-receipt-processing.md) §2–§3

### Production Replacement Rate

**Status:** Proposed (`docs/verifiability.md`).

**Definition:** The share of live Auto-posted Receipts that later received a Correction replacing their posting (total, currency or Expense Category). It is a monitoring signal, not a quality measure: an error nobody corrects never shows up in it.

**Not to be confused with:** *Auto-post Precision* — Precision is measured against labels. This rate comes only from Corrections in production.

**Avoid:** correction rate, error rate

**Code name:** TBD

**Example:** 3 of 200 Auto-posted Receipts this month had their total corrected: 1.5%.

**Related:** [[Auto-post Precision]], [[Correction]], [[Active Posting]]

**Source / decision:** `docs/verifiability.md` §6; [Event-Sourced Ledger ADR](adr/0012-event-sourced-ledger.md) Open Question 7

### Proposed Correction

**Status:** Term proposed. That an Agent can only propose, and only a Reviewer can apply, was decided by the group on 2026-12-25 ([journal](journal.md)). [ADR 5](adr/0005-reviewer-authorization.md) was accepted on 2026-12-26. Several changes in one, and only while the Receipt Needs Review: Tevel and Roni, 2026-12-30 ([PR #28](https://github.com/tevel-schlez/ReceiptLens/pull/28#issuecomment-8232941318)).

**Definition:** One or more changes to the Fields or the Expense Category of a Receipt, suggested together by an Agent or a Reviewer and not applied. It can be made only while the Receipt Needs Review. It changes nothing until a Reviewer applies it. Each applied change is then its own Correction.

**Not to be confused with:** *Correction* — a Correction has been made by a Reviewer.

**Avoid:** draft, suggestion, pending edit

**Code name:** `propose_correction` (Agent Tool name from the project brief)

**Example:** An Agent proposes changing `line_items[2].line_amount` to Rp 24,000.

**Related:** [[Correction]], [[Agent]], [[Agent Tool]], [[Reviewer]]

**Source / decision:** [ADR 5](adr/0005-reviewer-authorization.md), OpenSpec AGT-07, AGT-09

### Provisionally Posted

**Status:** Not adopted. Group decision 2026-12-05: one list of Auto-posted conditions, all required, so a Receipt is either Auto-posted or Needs Review. Its conditions became Needs Review reasons.

**Definition:** *(Not adopted.)* A proposed status for a Receipt that the system would post to the Ledger while it also waits in the Review Queue.

**Not to be confused with:** *Needs Review* — a Receipt that Needs Review is not in the Ledger. A Provisionally Posted Receipt is.

**Avoid:** provisional (alone), soft-posted, pending

**Code name:** none (not adopted; was `ReceiptStatus.PROVISIONALLY_POSTED`)

**Example:** Subtotal and total rules pass, but one quantity does not match its line amount.

**Related:** [[Auto-posted]], [[Needs Review]], [[Review Queue]]

**Source / decision:** proposed in [ADR 2](adr/0002-arithmetic-rules-and-posting-outcomes.md) (conflict 1); not adopted by the group on 2026-12-05 ([journal.md](journal.md)).

### Receipt

**Definition:** One uploaded receipt image together with everything ReceiptLens derives from it: its Fields, Line Items, Expense Category, status and history. It is the aggregate root that owns its Line Items.

**Not to be confused with:** *Ledger Entry* — a Receipt is the source document. A Ledger Entry is what is recorded in the books.

**Avoid:** invoice, bill, document, ticket, image (alone)

**Code name:** `Receipt` (proposed), `receipts` table

**Example:** Receipt R-0042: image `IMG_0042.jpg`, 3 Line Items, total Rp 45,500, status `auto_posted`.

**Related:** [[Line Item]], [[Merchant]], [[Receipt Status]]

**Source / decision:** [P1 project brief](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm), domain-model.md §2

### Receipt Amounts

These short terms are the Amounts printed on a Receipt. Other Charge and Printed Rounding have their own entries.

| Term | Definition | Avoid | Code name (proposed) | Related |
| ---- | ---------- | ----- | --------- | ------- |
| Subtotal | Sum of Line Item amounts before tax and service charge. Not Printed on 33 of 100 CORD validation receipts; then the Total Rule uses the sum of line amounts. | sub total, net | `Receipt.subtotal` (CORD: `subtotal_price`) | Subtotal Rule, Total Rule |
| Tax | Tax Amount for the whole receipt. Counts as 0 when Not Printed. How it enters the rules is the Tax Treatment. | VAT, PPN (use Tax in specs and code) | `Receipt.tax` (CORD: `tax_price`) | Total Rule, Tax Treatment |
| Service Charge | Service Amount for the whole receipt. Counts as 0 when Not Printed. | service, tip, gratuity | `Receipt.service_charge` (CORD: `service_price`) | Total Rule |
| Total | The final Amount the customer paid. This is the Amount posted to the Ledger and scored by Total Exact Match. | grand total, amount due, price | `Receipt.total` (CORD: `total_price`) | Total Rule, AP-2 |
| Discount | An Amount subtracted before the total. Present on 6 of 100 CORD validation receipts. Counts as 0 when Not Printed. A discount on one line is that Line Item's line discount. | promo, reduction | `Receipt.discount` (CORD: `discount_price`) | Total Rule, Line Rule |

### Receipt Status

**Definition:** Where a Receipt is in its lifecycle. It is exactly one of `received`, `auto_posted`, `needs_review`, `posted` or `rejected`. `received` lasts until the posting decision is made and, for a posted receipt, its Ledger Entry is written. A Duplicate skips `received` and starts as `needs_review`. A Receipt whose Delivery Attempts are all used up moves from `received` to `needs_review` with reason `processing_failed`. The diagram is in domain-model.md §3.

**Not to be confused with:** *ProcessingJob state* — `queued`, `running`, `done` and `dead` describe the background job, not the Receipt.

**Avoid:** state, stage, phase

**Code name:** `ReceiptStatus` (enum, proposed)

**Example:** After upload a Receipt is `received`, then becomes `auto_posted` or `needs_review`. A Duplicate upload is `needs_review` from the start.

**Related:** [[Auto-posted]], [[Needs Review]], [[Human Review]]

**Source / decision:** domain-model.md §3

### Rejection Reason

**Status:** Term proposed. That a rejection needs a reason was decided by the group on 2026-12-25 ([journal](journal.md)). [ADR 5](adr/0005-reviewer-authorization.md) was accepted on 2026-12-26.

**Definition:** The reason a Reviewer gives when rejecting a Receipt. It is required, and it is kept in the Receipt's history. It is one code from a closed list, with optional text that `other` requires.

**Not to be confused with:** *Review Reason* — a Review Reason is a code that the system stores to say why a Receipt Needs Review. A Rejection Reason says why the Reviewer rejected it.

**Avoid:** reject code, rejection note

**Code name:** `not_a_receipt`, `unreadable_image`, `same_receipt_twice`, `other` (values; decided by Roni on 2026-12-28)

**Example:** A Reviewer rejects a photo that shows no receipt and gives the reason `not_a_receipt`.

**Related:** [[Human Review]], [[Reviewer]], [[Review Reason]], [[Receipt Status]]

**Source / decision:** group decision of 2026-12-25 ([journal](journal.md)). OpenSpec REV-06, GUI-08

### Repair Attempt

**Definition:** One feedback-guided model call after Arithmetic Validation fails. The worker re-prompts the VLM with the same image and the violated rule, or the Unreadable Field, and runs Arithmetic Validation again on the new output. Each attempt consumes one call from the Repair Limit, also when it times out or fails schema validation; repeating it is another Repair Attempt. Its tokens are recorded. The prompt contains no earlier extracted value, and does not state the value that would make the rule pass or the difference. Among violated rules it names the Line Rule first, by lowest line index, then the Subtotal Rule, then the Total Rule (REP-06, ADR 3; the whole team approved the order on 2026-12-30).

**Not to be confused with:** *Correction* — see that entry. A *Retry*, which is a separate term for a further try of the First Extraction or of categorization with the same model, is also not a Repair Attempt, because no rule was violated. Nor is a *Delivery Attempt* — see that entry. Repair Attempts and Blind Extractions share the Repair Limit.

**Avoid:** retry (as a synonym; [[Retry]] is a different term), re-extraction, self-correction, fix

**Code name:** `RepairAttempt` (proposed), `Receipt.repair_attempts`

**Example:** Attempt 1: "The line amounts do not add up to the subtotal. Re-read the line items and the subtotal." The prompt states no amount (REP-06), because the sum of the line amounts would give away the value the rule needs.

**Related:** [[Repair Loop]], [[Repair Limit]], [[Arithmetic Validation]]

**Source / decision:** [#2](https://github.com/tevel-schlez/ReceiptLens/issues/2) ("repair attempt"), [#4](https://github.com/tevel-schlez/ReceiptLens/issues/4) ("re-prompting")

### Repair Classification

**Status:** Decided with [ADR 3](adr/0003-repairing-a-failed-receipt.md), accepted on 2026-12-26. How it affects posting (AP-8) was already decided by the group on 2026-12-05.

**Definition:** The label deterministic code gives a repair that makes the needed rules pass, by the evidence for what it changed: `non_posted_field` (only a value that is not posted, such as a quantity), `two_rules` (two independent rules confirm the change), `one_rule` (only one rule confirms it), `several_fields` (more than one Amount changed, or one Amount together with a quantity) or `risky` (the total or a voided status changed, an Unreadable Field became Not Printed, Line Items that were Unreadable as a whole were read, or no other label fits). A repair that adds or removes a line, or changes a read Field to Not Printed, is not accepted, so it gets no label (REP-15). If several apply, the strictest wins. Only `non_posted_field` and `two_rules` can be Auto-posted (AP-8).

**Not to be confused with:** *Repair Source* — the source says which step produced the value. The classification says how well the value is confirmed.

**Avoid:** repair confidence, repair quality

**Code name:** `RepairClassification` (enum)

**Example:** A Repair Attempt changes only the subtotal, and then the Subtotal and Total Rules both pass: `two_rules`.

**Related:** [[Repair Source]], [[Auto-posted]], [[Candidate Value]]

**Source / decision:** OpenSpec REP-08, REP-15 and REP-16, [ADR 3](adr/0003-repairing-a-failed-receipt.md)

### Repair Limit

**Definition:** The maximum number of Blind Extractions and Repair Attempts together for one Receipt: one shared limit. The First Extraction does not count. Every Repair Attempt counts against it, and so does every Blind Extraction; there is no separate limit for Blind Extractions. The count holds for the Receipt as a whole: a repair call that was started counts even if the worker stopped before saving it, and a new Delivery Attempt does not reset it. When the limit is reached and a rule still fails, the Receipt Needs Review: `arithmetic_failed` for the Subtotal or Total Rule, `line_rule_failed` for the Line Rule.

**Not to be confused with:** *Token budget* — the Repair Limit counts model calls. Token cost is measured separately for the hook evaluation. *Delivery Attempts* — those count how often the whole job ran, not repair calls.

**Avoid:** retry limit, max retries, repair budget, Blind Extraction limit

**Code name:** `REPAIR_LIMIT` config value (proposed)

**Example:** With a Repair Limit of 4, a failing receipt gets at most 4 repair calls after its First Extraction, in any mix of Blind Extractions and Repair Attempts. A repair call that times out still counts; further tries of the First Extraction do not. If the worker stops after the third repair call, the next Delivery Attempt may make only 1 more.

**Related:** [[Repair Attempt]], [[Blind Extraction]], [[Repair Loop]], [[Needs Review]], [[Delivery Attempt]]

**Source / decision:** [#1](https://github.com/tevel-schlez/ReceiptLens/issues/1) ("repair limit"). Shared limit and persistence across redelivery: [asynchronous receipt processing ADR](adr/0011-asynchronous-receipt-processing.md) §6. The proposed default is 4 ([proposed defaults](adr/0011-asynchronous-receipt-processing.md#proposed-defaults)), to be measured on `dev` (Q3). The rule for switching from Blind Extractions to Repair Attempts is open (ADR 10).

### Repair Loop

**Definition:** The bounded cycle of Extraction → Arithmetic Validation → repair call (Repair Attempt or Blind Extraction). It ends when the needed rules pass, when the Repair Limit is reached, or after a repair call fails with an error that permits no Retry (REP-13). The hook measures how much Total Exact Match and Auto-post Precision it gains against how many tokens it costs.

**Avoid:** retry loop, self-healing, agent loop

**Code name:** part of the extraction worker (proposed)

**Example:** Run the dev split in four arms: repair off (Repair Limit 0), Repair Attempts only, Blind Extractions only, and both. Compare Total Exact Match, Auto-post Precision, Auto-post Coverage and tokens per receipt.

**Related:** [[Repair Attempt]], [[Repair Limit]], [[Arithmetic Contract]]

**Source / decision:** [#2](https://github.com/tevel-schlez/ReceiptLens/issues/2), [#4](https://github.com/tevel-schlez/ReceiptLens/issues/4) ("bounded repair loop"). Four arms: OpenSpec change tasks.md 7.3.

### Repair Source

**Status:** Decided with [ADR 3](adr/0003-repairing-a-failed-receipt.md), accepted on 2026-12-26.

**Definition:** Which kind of repair call produced a repaired value: `repair_attempt` or `blind_extraction`. It is recorded so that Auto-post Precision can be reported per source. It never changes the Repair Classification or the posting decision.

**Avoid:** repair type, repair method

**Code name:** `RepairSource` (enum)

**Example:** Two Receipts get the same subtotal fix, one by a Repair Attempt and one by a Blind Extraction. Both are `two_rules`; only their Repair Source differs.

**Related:** [[Repair Classification]], [[Repair Attempt]], [[Blind Extraction]]

**Source / decision:** OpenSpec REP-09

### Retry

**Status:** Proposed, pending team decision.

**Definition:** A further model call of the First Extraction, or of categorization, with the same model, after a failed call. It does not count against the Repair Limit.

**Not to be confused with:** *Fallback* — a Fallback switches to another model. *Repair Attempt* — a Repair Attempt follows a schema-valid Extraction and names a violated rule or an Unreadable Field. *Delivery Attempt* — a Delivery Attempt runs the whole job again.

**Avoid:** re-run, repeat

**Code name:** TBD

**Example:** The first call times out, so the same model is called again.

**Related:** [[First Extraction]], [[Fallback]], [[Repair Limit]]

**Source / decision:** [Retry and Fallback Policy](retry-fallback-policy.md), OpenSpec EXT-04

### Review Queue

**Definition:** The list of all Receipts with status `needs_review`, oldest first.

**Avoid:** inbox, backlog, human queue

**Code name:** `list_review_queue` (agent tool), `receipts review list` (CLI). Both names come from the project brief.

**Example:** `receipts review list` shows 4 receipts, 3 with reason `arithmetic_failed`.

**Related:** [[Needs Review]], [[Human Review]]

**Source / decision:** [P1 project brief](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm)

### Review Reason

**Status:** Decided (list in the Needs Review entry).

**Definition:** A stored code that says why a Receipt Needs Review. Each code matches one failed Auto-posted condition, or is set outside the Posting Policy (`duplicate`, `processing_failed`). The one exception is `missing_date`: it matches no condition, so it never sends a Receipt to Needs Review by itself and is only added to other reasons. A Receipt that Needs Review carries every reason that applies. After a failed Extraction that is only `extraction_failed` or `schema_invalid`.

**Not to be confused with:** *Rule Result* — a Rule Result is the outcome of one arithmetic rule. A Review Reason is why the Receipt as a whole is not Auto-posted.

**Avoid:** flag, error code, issue

**Code name:** `ReviewReason` (enum), `Receipt.review_reasons` (proposed)

**Example:** A Receipt with a failing Total Rule and no category carries `arithmetic_failed` and `no_category`.

**Related:** [[Needs Review]], [[Auto-posted]], [[Decision Record]]

**Source / decision:** [#3](https://github.com/tevel-schlez/ReceiptLens/issues/3), OpenSpec POL-07

### Reviewer

**Status:** Decided by the group: individual accounts (date not recorded), and the permission and the GUI on 2026-12-25 ([journal](journal.md)). [ADR 5](adr/0005-reviewer-authorization.md) was accepted on 2026-12-26.

**Definition:** A person who does Human Review, logged in to the GUI with their own user account that has Reviewer permission. There is no shared account. The application layer checks the permission on every request. It is the only human role, and all human users currently have it. A Reviewer can also use the CLI in their own name with a [[Personal CLI Token]], but does Human Review only in the GUI.

**Not to be confused with:** *Agent* — an Agent is software. It can make a Proposed Correction, but only a Reviewer can confirm, reject or apply a Correction.

**Avoid:** admin, operator, user (alone), auditor

**Code name:** `Correction.reviewer`, `LedgerEntry.posted_by = reviewer` (proposed)

**Example:** A Reviewer opens receipt R-0042 from the Review Queue, corrects the total from Rp 54,500 to Rp 45,500, and confirms it as `posted`.

**Related:** [[Human Review]], [[Correction]], [[Agent]], [[Personal CLI Token]]

**Source / decision:** group decisions on ADR 5 ([journal](journal.md)), OpenSpec REV-07

### Rule Result

**Status:** Decided by the group on 2026-12-05 (ADR 2).

**Definition:** The result of one arithmetic rule: `pass`, `fail`, `not_applicable` (the rule does not apply to this receipt, for example no subtotal or no unit price is printed; a Not Printed tax or discount counts as 0 instead) or `uncheckable` (a value it needs is Unreadable or Not Extracted, or depends on an earlier failure). A printed subtotal without Line Items makes the Subtotal Rule `uncheckable`. The Total Rule is still calculated, and can give `pass` or `fail` independently.

**Not to be confused with:** *Posting outcome* — a Rule Result concerns one rule. The Posting Policy combines them.

**Avoid:** check status

**Code name:** `RuleResult` (enum)

**Example:** A line with no printed unit price gives `not_applicable` for the Line Rule.

**Related:** [[Arithmetic Validation]], [[Not Printed]], [[Unreadable]]

**Source / decision:** [ADR 2](adr/0002-arithmetic-rules-and-posting-outcomes.md)

### Sub-item

**Status:** Decided by the group on 2026-12-05 (ADR 2).

**Definition:** A Line Item printed under another Line Item as an option or add-on of it, such as a size or an extra topping. A priced Sub-item counts in the Subtotal Rule like any line.

**Avoid:** modifier, option line, add-on (as a term)

**Code name:** `LineItem.is_sub_item` (CORD: `menu.sub`)

**Example:** `Iced Tea 28,000` with Sub-item `Less Ice` (no price) and Sub-item `Extra Pearl 5,000`.

**Related:** [[Line Item]], [[Subtotal Rule]]

**Source / decision:** OpenSpec EXT-01, VAL-11. In CORD a sub-item sometimes repeats its parent's price, which then counts twice; such a receipt Needs Review, with no special rule (agreed with #1 on 2026-12-05, domain-model.md §10).

### Subtotal Rule

**Status:** Decided by the group on 2026-12-05 (ADR 2).

**Definition:** The arithmetic rule that line amounts, including priced Sub-items and leaving out Voided Line Items, add up to the printed subtotal, or to subtotal + tax, or to subtotal + tax + service charge. With no printed subtotal it gives `not_applicable`. With a printed subtotal but no Line Items it gives `uncheckable`, so a matching subtotal and total alone never make a Receipt eligible for Auto-posted. Refines INV-1.

**Not to be confused with:** *Total Rule* — see that entry.

**Avoid:** check B

**Code name:** `subtotal_rule`, as in `ArithmeticResult.subtotal_rule`

**Example:** Lines of 10,000 and 14,000 with subtotal 24,000 pass.

**Related:** [[Arithmetic Contract]], [[Tax Treatment]], [[Total Rule]]

**Source / decision:** [ADR 2](adr/0002-arithmetic-rules-and-posting-outcomes.md), OpenSpec VAL-11. The result without Line Items was decided by Shay on 2026-12-25 and approved by the group on 2026-12-26.

### Supported Currency

**Status:** Term proposed by Shay. That any other recognised currency Needs Review was decided by the group on 2026-12-25 (ADR 6, AP-6).

**Definition:** A currency in which ReceiptLens can store Amounts, because its number of decimal places is configured: IDR and ILS.

**Not to be confused with:** *Currency Marker* — a marker can be recognised although its currency is not supported. `€` is recognised as EUR, but EUR is not a Supported Currency.

**Avoid:** known currency, valid currency

**Code name:** the keys of `DECIMAL_PLACES`

**Example:** A receipt that prints `€ 45.50` Needs Review with `unsupported_currency`.

**Related:** [[Currency Marker]], [[Amount]], [[Needs Review]]

**Source / decision:** [ADR 6](adr/0006-currency-and-amount-normalisation.md#markers-without-a-supported-currency), OpenSpec VAL-03

### Tax Treatment

**Status:** Decided by the group on 2026-12-05 (ADR 2).

**Definition:** How tax relates to the printed prices: `added`, `included`, `lines_include_tax` or `lines_include_tax_and_service`. One Tax Treatment must satisfy the Subtotal and Total Rules together. If several do, Arithmetic Validation records the first in that order.

**Not to be confused with:** *Tax* — Tax is an Amount. Tax Treatment says how it takes part in the rules.

**Avoid:** tax mode, tax type

**Code name:** `TaxTreatment` (enum)

**Example:** Subtotal 24,000, tax 2,400 and total 26,400 match `added`.

**Related:** [[Subtotal Rule]], [[Total Rule]]

**Source / decision:** [ADR 2](adr/0002-arithmetic-rules-and-posting-outcomes.md)

### Tolerance

**Status:** Decided by the group on 2026-12-05: the Tolerance is 0 (exact comparison, VAL-09).

**Definition:** The largest difference between the two sides of an arithmetic rule that still gives `pass`. ReceiptLens uses none: Amounts are compared exactly, in the smallest currency unit.

**Not to be confused with:** *Printed Rounding* — Printed Rounding is an Amount on the receipt. The Tolerance is a rule setting.

**Avoid:** margin, epsilon, rounding allowance

**Code name:** none (exact comparison)

**Example:** Subtotal 18,181 + tax 1,818 = 19,999, but the total is 20,000. With Tolerance 0 the Total Rule gives `fail`.

**Related:** [[Arithmetic Contract]], [[Printed Rounding]], [[Plausible Range]]

**Source / decision:** [ADR 2](adr/0002-arithmetic-rules-and-posting-outcomes.md) (conflict 5), OpenSpec VAL-09. On the CORD validation labels a Tolerance of 1 would pass 92 receipts instead of 90 (domain-model.md §10).

### Total Exact Match

**Status:** Decided with [ADR 7](adr/0007-dataset-split-and-thresholds.md), accepted on 2026-12-26. Its thresholds stay drafts until they are frozen.

**Definition:** The share of evaluated Receipts with a labelled total whose normalised total equals the label exactly. A missing, Unreadable or failed extraction counts as wrong. It is the main measure for comparing the VLM with the Baseline and for the Repair Loop hook.

**Not to be confused with:** *Auto-post Precision* — Total Exact Match looks at all evaluated Receipts. Precision looks only at the Auto-posted ones.

**Avoid:** accuracy (alone), total accuracy

**Code name:** `total_exact_match` (`eval/contract.yaml`)

**Example:** 92 of 100 Receipts have the exact labelled total: 0.92.

**Related:** [[Auto-post Precision]], [[Baseline]], [[Repair Loop]], [[Dataset Split]]

**Source / decision:** [P1 project brief](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm) (hook: "what the repair loop buys in exact match"), `docs/verifiability.md` §6, [ADR 7](adr/0007-dataset-split-and-thresholds.md)

### Total Rule

**Status:** Decided by the group on 2026-12-05 (ADR 2).

**Definition:** The arithmetic rule that subtotal - discount + service charge + other charge + printed rounding + tax (unless already included) equals the printed total. With no printed subtotal it uses the sum of line amounts and adds only what the line prices do not already include. With neither a subtotal nor Line Items printed it gives `not_applicable`, and the Receipt Needs Review *(added by Shay on 2026-12-25, approved by the group on 2026-12-26)*. Refines INV-2.

**Not to be confused with:** *Subtotal Rule* — the Subtotal Rule compares Line Items with the subtotal.

**Avoid:** check C

**Code name:** `total_rule`, as in `ArithmeticResult.total_rule`

**Example:** Subtotal 24,000 + tax 2,400 = total 26,400.

**Related:** [[Arithmetic Contract]], [[Tax Treatment]], [[Subtotal Rule]]

**Source / decision:** [ADR 2](adr/0002-arithmetic-rules-and-posting-outcomes.md)

### Uncategorized

**Status:** Not adopted. Group decision 2026-12-05: one Expense Category per Receipt. A Receipt with no valid category Needs Review with `no_category` (AP-5).

**Definition:** *(Not adopted.)* A proposed system value for a Line Item that received no valid Expense Category. AI could not choose it.

**Not to be confused with:** *`other`* — `other` is a valid category chosen by AI.

**Avoid:** unknown, none

**Code name:** none (not adopted; was `uncategorized`)

**Example:** The categorizer skips one Line Item on every try, so it becomes Uncategorized.

**Related:** [[Expense Category]], [[Provisionally Posted]]

**Source / decision:** proposed in [ADR 8](adr/0008-expense-categories.md); not adopted by the group on 2026-12-05 ([journal.md](journal.md)).

### Undated

**Status:** Decided with [ADR 4](adr/0004-missing-or-invalid-dates.md), accepted on 2026-12-26.

**Definition:** The state of a posting whose Receipt has no valid date. It belongs to no month until a Reviewer adds the date.

**Not to be confused with:** *Posting time* — `posted_at` is when the system posted it, not the receipt date.

**Avoid:** dateless, no-date

**Code name:** `receipt_date = null` (proposed)

**Example:** A posted Receipt with a torn-off date appears in the Undated count of the monthly report.

**Related:** [[Auto-posted]], [[Ledger]]

**Source / decision:** [ADR 4](adr/0004-missing-or-invalid-dates.md)

### Unreadable

**Status:** Decided by the group on 2026-12-05 (ADR 2).

**Definition:** The state of a Field that is printed on the receipt but cannot be read or normalised. A rule that needs it is `uncheckable`. An amount whose number is clear is not Unreadable only because the Receipt has no currency. It stays read but gives no Amount, and a rule that needs it is still `uncheckable` *(Shay, 2026-12-25, approved by the group later)*. When the Baseline finds no value for one of its Declared Fields, that Field is Unreadable: the Baseline cannot tell a missing value from one it failed to read.

**Not to be confused with:** *Not Printed* and *Not Extracted* — see those entries.

**Avoid:** missing (alone), illegible

**Code name:** `unreadable` (`FieldState.UNREADABLE`)

**Example:** A smudged subtotal.

**Related:** [[Not Printed]], [[Rule Result]]

**Source / decision:** [ADR 2](adr/0002-arithmetic-rules-and-posting-outcomes.md)

### Voided Line Item

**Status:** Decided by the group on 2026-12-05 (ADR 2).

**Definition:** A Line Item that the receipt prints and then cancels. It is extracted and kept as evidence, but left out of the Subtotal Rule. An Unreadable or Not Extracted amount on it does not send the Receipt to Needs Review *(added by Shay on 2026-12-25, approved by the group on 2026-12-26)*.

**Avoid:** void line, cancelled item, deleted line

**Code name:** `LineItem.is_voided` (CORD: `void_menu`)

**Example:** `VOID Coffee -18,000` is kept, and the coffee does not count in the line sum.

**Related:** [[Line Item]], [[Subtotal Rule]]

**Source / decision:** OpenSpec EXT-01, VAL-11. The CORD validation split has none.
