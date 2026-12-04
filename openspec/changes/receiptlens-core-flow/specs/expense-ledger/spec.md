# Spec Delta

## Purpose

Keeps an append-only, auditable record of expenses, with Category Allocations that always add up to the posted total, and supports monthly queries and exports.

## ADDED Requirements

### Requirement: LED-01 One Ledger without AI
The system SHALL keep exactly one Ledger, and writing to it SHALL NOT use AI.

**Type:** constraint (AGENTS.md).

#### Scenario: Model is unavailable
- **WHEN** no model provider is available
- **THEN** a Reviewer can still confirm, correct, query and export

### Requirement: LED-02 What may be posted
The system SHALL post a Receipt only when the Posting Policy decides it is eligible for Auto-posted or Provisionally Posted, or when a Reviewer confirms it.

**Type:** functional.

**Open decision:** ADR 2 (conflict 1), group decision.

#### Scenario: Receipt that Needs Review
- **WHEN** an Agent calls `post_to_ledger` for a Receipt that Needs Review
- **THEN** the system returns a structured error with the review reasons and posts nothing

### Requirement: LED-03 Status and posting in one atomic write
The system SHALL write a posting Ledger Entry and the Receipt's new status in one atomic write: both or neither (INV-9). A Receipt SHALL have status `auto_posted`, `provisionally_posted` or `posted` only while it has exactly one active posting.

**Type:** quality attribute (data integrity).

**Open decision:** ADR 2 (conflict 1), group decision.

#### Scenario: Automatic posting is written
- **WHEN** the Posting Policy decides a Receipt is eligible for Auto-posted and the write succeeds
- **THEN** the posting is appended and the status becomes `auto_posted` in the same atomic write

#### Scenario: Provisionally Posted Receipt
- **WHEN** a Receipt is Provisionally Posted
- **THEN** it has exactly one active posting while it waits in the Review Queue

### Requirement: LED-04 Ledger write errors
If a posting write fails, nothing SHALL be written and the Receipt SHALL keep its previous status. Posting SHALL run again up to the configured number of posting runs within the current Delivery Attempt. When the posting runs are used up during automatic processing, the current Delivery Attempt SHALL fail (ING-06): the Receipt is processed again if Delivery Attempts remain, and gets `processing_failed` only when they are exhausted.

**Type:** quality attribute (reliability).

#### Scenario: Ledger write fails
- **WHEN** the Posting Policy decides a Receipt is eligible for Auto-posted and the Ledger write fails
- **THEN** no Ledger Entry is appended, the Receipt stays `received`, and posting runs again

#### Scenario: Posting runs used up with Delivery Attempts left
- **GIVEN** 3 Delivery Attempts are configured, and the Ledger write fails for every posting run of Delivery Attempt 1
- **WHEN** the posting runs of Delivery Attempt 1 are used up
- **THEN** Delivery Attempt 1 fails, and the Receipt stays `received` with no Ledger Entry and without `processing_failed`
- **AND** the Receipt is processed again in Delivery Attempt 2, with a new count of posting runs

#### Scenario: Recovered on the next Delivery Attempt
- **GIVEN** the Ledger write fails for every posting run of Delivery Attempt 1 and succeeds in Delivery Attempt 2
- **WHEN** Delivery Attempt 2 finishes
- **THEN** the Receipt is `auto_posted` with exactly one active posting and does not carry `processing_failed`

#### Scenario: Posting runs used up on the last Delivery Attempt
- **GIVEN** the Ledger write fails for every posting run of every Delivery Attempt
- **WHEN** the posting runs of the last configured Delivery Attempt are used up
- **THEN** the Receipt has status `needs_review` with reason `processing_failed`, has no Ledger Entry, and the Ledger write error can be read with the Receipt

#### Scenario: Posting runs again after a lost reply
- **WHEN** a posting was written but its success was not seen, and posting runs again
- **THEN** no second active posting is created and the status is unchanged

#### Scenario: Confirmation write fails
- **WHEN** a Reviewer confirms a Receipt that Needs Review and the Ledger write fails
- **THEN** the Receipt stays `needs_review`, no Ledger Entry is appended, and the Reviewer gets a structured error

