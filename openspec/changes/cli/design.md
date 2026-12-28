# Design

## Context

See [proposal.md](proposal.md) for why, and its Decisions table for what Roni decided on 2026-12-28. Current state:

- The repository is a uv workspace with `services/core` and `services/ai` ([ADR 16](../../../docs/adr/0016-technology-stack.md), accepted for the Python part). The web front end is an open point of ADR 16. There is no application API yet, and `build/compose.yaml` has no services.
- [ADR 5](../../../docs/adr/0005-reviewer-authorization.md) decides that Reviewer actions exist only in the GUI, and that the application layer checks the actor on every request. Its listed limit 2 is an Agent with direct database access.
- The core-flow change makes an exact-byte re-upload a Duplicate in the Review Queue (ING-05), and keeps upload idempotency keys out of scope.

## Goals / Non-Goals

**Goals:**
- One CLI shell that the commands of this change and of `agent-tools` share, so an Agent learns one output and error format.
- A CLI that can be given to an Agent without giving it any way past ADR 5.
- A batch upload that is safe to run again.
- No function that only the CLI offers.

**Non-Goals:**
- The CLI's language and folder. The owner of ADR 16 decides them with the web front end.
- The application API's endpoints and the OpenAPI contract (`application-api`). This design names what the CLI needs from it.
- The Agent commands of `agent-tools`.
- Packaging for distribution outside the repository.

## Decisions

### An Agent interface, with parity to the GUI

The CLI authenticates only with an Agent Token, so every CLI action is an Agent's action. People use the GUI. This is acceptable only because the GUI offers every function of the CLI (CLI-14, GUI-17); the parity table is in the [web-gui design](../web-gui/design.md#parity-with-the-cli).

**Alternative:** a person at the CLI also acts as an Agent, and the glossary's Agent definition is widened to include people. Rejected: the history would then call a person an Agent. **Alternative:** a new glossary term for whoever holds a CLI token. Rejected: one more term for the same permissions.

**Condition for switching:** if a CLI function has no GUI equivalent and cannot get one, the decision is reopened. Reviewer actions in the CLI stay governed by ADR 5's own condition.

### A thin client over the application API

The CLI is a separate package that calls the application API over HTTP and depends on no other package of the repository. It shares no code with `services/core`: the JSON it prints is built from API responses. Its language and folder are chosen with ADR 16; whatever is chosen, its argument parser must support subcommands and return exit code 2 on a usage error.

**Alternative:** call `services/core` and the database from the CLI process. Rejected: whoever runs the CLI would hold database credentials, which is ADR 5's limit 2, and the brief asks for separate deployable units. **Alternative:** put the CLI in `services/core`. Rejected because `core` would then depend on an HTTP client and the CLI would install the domain core.

### The Agent Token

The CLI reads the token from the environment variable `RECEIPTLENS_AGENT_TOKEN`, or else from the `token` key of a configuration file in the user's configuration directory (`%APPDATA%\receiptlens\config.toml` on Windows, `~/.config/receiptlens/config.toml` elsewhere). The API address is read the same way (`RECEIPTLENS_API_URL`, key `api_url`). A `--token` option does not exist (CLI-01), because a command-line argument is visible in shell history and in the process list.

The API records each action with actor Agent, the token's name and interface `cli`. A token carries the Agent permissions of ADR 5 and nothing more. How tokens are issued and revoked belongs to `application-api`.

**Alternative:** a Reviewer login in the CLI for reading. Rejected: ADR 5 rejected a saved Reviewer token, because an Agent on the same machine could read it.

### Output contract

Each command has a result type with a JSON Schema in the CLI package, and `schema_version` starts at `1`. A field that is added keeps the version. A field that is removed or changes meaning raises it. Tests validate each command's `--json` output against its schema.

The human-readable output is a table or a short summary. It is not a contract (CLI-03).

| Exit code | Meaning |
| --- | --- |
| 0 | Success |
| 1 | Any other error |
| 2 | Usage error: unknown command or option, bad argument (no request is sent) |
| 3 | Authentication or permission refused |
| 4 | At least one item failed, or did not finish within the `--wait` time limit (only `receipts ingest` has items) |
| 5 | The application API cannot be reached or does not answer in time |

