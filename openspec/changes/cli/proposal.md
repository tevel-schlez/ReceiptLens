# Proposal

## Why

The course brief asks for a CLI (`receipts ingest ./photos/*.jpg --json`, `receipts review list`, `ledger export --month 2027-01 --format csv`) that is "idempotent where possible". [receiptlens-core-flow](../receiptlens-core-flow/proposal.md) states what the system does, but not how its CLI behaves, and its proposal left `cli` for a later change. M1 feedback F3 asks for the CLI and the GUI as separate OpenSpec changes. This change is the CLI half; [web-gui](../web-gui/proposal.md) is the other.

**Status: preliminary.** The requirements follow [ADR 5](../../../docs/adr/0005-reviewer-authorization.md) (accepted 2026-12-26), which decides that the CLI never confirms, rejects or applies a Correction. The application API they call is not written yet (`application-api`).

## What Changes

- Define the CLI as an interface for Agents and for Reviewers, each recorded as themselves, and require that every function it offers is also possible in the GUI.
- Define the shared CLI shell that every command follows, including the Agent commands of the `agent-tools` change: authentication with an Agent Token or a Personal CLI Token, `--json` output, exit codes, structured errors, and safe printing of receipt text.
- Define the three commands of the brief: `receipts ingest` (files and folders, with `--wait`), `receipts review list` (with `--reason`) and `ledger export`.
- Make `receipts ingest` idempotent: running it again on the same files creates no new Receipts.
- Require `--dry-run` on every command that changes something.
- State that the CLI offers no Reviewer action, and reaches the system only through the application API.

## Decisions

Roni Ostrovsky decided these on 2026-12-28 for F3 (#20). The [design](design.md) gives the alternatives.

| Decision | Requirements |
| --- | --- |
| Agents and Reviewers both use the CLI. An Agent Token records the action as an Agent's; a Personal CLI Token records it in the name of the Reviewer it belongs to. This replaces the decision of earlier the same day that the CLI is an Agent interface only | CLI-01, CLI-15 |
| A Personal CLI Token never confirms, rejects or applies a Correction. ADR 5 keeps these in the GUI | CLI-02, REV-07 |
| Every function of the CLI is also possible in the GUI (parity), so that nobody needs the CLI | CLI-14, GUI-17 |
| `receipts ingest` always looks up the image hash first, and skips a file that is already uploaded | CLI-09 |
| `receipts ingest` accepts a folder: the JPEG and PNG files directly in it, without subfolders | CLI-08 |
| `receipts ingest --wait` waits for each decision up to a time limit; a Receipt still `received` makes the command exit with code 4 | CLI-13 |
| Every CLI command that changes something accepts `--dry-run`, as the brief asks (§1.4). Added after Shay's review of [PR #23](https://github.com/tevel-schlez/ReceiptLens/pull/23) | CLI-16 |
| `receipts review list --reason` filters by review reason. A filter by month is out of scope | CLI-10 |
| Exit codes 0 to 5, a `schema_version` in every JSON result, and the tokens only from the environment or the configuration file | CLI-01, CLI-03, CLI-04 |
| The CLI's language and folder are left to the owner of ADR 16 | (design) |

## Split with `agent-tools`

**Decided:** Roni proposed the split below, and Tevel, who owns `agent-tools`, agreed on 2026-12-28 in [PR #23](https://github.com/tevel-schlez/ReceiptLens/pull/23). MCP and the CLI both call the same application services: neither repeats their logic, and MCP does not depend on the CLI.

| Change | Owner | CLI part |
| --- | --- | --- |
| `cli` (this change) | Roni Ostrovsky | The shell (CLI-01 to CLI-07, CLI-12, CLI-14 to CLI-16) and the brief's three commands (CLI-08 to CLI-11, CLI-13) |
| `agent-tools` | Tevel Schlezinger | The Agent Tools in MCP and the Agent commands in the CLI: reading a Receipt, making a Proposed Correction with preview, `post_to_ledger` and `query_ledger`. The Agent commands follow the shell of this change, each needs a GUI equivalent (CLI-14), and each that changes something needs `--dry-run` (CLI-16) |

**Decided** (Tevel, 2026-12-28, PR #23): a Reviewer can also run the Agent commands with a Personal CLI Token, under the same limits as an Agent. They can make a Proposed Correction or run `post_to_ledger`, but neither bypasses the Posting Policy or applies a Correction. The recorded actor is that of the token (CLI-15). Confirming, rejecting and applying a Correction stay in the GUI (REV-07). The contracts of these commands are defined in `agent-tools`.

`receipts review list` gives an Agent read access to the Review Queue through the CLI. It covers the CLI half of the first criterion of US-A1 in the core-flow proposal; the MCP tool `list_review_queue` stays in `agent-tools`.

## Capabilities

### New Capabilities

- `cli` (CLI): the command-line interface: its shell (authentication, output, exit codes, errors), its parity with the GUI, and the commands `receipts ingest`, `receipts review list` and `ledger export`.

### Modified Capabilities

None. `openspec/specs/` is still empty: the core-flow change is not archived. The requirements here cite core-flow IDs (ING, REV, LED) and do not change them.

### Requirement IDs, types and priorities

As in the core-flow proposal: a stable ID with the prefix `CLI`, a type (functional, quality attribute with the attribute named, or constraint) and a MoSCoW priority on every requirement.

## Users

The CLI is for Agents and for Reviewers. The system records every CLI action with interface `cli` and the actor of the token: an Agent, or the Reviewer by their own user account (CLI-15). Reviewer actions stay in the GUI, which also offers every function of the CLI (GUI-17).

| Story (core-flow proposal) | Requirements here |
| --- | --- |
| US-A1 Read the Review Queue and a Receipt | CLI-10 (the Review Queue part) |
| US-M1 An Agent tries to decide a Receipt | CLI-02 |

## Glossary

- **[Agent Token](../../../docs/glossary.md#agent-token)** (new): the credential of an Agent in the CLI and MCP. It carries the permissions of an Agent and nothing more.
- **[Personal CLI Token](../../../docs/glossary.md#personal-cli-token)** (new): the credential of a Reviewer in the CLI. It names the Reviewer but carries no permission for Reviewer actions.

## Out of scope

- Any Reviewer action in the CLI: confirm, reject, apply a Correction, reverse (ADR 5; its switching condition decides when this could change).
- Reading one Receipt, Proposed Corrections, `post_to_ledger` and `query_ledger` (`agent-tools`).
- A filter of the Review Queue by month.
- Walking subfolders in `receipts ingest`.
- Creating and revoking Agent Tokens and Personal CLI Tokens: an administration task, left to `application-api`.
- Shell completion, colours and a configuration wizard.

## Impact

- **Code:** a new CLI package that calls the application API over HTTP. It imports neither `services/core` internals nor an LLM library. Its language and folder wait for ADR 16.
- **Depends on:** `application-api` (endpoints, the check of both kinds of token, OpenAPI contract), including a lookup of a Receipt by image hash (CLI-09) and the status of several Receipts (CLI-13).
- **Core-flow change:** REV-07 requires a GUI login session and refuses a Personal CLI Token.
- **Documents:** the glossary entries Agent Token and Personal CLI Token; the limits of ADR 5; claims for CLI-01 to CLI-16 in `docs/verifiability.md` (Aviel); the core-flow proposal's "Left for later changes" and the US-A1 gap point here.
- **Feedback:** F3 of M1 (#20).
