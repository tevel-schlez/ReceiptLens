# Spec Delta

## Purpose

Decides deterministically whether a Receipt is eligible for Auto-posted or Needs Review, explains why, and defines how those outcomes are measured.

The Posting Policy only decides. The stored Receipt Status changes in the same atomic write as the Ledger Entry, as `expense-ledger` LED-03 requires. The two outcomes come from ADR 2 (group decision 2026-12-05). Their conditions are the Auto-posted conditions AP-1 to AP-8 in the glossary, and each failed condition is a Needs Review reason.

## ADDED Requirements

### Requirement: POL-01 Deterministic decision
The Posting Policy SHALL use only recorded validation, repair, currency and category results. It SHALL NOT call a model or use model confidence. It runs only for Receipts that are processed: a Duplicate Needs Review at upload and never reaches it (ING-05).

**Type:** constraint (AGENTS.md).

**Priority:** Must.

#### Scenario: Same inputs
- **WHEN** the policy runs twice on the same recorded results and configuration
- **THEN** the decision and review reasons are identical

### Requirement: POL-02 Two outcomes
The Posting Policy SHALL give every processed Receipt exactly one decision: eligible for Auto-posted, or Needs Review. A Receipt SHALL Need Review when any condition in POL-04, POL-05 or POL-06 applies. There SHALL be no third outcome.

**Type:** functional.

**Priority:** Must.

#### Scenario: Two conditions
- **WHEN** a Receipt has no total and no valid Expense Category
- **THEN** it Needs Review and carries both `missing_total` and `no_category`

### Requirement: POL-03 Eligible for Auto-posted
A Receipt SHALL be eligible for Auto-posted if and only if no condition for Needs Review applies. Being eligible is the decision. The Receipt becomes `auto_posted` only when its posting is written (LED-03). How the arithmetic results were reached, by the first Extraction or by a repair, SHALL NOT matter except through the repair classification. The receipt date SHALL NOT affect eligibility.

**Type:** functional.

**Priority:** Must.

#### Scenario: All rules pass
- **WHEN** the Line Rule, Subtotal Rule and Total Rule give `pass` and no other condition applies
- **THEN** the Receipt is eligible for Auto-posted

#### Scenario: No subtotal printed
- **WHEN** the Line Rule gives `pass` or `not_applicable`, the Subtotal Rule gives `not_applicable`, the Total Rule gives `pass`, and no other condition applies
- **THEN** the Receipt is eligible for Auto-posted

#### Scenario: No quantities or unit prices printed
- **WHEN** the Line Rule gives `not_applicable`, the Subtotal Rule and Total Rule give `pass`, and no other condition applies
- **THEN** the Receipt is eligible for Auto-posted

#### Scenario: Only a unit price is Unreadable
- **WHEN** every line amount is clearly read, the Line Rule gives `uncheckable` only because of a quantity or unit price, the Subtotal Rule gives `pass` or `not_applicable`, the Total Rule gives `pass`, and no other condition applies
- **THEN** the Receipt is eligible for Auto-posted and the Unreadable value stays empty

#### Scenario: Repaired with two rules
- **WHEN** a repair classified `two_rules` or `non_posted_field` makes all needed rules pass and no other condition applies
- **THEN** the Receipt is eligible for Auto-posted, whether the source is `blind_extraction` or `repair_attempt`

#### Scenario: No date
- **WHEN** all rules pass, no other condition applies, and the Receipt has no valid date
- **THEN** the Receipt is eligible for Auto-posted, its posting is Undated, and `missing_date` is stored in the decision record

### Requirement: POL-04 Arithmetic conditions for Needs Review
A Receipt SHALL Need Review when the Total Rule does not give `pass`, the Subtotal Rule gives `fail` or `uncheckable`, or a line amount is Unreadable or Not Extracted.

**Type:** functional.

**Priority:** Must.

#### Scenario: Subtotal Rule fails
- **WHEN** the Subtotal Rule gives `fail` and the Total Rule gives `pass`
- **THEN** the Receipt Needs Review with reason `arithmetic_failed`

#### Scenario: Total Rule cannot be evaluated
- **WHEN** the Total Rule gives `uncheckable`
- **THEN** the Receipt Needs Review with reason `arithmetic_uncheckable`

#### Scenario: Line failure without a subtotal
- **WHEN** the Line Rule gives `fail` and the subtotal is Not Printed
- **THEN** the Receipt Needs Review

