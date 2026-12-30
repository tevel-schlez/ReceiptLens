# Design

## Context

See [proposal.md](proposal.md) for why, and its Decisions table for what Roni decided on 2026-12-28. Current state:

- [ADR 16](../../../docs/adr/0016-technology-stack.md) accepted Python for the core and the AI component (2026-12-26), and Next.js in `apps/web/` for the web front end (2026-12-29). The repository has an empty pnpm workspace (`package.json`, `pnpm-workspace.yaml`) and no front end code. `build/compose.yaml` has no services.
- [ADR 5](../../../docs/adr/0005-reviewer-authorization.md) decides individual Reviewer accounts, Reviewer actions only in the GUI, a login session being enough, and the check of the Reviewer in the application layer on every request. It lists four limits: an Agent with a Reviewer's login, with database access, controlling a browser where a Reviewer is logged in, or able to read a Reviewer's Personal CLI Token.
- The [cli](../cli/proposal.md) change lets Agents and Reviewers use the CLI, each recorded as themselves, without any Reviewer action. The GUI offers every function of the CLI.
- The Extractor interface ([ADR 17](../../../docs/adr/0017-shared-extractor-interface.md)) returns Fields with their printed text and state, but no position in the image.
- REV-09 already gives a preview of a Proposed Correction without storing it. The GUI uses the same preview for a Reviewer's own changes.

## Goals / Non-Goals

**Goals:**
- Every rule about who may decide stays in the application layer. The GUI shows and asks; it is not the protection (ADR 5 point 4).
- A Reviewer can decide a Receipt from one screen, without another tool.
- A person never needs the CLI.
- Receipt text and Agent text can never act in the browser.

**Non-Goals:**
- Choosing the front end framework. The owner of ADR 16 decides it, together with the CLI's language (task 1.1).
- The application API's endpoints, session store and session idle time (`application-api`; the idle time is a setting there). This design names what the GUI needs from it.
- Live updates of the Review Queue while it is open. The screen loads the current state when it is opened or after an action. Notifications of decisions (GUI-18) are the one exception.

## Decisions

### Parity with the CLI

The GUI offers each function of the CLI, so that a Reviewer can use the CLI but never needs it (GUI-17, CLI-14). Options that change only the output, such as `--json`, need no equivalent.

| CLI command or option | Change | GUI equivalent |
| --- | --- | --- |
| `receipts ingest <files>` | `cli` | Upload of several images (GUI-14) |
| `receipts ingest <folder>` | `cli` | Upload of a folder (GUI-14) |
| `existing` outcome (hash lookup) | `cli` | "Already uploaded as R-…" (GUI-14) |
| `receipts ingest --dry-run` | `cli` | The list of files shown before the upload, which the Reviewer can cancel (GUI-14) |
| `receipts ingest --wait` | `cli` | Notifications of decisions, in the GUI and optionally by email (GUI-18) |
| `receipts review list` | `cli` | Review Queue screen (GUI-03) |
| `receipts review list --reason` | `cli` | Filter by review reason (GUI-03) |
| `ledger export --month --format csv` | `cli` | Export from the Monthly Dashboard (GUI-13) |
| `ledger export --position` | `cli` | Export again at an earlier Ledger Position (GUI-13) |
| Read a Receipt | `agent-tools` | Review screen (GUI-04, GUI-05) |
| Proposed Correction with preview | `agent-tools` | Preview of a change before the Correction (GUI-06); a Reviewer applies directly |
| `query_ledger` | `agent-tools` | Monthly Dashboard and its Undated list (GUI-12). Any query beyond monthly totals needs a GUI equivalent in `agent-tools` |
| `post_to_ledger` | `agent-tools` | The Posting Policy runs after upload without anyone asking; a Reviewer posts a Receipt that Needs Review by confirming it (GUI-07) |

The `agent-tools` rows follow the scope in the core-flow proposal. When Tevel writes that change, each of its commands is checked against this table, with its `--dry-run` if it changes something (CLI-16).

**Condition for switching:** if a CLI function has no GUI equivalent and cannot get one, the decision that nobody needs the CLI is reopened (proposal of `cli`).

### One origin for the GUI and the API

