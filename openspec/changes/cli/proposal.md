# Proposal

## Why

The course brief asks for a CLI (`receipts ingest ./photos/*.jpg --json`, `receipts review list`, `ledger export --month 2027-01 --format csv`) that is "idempotent where possible". [receiptlens-core-flow](../receiptlens-core-flow/proposal.md) states what the system does, but not how its CLI behaves, and its proposal left `cli` for a later change. M1 feedback F3 asks for the CLI and the GUI as separate OpenSpec changes. This change is the CLI half; [web-gui](../web-gui/proposal.md) is the other.

**Status: preliminary.** The requirements follow [ADR 5](../../../docs/adr/0005-reviewer-authorization.md) (accepted 2026-12-26), which decides that the CLI never confirms, rejects or applies a Correction. The application API they call is not written yet (`application-api`).

## What Changes

- Define the CLI as an Agent interface, and require that every function it offers is also possible in the GUI.
- Define the shared CLI shell that every command follows, including the Agent commands of the `agent-tools` change: authentication with an Agent Token, `--json` output, exit codes, structured errors, and safe printing of receipt text.
- Define the three commands of the brief: `receipts ingest` (files and folders, with `--wait`), `receipts review list` (with `--reason`) and `ledger export`.
- Make `receipts ingest` idempotent: running it again on the same files creates no new Receipts.
- State that the CLI offers no Reviewer action, and reaches the system only through the application API.

## Decisions

Roni Ostrovsky decided these on 2026-12-28 for F3 (#20). The [design](design.md) gives the alternatives.

| Decision | Requirements |
| --- | --- |
| The CLI is an Agent interface only. It authenticates with an Agent Token, and people use the GUI | CLI-01 |
| **Condition:** this holds only while every function of the CLI is also possible in the GUI (parity). If a CLI function has no GUI equivalent, the decision is reopened | CLI-14, GUI-17 |
| `receipts ingest` always looks up the image hash first, and skips a file that is already uploaded | CLI-09 |
| `receipts ingest` accepts a folder: the JPEG and PNG files directly in it, without subfolders | CLI-08 |
| `receipts ingest --wait` waits for each decision up to a time limit; a Receipt still `received` makes the command exit with code 4 | CLI-13 |
| `receipts review list --reason` filters by review reason. A filter by month is out of scope | CLI-10 |
| Exit codes 0 to 5, a `schema_version` in every JSON result, and the Agent Token only from the environment or the configuration file | CLI-01, CLI-03, CLI-04 |
| The CLI's language and folder are left to the owner of ADR 16 | (design) |

## Split with `agent-tools`

**Open decision:** the split below is Roni's position, sent to Tevel, who owns `agent-tools`, in the PR of this change and in the journal (Tevel, #18, due 2026-12-30).

| Change | Owner | CLI part |
| --- | --- | --- |
| `cli` (this change) | Roni Ostrovsky | The shell (CLI-01 to CLI-07, CLI-12, CLI-14) and the brief's three commands (CLI-08 to CLI-11, CLI-13) |
| `agent-tools` | Tevel Schlezinger | The Agent commands in MCP and in the CLI: reading a Receipt, making a Proposed Correction with preview, `post_to_ledger` and `query_ledger`. Their CLI form follows the shell of this change, and each needs a GUI equivalent (CLI-14) |

`receipts review list` gives an Agent read access to the Review Queue through the CLI. It covers the CLI half of the first criterion of US-A1 in the core-flow proposal; the MCP tool `list_review_queue` stays in `agent-tools`.

## Capabilities

### New Capabilities

- `cli` (CLI): the command-line interface: its shell (authentication, output, exit codes, errors), its parity with the GUI, and the commands `receipts ingest`, `receipts review list` and `ledger export`.

### Modified Capabilities

None. `openspec/specs/` is still empty: the core-flow change is not archived. The requirements here cite core-flow IDs (ING, REV, LED) and do not change them.

### Requirement IDs, types and priorities

As in the core-flow proposal: a stable ID with the prefix `CLI`, a type (functional, quality attribute with the attribute named, or constraint) and a MoSCoW priority on every requirement.

## Users

The CLI is for Agents. The system records every CLI action with actor Agent and interface `cli`. People use the GUI, which offers every function of the CLI (GUI-17).

| Story (core-flow proposal) | Requirements here |
| --- | --- |
| US-A1 Read the Review Queue and a Receipt | CLI-10 (the Review Queue part) |
| US-M1 An Agent tries to decide a Receipt | CLI-02 |

## Glossary

- **Agent Token** (new): the credential that the CLI and MCP send. It carries the permissions of an Agent and nothing more. The glossary's Agent entry already mentions it ("through the CLI with an Agent token") and stays as it is. Roni owns the glossary and adds the entry in the PR of this change.

## Out of scope

- Any Reviewer action in the CLI: confirm, reject, apply a Correction, reverse (ADR 5; its switching condition decides when this could change).
- Reading one Receipt, Proposed Corrections, `post_to_ledger` and `query_ledger` (`agent-tools`).
- A filter of the Review Queue by month.
- Walking subfolders in `receipts ingest`.
- Creating and revoking Agent Tokens: an administration task, left to `application-api`.
- Shell completion, colours and a configuration wizard.

## Impact

- **Code:** a new CLI package that calls the application API over HTTP. It imports neither `services/core` internals nor an LLM library. Its language and folder wait for ADR 16.
- **Depends on:** `application-api` (endpoints, Agent Token check, OpenAPI contract), including a lookup of a Receipt by image hash (CLI-09) and the status of several Receipts (CLI-13).
- **Documents:** the Agent Token glossary entry; claims for CLI-01 to CLI-14 in `docs/verifiability.md` (Aviel); the core-flow proposal's "Left for later changes" and the US-A1 gap point here.
- **Feedback:** F3 of M1 (#20).
