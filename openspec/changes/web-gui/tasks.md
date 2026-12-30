# Tasks

Draft. Group 2 and later need the front end stack (task 1.1) and the `application-api` change. Until the API exists, tests run against a fake API. Requirement IDs refer to [specs/web-gui/spec.md](specs/web-gui/spec.md).

## 1. Decisions and documents

- [ ] 1.1 Ask the owner of ADR 16 to decide the web front end and the CLI's language, with alternatives and a condition for switching; verify ADR 16 records them as Accepted and its open point is closed
- [x] 1.2 Add the Rejection Reason to REV-06 in the core-flow change: required, one of `not_a_receipt`, `unreadable_image`, `same_receipt_twice` and `other`, with text that `other` requires (ADR 5 point 6); verify `openspec validate receiptlens-core-flow --strict` passes and REV-06 has scenarios for a missing reason and for `other` without text
- [x] 1.3 Add the glossary entry Monthly Dashboard, and give the Rejection Reason entry its code list; verify both have a status, a code name and a source, and the note that REV-06 does not ask for the reason is gone
- [ ] 1.4 List what the GUI needs in the `application-api` change: Reviewer login, logout and session with an anti-forgery token, the `Origin` check, the session idle time as a setting, the Review Queue with a reason filter, a Receipt with the Fields each Rule Result uses, preview of a change with its Ledger effect, Correction, confirm, reject with a Rejection Reason, Proposed Corrections, monthly totals, export at a Ledger Position, upload, lookup by image hash, notifications per Reviewer and the email setting per account; verify each is a requirement there with an ID
- [ ] 1.5 Ask Aviel to add claims for GUI-01 to GUI-18 to `docs/verifiability.md`; verify each ID appears there with a verification method

## 2. Unit, login and safety

- [ ] 2.1 Create the front end package and add it to `build/compose.yaml` with `/api/*` forwarded to the application API; verify `docker compose up` serves the login screen and the service's configuration holds no database, object store or model provider credentials (GUI-16)
- [ ] 2.2 Implement login, logout and the redirect to the login screen; verify end-to-end tests for no session, a wrong password (same message for an unknown account) and an old session after logout (GUI-01)
- [ ] 2.3 Send the anti-forgery token with every Reviewer action; verify a test that posts a confirmation from another origin with a valid session cookie is refused and the Receipt is unchanged (GUI-02)
- [ ] 2.4 Set the Content Security Policy and a lint rule against raw HTML insertion; verify end-to-end tests with `<img src=x onerror=alert(1)>` as Merchant text and as a Proposed Correction run no script, and the lint fails on a raw HTML insertion added on purpose (GUI-15)

## 3. Review Queue and review screen

- [ ] 3.1 Implement the Review Queue screen with the filter by review reason and the explanation table; verify tests for oldest-first order, all reasons with explanations, `unsupported_currency`, the filter, an unknown code shown as itself, and that a test fails when a glossary review reason has no explanation (GUI-03)
- [ ] 3.2 Implement the review screen with the zoomable image, the Fields, Rule Results, repair changes, Proposed Corrections and Field selection; verify tests for side by side, a selected subtotal highlighting the Subtotal Rule and Total Rule, a repaired value, and a deleted image (GUI-04)
- [ ] 3.3 Show the Field states by their glossary names; verify a Receipt with a Not Printed tax and an Unreadable line amount shows neither as `0` (GUI-05)

## 4. Reviewer actions

- [ ] 4.1 Implement a Correction through the preview; verify tests for a Correction that makes the Total Rule pass without posting, text that is not an Amount (nothing stored), and an undo that stores a second Correction (GUI-06)
- [ ] 4.2 Implement confirmation, with the entered total when the arithmetic does not back it, and no bulk selection; verify tests for one-action confirmation when the rules pass, a failing Line Rule confirmed only after entering the right total, a wrong total (nothing sent), a missing total or Expense Category, and no multi-select in the Review Queue (GUI-07)
- [ ] 4.3 Implement rejection with the Rejection Reason list; verify tests for no reason, `other` without text (nothing sent), `not_a_receipt`, and `same_receipt_twice` with text in the history (GUI-08)
- [ ] 4.4 Implement preview and apply of a Proposed Correction; verify the preview stores nothing, applying stores a Correction that names the Reviewer and the proposal without posting the Receipt, and an unapplied proposal is still listed later with no remove action (GUI-09)
- [ ] 4.5 Implement the Ledger effect message for a posted Receipt; verify the 100 ILS to 110 ILS example announces a reversal and a new posting, and a Merchant-only Correction announces none (GUI-10)
- [ ] 4.6 Handle an outdated view; verify the two-Reviewer test (second sees `posted`, rejection not stored) and the double-click test (one posting) (GUI-11)

## 5. Monthly Dashboard, upload and notifications

- [ ] 5.1 Implement the Monthly Dashboard; verify tests for separate IDR and ILS totals and for the Undated count, total and list, with a link that opens each Receipt (GUI-12)
- [ ] 5.2 Implement the export download with its Ledger Position, and the export at an earlier Ledger Position; verify the downloaded file equals the system's export for the month, and the export at position 1204 is byte-for-byte the same after a later Correction (GUI-13)
- [ ] 5.3 Implement upload of several files and of a folder, with the hash lookup in the browser; verify tests for a folder with a text file and a subfolder, an image already uploaded (nothing created), the list cancelled before the upload (nothing sent), a Duplicate made by the server, and a PDF that shows the system's error (GUI-14)
- [ ] 5.4 Implement notifications of decisions and the email setting; verify tests for a notification on another screen, notifications shown after logging in again, one email per upload with counts and no receipt text when email is on, and no email when it is off (GUI-18)
- [ ] 5.5 Document how to start the GUI, create a Reviewer account, log in and turn on email, in the README; verify the steps work as written on a fresh `docker compose up`

## 6. Parity and integration

- [ ] 6.1 Add a test that compares the CLI's command list with the parity table in [design.md](design.md#parity-with-the-cli); verify it fails when a CLI command that reads or changes ReceiptLens is missing from the table, and when a GUI equivalent named in the table has no end-to-end test (GUI-17)
- [ ] 6.2 With the core, the worker and the API running, upload a folder of CORD `dev` images from the GUI, wait for the notification, correct and confirm one Receipt that Needs Review by entering its total, correct its total once posted, and export the month; verify the Receipt's history shows each Correction with the Reviewer's account, the confirmation, the reversal and the new posting, and the export's Ledger Position reproduces it (GUI-06, GUI-07, GUI-10, GUI-13, GUI-14, GUI-18)

## Workflow follow-up

- Archive this change after the core-flow change, so that the GUI requirements are archived with the requirements they cite.
