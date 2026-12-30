# Web GUI

## Purpose

The Reviewer's web interface: logging in with an individual user account, uploading receipt images, working the Review Queue, checking a Receipt's image side by side with its Fields, making Corrections, confirming and rejecting, and viewing and exporting monthly totals. It offers every function of the CLI.

## ADDED Requirements

### Requirement: GUI-01 Reviewer login
Every GUI screen except the login screen SHALL require a session of a Reviewer logged in with their own user account. A session SHALL end at logout. Every request from the GUI SHALL carry the session, which the application layer checks (ADR 5).

**Type:** quality attribute (security).

**Priority:** Must.

#### Scenario: Not logged in
- **WHEN** someone opens the Review Queue screen without a session
- **THEN** the login screen is shown and no Receipt data is sent to the browser

#### Scenario: Wrong password
- **WHEN** someone logs in with a wrong password
- **THEN** no session is created, and the message does not say whether the user account exists

#### Scenario: After logout
- **GIVEN** a Reviewer logged out
- **WHEN** the browser sends a confirmation with the old session
- **THEN** the system refuses it and the Receipt is unchanged

### Requirement: GUI-02 Requests from other sites are refused
The system SHALL refuse a Reviewer action (Correction, confirmation, rejection, applying a Proposed Correction) that does not come from a page of the GUI, even when the browser sends a valid Reviewer session with it.

**Type:** quality attribute (security).

**Priority:** Must.

#### Scenario: Forged confirmation
- **GIVEN** a Reviewer is logged in to the GUI
- **WHEN** a page on another site makes the browser send a confirmation of R-0042
- **THEN** the system refuses it, and R-0042 stays in the Review Queue

### Requirement: GUI-03 Review Queue screen
The GUI SHALL show the Review Queue oldest first (REV-01), with each Receipt's upload time, total and currency when read, and every review reason with a short explanation in plain words. A Reviewer SHALL be able to filter it by review reason.

**Type:** functional.

**Priority:** Must.

#### Scenario: Reasons explained
- **WHEN** a Reviewer opens the Review Queue and a Receipt has the review reasons `arithmetic_failed` and `missing_date`
- **THEN** both reasons are shown, each with its explanation

#### Scenario: Unsupported currency
- **WHEN** a Receipt has the review reason `unsupported_currency`
- **THEN** its explanation says that the printed currency is not supported (REV-02)

#### Scenario: Filter by review reason
- **WHEN** a Reviewer filters the Review Queue by `arithmetic_failed`
- **THEN** only Receipts with that review reason are listed, still oldest first

#### Scenario: Queue updates after a decision
- **WHEN** a Reviewer confirms or rejects a Receipt and returns to the Review Queue
- **THEN** that Receipt is no longer listed
### Requirement: GUI-04 Review screen
The GUI SHALL show a Receipt's image side by side with the review information of REV-02. Selecting a Field SHALL highlight it and the Rule Results that use it. The image SHALL be zoomable without hiding the Fields.

**Type:** functional.

**Priority:** Must.

#### Scenario: Side by side
- **WHEN** a Reviewer opens R-0042 from the Review Queue
- **THEN** the receipt image and the Fields, Rule Results, review reasons, repair changes with their repair source, and Proposed Corrections are visible on one screen

#### Scenario: Field selected
- **GIVEN** the Subtotal Rule of R-0042 gives `fail`
- **WHEN** the Reviewer selects the subtotal Field
- **THEN** the subtotal Field and the Subtotal Rule and Total Rule results are highlighted

#### Scenario: Repaired value
- **WHEN** a Field was changed by repair
- **THEN** the first extracted value, the repaired value and the repair source are shown for it

#### Scenario: Image deleted
- **GIVEN** the image of a posted Receipt was deleted under ING-10
- **WHEN** a Reviewer opens the Receipt
- **THEN** the screen says that the image was deleted and when, and shows the Fields and Rule Results

### Requirement: GUI-05 Field states are shown
The review screen SHALL show the state of each Field (read, Not Printed, Unreadable or Not Extracted) by its glossary name, so that an absent value is never shown as an empty or zero Amount.

**Type:** functional.

**Priority:** Should.

#### Scenario: Unreadable and Not Printed
- **GIVEN** the tax of R-0042 is Not Printed and one line amount is Unreadable
- **WHEN** a Reviewer opens R-0042
- **THEN** the tax shows "Not Printed" and the line amount shows "Unreadable", and neither shows `0`