The browser loads the GUI and sends every API request to the same origin: the GUI unit serves the pages and forwards `/api/*` to the application API. The application API is not exposed to the browser on another origin.

**Alternative:** the browser calls the application API on its own origin, with CORS. Rejected: the session cookie would have to be sent cross-site, which weakens the protection of GUI-02, and CORS settings are easy to get wrong.

### Session and protection against requests from other sites

Login goes to the application API, which creates a server-side session and sets a cookie that is `HttpOnly`, `Secure` and `SameSite=Strict`. Each session also has an anti-forgery token, which the GUI sends in a header with every Reviewer action. The application API refuses a Reviewer action with a missing or wrong token, or with an `Origin` header that is not the GUI's (GUI-02). Logout deletes the session on the server (GUI-01). How long an idle session lasts is a setting of `application-api`.

GUI-02 is about other sites in the same browser. It does not protect against ADR 5's four limits, and does not try to: an Agent that controls the Reviewer's browser sends requests from the GUI's own pages.

**Alternative:** a bearer token kept in browser storage. Rejected: any script on the page can read it, so one injected script would take the session. **Alternative:** the cookie alone with `SameSite=Strict`. Rejected as the only protection: it depends on browser behaviour, so the anti-forgery token is a second, server-checked layer. **Alternative for the idle time:** a fixed 30 minutes or 8 hours in the specs. Rejected by Roni: it is a setting, not a behaviour.

### Side by side, without regions on the image

The review screen has two panes: the image, which can be zoomed and moved, and the Fields grouped as on a receipt (header, Line Items, subtotal, Other Charges, total), with the Rule Results and review reasons. Selecting a Field highlights it and each Rule Result that uses it. Which Fields a rule uses follows the ADR 2 rules: quantity and unit price → Line Rule; a line amount → Line Rule and Subtotal Rule; the subtotal → Subtotal Rule and Total Rule; tax, service, Other Charges and the total → Total Rule. The system returns this with the Rule Results, so the GUI does not hard-code it.

**Alternative:** require Field positions and draw a box on the image. Rejected by Roni: ADR 17 would need a position for every Field, the VLM prompt and the Baseline would change, and the positions would need their own evaluation. **Alternative:** draw a box when an Extraction gives a position. Rejected: no extractor gives one, so it would be untested code.

**Condition for switching:** add optional positions to ADR 17 (its owner decides) when the GUI's own timing shows that Receipts with many Line Items take a Reviewer more than twice as long per Receipt as the rest, or when Reviewers record in the improvement log that they could not find a Field on the image.

### Corrections go through the preview

When a Reviewer changes a Field, the GUI first calls the preview of the change (REV-09), which runs normalisation and Arithmetic Validation in the core. If normalisation fails, the GUI shows the error and stores nothing (GUI-06). Otherwise it sends the Correction and shows the Rule Results that the system returns (REV-04). For a posted Receipt, the preview also says whether a reversal and a new posting would be appended, and the GUI shows that before the Reviewer agrees (GUI-10).

The GUI never parses an Amount or runs a rule itself: there is one implementation of VAL-02 and the ADR 2 rules, in the core.

**Alternative:** parse and validate in the browser for a faster answer. Rejected: two implementations of normalisation would drift, and the deterministic rules belong to the core (AGENTS.md).

### Confirming by entering the total

The confirm action is available when the Receipt has a total and an Expense Category (LED-07). When the Total Rule gives `pass` and no rule gives `fail` or `uncheckable`, one action confirms. Otherwise the arithmetic does not back the total, so the GUI lists the Rule Results that are not `pass` and asks the Reviewer to type the total, the one value that every posting records. The GUI normalises the typed text through the preview and sends the confirmation only when it equals the Receipt's total; otherwise it says that the totals differ and sends nothing (GUI-07). The system stores the failed rules with the confirmation (REV-05).

**Alternative:** ask the Reviewer to confirm a second time. Rejected by Roni: a second click can be made without reading; typing the total makes the Reviewer look at the receipt. **Alternative:** require a written reason for confirming anyway. Rejected: it adds text to review without checking the value that is posted. **Alternative:** no confirmation until every rule passes. Rejected: REV-05 allows it, and a correct receipt can fail exact comparison, such as the 2 of 100 CORD `dev` receipts that round without a rounding line.