#### Scenario: Unreadable line amount
- **WHEN** one line amount is Unreadable and the printed subtotal and total agree
- **THEN** the Receipt Needs Review with reason `unreadable_line_amount`

### Requirement: POL-05 Other conditions for Needs Review
A Receipt SHALL Need Review when any of `extraction_failed`, `schema_invalid`, `missing_total`, `currency_conflict` or `total_out_of_range` applies, or when its repair is classified `risky`. Two reasons are set outside the Posting Policy: `duplicate` at upload (ING-05) and `processing_failed` when processing cannot finish (ING-06).

**Type:** functional.

**Priority:** Must.

#### Scenario: Duplicate
- **GIVEN** the system detected that an uploaded receipt image has the same SHA-256 hash as a previously uploaded image
- **WHEN** the status of the duplicate Receipt is requested
- **THEN** the response returns status `needs_review` with reason `duplicate`

#### Scenario: Total changed by repair
- **WHEN** repair changed the total and all rules then pass
- **THEN** the Receipt Needs Review with reason `risky_repair`

### Requirement: POL-06 Line Rule, repair, separator and category conditions for Needs Review
A Receipt SHALL Need Review when the Line Rule gives `fail` (`line_rule_failed`), its repair is classified `one_rule` or `several_fields` (`repaired_amount`), its amounts use separators inconsistently (`inconsistent_separators`, VAL-04), or it has no valid Expense Category (`no_category`, CAT-05). This holds also when the Subtotal Rule and Total Rule give `pass`. A Receipt that Needs Review SHALL have no posting until a Reviewer confirms it.

**Type:** functional.

**Priority:** Must.

#### Scenario: Line Rule fails
- **WHEN** the Line Rule gives `fail` and the Subtotal Rule and Total Rule give `pass`
- **THEN** the Receipt Needs Review with reason `line_rule_failed`

#### Scenario: Repair supported by one rule
- **WHEN** a repair classified `one_rule` makes all needed rules pass
- **THEN** the Receipt Needs Review with reason `repaired_amount`

#### Scenario: Repair changed several Amounts
- **WHEN** a repair classified `several_fields` makes all needed rules pass
- **THEN** the Receipt Needs Review with reason `repaired_amount`

#### Scenario: Inconsistent separators
- **WHEN** all rules pass and `inconsistent_separators` is reported
- **THEN** the Receipt Needs Review with reason `inconsistent_separators`

#### Scenario: No category
- **WHEN** all rules pass and the Receipt has no valid Expense Category
- **THEN** the Receipt Needs Review with reason `no_category`

#### Scenario: Not posted while in the Review Queue
- **WHEN** a Receipt Needs Review
- **THEN** it has no Ledger Entry and is listed in the Review Queue

### Requirement: POL-07 Review reasons
Every Receipt that is not Auto-posted SHALL carry every review reason that applies. `missing_date` SHALL be carried as a review reason when the Receipt is in the Review Queue for another reason, so that a Reviewer can add the date.

**Type:** functional.

**Priority:** Must.

#### Scenario: Several reasons
- **WHEN** a Receipt has no date and no valid Expense Category
- **THEN** it carries `missing_date` and `no_category`

### Requirement: POL-08 Decision record
The system SHALL store, for every decision, the decision, review reasons, Rule Results, Tax Treatment, repair classification, repair source, whether a valid date was found, and the policy version.

**Type:** quality attribute (auditability).

**Priority:** Must.

#### Scenario: Explain a posting
- **WHEN** a user asks why a Receipt was Auto-posted
- **THEN** the stored record shows each condition and its result

### Requirement: POL-09 Measurable outcomes
The system SHALL allow Auto-post Precision and Auto-post Coverage to be computed from stored records and labels. Only Auto-posted Receipts SHALL be counted in Auto-post Precision; a Receipt a Reviewer confirmed SHALL NOT be.

**Type:** functional.

**Priority:** Must.

#### Scenario: Precision
- **WHEN** 60 of 100 labelled Receipts are Auto-posted and 57 of those match their labels in the total and the Expense Category
- **THEN** Auto-post Precision is 95% and Auto-post Coverage is 60%

#### Scenario: Breakdown
- **WHEN** results are reported
- **THEN** they can be broken down by Tax Treatment, repair classification, repair source and review reason

#### Scenario: Dataset without dates
- **WHEN** results are reported for a dataset without date labels, such as CORD v2
- **THEN** Auto-post Coverage and Auto-post Precision are computed with the production configuration, because the receipt date affects neither the decision nor precision