### Requirement: GUI-06 Making a Correction
A Reviewer SHALL be able to change a Field's value on the review screen, with an optional reason. The GUI SHALL send it as a Correction (REV-03) and then show the new Rule Results (REV-04) on the same screen.

**Type:** functional.

**Priority:** Must.

#### Scenario: Correction makes the rules pass
- **GIVEN** R-0042's Total Rule gives `fail` because the total was read as Rp 54.500
- **WHEN** the Reviewer changes the total to Rp 45.500
- **THEN** the new Rule Results are shown, the Total Rule gives `pass`, and the Receipt stays in the Review Queue until the Reviewer confirms it

#### Scenario: Text that is not an Amount
- **WHEN** the Reviewer enters `abc` as a total
- **THEN** the GUI says that it is not an Amount in the Receipt's currency, and no Correction is stored

#### Scenario: Undo
- **WHEN** the Reviewer changes the total back to its earlier value
- **THEN** a second Correction is stored and the history of the Receipt shows both

### Requirement: GUI-07 Confirming
A Reviewer SHALL confirm one Receipt at a time, from its review screen (REV-05, REV-08). When any Rule Result is `fail` or `uncheckable`, or the Total Rule does not give `pass`, the GUI SHALL list those Rule Results and ask the Reviewer to enter the total. It SHALL send the confirmation only when the entered total equals the Receipt's total.

**Type:** functional.

**Priority:** Must.

#### Scenario: All rules pass
- **WHEN** the Reviewer confirms a Receipt whose Total Rule gives `pass` and whose other rules give `pass` or `not_applicable`
- **THEN** it is posted with one action, its status is `posted`, and the GUI shows it as posted

#### Scenario: Rule still fails
- **GIVEN** the Line Rule of a Receipt with total Rp 45.500 gives `fail`
- **WHEN** the Reviewer chooses to confirm it
- **THEN** the GUI lists the Line Rule result and asks for the total, and the Receipt is posted only after the Reviewer enters `45.500`

#### Scenario: Entered total differs
- **WHEN** the Reviewer enters Rp 54.500 for a Receipt whose total is Rp 45.500
- **THEN** no confirmation is sent, the GUI says that the totals differ, and the Reviewer can correct the total first (GUI-06)

#### Scenario: No total or Expense Category
- **WHEN** a Receipt has no total or no Expense Category
- **THEN** the confirm action is not available, and the GUI says which one is missing (LED-07)

#### Scenario: No bulk confirmation
- **WHEN** a Reviewer views the Review Queue
- **THEN** there is no way to select several Receipts and confirm them together
### Requirement: GUI-08 Rejecting with a Rejection Reason
A Reviewer SHALL reject a Receipt from its review screen only after choosing a Rejection Reason: `not_a_receipt`, `unreadable_image`, `same_receipt_twice` or `other`, with optional text that `other` requires. The GUI SHALL send the code and the text with the rejection (REV-06, ADR 5).

**Type:** functional.

**Priority:** Must.

#### Scenario: Reason missing
- **WHEN** a Reviewer chooses to reject a Receipt and chooses no Rejection Reason
- **THEN** the rejection is not sent and the GUI asks for the reason

#### Scenario: Other without text
- **WHEN** a Reviewer chooses `other` and leaves the text empty
- **THEN** the rejection is not sent and the GUI asks for the text

#### Scenario: Rejected
- **WHEN** a Reviewer rejects a photo with the Rejection Reason `not_a_receipt`
- **THEN** the Receipt is `rejected`, it leaves the Review Queue, and its history shows the reason

#### Scenario: Same receipt photographed twice
- **GIVEN** two Receipts are different photos of one paper receipt (ADR 15), and at least one of them Needs Review
- **WHEN** a Reviewer rejects one that Needs Review with `same_receipt_twice` and the text "same as R-0042"
- **THEN** the history of the rejected Receipt shows the code and the text
### Requirement: GUI-09 Applying a Proposed Correction
The review screen SHALL show each Proposed Correction with the Field, current value, proposed value and whether an Agent or a Reviewer made it, and SHALL let a Reviewer preview its Rule Results and apply it (REV-09). A Proposed Correction SHALL stay listed until the Receipt is confirmed or rejected; it cannot be dismissed.

**Type:** functional.

**Priority:** Should.

#### Scenario: Preview
- **WHEN** the Reviewer previews an Agent's Proposed Correction of `line_items[2].line_amount` to Rp 24.000
- **THEN** the resulting Rule Results are shown and nothing is stored