### Rejection Reasons

The GUI offers the four codes of GUI-08 and a text box; `other` requires the text. `same_receipt_twice` is for ADR 15's case: two photos of one paper receipt are two Receipts, and the Reviewer rejects one that Needs Review. The codes let the improvement log count rejections by cause.

**Alternative:** free text only. Rejected by Roni: rejections could not be counted by cause. **Alternative:** a fifth code for a personal purchase. Rejected by Roni: it goes under `other` with text.

### Proposed Corrections are not dismissed

A Proposed Correction stays on the review screen until the Receipt is confirmed or rejected. A Reviewer who disagrees does not apply it (GUI-09).

**Alternative:** a dismiss action that keeps the proposal in the history. Rejected by Roni: it needs a new state of a Proposed Correction and a REV-09 change, and a Receipt rarely has many proposals.

### Upload and notifications

The upload screen accepts several files or one folder. As in the CLI, it takes only `.jpg`, `.jpeg` and `.png` files directly in the folder, shows other files as skipped, computes the SHA-256 of each image in the browser and asks the API for an existing Receipt with that hash before uploading. It then lists the files to upload, those already uploaded and those skipped, and uploads only after the Reviewer agrees. This is the equivalent of `receipts ingest --dry-run` (GUI-14).

After the upload, the Reviewer can leave the screen. The application API records a notification for the Reviewer when each Receipt they uploaded leaves `received`. The GUI asks for new notifications every few seconds on any screen and shows them grouped by upload; the upload screen lists every Receipt of the Reviewer's recent uploads with its Receipt Status (GUI-18). In their account settings, a Reviewer can turn on email: one email per upload, sent when its last Receipt leaves `received`, with the count per Receipt Status and a link to the GUI. Email is off until the Reviewer turns it on. The email holds no receipt text, because that text is untrusted and can hold personal data.

**Alternative:** notifications in the GUI only. Rejected by Roni: a Reviewer who uploads a large folder and leaves should be able to choose email. **Alternative:** always upload and let the server make Duplicates. Rejected by Roni: it would differ from the CLI, and a repeated folder upload would fill the Review Queue.

### Explaining review reasons

The GUI has one table of explanations, keyed by review reason code, in the order of the glossary's Needs Review entry. A test fails if a code of that list has no explanation. An unknown code is shown as the code itself, so a new reason is never hidden.

### Outdated views

Each Reviewer action sends the Receipt's version from when the screen was loaded. When the system refuses it as outdated (LED-16), the GUI shows a message, loads the current Receipt and drops the action (GUI-11). The buttons are disabled while an action is being sent, and the system's LED-16 handling makes a repeated request harmless anyway.

### Rendering untrusted text

All receipt and Agent text is inserted as text, using the framework's default escaping. Raw HTML insertion is not allowed in the GUI code, and a lint rule or test fails on it. Links are made only from `receipt_id`s that the system returns, never from text. A Content Security Policy that allows no inline script is a second layer (GUI-15).

## Risks / Trade-offs

- **The front end stack changes later** → The requirements and the API contract do not depend on the framework. ADR 16 decided Next.js on 2026-12-29.
- **A CLI function has no GUI equivalent** → GUI-17 and the parity table; the `agent-tools` rows are checked when that change is written.
- **An Agent controlling a logged-in browser can confirm** → ADR 5 limit 3, accepted by the group. The history records the Reviewer's account, so the action is attributed to the person whose session was used. Typing the total does not stop such an Agent, because it can read the total from the screen.
- **Without regions on the image, a Reviewer looks for each Field** → Field selection highlights the rules, the image can be zoomed, and the switching condition above says when to add positions.
- **Email can reach the wrong person or be read by others** → It is off by default, goes only to the Reviewer's own account address, and holds counts and a link, no receipt text.
- **A session stays valid while the browser is open** → ADR 5 accepted that a login is enough. The idle time is a setting of `application-api`.
- **Script in receipt text** → Escaping by default, no raw HTML, and a Content Security Policy (GUI-15).
- **The preview and the Correction are two requests** → If the Receipt changes in between, the Correction is refused as outdated (LED-16) and the GUI reloads (GUI-11).

## Migration Plan

None. There is no existing GUI.
