# Spec Delta

## Purpose

Lets a Reviewer check Receipts against their images, make Corrections, and confirm or reject them, so that posted numbers without full arithmetic support have a human decision.

## ADDED Requirements

### Requirement: REV-01 Review Queue
The Review Queue SHALL list every Receipt that Needs Review, oldest first. A Receipt in the queue SHALL have no posting. A Receipt SHALL leave the queue when a Reviewer confirms or rejects it.

**Type:** functional.

**Priority:** Must.

#### Scenario: Queue order
- **WHEN** the queue holds an older and a newer Receipt that Needs Review
- **THEN** the older Receipt is listed first

#### Scenario: Reasons are shown
- **WHEN** a Reviewer lists the queue
- **THEN** each Receipt shows all its review reasons

### Requirement: REV-02 Review information
The system SHALL show a Reviewer the image (or, once it was deleted under ING-10, that it was deleted and when), the Fields, Rule Results, review reasons, repair changes with their repair source, and any Proposed Corrections of a Receipt.

**Type:** functional.

**Priority:** Must.

**Open decision:** ADR 6: telling the user about an unsupported currency (Shay, 2026-12-25).

#### Scenario: Repaired Receipt
- **WHEN** a Reviewer opens a repaired Receipt
- **THEN** the first extracted value, the repaired value and whether it came from a Blind Extraction or a Repair Attempt are shown with the image

#### Scenario: Image deleted after the retention period
- **GIVEN** the image of a posted Receipt was deleted under ING-10
- **WHEN** a Reviewer opens the Receipt
- **THEN** the Fields, Rule Results and Corrections are shown, with a notice that the image was deleted and when

#### Scenario: Unsupported currency
- **WHEN** a Reviewer opens a Receipt with the review reason `unsupported_currency`
- **THEN** a message says explicitly that the printed currency is not supported

### Requirement: REV-03 Corrections
The system SHALL record each change by a Reviewer as a Correction with the Field, old value, new value, Reviewer, time and optional reason. A Correction SHALL never be edited or deleted.

**Type:** functional.

**Priority:** Must.

#### Scenario: Correct a line amount
- **WHEN** a Reviewer changes a line amount from 29.000 to 24.000
- **THEN** a Correction with both values, the Reviewer and the time is stored

#### Scenario: Undo a Correction
- **WHEN** a Reviewer restores the earlier value
- **THEN** a new Correction is stored and the first one remains

### Requirement: REV-04 Validation after a Correction
After a Correction, the system SHALL run normalisation and Arithmetic Validation again and show the new Rule Results. It SHALL NOT call a model or start repair.

**Type:** functional.

**Priority:** Must.

#### Scenario: Corrected Receipt passes
- **WHEN** a Correction makes the Subtotal Rule pass
- **THEN** the new result is shown and the Receipt still waits for the Reviewer's decision

### Requirement: REV-05 Confirmation
A Receipt that Needs Review SHALL become `posted` only when a Reviewer confirms it. Confirming SHALL post it, and the status and the posting SHALL be written in one atomic write (LED-03).

**Type:** functional.

**Priority:** Must.

#### Scenario: Confirm a Receipt that Needs Review
- **WHEN** a Reviewer confirms it
- **THEN** it is posted to the Ledger with the Reviewer recorded, its status is `posted`, and it leaves the queue

#### Scenario: Rules still fail
- **WHEN** a Reviewer confirms a Receipt that has a total although a rule still fails
- **THEN** it is posted, and the failed rules are stored with the confirmation

#### Scenario: No total
- **WHEN** a Reviewer confirms a Receipt without a total
- **THEN** the system returns a structured error and posts nothing

#### Scenario: No category
- **WHEN** a Reviewer confirms a Receipt without an Expense Category
- **THEN** the system returns a structured error and posts nothing (LED-07)