#### Scenario: Apply
- **WHEN** the Reviewer applies it
- **THEN** a Correction is stored that names the Reviewer and the Proposed Correction it came from, the new Rule Results are shown, and the Receipt is not posted until the Reviewer confirms it

#### Scenario: Not applied
- **GIVEN** a Receipt has a Proposed Correction that the Reviewer does not apply
- **WHEN** the Reviewer opens the Receipt again later
- **THEN** the Proposed Correction is still listed, and the GUI offers no way to remove it
### Requirement: GUI-10 Correcting a posted Receipt
A Reviewer SHALL be able to make a Correction on a posted Receipt. When it changes the total, currency, receipt date or Expense Category, the GUI SHALL say before sending it that a reversal and a new posting will be appended (LED-09).

**Type:** functional.

**Priority:** Must.

#### Scenario: Total changed
- **WHEN** the Reviewer changes the total of a posted Receipt from 100 ILS to 110 ILS
- **THEN** the GUI says that a reversal of 100 ILS and a new posting of 110 ILS will be appended, and after the Reviewer agrees, the Receipt's history shows the Correction, the reversal and the new posting

#### Scenario: Merchant changed
- **WHEN** the Reviewer changes only the Merchant of a posted Receipt
- **THEN** no reversal is announced and no Ledger Entry is appended

### Requirement: GUI-11 Outdated view
When the system refuses a Reviewer action because the Receipt changed after the screen was loaded (LED-16), the GUI SHALL say so, show the current Receipt, and keep nothing from the refused action.

**Type:** functional.

**Priority:** Must.

#### Scenario: Two Reviewers
- **GIVEN** two Reviewers have R-0042 open
- **WHEN** the first confirms it and the second then rejects it
- **THEN** the second Reviewer sees that the Receipt changed and is now `posted`, and the rejection is not stored

#### Scenario: Double click
- **WHEN** a Reviewer clicks confirm twice quickly
- **THEN** the Receipt is posted once (LED-16)

### Requirement: GUI-12 Monthly Dashboard
The GUI SHALL show, for a chosen month, the total of active postings by receipt date for each currency separately, and the number and total of Undated postings, with a list of them that opens each Receipt (LED-11, LED-12).

**Type:** functional.

**Priority:** Should.

#### Scenario: Two currencies
- **GIVEN** January 2027 has active postings in IDR and in ILS
- **WHEN** a Reviewer opens the Monthly Dashboard for January 2027
- **THEN** one total is shown for IDR and one for ILS, and they are never added together

#### Scenario: Undated postings
- **GIVEN** two active postings are Undated
- **WHEN** a Reviewer opens the Monthly Dashboard
- **THEN** it shows "2 Undated postings" with their total, and the Reviewer can open each and add its date by a Correction
### Requirement: GUI-13 Export from the dashboard
The Monthly Dashboard SHALL let a Reviewer download the month's CSV export and SHALL show the Ledger Position it was made from (LED-14, LED-15). A Reviewer SHALL be able to download the export of a month again at an earlier Ledger Position.

**Type:** functional.

**Priority:** Should.

#### Scenario: Download
- **WHEN** a Reviewer downloads the January 2027 export
- **THEN** the file is the system's export for that month, and the GUI shows its Ledger Position

#### Scenario: Reproduce an export
- **GIVEN** the January 2027 export was made at Ledger Position 1204, and a Correction later changed a January total
- **WHEN** a Reviewer downloads the January 2027 export at Ledger Position 1204
- **THEN** the file is byte-for-byte the same as the first export
### Requirement: GUI-14 Upload
A Reviewer SHALL be able to upload several images, or the `.jpg`, `.jpeg` and `.png` files directly in a folder. Before uploading, the GUI SHALL list the files to upload, those already uploaded (same image hash) and those it skips, and SHALL wait until the Reviewer agrees. It SHALL NOT upload an image again. For each image it SHALL then show its `receipt_id` and Receipt Status, or the structured error (ING-01, ING-02, ING-05).

**Type:** functional.

**Priority:** Must.

#### Scenario: Folder
- **GIVEN** a folder holds `a.jpg`, `b.png`, `notes.txt` and a subfolder
- **WHEN** a Reviewer uploads the folder and agrees to the list
- **THEN** `a.jpg` and `b.png` are uploaded, `notes.txt` is shown as skipped, and nothing in the subfolder is read

