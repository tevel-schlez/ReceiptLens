# Spec Delta

## Purpose

Decides deterministically whether a Receipt is Auto-posted, Provisionally Posted or Needs Review, explains why, and defines how those outcomes are measured.

## ADDED Requirements

### Requirement: Deterministic decision
The Posting Policy SHALL use only recorded validation, repair, date, currency, category and Duplicate results. It SHALL NOT call a model or use model confidence.

#### Scenario: Same inputs
- **WHEN** the policy runs twice on the same recorded results and configuration
- **THEN** the outcome and review reasons are identical

### Requirement: Strictest outcome wins
The system SHALL give every processed Receipt exactly one outcome. When several conditions apply, the order from strictest SHALL be Needs Review, Provisionally Posted, Auto-posted.

#### Scenario: Two conditions
- **WHEN** a Receipt is a Duplicate and has no valid date
- **THEN** it Needs Review and carries both `duplicate` and `missing_date`

### Requirement: Auto-posted conditions
A Receipt SHALL be Auto-posted if and only if no condition for Needs Review or Provisionally Posted applies.

#### Scenario: All rules pass
- **WHEN** the Line Rule, Subtotal Rule and Total Rule give `pass` and no other condition applies
- **THEN** the Receipt is Auto-posted

#### Scenario: No subtotal printed
- **WHEN** the Line Rule gives `pass` or `not_applicable`, the Subtotal Rule gives `not_applicable`, the Total Rule gives `pass`, and no other condition applies
- **THEN** the Receipt is Auto-posted

#### Scenario: No quantities or unit prices printed
- **WHEN** the Line Rule gives `not_applicable`, the Subtotal Rule and Total Rule give `pass`, and no other condition applies
- **THEN** the Receipt is Auto-posted

#### Scenario: Only a unit price is Unreadable
- **WHEN** every line amount is clearly read, the Line Rule gives `uncheckable` only because of a quantity or unit price, the Subtotal Rule gives `pass` or `not_applicable`, the Total Rule gives `pass`, and no other condition applies
- **THEN** the Receipt is Auto-posted and the Unreadable value stays empty

### Requirement: Arithmetic conditions for Needs Review
A Receipt SHALL Need Review when the Total Rule does not give `pass`, the Subtotal Rule gives `fail` or `uncheckable`, or a line amount is Unreadable.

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

### Requirement: Other conditions for Needs Review
A Receipt SHALL Need Review when any of `extraction_failed`, `schema_invalid`, `missing_total`, `duplicate`, `currency_conflict` or `total_out_of_range` applies, or when its repair is classified `risky`.

#### Scenario: Duplicate
- **WHEN** a Receipt is a Duplicate and all rules pass
- **THEN** it Needs Review with reason `duplicate`

#### Scenario: Total changed by repair
- **WHEN** repair changed the total and all rules then pass
- **THEN** the Receipt Needs Review with reason `risky_repair`

### Requirement: Conditions for Provisionally Posted
A Receipt that does not Need Review SHALL be Provisionally Posted when the Line Rule gives `fail`, its repair is classified `one_rule` or `re_prompted`, or any of `missing_date`, `inconsistent_separators` or `no_category` applies.

#### Scenario: Line Rule fails
- **WHEN** the Line Rule gives `fail` and the Subtotal Rule and Total Rule give `pass`
- **THEN** the Receipt is Provisionally Posted with reason `line_rule_failed`

#### Scenario: Repair supported by one rule
- **WHEN** a repair classified `one_rule` makes all needed rules pass
- **THEN** the Receipt is Provisionally Posted with reason `repaired_amount`

#### Scenario: Repair supported by two rules
- **WHEN** a repair classified `two_rules` or `non_posted_field` makes all needed rules pass and no other condition applies
- **THEN** the Receipt is Auto-posted

#### Scenario: No date
- **WHEN** all rules pass and the Receipt has no valid date
- **THEN** the Receipt is Provisionally Posted with reason `missing_date`

#### Scenario: No category
- **WHEN** all rules pass and one Line Item is `uncategorized`
- **THEN** the Receipt is Provisionally Posted with reason `no_category`

### Requirement: Review reasons
Every Receipt that is not Auto-posted SHALL carry every review reason that applies.

#### Scenario: Several reasons
- **WHEN** a Receipt has no date and one `uncategorized` Line Item
- **THEN** it carries `missing_date` and `no_category`

### Requirement: Decision record
The system SHALL store, for every decision, the outcome, review reasons, Rule Results, Tax Treatment, repair classification and policy version.

#### Scenario: Explain a posting
- **WHEN** a user asks why a Receipt was Auto-posted
- **THEN** the stored record shows each condition and its result

### Requirement: Measurable outcomes
The system SHALL allow Auto-post Precision and Auto-post Coverage to be computed from stored records and labels. Provisionally Posted Receipts SHALL be reported separately and never counted as Auto-posted.

#### Scenario: Precision
- **WHEN** 60 of 100 labelled Receipts are Auto-posted and 57 of those match in the total and in every line amount used in their Category Allocations
- **THEN** Auto-post Precision is 95% and Auto-post Coverage is 60%

#### Scenario: Breakdown
- **WHEN** results are reported
- **THEN** they can be split by Tax Treatment, repair classification and review reason

#### Scenario: Dataset without dates
- **WHEN** results are reported for a dataset without date labels
- **THEN** outcomes are shown both with and without the `missing_date` reason, with the same policy configuration as in production
