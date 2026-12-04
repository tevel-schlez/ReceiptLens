# Spec Delta

## Purpose

Decides deterministically whether a Receipt is eligible for Auto-posted, should be Provisionally Posted, or Needs Review, explains why, and defines how those outcomes are measured.

The Posting Policy only decides. The stored Receipt Status changes in the same atomic write as the Ledger Entry, as `expense-ledger` LED-03 requires. The three outcomes and their conditions come from ADR 2, which needs a group decision.

## ADDED Requirements

### Requirement: POL-01 Deterministic decision
The Posting Policy SHALL use only recorded validation, repair, currency and category results. It SHALL NOT call a model or use model confidence. It runs only for Receipts that are processed: a Duplicate Needs Review at upload and never reaches it (ING-05).

**Type:** constraint (AGENTS.md).

#### Scenario: Same inputs
- **WHEN** the policy runs twice on the same recorded results and configuration
- **THEN** the decision and review reasons are identical

### Requirement: POL-02 Strictest outcome wins
The Posting Policy SHALL give every processed Receipt exactly one decision. When several conditions apply, the order from strictest SHALL be Needs Review, Provisionally Posted, Auto-posted.

**Type:** functional.

**Open decision:** ADR 2 (conflict 1), group decision.

#### Scenario: Two conditions
- **WHEN** a Receipt has no total and has one Line Item that is `uncategorized`
- **THEN** it Needs Review and carries both `missing_total` and `no_category`

### Requirement: POL-03 Eligible for Auto-posted
A Receipt SHALL be eligible for Auto-posted if and only if no condition for Needs Review or Provisionally Posted applies. Being eligible is the decision. The Receipt becomes `auto_posted` only when its posting is written (LED-03). How the arithmetic results were reached, by the first Extraction or by a repair, SHALL NOT matter except through the repair classification. The receipt date SHALL NOT affect eligibility.

**Type:** functional.

**Open decision:** ADR 2 (conflict 1), group decision.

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

**Open decision:** ADR 2 (conflicts 1 and 4), group decision.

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

**Open decision:** ADR 2 (conflict 1), group decision.

#### Scenario: Duplicate
- **GIVEN** the system detected that an uploaded receipt image has the same SHA-256 hash as a previously uploaded image
- **WHEN** the status of the duplicate Receipt is requested
- **THEN** the response returns status `needs_review` with reason `duplicate`

#### Scenario: Total changed by repair
- **WHEN** repair changed the total and all rules then pass
- **THEN** the Receipt Needs Review with reason `risky_repair`

### Requirement: POL-06 Conditions for Provisionally Posted
A Receipt that does not Need Review SHALL be Provisionally Posted when the Line Rule gives `fail`, its repair is classified `one_rule` or `several_fields`, or any of `inconsistent_separators` or `no_category` applies. A Provisionally Posted Receipt SHALL have exactly one active posting and SHALL be in the Review Queue until a Reviewer decides.

**Type:** functional.

**Open decision:** ADR 2 (conflict 1), group decision.

#### Scenario: Line Rule fails
- **WHEN** the Line Rule gives `fail` and the Subtotal Rule and Total Rule give `pass`
- **THEN** the Receipt is Provisionally Posted with reason `line_rule_failed`

#### Scenario: Repair supported by one rule
- **WHEN** a repair classified `one_rule` makes all needed rules pass
- **THEN** the Receipt is Provisionally Posted with reason `repaired_amount`

#### Scenario: Repair changed several Amounts
- **WHEN** a repair classified `several_fields` makes all needed rules pass
- **THEN** the Receipt is Provisionally Posted with reason `repaired_amount`

#### Scenario: No category
- **WHEN** all rules pass and one Line Item is `uncategorized`
- **THEN** the Receipt is Provisionally Posted with reason `no_category`

#### Scenario: Active posting while in the Review Queue
- **WHEN** a Receipt is Provisionally Posted
- **THEN** it has exactly one active posting and is listed in the Review Queue

### Requirement: POL-07 Review reasons
Every Receipt that is not Auto-posted SHALL carry every review reason that applies. `missing_date` SHALL be carried as a review reason when the Receipt is in the Review Queue for another reason, so that a Reviewer can add the date.

**Type:** functional.

#### Scenario: Several reasons
- **WHEN** a Receipt has no date and one `uncategorized` Line Item
- **THEN** it carries `missing_date` and `no_category`

### Requirement: POL-08 Decision record
The system SHALL store, for every decision, the decision, review reasons, Rule Results, Tax Treatment, repair classification, repair source, whether a valid date was found, and the policy version.

**Type:** quality attribute (auditability).

#### Scenario: Explain a posting
- **WHEN** a user asks why a Receipt was Auto-posted
- **THEN** the stored record shows each condition and its result

### Requirement: POL-09 Measurable outcomes
The system SHALL allow Auto-post Precision and Auto-post Coverage to be computed from stored records and labels. Provisionally Posted Receipts SHALL be reported separately and never counted as Auto-posted.

**Type:** functional.

**Open decision:** ADR 2 (conflict 1), group decision.

#### Scenario: Precision
- **WHEN** 60 of 100 labelled Receipts are Auto-posted and 57 of those match in the total and in every line amount used in their Category Allocations
- **THEN** Auto-post Precision is 95% and Auto-post Coverage is 60%

#### Scenario: Breakdown
- **WHEN** results are reported
- **THEN** they can be broken down by Tax Treatment, repair classification, repair source and review reason

#### Scenario: Dataset without dates
- **WHEN** results are reported for a dataset without date labels, such as CORD v2
- **THEN** Auto-post Coverage and Auto-post Precision are computed with the production configuration, because the receipt date affects neither the decision nor precision
