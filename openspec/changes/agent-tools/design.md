# Design

## Context

See [proposal.md](proposal.md) for why, and for which points are accepted, decided by Tevel or still proposed. The IDs T1 to T4, R1 to R5, W1 to W4 and S1 to S4 are defined there. Current state:

- There is no application API, CLI package or MCP server. The repository has `services/core` and `services/ai` ([ADR 16](../../../docs/adr/0016-technology-stack.md)).
- ADR 16 decides Python for the CLI, in `services/cli/`, and Next.js for the web front end, in `apps/web/` (approved by the group on 2026-12-29). It has no MCP server.
- [ADR 5](../../../docs/adr/0005-reviewer-authorization.md) decides what an Agent may do. [ADR 14](../../../docs/adr/0014-image-retention-and-privacy.md) records that what an Agent reads goes to the Agent's own model provider, and leaves the limits to this change.

## Goals / Non-Goals

**Goals:**
- An Agent can do useful work on the Review Queue, and the worst it can do by following a printed instruction is a wrong upload or a wrong Proposed Correction.
- One contract for each operation, used by MCP and by the CLI.
- An Agent sees when something is missing, shortened, outdated or refused.

**Non-Goals:**
- The endpoints of `application-api`. This design names what the tools need from it.
- The CLI shell, which the [cli design](../cli/design.md) describes.
- A choice of MCP library or version. M3 makes it.

## Decisions