### Requirement: REV-06 Rejection
A Reviewer SHALL be able to reject a Receipt that Needs Review. A rejected Receipt SHALL have status `rejected` and no posting, and SHALL leave the Review Queue. Rejecting SHALL append no Ledger Entry. A rejection SHALL carry a Rejection Reason: `not_a_receipt`, `unreadable_image`, `same_receipt_twice` or `other`, with optional text that `other` requires. The code and the text SHALL be kept in the Receipt's history.

**Type:** functional.

**Priority:** Must.

#### Scenario: Reject a Receipt that Needs Review
- **WHEN** a Reviewer rejects it with the Rejection Reason `not_a_receipt`
- **THEN** its status is `rejected`, no Ledger Entry is appended, it leaves the queue, and its history shows the Rejection Reason

#### Scenario: No Rejection Reason
- **WHEN** a rejection is sent without a Rejection Reason, or with a code that is not in the list
- **THEN** the system returns a structured error and the Receipt is unchanged

#### Scenario: Other without text
- **WHEN** a rejection is sent with `other` and no text
- **THEN** the system returns a structured error and the Receipt is unchanged

### Requirement: REV-07 Only a Reviewer can decide
A Reviewer SHALL confirm, reject and apply a Correction only in the GUI, logged in with their own user account. The CLI and MCP SHALL NOT offer these actions. The system SHALL refuse these actions, regardless of the interface used, when the request does not carry a Reviewer's GUI login session. An Agent Token or a Personal CLI Token SHALL NOT be enough.

**Type:** quality attribute (security).

**Priority:** Must.

#### Scenario: Agent tries to confirm
- **WHEN** an Agent asks to confirm a Receipt
- **THEN** the system returns a permission error and the Receipt is unchanged

#### Scenario: Declared role is not enough
- **WHEN** a request states that it comes from a human but has no Reviewer authentication
- **THEN** the system returns a permission error

#### Scenario: Personal CLI Token is not enough
- **WHEN** a request to confirm, reject or apply a Correction is sent to the system with a valid Personal CLI Token of a Reviewer
- **THEN** the system returns a permission error and the Receipt is unchanged

#### Scenario: Not offered in the CLI or through MCP
- **WHEN** someone looks for a way to confirm, reject or apply a Correction in the CLI or through MCP
- **THEN** no such command or tool exists

#### Scenario: Logged-in Reviewer
- **WHEN** a Reviewer who is logged in to the GUI with their own user account confirms a Receipt
- **THEN** the system accepts it without asking for the password again

### Requirement: REV-08 No bulk confirmation
The system SHALL accept a confirmation for one Receipt at a time.

**Type:** quality attribute (security).

**Priority:** Must.

#### Scenario: Several Receipts
- **WHEN** a request tries to confirm two Receipts
- **THEN** the system refuses it and neither Receipt changes

### Requirement: REV-09 Proposed Corrections
An Agent or Reviewer SHALL be able to make a Proposed Correction, and to preview its effect on Rule Results without storing it. A Proposed Correction SHALL NOT change the Receipt or its outcome until a Reviewer applies it.

**Type:** functional.

**Priority:** Should.

#### Scenario: Proposal that passes every rule
- **WHEN** an Agent makes a Proposed Correction that would make every rule pass
- **THEN** the Receipt stays in the Review Queue and is not posted

#### Scenario: Dry-run
- **WHEN** an Agent previews a Proposed Correction
- **THEN** the resulting Rule Results are returned and nothing is stored

#### Scenario: Reviewer applies a proposal
- **WHEN** a Reviewer applies a Proposed Correction
- **THEN** a Correction is stored that names the Reviewer and the proposal it came from

### Requirement: REV-10 Review data for improvement
The system SHALL make stored Corrections, confirmations and rejections available with the Extraction, review reasons, repair classification and repair source they concern.

**Type:** functional.

**Priority:** Should.

#### Scenario: Find repeated errors
- **WHEN** Corrections are exported for analysis
- **THEN** each one can be linked to the model, prompt version and review reasons of its Receipt
