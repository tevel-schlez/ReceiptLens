# Spec Delta

## Purpose

Keeps an append-only, auditable record of expenses, one posting per Receipt with its single Expense Category, and supports monthly queries and exports.

## ADDED Requirements

### Requirement: LED-01 One Ledger without AI
The system SHALL keep exactly one Ledger, and writing to it SHALL NOT use AI.

**Type:** constraint (AGENTS.md).

**Priority:** Must.

#### Scenario: Model is unavailable
- **WHEN** no model provider is available
- **THEN** a Reviewer can still confirm, correct, query and export

### Requirement: LED-02 What may be posted
The system SHALL post a Receipt only when the Posting Policy decides it is eligible for Auto-posted, or when a Reviewer confirms it. `post_to_ledger` SHALL only report the outcome of a Receipt. It SHALL NOT append a Ledger Entry or change a Receipt.

**Type:** functional.

**Priority:** Must.

**Open decision:** what `post_to_ledger` does, ADR 12, question 9 (Roni's opinion, 2026-12-29, not a team decision; to be approved or declined in the review of PR #23).

#### Scenario: Receipt that Needs Review
- **WHEN** an Agent calls `post_to_ledger` for a Receipt that Needs Review
- **THEN** the system returns a structured error with the review reasons and posts nothing

#### Scenario: Receipt still being processed
- **WHEN** an Agent calls `post_to_ledger` for a Receipt with status `received`
- **THEN** the system returns that the Receipt is still being processed and posts nothing

#### Scenario: Receipt already posted
- **WHEN** an Agent calls `post_to_ledger` for a Receipt with status `auto_posted` or `posted`
- **THEN** the system returns its active posting, and a repeated call appends no Ledger Entry

### Requirement: LED-03 Status and posting in one atomic write
The system SHALL write a posting Ledger Entry and the Receipt's new status in one atomic write: both or neither (INV-9). A Receipt SHALL have status `auto_posted` or `posted` only while it has exactly one active posting.

**Type:** quality attribute (data integrity).

**Priority:** Must.

#### Scenario: Automatic posting is written
- **WHEN** the Posting Policy decides a Receipt is eligible for Auto-posted and the write succeeds
- **THEN** the posting is appended and the status becomes `auto_posted` in the same atomic write

#### Scenario: Receipt that Needs Review
- **WHEN** the Posting Policy decides a Receipt Needs Review
- **THEN** its status becomes `needs_review` and no Ledger Entry is appended

### Requirement: LED-04 Ledger write errors
If a posting write fails, nothing SHALL be written and the Receipt SHALL keep its previous status. Posting SHALL run again up to the configured number of posting runs within the current Delivery Attempt. When the posting runs are used up during automatic processing, the current Delivery Attempt SHALL fail (ING-06): the Receipt is processed again if Delivery Attempts remain, and gets `processing_failed` only when they are exhausted.

**Type:** quality attribute (reliability).

**Priority:** Must.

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
A posting SHALL record the Receipt, its printed or corrected total, currency, receipt date if any, its Expense Category with the list version, posting time, and whether the system or a Reviewer posted it.

**Type:** functional.

**Priority:** Must.

#### Scenario: Automatic posting
- **WHEN** a Receipt is Auto-posted
- **THEN** its posting holds the total from the Receipt and is recorded as posted by the system

### Requirement: LED-06 One active posting per Receipt
A Receipt SHALL have at most one active posting.

**Type:** functional.

**Priority:** Must.

#### Scenario: Post twice
- **WHEN** a Receipt that already has an active posting is posted again
- **THEN** no second active posting is created

### Requirement: LED-07 One Expense Category per posting
A posting SHALL hold exactly one Expense Category, which applies to its whole total. A posting SHALL NOT be split by category, and a Receipt SHALL NOT be posted without an Expense Category.

**Type:** functional.

**Priority:** Must.

#### Scenario: Mixed Receipt
- **WHEN** a Receipt with line amounts of 60 for groceries and 40 for stationery and a total of 110 is posted with the Expense Category `groceries`
- **THEN** its posting holds the total of 110 under `groceries`

#### Scenario: No category
- **WHEN** a Receipt has no Expense Category
- **THEN** no posting is appended for it

### Requirement: LED-08 History is never lost
Every change to the Ledger SHALL keep its full history and SHALL be possible to undo. A Ledger Entry SHALL never be updated or deleted.

**Type:** constraint (append-only Ledger, AGENTS.md).

**Priority:** Must.

#### Scenario: View history
- **WHEN** a Reviewer requests the history of a Receipt
- **THEN** every posting, reversal, Correction, confirmation and rejection is returned in order with its actor, interface, time and source proposal, if any

### Requirement: LED-09 Changing a posted Receipt
When a Correction changes the total, currency, receipt date or Expense Category of a posted Receipt, the system SHALL append a reversal of the active posting and a new posting, in one atomic write with the Correction and the corrected Fields. A Correction that changes none of these SHALL append no Ledger Entry. The Receipt Status SHALL NOT change.

**Type:** functional.

**Priority:** Must.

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
- **GIVEN** a posted Receipt
- **WHEN** a Reviewer corrects one line amount and not the total or the Expense Category
- **THEN** the Correction is stored and no Ledger Entry is appended

### Requirement: LED-10 Reversal
A reversal SHALL cancel exactly one posting, with the same total, currency and Expense Category. A reversal SHALL be appended only as part of a Correction. An Agent SHALL NOT reverse a posting.

**Type:** functional.

**Priority:** Must.

#### Scenario: Reversal in a Correction
- **WHEN** a Correction replaces a posting of 110 under `groceries`
- **THEN** the reversal has the total 110 and the Expense Category `groceries`

#### Scenario: Agent tries to reverse a posting
- **WHEN** an Agent asks to reverse any posting
- **THEN** the system returns a permission error and appends nothing

### Requirement: LED-11 Monthly reporting
Monthly queries and exports SHALL include active postings by receipt date, leave out Undated postings, and state the number and total of Undated postings. The system SHALL list Undated postings so that a Reviewer can add their dates.

**Type:** functional.

**Priority:** Should.

#### Scenario: Undated posting
- **WHEN** a March report is requested and one Undated posting of 20.000 exists
- **THEN** the posting is not in the March total, and the report states one Undated posting with a total of 20.000

#### Scenario: Undated Auto-posted Receipt
- **WHEN** a Receipt without a valid date is Auto-posted
- **THEN** it is not in the Review Queue, and it appears in the list of Undated postings

### Requirement: LED-12 Totals per currency
The system SHALL show totals separately for each currency.

**Type:** functional.

**Priority:** Should.

#### Scenario: Two currencies
- **WHEN** a month contains IDR and ILS postings
- **THEN** the report shows one total for each and no combined total

### Requirement: LED-14 Reproducible exports
Each export SHALL record the Ledger position it was made from, and SHALL be reproducible from that position.

**Type:** quality attribute (auditability).

**Priority:** Should.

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

**Priority:** Must.

#### Scenario: Formula in a Merchant name
- **WHEN** a Merchant name is `=HYPERLINK("http://example.com")`
- **THEN** the exported cell is stored as text

### Requirement: LED-16 Repeated and concurrent Reviewer actions
A Reviewer's Correction, confirmation or rejection that is sent again SHALL be applied at most once. An action made from an outdated view of the Receipt SHALL be refused with a structured error, and nothing from it SHALL be written. No combination of automatic posting and Reviewer actions SHALL leave a Receipt with more than one active posting (INV-7).

**Type:** quality attribute (data integrity).

**Priority:** Must.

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