The decisions and positions T, R, W, S1 and S2 are Tevel's. The coding agent drafted most of the reasons, alternatives and conditions for switching below. Tevel reviewed and approved them on 2026-12-30, with changes to six of them (task 1.6). The condition for a remote MCP server over HTTP and the reasons for the [CLI names](#agent-commands-in-the-cli) are Tevel's own. **This approval covers only the reasoning.** Roni approved R1 to R5, S1, S4, the CLI names and W1 to W4 on 2026-12-30 ([PR #28](https://github.com/tevel-schlez/ReceiptLens/pull/28#issuecomment-8232941318)), and Shay approved W1 to W4 on the same day ([PR #28](https://github.com/tevel-schlez/ReceiptLens/pull/28#issuecomment-8234082029)). W1 to W4 are provisional until Aviel confirms them, and S3 waits for ADR 12 question 3.

### Contracts of the Agent Tools

Names follow the glossary and the types in `services/core`: a Field path is a `FieldPath` such as `line_items[2].line_amount`, Field states are `read`, `not_printed`, `unreadable` and `not_extracted`, and Rule Results are `pass`, `fail`, `not_applicable` and `uncheckable`. The types below are the contract. Their JSON Schemas are written in M3.

| Agent Tool | Inputs | Result | Changes something |
| --- | --- | --- | --- |
| `post_to_ledger` | `receipt_id: string` | `OutcomeResult` | No |
| `propose_correction` | `receipt_id: string`, `receipt_version: integer`, `changes: Change[]` (at least 1), `reason?: string`, `dry_run?: boolean = false` | `ProposalResult` | Yes, unless `dry_run` |
| `get_receipt` | `receipt_id: string`, `include_image?: boolean = false`, `line_cursor?: string` | `ReceiptResult` | No |
| `list_review_queue` | `reason?: ReviewReason`, `cursor?: string` | `ReviewQueueResult` | No |
| `ingest_receipt` | `path: string`, `dry_run?: boolean = false` | `UploadResult` | Yes, unless `dry_run` |
| `query_ledger` | `month: string` (`YYYY-MM`) | `MonthlyTotalsResult` | No |

Every result also has `schema_version: integer`, starting at 1.

| Type | Content |
| --- | --- |
| `Change` | Either `kind: "field"`, `field: FieldPath` and `new_text: string`, or `kind: "expense_category"` and `new_category: ExpenseCategory`. `line_items` as a whole is not accepted, because it has no text of its own |
| `Amount` | `value: integer` in the smallest unit, `currency: string` |
| `Field` | `state`, `text?: string` as printed, `amount?: Amount` for an amount that could be normalised, `text_shortened?: true` |
| `RuleResults` | `line_rule`, `line_results[]`, `subtotal_rule`, `total_rule`, each a Rule Result |
| `OutcomeResult` | `receipt_id`, `status: received \| auto_posted \| posted`, and for the last two `active_posting`: `entry_id`, `total: Amount`, `receipt_date?`, `expense_category`, `posted_at` |
| `ProposalResult` | `dry_run: boolean`, `outcome: created \| existing \| would_create`, `proposal_id?: string` (not for `would_create`), `receipt_id`, `changes[]` with `kind`, `field?`, `current` and `proposed` (a `Field`, or an Expense Category, which can be missing in `current`), `rule_results: RuleResults` |
| `ReceiptResult` | `receipt_id`, `status`, `version`, `uploaded_at`, `duplicate_of?`, `fields?` and `line_items?` with `total_count` and `next_cursor?` (both missing without a successful Extraction, as for a Duplicate), `expense_category?`, `rule_results?`, `review_reasons[]`, `repair_changes[]` with `field`, `first_extracted`, `repaired` and `repair_source`, `corrections[]` with `field`, `old` and `new`, `proposed_corrections[]` with `proposal_id` and `changes[]`, `image` with `available: boolean`, `deleted_at?` and, on request, the copy |
| `ReviewQueueResult` | `total_count`, `next_cursor?`, `items[]` with `receipt_id`, `uploaded_at`, `review_reasons[]` and `total?: Field` (the data of CLI-10). A total that was read without a known currency has its text and no `amount` |
| `UploadResult` | `dry_run: boolean`, `outcome: created \| existing \| would_create`, `receipt_id?`, `status?`, `review_reasons[]` |
| `MonthlyTotalsResult` | `month`, `totals[]` of `Amount`, `undated[]` with `currency`, `count` and `total: Amount` |

### Structured errors

An error has `kind`, `message`, `input?` (the input or Field concerned) and `details?` (typed, for example the review reasons). The kinds come from the application API, so the CLI and MCP cannot differ. The two that no API answer can give, `unavailable` and an `unauthenticated` without a token, are set by the client.

| Kind | When | What the message says to do |
| --- | --- | --- |
| `invalid_input` | An input does not fit its schema, or is not named in it | Which input, and the values it accepts |
| `invalid_value` | A proposed text cannot be normalised for its Field, or a category is not on the list of CAT-01 | Which Field, or the accepted categories, without repeating the text |
| `unauthenticated` | No Agent Token, or one that is not accepted | Ask the person who runs the Agent to check the token |
| `permission_denied` | A Reviewer action with an Agent Token | Only a Reviewer can do this, in the GUI |
| `not_found` | No Receipt has this `receipt_id` | Use `list_review_queue` to find one |
| `needs_review` | `post_to_ledger` for a Receipt that Needs Review, with `review_reasons` | Read the Receipt, and make a Proposed Correction if a value was misread |
| `receipt_rejected` | `post_to_ledger` for a `rejected` Receipt | It stays out of the Ledger. Do not call again: the answer will not change |
| `status_not_allowed` | A Proposed Correction for a Receipt that does not Need Review, with `status` | Only a Reviewer can change this Receipt |
| `no_extraction` | A Proposed Correction for a Receipt that Needs Review without a successful Extraction, with `status` | An Agent cannot propose values here. A Reviewer has to decide this Receipt |
| `outdated` | The Receipt changed after the Agent read it | Read it again with `get_receipt` |
| `proposal_incompatible` | A Reviewer applies a change that is incompatible with the current Receipt (AGT-25, GUI only) | Compare with the current value, and make a Correction directly if it is still needed |
| `unavailable` | The application API does not answer | Try again later |
| `internal_error` | Anything else | Report it, without internal details |

The upload errors of ING-02 keep the kinds that the system gives them. In the CLI the exit code follows CLI-04: 2 for `invalid_input` found before a request, 3 for `unauthenticated` and `permission_denied`, 5 for `unavailable`, and 1 for the rest.

`received` is a result and not an error, because nothing went wrong: the Agent asked for the outcome and there is none yet. `needs_review` is an error because LED-02 says so.

**Alternative:** return `received` as an error too, so that every answer without a posting is one. **Condition for switching:** Agents in the M3 task suite take `received` for a finished outcome.

### `post_to_ledger` only reports

Accepted by the whole team (LED-02). The name comes from the brief and promises more than the tool does, so its description starts with "Reports whether a Receipt is posted. It never posts." In the CLI, the name of the command does not repeat the promise (see [Agent commands](#agent-commands-in-the-cli)). It changes nothing, so CLI-16 (`--dry-run`) does not apply to it.

For a `rejected` Receipt, the error holds the status and not the Rejection Reason, because its text is written by a Reviewer (R4, W1).

**Alternative:** return `rejected` as a normal outcome, like `received`. It would treat every final status alike. Not chosen (R4). A rejected Receipt will not be posted, and an error makes that clear to an Agent that expects a posting. The error is non-retryable: `rejected` is a final status, so a repeated call gives the same error, and the message says so.

**Condition for switching:** if Agents in the M3 task suite treat the error as a failure to retry, return it as a result.

### One Proposed Correction with several changes

A receipt with two misread values has no single change that makes every rule pass. With one Field per proposal, each preview would show a failing rule and the Agent could not check its work. So one Proposed Correction holds several changes, each recorded on its own, and they are validated together (R2).

A Proposed Correction that leaves a rule failing can still be stored. REV-09 does not require it to pass, and a Reviewer sees the Rule Results. One that cannot be normalised is refused as a whole.

**Alternative:** one Field per Proposed Correction. *The agent proposed one Field per proposal, because the glossary and GUI-09 describe a single Field; Tevel chose several changes, each recorded separately and validated together.*

**Expense Category.** It can be one of the changes, because a Correction can already change it (LED-09) and a Receipt can Need Review only for `no_category`. The value has to be on the list of CAT-01. It takes part in no arithmetic rule, so it never changes a Rule Result. The glossary's *Field* does not include it, so the contract names it as its own kind of change.

**Condition for switching:** go back to one change per proposal if Reviewers mostly apply only part of one.

### Effect on the accepted Correction rules

A Proposed Correction with several changes must not change what a Correction is. Checked against the accepted texts:

| Accepted | Says | With R2 |
| --- | --- | --- |
| REV-03 | Each change is a Correction with the Field, old and new value, Reviewer and time | Unchanged. Each applied change is its own Correction. There is no Correction with several Fields |
| REV-04 | Validation runs again after a Correction, without a model | Unchanged. The preview does not replace it |
| REV-07, ADR 5 | Only a Reviewer applies, in the GUI | Unchanged |
| LED-09 | A Correction of a posted Receipt that changes the posting appends a reversal and a posting | Not reached: a Proposed Correction is made only while the Receipt Needs Review (R1) and listed only until it is decided (GUI-09), and such a Receipt has no posting |
| REV-09 | Applying a Proposed Correction stores "a Correction" that names it | **Needs new wording:** several changes give several Corrections, each naming the same Proposed Correction (task 2.2) |
| GUI-09 | Shows "the Field, current value, proposed value" and lets a Reviewer apply it | **Needs new wording** for several changes, the Expense Category and an incompatible change (task 2.4) |
| ADR 12, question 3 | Open: are several Corrections sent as one command, with one reversal and one replacement? | **Stays open.** See below |

**ADR 12 question 3 is not decided here.** This change does not say whether a Reviewer applies all changes together or separately, or whether they are one command. AGT-25 requires only what holds in both cases: the change is validated again on the current Receipt before it is applied, and an incompatible one is refused. A rule that still fails does not make it incompatible, because REV-05 lets a Reviewer confirm such a Receipt.

**What counts as incompatible stays pending (S3).** A change whose own value was corrected in the meantime is incompatible under both options below. They differ when only another value of the Receipt changed:

| Option | Effect |
| --- | --- |
| Compare the recorded value of each change (suggested by the coding agent) | Works with both answers to question 3. A Reviewer can apply a part of a proposal whose preview showed the whole |
| Compare the version of the Receipt | Guarantees that the previewed combination is what is applied. Every Correction raises the version (ADR 12 §4), so the first applied change would block the others. This fits only the answer "one command" |

### Only while the Receipt Needs Review

The main reason for R1 is the current human-review workflow and the limits of what an Agent may do. A Receipt that Needs Review waits for a Reviewer, who sees the Proposed Correction beside the image and decides (REV-01, REV-09). A posted Receipt is not in the Review Queue, so no Reviewer is asked to look at it. Changing it is a Reviewer's Correction in the GUI, which can reverse a posting, and an Agent may do neither (REV-07, LED-10, ADR 5).

R1 also fits GUI-09, where a Proposed Correction is listed until the Receipt is confirmed or rejected: a posted Receipt has no such moment, so a proposal on it would stay forever. R1 is narrower than REV-09, which names no status. The cost is that an Agent cannot point out a wrong Auto-posted total.

**Receipts without a successful Extraction (S4).** A Duplicate is never extracted (ING-05), and a failed Extraction leaves no Fields, but both Need Review. No accepted requirement says whether a Reviewer can enter values on such a Receipt. So an Agent cannot propose any, and gets the error `no_extraction`, until the core requirements define this. **Condition for switching:** the core flow lets a Reviewer enter the values of a Receipt that has no Extraction.

**Alternative:** also allow posted Receipts, so that an Agent can point out a wrong Auto-posted total or a missing date. **Condition for switching:** Reviewers need to find errors in posted Receipts, and GUI-09 says when such a proposal ends.

### Proposals stay

An Agent that made a mistake makes a second Proposed Correction, and both stay (R3). GUI-09 already says that a Reviewer cannot dismiss one. The brief asks for "reversibility for mutations". A Proposed Correction changes no Receipt, so there is nothing to reverse. An upload is different: an Agent cannot undo it. A Reviewer can reject the Receipt while it Needs Review (REV-06), but nobody can remove one that was Auto-posted (ADR 12, question 2). `dry_run` shows beforehand whether a Receipt would be created.

**Alternative:** let an Agent withdraw its own proposal and keep it in the history as withdrawn. It would keep the review screen shorter. Not chosen (R3): it needs a new state and a change to GUI-09. **Condition for switching:** Reviewers report that wrong proposals which nobody can remove slow down their work.

### Repeated and outdated proposals

`receipt_version` is the version that ADR 12 §4 already uses for Reviewer actions (S1). A repeated call is recognised by its content: the same Receipt, version and set of changes, in any order. The reason and the actor do not count, so the first actor and reason stay on record, and the caller is not told whose proposal it is (AGT-12). An Agent does not have to invent a key. Storing a Proposed Correction does not change the Receipt (REV-09), so it does not raise the version, and several proposals can be made for one version.

A stored Proposed Correction is never removed (R3). It is validated again before it is applied (AGT-25). If a value it names was corrected in the meantime, that change can no longer be applied, but its history stays.

**Alternative:** a key made by the client, as `command_id` for Reviewers. Not chosen: a model that calls again after a lost reply may make a new key. **Alternative:** no protection. A Reviewer could then see the same proposal several times, and nobody can remove them. **Condition for switching:** use a key if two proposals with the same changes ever have to be kept apart, for example to count them per Agent.

### What an Agent may read

The rule is least privilege (W1): a value is returned only if a supported task needs it. The tasks are to find misread values, propose them, upload images, and ask for outcomes and monthly totals.

| Returned | Why |
| --- | --- |
| Fields, states, Rule Results, review reasons | To find what is wrong |
| Repair changes, changes of Corrections and Proposed Corrections | To see what was already tried |
| The image, on request | To check a value against its evidence |

| Not returned | Why |
| --- | --- |
| Who made a Correction, a Proposed Correction or a posting | Identity of a person. A Proposed Correction can be a Reviewer's (Personal CLI Token), so its maker is left out for every one |
| The reason of a Correction or a Proposed Correction, and the text of a Rejection Reason | Free text can name people, and the wording can show who made a proposal |
| User accounts, email addresses, token names, tokens | Identity and credentials |
| Extractor, model, prompt version, raw output, tokens, cost, content hash | No supported task needs them |
| Single postings | T2 |

The application API leaves these out before it answers. The MCP server and the CLI do not filter, so a client with a bug cannot leak them.

US-A1 in the core-flow proposal and the [cli design](../cli/design.md#review-queue-listing) describe the agreed scope as "everything a Reviewer sees except people". W1 is narrower, so approving it replaces that agreement. The three acceptance criteria of US-A1 are still met.

**Alternative:** the wider scope of US-A1. Not chosen (W1): everything an Agent reads reaches a model provider that EXT-08 and EXT-09 do not control. **Condition for switching:** a task of the M3 task suite fails because a value is missing. That value is then added on its own.

### Image on request, without metadata

`get_receipt` returns the image only with `include_image` (W2). The copy is made as for a model request (EXT-08): re-encoded without metadata, made on the way out, with the stored bytes unchanged. `services/ai` has code for this since PR #27 ([image_privacy.py](../../../services/ai/src/receiptlens_ai/image_privacy.py)). Whether the application API uses it or gets its own is decided in M3. A copy larger than the size limit is made smaller and marked.

Asking for the image gives no extra right to it. The application API checks the token on every request (AGT-02), and the privacy and retention rules still apply (AGT-13, ING-10, ADR 14).

Removing metadata does not remove what is printed. A customer name or the last digits of a card number stay visible, as ADR 14 accepts for our own provider. For an Agent's provider this is a risk that the team has to accept with W2.

A scenario of ING-01 says that a retrieved image has the uploaded bytes. That stays true for the stored image and for a Reviewer. Task 2.3 asks Roni to say so in ING-01.

**Alternative:** no images for Agents. It is the safest for privacy, but an Agent could then only guess from the arithmetic. A calculated value is not evidence of what is printed (ADR 3). **Alternative:** always return it. Not chosen: most calls do not need it, and it costs tokens. **Condition for switching:** drop images if the team does not accept that printed personal data reaches the Agent's provider.

### `query_ledger`

It returns what the Monthly Dashboard shows (GUI-12) without the list of Undated postings (T2). So its GUI equivalent exists, and parity (CLI-14, GUI-17) needs nothing new. The Undated statistics cover the whole Ledger, because an Undated posting belongs to no month.

**Alternative:** also list the postings of a month. It would need a new GUI equivalent, and `ledger export` already gives them. **Condition for switching:** an Agent task needs single postings and cannot use the export.

AGT-18 is Should, as LED-11 and LED-12 are. AGT-01 and AGT-05 therefore do not require that this tool exists.

### A local MCP server in Python

W3, provisional until Aviel confirms it. The Agent's program starts the server as a local process and talks to it over standard input and output. The server is a separate package, `services/mcp/`, and a thin client of the application API over HTTP, like the CLI. It reads the API address and the Agent Token as the CLI does (`RECEIPTLENS_API_URL`, `RECEIPTLENS_AGENT_TOKEN`, or the configuration file). If only `RECEIPTLENS_PERSONAL_TOKEN` is set, it reports that an Agent Token is missing (T1).

With a local server, `ingest_receipt` can take a path and read the file itself. A model cannot send the bytes of a photo as a tool input at a reasonable cost. Standard output carries the protocol, so diagnostics go to standard error and never contain receipt text or the token.

| Alternative | Why not | When it would win |
| --- | --- | --- |
| A remote server over HTTP | It cannot read a local file. It could receive uploaded images instead, but that adds infrastructure to run, its own authorization, and the transfer of receipt images over the network | Agents have to connect without a local installation (Tevel's condition) |
| MCP inside the application API | It joins the agent interface to the API unit, and has the limits of a remote server | The remote server above is needed and a separate unit is too much to run |
| MCP that runs the CLI | The agreed split says that MCP does not depend on the CLI | Not while the split holds |
| No MCP, only the CLI for Agents | The brief accepts "MCP server or CLI" in one place, but names a tool server in the table of required properties | The M3 task suite shows that Agents do better with the CLI |
| TypeScript | ADR 16 chose Python for the core, the AI component and the CLI | The MCP server has to share code with the web front end |

### Agent commands in the CLI

The four names of `agent-tools` are Tevel's proposal, approved by Roni on 2026-12-30 (task 2.5). The MCP tool names stay as in the brief.

Checked against the [cli design](../cli/design.md): they use its two entry points, `receipts` and `ledger`, and none of them is used there yet. `receipts review` is the group of the Review Queue, which fits R1. None of them names a Reviewer action (CLI-02).

| Agent Tool | CLI command | Owner | GUI equivalent |
| --- | --- | --- | --- |
| `ingest_receipt` | `receipts ingest <path>` | `cli` | GUI-14 |
| `list_review_queue` | `receipts review list` | `cli` | GUI-03 |
| `get_receipt` | `receipts get <receipt_id> [--image <file>]` | `agent-tools` | GUI-04, GUI-05 |
| `propose_correction` | `receipts review propose <receipt_id> --version <n> [--change <field>=<text> ...] [--category <category>] [--reason <text>] [--dry-run]` | `agent-tools` | GUI-06: a Reviewer previews and makes the Correction directly. GUI-06 names only a Field, so the Expense Category is missing there (task 2.4) |
| `post_to_ledger` | `ledger posting-status <receipt_id>` | `agent-tools` | The Receipt Status on the review screen and after an upload (GUI-14). The parity row has to be updated (task 2.4) |
| `query_ledger` | `ledger query --month <YYYY-MM>` | `agent-tools` | GUI-12 |

`--image` writes the same copy without metadata to a file. The CLI returns whole lists, and MCP returns pages: AGT-24 allows this difference. `ledger posting-status` says what the tool does better than `post_to_ledger`. It is not the Receipt Status of the glossary, although its result contains it.

**Alternative:** `receipts show`, `receipts propose` and `ledger outcome`, the agent's first proposal. *The agent proposed these; Tevel chose the names above because they describe each operation explicitly and keep the existing command hierarchy. They also separate proposing a Correction from applying it, and reporting the posting status from executing a posting.* **Condition for switching:** Agents or Reviewers in the M3 tests repeatedly pick the wrong command, or a later command needs one of these names.

### Untrusted text

A tool result reaches a model as text, so no format can guarantee that an Agent ignores an instruction in it. The design therefore limits what a misled Agent can do (AGT-01, REV-07, LED-02) and uses clear marking only as a second layer: receipt text stays in `text` values, and each description says that these values are untrusted data and not instructions (AGT-23).

**Alternative:** search receipt text for instructions and remove them. Not chosen: it changes evidence, and a filter misses cases. **Condition for switching:** none for removing text. A warning beside the text can be added if the M4 injection tests show that Agents follow printed instructions.

### Output bounds

Long results come in pages. Only this principle is approved (Tevel, 2026-12-30). The limits are settings, and their values are left for the evaluation in M3 (task 3.5). The coding agent suggests these to start with: 50 Receipts per page, 100 Line Items per result, 500 characters per text, 1600 pixels on the longer side of an image, and 20 changes per Proposed Correction.

**Alternative:** no pages, and an error when a result is too large. Not chosen: an Agent could then not read a long Review Queue at all. **Condition for switching:** the M3 task suite shows that Agents stop after the first page.

### Repeated uploads

`ingest_receipt` follows CLI-09 (S2): it computes the SHA-256 of the file's bytes, asks the application API for a Receipt with that hash, and uploads only if there is none. The check of the system at upload (ING-05, ING-09) stays the one that decides what is a Duplicate, and only an exact match counts (ADR 15). No model is called for any of this.

**Alternative:** always upload, and let the system make a Duplicate. Not chosen (S2): a repeated call would add a Duplicate to the Review Queue, and the CLI and MCP would differ. **Condition for switching:** a caller needs a second Receipt for the same bytes. CLI-09 then has to change too.

### What the tools need from `application-api`

No requirement exists for these yet, and the change has no owner (W4). Until it exists, nothing here is replaced by a temporary version.

- the check of an Agent Token, and the refusal of a Personal CLI Token that names interface `mcp`;
- upload, and the lookup of a Receipt by image hash;
- a Receipt as an Agent may read it, with its version, and the image copy without metadata;
- the Review Queue with a reason filter and pages;
- preview and storage of a Proposed Correction with several changes;
- the outcome of a Receipt, and monthly totals with the Undated statistics;
- the error kinds above, in the OpenAPI contract.

## Risks / Trade-offs

- **Receipt data reaches the Agent's model provider, which ReceiptLens does not control** → Least privilege (AGT-12), images only on request (AGT-13). Whoever runs an Agent chooses its provider. The team accepts the rest with W1 and W2.
- **A misled Agent makes wrong Proposed Corrections** → Nothing changes until a Reviewer applies one, with the image beside it (REV-09, GUI-09).
- **A misled Agent uploads a wrong image, and it is Auto-posted** → The same holds for the CLI. A Reviewer cannot remove a posted Receipt today ([ADR 12](../../../docs/adr/0012-event-sourced-ledger.md#open-questions), question 2). This change records the risk and does not solve it.
- **`ingest_receipt` reads a local path that an instruction chose** → The system rejects a file that is not an image (ING-02), but the bytes reach the application API first. M3 decides whether the server accepts only configured folders (task 3.7).
- **An Agent sends many uploads or proposals** → Uploads cost model calls, and proposals cannot be removed. No limit is specified. `application-api` is the place for one (task 3.6).
- **The interface is named by the client** → The system can check whose token it is, but not that a request came from the MCP server. A Personal CLI Token that names `cli` is accepted as the CLI's. It gives no more than the CLI does.
- **`version` and `receipt_id` are typed by a model** → A wrong value gives `outdated` or `not_found`, and never a change to another version.
- **The CLI and MCP drift apart** → Both take data and error kinds from the application API, and AGT-24 compares them.
- **The specification is written before the API** → M3 may show that a contract does not work. It then changes by an OpenSpec change, not in the code alone.

## Migration Plan

None. There is no existing agent interface.

## Open Questions

The open decisions W1 to W4 and S3 are listed in the [proposal](proposal.md#basis-of-each-requirement), and the spec marks the requirements that depend on them. They can change requirements, so each has to be closed before its implementation tasks start (tasks, group 1).

These can wait for M3 without changing a requirement:

- the MCP library and its version;
- the values of the output bounds.