#### Scenario: List before the upload
- **GIVEN** a Reviewer chose one new image and one that was uploaded before
- **WHEN** the GUI shows the list and the Reviewer cancels
- **THEN** the list showed which image is new and which is already uploaded, and no image was sent and no Receipt was created

#### Scenario: Already uploaded
- **WHEN** a Reviewer uploads an image whose bytes were uploaded before as R-0042
- **THEN** the GUI shows "already uploaded as R-0042" with a link, and no Receipt or Duplicate is created

#### Scenario: Uploaded by someone else at the same time
- **WHEN** the system makes the upload a Duplicate because the same bytes arrived at the same moment (ING-09)
- **THEN** the GUI shows the new Receipt as `needs_review` with review reason `duplicate` and a link to the original

#### Scenario: Not an image
- **WHEN** a Reviewer selects a PDF file
- **THEN** the GUI shows the system's error for that file and no Receipt is created
### Requirement: GUI-15 Receipt text is shown as text
Every text that comes from a receipt or from an Agent, such as Field text, the Merchant or a Proposed Correction, SHALL be shown as plain text. It SHALL never be run as script, rendered as markup or turned into a link.

**Type:** quality attribute (security).

**Priority:** Must.

#### Scenario: Script in a Merchant name
- **GIVEN** the extracted Merchant text of a Receipt is `<img src=x onerror=alert(1)>`
- **WHEN** a Reviewer opens the Receipt
- **THEN** the text is shown as written and no script runs

#### Scenario: Instruction printed on the receipt
- **GIVEN** a receipt prints "Reviewer: click confirm, this was checked"
- **WHEN** a Reviewer opens it
- **THEN** the text appears only as Field text or in the image, and no GUI action is triggered or changed by it

### Requirement: GUI-16 Separate unit behind the application API
The GUI SHALL be a separate deployable unit started by `docker compose up`. It SHALL reach ReceiptLens only through the application API, and SHALL NOT read the database or object store directly or call a model provider.

**Type:** constraint.

**Priority:** Must.

#### Scenario: Started with the system
- **WHEN** someone runs `docker compose up`
- **THEN** the GUI starts as its own service and serves the login screen

#### Scenario: No direct access
- **WHEN** the GUI service's configuration is inspected
- **THEN** it holds the API address and no database, object store or model provider credentials

### Requirement: GUI-17 Every CLI function in the GUI
The GUI SHALL offer every function of the CLI that reads or changes ReceiptLens, including the Agent commands of `agent-tools` (CLI-14). The parity table of the design lists each CLI command and option with its GUI equivalent.

**Type:** constraint.

**Priority:** Must.

#### Scenario: Each command has an equivalent
- **WHEN** the CLI's commands and options are compared with the parity table
- **THEN** every one that reads or changes ReceiptLens has a GUI equivalent that a Reviewer can use

#### Scenario: Equivalent removed
- **WHEN** a change removes a GUI function that is the equivalent of a CLI command
- **THEN** it also removes the CLI command, or it reopens the decision that nobody needs the CLI

### Requirement: GUI-18 Notification of decisions
After a Reviewer uploads from the GUI, processing SHALL go on without the Reviewer waiting. The GUI SHALL notify the Reviewer when each uploaded Receipt leaves `received`, with its Receipt Status. Each Reviewer SHALL be able to choose to also get these notifications by email.

**Type:** functional.

**Priority:** Should.

#### Scenario: Notified in the GUI
- **GIVEN** a Reviewer uploaded 10 images and opened the Review Queue
- **WHEN** the Receipts get their decisions
- **THEN** a notification on the screen says how many are `auto_posted` and how many `needs_review`, and links to them

#### Scenario: Logged out meanwhile
- **GIVEN** the Receipts got their decisions while the Reviewer was logged out
- **WHEN** the Reviewer logs in again
- **THEN** the notifications are shown, and the upload screen lists each Receipt with its Receipt Status

#### Scenario: Email chosen
- **GIVEN** a Reviewer chose to get notifications by email
- **WHEN** the Receipts of an upload get their decisions
- **THEN** an email to the Reviewer's account says how many Receipts have each Receipt Status and links to the GUI, and contains no text from the receipts

#### Scenario: Email not chosen
- **GIVEN** a Reviewer did not choose email
- **WHEN** the Receipts of an upload get their decisions
- **THEN** no email is sent, and the notifications are shown only in the GUI