**Alternative:** exit code 1 for every error. Rejected: an Agent needs to tell "change your command" (2) from "try again later" (5) without reading the message. 2 matches the convention of common argument parsers. **Alternative for `--wait`:** a separate exit code 6 for a time limit. Rejected by Roni: 4 already means "some items did not succeed", and the JSON shows which.

### Idempotent `receipts ingest`

The CLI builds its list of files first: each named file, and each file directly in a named folder whose name ends in `.jpg`, `.jpeg` or `.png` in any case. Other files in a folder are reported as `skipped` and not sent; subfolders are not read. For each file, in path order, the CLI computes the SHA-256 of the bytes and asks the API for a Receipt with that image hash. If one exists, it reports `existing` and does not upload (CLI-09). Otherwise it uploads. The server still runs Duplicate detection (ING-05, ING-09), so two runs at the same moment give one original and one Duplicate, which CLI-08 reports.

This needs one endpoint from `application-api`: a lookup of a Receipt by image hash. It returns what `receipts review list` would show anyway, so it gives an Agent no new information.

**Alternative:** always upload and let the server make Duplicates. Rejected: running a batch again would put one Duplicate per file in the Review Queue. **Alternative:** skip only with a `--skip-existing` option. Rejected: the default would not be idempotent, as the brief asks. **Alternative:** walk subfolders. Rejected by Roni: it could pick up unrelated images, and a person can name each subfolder.

### `--wait`

After the uploads, the CLI asks the API for the status of all its Receipts every 2 seconds, until none is `received` or `--timeout` seconds (default 300) have passed. Files reported as `existing` or as a Duplicate are not waited for. Processing on the server does not depend on the CLI: stopping the CLI or reaching the limit stops only the waiting (CLI-13, ING-08).

**Alternative:** a server push (such as server-sent events). Rejected for the CLI: polling needs only a read endpoint, and the interval is far below the processing time.

### Safe printing

The human-readable formatter passes every string that comes from a receipt through one escaping function, which replaces control characters (including ESC) with visible escapes such as `\x1b`. JSON output uses a standard encoder, which escapes them (CLI-07). Receipt text is never placed in a message template that is then interpreted.

### Review Queue listing

`receipts review list` calls the API's Review Queue endpoint. The API returns no Reviewer identity to an Agent (the agreed `agent-tools` scope: everything a Reviewer sees except people), and the CLI prints only the fields CLI-10 names. `--reason` accepts the codes of the glossary's Needs Review entry; the CLI checks the code before sending a request.

### Ledger export

The CLI writes the bytes that the API's export endpoint returns, to `--output` or to standard output, and prints the Ledger Position from the response to standard error (or into the JSON document with `--json`, where the CSV then goes to `--output`, which is required). The CLI does not parse or rewrite the CSV, so LED-15 and the Undated summary of LED-11 stay in one place, the system's export.

## Risks / Trade-offs

- **An Agent that has shell access can read the Agent Token** → It only gets Agent permissions, which is what it already has. The token is never a Reviewer credential.
- **A CLI function is added without a GUI equivalent** → CLI-14 forbids it, and the CLI's command list test compares the commands with the parity table.
- **The hash lookup and the upload are two requests** → A file uploaded by someone else in between becomes a Duplicate (ING-09), which CLI-08 reports. Nothing is lost.
- **`schema_version` changes break Agent scripts** → Fields are only added within a version. A breaking change raises the version and is noted in the README.
- **Receipt text in the output can carry a prompt injection to an Agent** → CLI-07 keeps it in string values and escapes control characters, but an Agent can still read the words. The Agent cannot act on them through the CLI (CLI-02), and ADR 14 is to record what an Agent reads as a risk (core-flow proposal, US-A1).
- **The CLI's language is not decided** → The tasks after group 1 wait for ADR 16. The requirements do not depend on the language.

## Migration Plan

None. There is no existing CLI.
