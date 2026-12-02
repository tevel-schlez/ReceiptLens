# Spec Delta

## Purpose

Keeps an append-only, auditable record of expenses, with Category Allocations that always add up to the posted total, and supports monthly queries and exports.

## ADDED Requirements

### Requirement: One Ledger without AI
The system SHALL keep exactly one Ledger, and writing to it SHALL NOT use AI.

#### Scenario: Model is unavailable
- **WHEN** no model provider is available
- **THEN** a Reviewer can still confirm, correct, query and export

### Requirement: What may be posted
The system SHALL post a Receipt only when the Posting Policy gives Auto-posted or Provisionally Posted, or when a Reviewer confirms it.

#### Scenario: Receipt that Needs Review
- **WHEN** an Agent calls `post_to_ledger` for a Receipt that Needs Review
- **THEN** the system returns a structured error with the review reasons and posts nothing

### Requirement: Posting content
A posting SHALL record the Receipt, its printed or corrected total, currency, receipt date if any, Category Allocations, posting time, and whether the system or a Reviewer posted it.

#### Scenario: Automatic posting
- **WHEN** a Receipt is Auto-posted
- **THEN** its posting holds the total from the Receipt and is recorded as posted by the system

### Requirement: One active posting per Receipt
A Receipt SHALL have at most one active posting.

#### Scenario: Post twice
- **WHEN** a Receipt that already has an active posting is posted again
- **THEN** no second active posting is created

### Requirement: Category Allocations add up
The Category Allocations of a posting SHALL add up exactly to its total. Each SHALL be the total multiplied by the category's share of all line amounts. Leftover units SHALL go to the largest remainders, with ties in category-list order.

#### Scenario: Mixed categories
- **WHEN** line amounts are 60 for `groceries` and 40 for `office` and the total is 110
- **THEN** the Category Allocations are 66 and 44

#### Scenario: Leftover unit
- **WHEN** three categories have equal line amounts and the total is 100 smallest units
- **THEN** the Category Allocations are 34, 33 and 33, with the extra unit in the category that is first in the list

#### Scenario: One category
- **WHEN** all Line Items have the same category
- **THEN** one Category Allocation equals the total

#### Scenario: No usable line amounts
- **WHEN** a confirmed Receipt has no line amounts, or they add up to zero
- **THEN** one Category Allocation equals the total, with the Receipt's category or `uncategorized`

### Requirement: History is never lost
Every change to the Ledger SHALL keep its full history and SHALL be possible to undo. A Ledger Entry SHALL never be updated or deleted.

#### Scenario: View history
- **WHEN** a user requests the history of a Receipt
- **THEN** every posting, reversal, Correction, confirmation and rejection is returned in order with its actor, interface, time and source proposal, if any

### Requirement: Changing a posted Receipt
When a Correction changes the total, currency, receipt date, a category or a Category Allocation of a posted Receipt, the system SHALL append a reversal of the active posting and a new posting. A Correction that changes none of these SHALL append no Ledger Entry.

#### Scenario: Corrected total
- **WHEN** a Reviewer corrects the total of a posted Receipt from 54.500 to 45.500
- **THEN** a reversal of 54.500 and a posting of 45.500 are appended, and only the new posting is active

#### Scenario: Corrected quantity
- **WHEN** a Reviewer corrects only a quantity on a posted Receipt
- **THEN** the Correction is stored and no Ledger Entry is appended

#### Scenario: Date added
- **WHEN** a Reviewer adds the date of an Undated Receipt
- **THEN** its new posting belongs to that month

### Requirement: Reversal
A reversal SHALL cancel exactly one posting, with the same total and Category Allocations. An Agent SHALL only be able to reverse a posting that it triggered and that no Reviewer has confirmed.

#### Scenario: Agent reverses its own posting
- **WHEN** an Agent reverses an unconfirmed posting that it triggered
- **THEN** a reversal is appended and the Agent is recorded

#### Scenario: Agent reverses a confirmed posting
- **WHEN** an Agent tries to reverse a posting confirmed by a Reviewer
- **THEN** the system returns a permission error and appends nothing

### Requirement: Monthly reporting
Monthly queries and exports SHALL include active postings by receipt date, leave out Undated postings, and state the number and total of Undated postings.

#### Scenario: Undated posting
- **WHEN** a March report is requested and one Undated posting of 20.000 exists
- **THEN** the posting is not in the March total, and the report states one Undated posting with a total of 20.000

### Requirement: Totals per currency
The system SHALL show totals separately for each currency.

#### Scenario: Two currencies
- **WHEN** a month contains IDR and ILS postings
- **THEN** the report shows one total for each and no combined total

### Requirement: Provisional amounts are visible
Queries, reports and exports SHALL show which postings belong to Provisionally Posted Receipts, and monthly reports SHALL show their total.

#### Scenario: Export with provisional postings
- **WHEN** a month with one Provisionally Posted Receipt is exported
- **THEN** its row shows that status and the report states the provisional total

### Requirement: Reproducible exports
Each export SHALL record the Ledger position it was made from, and SHALL be reproducible from that position.

#### Scenario: Export after a Correction
- **WHEN** a posting is corrected after an export and the export is requested again at its recorded position
- **THEN** the result equals the original export

### Requirement: Safe CSV export
CSV exports SHALL NOT contain receipt text that a spreadsheet program would run as a formula.

#### Scenario: Formula in a Merchant name
- **WHEN** a Merchant name is `=HYPERLINK("http://example.com")`
- **THEN** the exported cell is stored as text
