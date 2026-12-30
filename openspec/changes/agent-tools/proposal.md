# Proposal

## Why

The course brief asks for an agent interface next to the CLI and the GUI: "tool server (MCP) exposing small orthogonal primitives; side-effect-free queries; dry-run and reversibility for mutations; structured errors" (§1.4). For ReceiptLens it suggests six tools: `ingest_receipt`, `get_receipt`, `list_review_queue`, `propose_correction` (dry-run), `post_to_ledger` and `query_ledger`. LED-02 and REV-09 in [receiptlens-core-flow](../receiptlens-core-flow/proposal.md) already depend on two of them, and US-A1 there has a gap: no requirement gives an Agent read access. M1 feedback F3 and [#18](https://github.com/tevel-schlez/ReceiptLens/issues/18) ask for this as a separate OpenSpec change.

**Status: preliminary, specification only.** Implementation belongs to M3. The application API that the tools call is not written yet (`application-api`).

## What Changes

- Define the six Agent Tools of the MCP server, and state that it offers no other.
- Define the contracts of the four Agent commands that `agent-tools` owns in the CLI: reading a Receipt, making a Proposed Correction with preview, `post_to_ledger` and `query_ledger`.
- Define what an Agent may read, and when it gets the receipt image (the US-A1 gap and an open point of ADR 14).
- Define what a Proposed Correction holds, when it can be made and that its history stays.
- Complete the outcomes of `post_to_ledger` that LED-02 does not name.
- Define authentication and the recorded actor for MCP, which CLI-01 and CLI-15 do not cover.
- Require structured errors, bounded output, receipt text returned as data, and the same result through the CLI and MCP.

## Basis of each requirement

Three kinds of basis are kept apart. A requirement with an **Open decision** line in the [spec](specs/agent-tools/spec.md) is a proposal until the people named there approve it.

### Accepted, cited here and not changed

| What | Where | Used by |
| --- | --- | --- |
| `post_to_ledger` only reports the outcome of a Receipt and never posts (whole team, PR #23, 2026-12-30) | LED-02, [ADR 5](../../../docs/adr/0005-reviewer-authorization.md), [ADR 12](../../../docs/adr/0012-event-sourced-ledger.md#open-questions) question 9 | AGT-06 |
| An Agent can make a Proposed Correction and preview it, and only a Reviewer applies it | REV-09, ADR 5 | AGT-07, AGT-08 |
| Confirming, rejecting and applying a Correction are possible only in the GUI, and an Agent never reverses a posting | REV-07, LED-10, ADR 5 | AGT-01 |
| `cli` owns the CLI shell and its three commands. `agent-tools` owns the Agent commands in MCP and in the CLI. Both call the same application services (Tevel and Roni, 2026-12-28, PR #23) | [cli proposal](../cli/proposal.md#split-with-agent-tools) | AGT-01, AGT-05 |
| A Reviewer can run the Agent commands of the CLI with a Personal CLI Token, under the limits of an Agent | same, CLI-15 | AGT-05 |
| The CLI is written in Python, in `services/cli/`, and depends on no other package of the repository (group, 2026-12-29) | [ADR 16](../../../docs/adr/0016-technology-stack.md) | AGT-05 |
| Validation, normalisation and posting are deterministic and call no model | VAL-01, LED-01, [AGENTS.md](../../../AGENTS.md) | AGT-04, AGT-08 |
| One result through every interface, structured errors, `--dry-run` on every mutation | course brief §1.4 | AGT-17, AGT-21, AGT-24 |

### Decided by Tevel Schlezinger as owner of this change (2026-12-30)

| ID | Decision | Requirements |
| --- | --- | --- |
| T1 | MCP accepts only an Agent Token. The Personal CLI Token stays exclusive to the CLI | AGT-02, AGT-03 |
| T2 | `query_ledger` returns only monthly totals per currency and the Undated statistics | AGT-18 |
| T3 | Prefix `AGT`. Reading and security are Must. Proposed Corrections are Should, as in REV-09, and `query_ledger` is Should, as in LED-11 and LED-12. The priorities of existing requirements stay | all |
| T4 | The agent skill and the agent task suite are left for M3 | (out of scope) |
| S2 | `ingest_receipt` skips an image that is already uploaded, by the same SHA-256 lookup as CLI-09. No model call is added, and ING-05 and ADR 15 stay as they are | AGT-16 |

### Tevel's positions, pending coordination with Roni Ostrovsky

| ID | Position | Requirements |
| --- | --- | --- |
| R1 | A Proposed Correction can be made only for a Receipt with status `needs_review` | AGT-09 |
| R2 | One Proposed Correction can hold changes to several Fields and to the Expense Category, which must be on the list of CAT-01. Each change is recorded separately, all are validated together without a model, and only a Reviewer applies them | AGT-07, AGT-08 |
| R3 | A stored Proposed Correction cannot be withdrawn or deleted, and its history stays | AGT-10 |
| R4 | `post_to_ledger` returns a structured error for a `rejected` Receipt, and neither changes nor re-processes it | AGT-06 |
| R5 | The glossary gets an entry for Agent Tool ([text below](#glossary)), in the pull request of this change | (glossary) |
| S1 | The same changes for the same Receipt version are stored once, and a repeated call gets the existing identifier. An outdated Proposed Correction is refused. A stored one stays in the history, is validated again before it is applied, and cannot be applied to an incompatible version of the Receipt | AGT-11, AGT-25 |
| Names | The CLI commands are `receipts get`, `receipts review propose`, `ledger posting-status` and `ledger query`. The MCP tool names stay | AGT-05, [design](design.md#agent-commands-in-the-cli) |

### Tevel's positions, pending whole-team approval

| ID | Position | Requirements |
| --- | --- | --- |
| W1 | Least privilege: an Agent reads only the business information that its supported tasks need, and no human identity, credential or unnecessary sensitive information. Approving it replaces the wider scope that US-A1 and the [cli design](../cli/design.md#review-queue-listing) call agreed: everything a Reviewer sees except people | AGT-12 |
| W2 | An image is returned only on explicit request, without metadata, and only while ING-10 keeps it. The stored original does not change | AGT-13 |
| W3 | A Python MCP server in `services/mcp/`, run locally over stdio, that reaches the system only through the application API | AGT-04, [design](design.md#a-local-mcp-server-in-python) |
| W4 | The dependency on `application-api` is documented. Its implementation and its owner are left for M3, with no temporary or duplicated business logic | AGT-04 |

### Suggestions, decided by nobody yet

| ID | Suggestion | Requirements |
| --- | --- | --- |
| S3 | What counts as "incompatible". Suggested by the coding agent: each change is checked on its own, and is incompatible when the Receipt's value for it is no longer the one recorded. **Pending until ADR 12 question 3 is resolved** (Tevel, 2026-12-30), because comparing only the version would decide that question ([design](design.md#effect-on-the-accepted-correction-rules)) | AGT-25 |
| S4 | Whether an Agent can propose values for a Receipt that Needs Review but has no stored Extraction: a Duplicate, or one whose Extraction or processing failed. Recommended by the coding agent and by Tevel (2026-12-30), pending with Roni: no, until the core requirements define this ([design](design.md#open-questions)) | AGT-07, AGT-09 |

### Target dates

2026-12-30 is Tevel's proposed target for the decisions above that complete M2 and F3: R1 to R5, S1, W1 to W4 and the CLI command names. The other members have not agreed to it. For W4, the decision is to leave the application API to M3. The implementation of the MCP server and of the application API, and the choice of the API's owner, belong to M3 and have no date. S3 has no date either: it waits for ADR 12 question 3. S4 has to be decided before task 4.2.

On 2026-12-30 at 21:30 nobody had answered in [PR #28](https://github.com/tevel-schlez/ReceiptLens/pull/28), so R1 to R5, S1, W1 to W4 and the names are all still open.

## Capabilities

### New Capabilities

- `agent-tools` (AGT): the Agent Tools of the MCP server and the Agent commands of the CLI: their contracts, permissions, privacy limits, errors and output bounds, and their conformance with each other.

### Modified Capabilities

None. `openspec/specs/` is still empty: the core-flow change is not archived, so there is no requirement to modify here. Where a position above needs a change in another document, [tasks.md](tasks.md) lists it as a follow-up for its owner. Nothing outside this folder was changed.

### Requirement IDs, types and priorities

As in the core-flow proposal: a stable ID with the prefix `AGT`, a type and a MoSCoW priority on every requirement.

## Users

| Story (core-flow proposal) | Requirements here |
| --- | --- |
| US-A1 Read the Review Queue and a Receipt (priority set here: Must) | AGT-12, AGT-13, AGT-14 |
| US-A2 Propose a Correction and preview it | AGT-07 to AGT-11 |
| US-R7 Apply an Agent's Proposed Correction | AGT-25 |
| US-M1 An Agent tries to decide a Receipt | AGT-01, AGT-02, AGT-23 |

No story exists yet for an Agent that uploads an image, asks for the outcome of a Receipt or asks for monthly totals (follow-up task 2.6).

**How an Agent resolves a mismatch.** The brief's example task is "Find March receipts whose line items do not add up to the total and resolve them." The Agent lists the Review Queue with the reason `arithmetic_failed`, reads each Receipt and its receipt date, and makes a Proposed Correction. A Reviewer applies it. ADR 5 records this reading of "resolve". Course staff have not confirmed it.

## Glossary

Proposed entry, pending coordination with Roni (R5). It is not in [glossary.md](../../../docs/glossary.md) yet. Task 2.1 adds it in the pull request of this change, after Roni has agreed.

> ### Agent Tool
>
> **Status:** Proposed by Tevel on 2026-12-30 (#18), pending coordination with Roni.
>
> **Definition:** One operation that ReceiptLens offers to an Agent through MCP. There are six: `ingest_receipt`, `get_receipt`, `list_review_queue`, `propose_correction`, `post_to_ledger` and `query_ledger`. Each has a CLI command that gives the same data. The CLI commands of `get_receipt`, `propose_correction`, `post_to_ledger` and `query_ledger` are called Agent commands.
>
> **Not to be confused with:** *Agent* — the Agent is the software that calls an Agent Tool. An Agent Tool never decides a Receipt.
>
> **Avoid:** function, plugin
>
> **Code name:** the six names above (from the project brief)
>
> **Example:** Claude Code calls `get_receipt` for R-0042 and then `propose_correction` with `dry_run`.
>
> **Related:** [[Agent]], [[Agent Token]], [[Proposed Correction]]
>
> **Source / decision:** course brief (§1.4 and P1), OpenSpec AGT-01

*Avoid* no longer lists "action" and "skill". ADR 5 and CLI-15 use "action" for anything an actor does, and the agent skill of the brief (T4) is something else than an Agent Tool.

R2 also needs two other entries to change: *Proposed Correction* says "a change to a Field", and *Correction* says "one extracted Field" but then names the Expense Category, which *Field* does not include. Task 2.1 covers both.

## Out of scope

- Implementation, new dependencies and any code. They belong to M3.
- The agent skill and the agent task suite of at least 20 tasks (T4, M3).
- Any tool that confirms, rejects, applies a Correction or reverses a posting (ADR 5).
- `receipts ingest`, `receipts review list`, `ledger export` and the CLI shell (`cli`).
- Creating and revoking Agent Tokens, and the endpoints themselves (`application-api`).
- An MCP server that is reached over the network (see the design's condition for switching).
- Single postings, the list of Undated postings and earlier Ledger Positions in `query_ledger` (T2).
- Adding or removing a Line Item, or setting a Field to Not Printed, by a Proposed Correction.
- A limit on how many images or Proposed Corrections one Agent sends (a risk in the design).

## Impact

- **Code (M3):** a new package `services/mcp/` (W3) and four commands in the CLI package.
- **Depends on:** `application-api`, which has no change and no owner yet (W4). The [design](design.md#what-the-tools-need-from-application-api) lists what the tools need from it.
- **Other changes:** LED-02, LED-08, REV-03, REV-09, GUI-06, GUI-09, ING-01, the parity table of `web-gui` and the `cli` design need follow-ups. Each is a task for its owner, not a change made here.
- **ADRs:** ADR 16 has no MCP server (task 1.4). ADR 12 question 9 is decided and agrees with AGT-06. ADR 14 keeps its open point about what an Agent reads until W1 and W2 are answered (task 2.8).
- **Documents:** claims for AGT-01 to AGT-25 in `docs/verifiability.md` (Aviel).
- **Feedback:** F3 of M1 (#18).