### Requirement: LED-05 Posting content
A posting SHALL record the Receipt, its printed or corrected total, currency, receipt date if any, Category Allocations, posting time, and whether the system or a Reviewer posted it.

**Type:** functional.

#### Scenario: Automatic posting
- **WHEN** a Receipt is Auto-posted
- **THEN** its posting holds the total from the Receipt and is recorded as posted by the system

### Requirement: LED-06 One active posting per Receipt
A Receipt SHALL have at most one active posting.

**Type:** functional.

#### Scenario: Post twice
- **WHEN** a Receipt that already has an active posting is posted again
- **THEN** no second active posting is created

### Requirement: LED-07 Category Allocations add up
One posting SHALL hold one or more Category Allocations. The Category Allocations of a posting SHALL add up exactly to its total. Each SHALL be the total multiplied by the category's share of all line amounts. Leftover units SHALL go to the largest remainders, with ties in category-list order.

**Type:** functional.

**Open decision:** conflict 3 (ADR 1), group decision.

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

### Requirement: LED-08 History is never lost
Every change to the Ledger SHALL keep its full history and SHALL be possible to undo. A Ledger Entry SHALL never be updated or deleted.

**Type:** constraint (append-only Ledger, AGENTS.md).

#### Scenario: View history
- **WHEN** a user requests the history of a Receipt
- **THEN** every posting, reversal, Correction, confirmation and rejection is returned in order with its actor, interface, time and source proposal, if any

### Requirement: LED-09 Changing a posted Receipt
When a Correction changes the total, currency, receipt date, a category or a Category Allocation of a posted Receipt, the system SHALL append a reversal of the active posting and a new posting, in one atomic write with the Correction and the corrected Fields. A Correction that changes none of these SHALL append no Ledger Entry. The Receipt Status SHALL NOT change.

**Type:** functional.

**Open decision:** ADR 12. Reversal plus new posting is the proposed mechanism; amendment is the alternative.

#### Scenario: Corrected total
- **WHEN** a Reviewer corrects the total of a posted Receipt from 54.500 to 45.500
- **THEN** a reversal of 54.500 and a posting of 45.500 are appended, and only the new posting is active

#### Scenario: Corrected quantity
- **WHEN** a Reviewer corrects only a quantity on a posted Receipt
- **THEN** the Correction is stored and no Ledger Entry is appended

#### Scenario: Date added
- **WHEN** a Reviewer adds the date of an Undated Receipt
- **THEN** its new posting belongs to that month

#### Scenario: Corrected total in the history and the report
- **GIVEN** an Auto-posted Receipt dated in March whose active posting is 100.00 ILS
- **WHEN** a Reviewer corrects its total to 110.00 ILS
- **THEN** its history shows the posting of 100.00 ILS, the Correction, a reversal of 100.00 ILS and a posting of 110.00 ILS, in that order
- **AND** only the posting of 110.00 ILS is active, the Receipt stays `auto_posted`, and the current March report counts 110.00 ILS for it

#### Scenario: Correction write fails
- **GIVEN** a posted Receipt whose active posting is 100.00 ILS
- **WHEN** a Reviewer corrects its total to 110.00 ILS and the write fails
- **THEN** the Reviewer gets a structured error, no Correction and no Ledger Entry are stored, the total is still 100.00 ILS, and the posting of 100.00 ILS is still active

#### Scenario: Line amount that leaves the posting unchanged
- **GIVEN** a posted Receipt whose Line Items all have the same category
- **WHEN** a Reviewer corrects one line amount and not the total
- **THEN** the Correction is stored and no Ledger Entry is appended

### Requirement: LED-10 Reversal
A reversal SHALL cancel exactly one posting, with the same total and Category Allocations. A reversal SHALL be appended only as part of a Correction or of a Reviewer's rejection. An Agent SHALL NOT reverse a posting.

**Type:** functional.

**Open decision:** ADR 5 (conflict 8).

