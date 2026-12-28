# Proposal

## Why

Under [ADR 5](../../../docs/adr/0005-reviewer-authorization.md) (accepted 2026-12-26), the GUI is the only place where a Reviewer confirms, rejects or applies a Correction. Every Receipt that Needs Review therefore waits for it. Since the CLI is an Agent interface only (see [cli](../cli/proposal.md)), the GUI is also where people do everything else: upload, list the Review Queue and export. The course brief asks for a GUI with the "image with extracted fields highlighted side by side, review queue, monthly dashboard", "centred on review and correction of AI output". [receiptlens-core-flow](../receiptlens-core-flow/proposal.md) states what a Reviewer can do (REV, LED), but not what the GUI shows or how it protects those actions, and it left `web-gui` for a later change. M1 feedback F3 asks for the CLI and the GUI as separate OpenSpec changes. This is the GUI half.

**Status: preliminary.** The web front end stack is still open in [ADR 16](../../../docs/adr/0016-technology-stack.md), and the application API it calls is not written yet (`application-api`). The requirements do not depend on either.

## What Changes

- Define the Reviewer's login with their own user account, and the protection of Reviewer actions against requests from other sites.
- Define the Review Queue screen, with a filter by review reason, and the review screen: the receipt image side by side with its Fields, Rule Results, review reasons, repair changes and Proposed Corrections.
- Define how a Reviewer makes a Correction, confirms (entering the total when the arithmetic does not back it), rejects with a Rejection Reason from a closed list, applies a Proposed Correction and corrects a posted Receipt, and what the GUI shows when the Receipt changed meanwhile.
- Define the Monthly Dashboard with totals per currency, Undated postings and the export.
- Define upload of several images or a folder, without uploading an image twice, and a notification when each uploaded Receipt has its decision, in the GUI and optionally by email.
- Require that the GUI offers every function of the CLI.
- State that receipt text is always shown as text, and that the GUI reaches the system only through the application API.

## Decisions

Roni Ostrovsky decided these on 2026-12-28 for F3 (#20). The [design](design.md) gives the alternatives.

| Decision | Requirements |
| --- | --- |
| Side by side, without regions on the image: the Extractor interface ([ADR 17](../../../docs/adr/0017-shared-extractor-interface.md)) returns no position of a Field. Selecting a Field highlights it and the Rule Results that use it | GUI-04 |
| The GUI offers every function of the CLI, including the Agent commands of `agent-tools`. This is the condition for the CLI being an Agent interface only | GUI-17, CLI-14 |
| When a rule gives `fail` or `uncheckable`, or the Total Rule does not give `pass`, the Reviewer confirms by entering the total. The confirmation is sent only when it equals the Receipt's total | GUI-07 |
| A Rejection Reason is one of `not_a_receipt`, `unreadable_image`, `same_receipt_twice` and `other`, with text; `other` requires the text | GUI-08 |
| A Proposed Correction cannot be dismissed. It stays listed until the Receipt is confirmed or rejected | GUI-09 |
| Upload, like `receipts ingest`, takes several images or the JPEG and PNG files directly in a folder, and skips an image that is already uploaded | GUI-14 |
| The equivalent of `receipts ingest --wait`: processing runs in the background and the Reviewer gets a notification for each decision. Each Reviewer chooses whether to also get it by email | GUI-18 |
| The Monthly Dashboard is Should, as LED-11 and LED-12 are | GUI-12 |
| The front end stack is left to the owner of ADR 16. The session's idle time is a setting of `application-api` | (design) |
| One origin with `/api` forwarded, a session cookie with an anti-forgery token, Corrections through the preview, and text-only rendering | GUI-02, GUI-06, GUI-15 |

## Capabilities

### New Capabilities

- `web-gui` (GUI): the Reviewer's web interface: login, Review Queue, review screen, Reviewer actions, Monthly Dashboard, upload with notifications, and parity with the CLI.

### Modified Capabilities

None. `openspec/specs/` is still empty: the core-flow change is not archived. The requirements here cite core-flow IDs (REV, LED, ING) and do not change them. REV-06 in the core-flow change does not yet require a Rejection Reason, which ADR 5 point 6 decided; Roni owns that change and adds it there (task 1.2).

### Requirement IDs, types and priorities

As in the core-flow proposal: a stable ID with the prefix `GUI`, a type and a MoSCoW priority on every requirement.

## User stories

The Reviewer stories of the core-flow proposal are carried out in the GUI:

| Story | Requirements here |
| --- | --- |
| US-R1 Work the Review Queue | GUI-03 |
| US-R2 Check a Receipt against its evidence | GUI-04, GUI-05 |
| US-R3 Correct a Field and see the new Rule Results | GUI-06 |
| US-R4 Confirm or reject a Receipt | GUI-07, GUI-08, GUI-11 |
| US-R5 Correct a posted Receipt without losing its history | GUI-10, GUI-11 |
| US-R6 Report a month and export it | GUI-12, GUI-13 |
| US-R7 Apply an Agent's Proposed Correction | GUI-09 |
| US-M1 An Agent tries to decide a Receipt | GUI-01, GUI-02 |

GUI-14, GUI-17 and GUI-18 follow from the CLI decisions rather than from a story; GUI-15 and GUI-16 constrain how the GUI is built.

## Glossary

Roni owns the glossary and makes these changes in the PR of this change:

- **Monthly Dashboard** (new): the GUI screen with one month's totals per currency and its Undated postings. The brief names it.
- **Rejection Reason** (change): its code name becomes the closed list `not_a_receipt`, `unreadable_image`, `same_receipt_twice`, `other`, and the note that REV-06 does not ask for it is removed once task 1.2 is done.

## Out of scope

- Creating, changing and removing user accounts, and password reset (ADR 5, open point). How accounts are created is left to `application-api`.
- SSO, several organisations, roles other than Reviewer (ADR 5).
- Any Agent use of the GUI. Agents use the CLI and MCP.
- Bulk confirmation (REV-08), assignment of Receipts to a Reviewer, AI-suggested Corrections, dismissing a Proposed Correction.
- Drawing Field positions on the image (see Decisions).
- Notifications for uploads made through the CLI, and channels other than the GUI and email.
- Charts beyond the monthly totals, and mobile layouts.

## Impact

- **Code:** a new web front end, a separate deployable unit in `build/compose.yaml`. Its stack is chosen in ADR 16 first (task 1.1).
- **Depends on:** `application-api`: Reviewer login and session, the check of the Reviewer on every request (ADR 5 point 4), the endpoints for the queue, a Receipt, previews, Corrections, confirm, reject, Proposed Corrections, monthly totals, export and upload, the lookup by image hash, and notifications with an email setting per account.
- **Core-flow change:** REV-06 gets the Rejection Reason (task 1.2).
- **Documents:** the glossary changes above; claims for GUI-01 to GUI-18 in `docs/verifiability.md` (Aviel); the core-flow proposal's "Left for later changes" points here.
- **Feedback:** F3 of M1 (#20).
