# Design

## Context

See [proposal.md](proposal.md) for why, and its Decisions table for what Roni decided on 2026-12-28. Current state:

- The repository is a uv workspace with `services/core` and `services/ai` ([ADR 16](../../../docs/adr/0016-technology-stack.md), accepted 2026-12-26). Since 2026-12-29 ADR 16 also decides the CLI, in Python in `services/cli/`, and the web front end, in Next.js in `apps/web/`. There is no application API yet, and `build/compose.yaml` has no services.
- [ADR 5](../../../docs/adr/0005-reviewer-authorization.md) decides that Reviewer actions exist only in the GUI, and that the application layer checks the actor on every request. Its listed limit 2 is an Agent with direct database access.
- The core-flow change makes an exact-byte re-upload a Duplicate in the Review Queue (ING-05), and keeps upload idempotency keys out of scope.

## Goals / Non-Goals

**Goals:**
- One CLI shell that the commands of this change and of `agent-tools` share, so an Agent learns one output and error format.
- A CLI that can be given to an Agent without giving it any way past ADR 5.
- A history that names the Reviewer who used the CLI.
- A batch upload that is safe to run again.
- No function that only the CLI offers.

**Non-Goals:**
- The CLI's language and folder. The owner of ADR 16 decides them with the web front end.
- The application API's endpoints and the OpenAPI contract (`application-api`). This design names what the CLI needs from it.
- The Agent commands of `agent-tools`.
- Packaging for distribution outside the repository.

## Decisions

### For Agents and Reviewers, with parity to the GUI

The CLI accepts an Agent Token or a Personal CLI Token, and the token decides the actor (CLI-15). Both allow the commands of this change and the Agent commands of `agent-tools`; only the recorded actor differs. The CLI cannot detect whether a person or a program runs it, so the credential is the only evidence. The GUI still offers every function of the CLI (CLI-14, GUI-17), so nobody needs the CLI; the parity table is in the [web-gui design](../web-gui/design.md#parity-with-the-cli).

**Alternative:** the CLI is an Agent interface only, and people use the GUI. Roni chose this first on 2026-12-28 and replaced it the same day: what a person does in the CLI should be in their own name. **Alternative:** the caller states whether it is a person. Rejected: an Agent can make the same statement (ADR 5). **Alternative:** a person at the CLI also acts as an Agent, and the glossary's Agent definition is widened to include people. Rejected: the history would then call a person an Agent. **Alternative:** a new glossary term for whoever holds a CLI token. Rejected: one more term for the same permissions.

**Condition for switching:** if CLI uploads turn out to be recorded in the name of a Reviewer who did not make them, go back to Agent Tokens only. If a CLI function has no GUI equivalent and cannot get one, the parity decision is reopened. Reviewer actions in the CLI stay governed by ADR 5's own condition.

### A thin client over the application API

The CLI is a separate package that calls the application API over HTTP and depends on no other package of the repository. It shares no code with `services/core`: the JSON it prints is built from API responses. Its language and folder are chosen with ADR 16; whatever is chosen, its argument parser must support subcommands and return exit code 2 on a usage error.

**Alternative:** call `services/core` and the database from the CLI process. Rejected: whoever runs the CLI would hold database credentials, which is ADR 5's limit 2, and the brief asks for separate deployable units. **Alternative:** put the CLI in `services/core`. Rejected because `core` would then depend on an HTTP client and the CLI would install the domain core.

### The tokens

The CLI reads the Agent Token from the environment variable `RECEIPTLENS_AGENT_TOKEN` or the key `agent_token`, and the Personal CLI Token from `RECEIPTLENS_PERSONAL_TOKEN` or the key `personal_token`. The keys are in a configuration file in the user's configuration directory (`%APPDATA%\receiptlens\config.toml` on Windows, `~/.config/receiptlens/config.toml` elsewhere). The API address is read the same way (`RECEIPTLENS_API_URL`, key `api_url`). A `--token` option does not exist (CLI-01), because a command-line argument is visible in shell history and in the process list.

If both tokens are configured, from either source, the CLI sends the Agent Token. An Agent that is started with its own token on a Reviewer's machine is then recorded as an Agent, and the error in the other direction (a person recorded as an Agent) never claims that a person acted.

The API records each action with interface `cli` and the token's actor: Agent and the token's name, or the Reviewer's user account. An Agent Token carries the Agent permissions of ADR 5 and nothing more. A Personal CLI Token allows uploading, reading the Review Queue and Receipt Status, exporting, and the Agent commands of `agent-tools` under the same limits as an Agent (for example, `post_to_ledger` only reports the outcome of a Receipt and never posts, LED-02). It allows nothing else. It is not a Reviewer session: the application layer refuses it for confirming, rejecting and applying a Correction, also when the request does not come from the CLI (REV-07). How tokens are issued and revoked belongs to `application-api`.

**Alternative:** a saved token with the Reviewer's full permission. Rejected by ADR 5: an Agent on the same machine may read it and could then confirm a Receipt. The Personal CLI Token can be read in the same way, but gives no Reviewer action; what remains is the attribution risk below.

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

### `--dry-run`

`receipts ingest --dry-run` builds the same list of files and makes the same hash lookup, but sends no image. A file that a real run would upload is reported as `would_create`. A file with the same bytes as an earlier file of the same run is reported as `existing`, with the name of that file instead of a `receipt_id`. There is nothing to wait for, so `--wait` has no effect.

Because no image is sent, a dry run does not run the server's checks: a file reported as `would_create` can still be rejected in the real run (ING-02), or become a Duplicate if someone else uploads the same bytes first (ING-09).

**Alternative:** send the image and let the server check it without storing it. Rejected: it needs a second upload path in `application-api`, and the dry run would take as long as the upload.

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
- **An Agent that can read a Personal CLI Token acts in that Reviewer's name** → Risk accepted by Roni on 2026-12-28 and discussed in the group chat. The history can then name a Reviewer for an upload, a Proposed Correction or a `post_to_ledger` call that an Agent made, so interface `cli` with a Reviewer as actor means "made with that Reviewer's token", not proof that the person was there. The damage is limited: the token cannot confirm, reject or apply a Correction (REV-07), an Agent Token takes precedence when both are configured (CLI-01), and the token can be revoked. A Receipt uploaded this way can still be Auto-posted, as one uploaded with an Agent Token can. It is also recorded in the limits of [ADR 5](../../../docs/adr/0005-reviewer-authorization.md#consequences).
- **A CLI function is added without a GUI equivalent** → CLI-14 forbids it, and the CLI's command list test compares the commands with the parity table.
- **The hash lookup and the upload are two requests** → A file uploaded by someone else in between becomes a Duplicate (ING-09), which CLI-08 reports. Nothing is lost.
- **`schema_version` changes break Agent scripts** → Fields are only added within a version. A breaking change raises the version and is noted in the README.
- **Receipt text in the output can carry a prompt injection to an Agent** → CLI-07 keeps it in string values and escapes control characters, but an Agent can still read the words. The Agent cannot act on them through the CLI (CLI-02), and [ADR 14](../../../docs/adr/0014-image-retention-and-privacy.md#open-points) records what an Agent reads as a risk (core-flow proposal, US-A1).
- **The CLI's language changes later** → The requirements do not depend on the language. ADR 16 decided Python on 2026-12-29.

## Migration Plan

None. There is no existing CLI.