#### Scenario: Reversal in a Correction
- **WHEN** a Correction replaces a posting with Category Allocations of 66 and 44
- **THEN** the reversal has the same total and the Category Allocations 66 and 44

#### Scenario: Agent tries to reverse a posting
- **WHEN** an Agent asks to reverse any posting
- **THEN** the system returns a permission error and appends nothing

### Requirement: LED-11 Monthly reporting
Monthly queries and exports SHALL include active postings by receipt date, leave out Undated postings, and state the number and total of Undated postings. The system SHALL list Undated postings so that a Reviewer can add their dates.

**Type:** functional.

**Open decision:** ADR 4 (conflict 7).

#### Scenario: Undated posting
- **WHEN** a March report is requested and one Undated posting of 20.000 exists
- **THEN** the posting is not in the March total, and the report states one Undated posting with a total of 20.000

#### Scenario: Undated Auto-posted Receipt
- **WHEN** a Receipt without a valid date is Auto-posted
- **THEN** it is not in the Review Queue, and it appears in the list of Undated postings

### Requirement: LED-12 Totals per currency
The system SHALL show totals separately for each currency.

**Type:** functional.

#### Scenario: Two currencies
- **WHEN** a month contains IDR and ILS postings
- **THEN** the report shows one total for each and no combined total

### Requirement: LED-13 Provisional amounts are visible
Queries, reports and exports SHALL show which postings belong to Provisionally Posted Receipts, and monthly reports SHALL show their total.

**Type:** functional.

**Open decision:** ADR 2 (conflict 1), group decision.

#### Scenario: Export with provisional postings
- **WHEN** a month with one Provisionally Posted Receipt is exported
- **THEN** its row shows that status and the report states the provisional total

### Requirement: LED-14 Reproducible exports
Each export SHALL record the Ledger position it was made from, and SHALL be reproducible from that position.

**Type:** quality attribute (auditability).

#### Scenario: Export after a Correction
- **WHEN** a posting is corrected after an export and the export is requested again at its recorded position
- **THEN** the result equals the original export

#### Scenario: Corrected date moves the expense
- **GIVEN** a March export was saved at a Ledger position while a Receipt dated in March had an active posting of 110.00 ILS
- **WHEN** a Reviewer later corrects that Receipt's date to a day in April
- **THEN** the current March report no longer counts the Receipt, and the current April report counts 110.00 ILS for it
- **AND** the March export requested again at its recorded position still counts 110.00 ILS for the Receipt in March

### Requirement: LED-15 Safe CSV export
CSV exports SHALL NOT contain receipt text that a spreadsheet program would run as a formula.

**Type:** quality attribute (security).

#### Scenario: Formula in a Merchant name
- **WHEN** a Merchant name is `=HYPERLINK("http://example.com")`
- **THEN** the exported cell is stored as text

### Requirement: LED-16 Repeated and concurrent Reviewer actions
A Reviewer's Correction, confirmation or rejection that is sent again SHALL be applied at most once. An action made from an outdated view of the Receipt SHALL be refused with a structured error, and nothing from it SHALL be written. No combination of automatic posting and Reviewer actions SHALL leave a Receipt with more than one active posting (INV-7).

**Type:** quality attribute (data integrity).

**Open decision:** Event-Sourced Ledger ADR (Proposed).

#### Scenario: Correction sent twice
- **WHEN** the same Correction request of a Reviewer arrives twice, because the first reply was lost
- **THEN** one Correction is stored, at most one reversal and one new posting are appended, and the second request returns the first result

#### Scenario: Two Reviewers correct the same total
- **GIVEN** two Reviewers open a posted Receipt whose active posting is 100.00 ILS
- **WHEN** the first corrects the total to 110.00 ILS, and then the second, still seeing 100.00 ILS, corrects it to 120.00 ILS
- **THEN** the first Correction is applied, the second is refused with a conflict error, and the posting of 110.00 ILS is the only active posting

#### Scenario: Confirmation sent from two windows
- **GIVEN** a Receipt that Needs Review
- **WHEN** a Reviewer confirms it from two windows at the same time
- **THEN** it has exactly one active posting and one recorded confirmation
