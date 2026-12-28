# Tasks

Draft. Group 2 and later need the CLI's language from ADR 16 (task 1.2) and the `application-api` change: its check of both kinds of token, the Review Queue, upload, image-hash lookup, Receipt status and export endpoints. Until the API exists, tests run against a fake API server. Requirement IDs refer to [specs/cli/spec.md](specs/cli/spec.md).

## 1. Decisions and documents

- [ ] 1.1 Send the CLI split to Tevel in the PR of this change and in the journal entry of the session, with Roni's position (proposal, "Split with `agent-tools`"); verify Tevel's answer is in the journal and the Open decision line is removed or changed by 2026-12-30. Ask also what the Agent commands do with a Personal CLI Token
- [ ] 1.2 Ask the owner of ADR 16 to choose the CLI's language and folder together with the web front end; verify ADR 16 records the choice as Accepted
- [x] 1.3 Add the glossary entries Agent Token and Personal CLI Token; verify each has a status, a code name and a source, and the Agent and Reviewer entries link to them
- [ ] 1.4 List the endpoints the CLI needs in the `application-api` change: check of Agent Tokens and Personal CLI Tokens, creating and revoking them, upload, lookup by image hash, status of several Receipts, Review Queue with a reason filter, monthly export with a Ledger Position; verify each is a requirement there with an ID
- [ ] 1.5 Ask Aviel to add claims for CLI-01 to CLI-16 to `docs/verifiability.md`, and to add a Personal CLI Token to the refused callers in the REV-07 claim; verify each ID appears there with a verification method

## 2. Shell

- [ ] 2.1 Create the CLI package with a `receipts` and a `ledger` entry point; verify `receipts --help` and `ledger --help` run and the package has no database, object store or LLM dependency (CLI-12, test on the dependency list)
- [ ] 2.2 Read the Agent Token, the Personal CLI Token and the API address from the environment or the configuration file, with no `--token` option; verify tests for no token (exit 3, no request sent), a refused token (exit 3), `--token` (exit 2) and both tokens configured (the Agent Token is sent) (CLI-01)
- [ ] 2.3 Implement the result types with JSON Schemas, `--json` on every command, diagnostics on standard error, the exit codes and structured errors; verify a test runs every command with `--json` against the fake API and validates standard output against its schema, and a table test covers exit codes 0 to 5 (CLI-03, CLI-04, CLI-05)
- [ ] 2.4 Implement the escaping of receipt text in human-readable output; verify tests with an ANSI escape sequence and with JSON-like text in a Merchant name (CLI-07)
- [ ] 2.5 Add a test that lists every command and option of the CLI, fails if one confirms, rejects, applies a Correction or reverses, and fails if one that reads or changes ReceiptLens is missing from the parity table of the `web-gui` design; verify it fails when a `receipts confirm` command, or a command not in the table, is added on purpose (CLI-02, CLI-14). Let the same test fail if a command that changes ReceiptLens has no `--dry-run` (CLI-16)

## 3. Commands

- [ ] 3.1 Implement `receipts ingest` for files and folders, with the hash lookup before each upload; verify tests for new files, an invalid file (exit 4), a folder with a text file and a subfolder (text file `skipped`, subfolder not read), a Duplicate made by the server, a repeated run (all `existing`, no upload sent) and a renamed file (CLI-08, CLI-09)
- [ ] 3.2 Implement `--wait` and `--timeout`; verify tests for all Receipts decided (exit 0), one still `received` at the limit (exit 4, reported as `received`), and an `existing` file reported without waiting (CLI-13)
- [ ] 3.3 Implement `receipts review list` with `--reason`; verify tests for oldest-first order, all review reasons, the filter, an unknown reason (exit 2) and that no Reviewer identity is printed even when the API response is given one by mistake (CLI-10)
- [ ] 3.4 Implement `ledger export` with `--month`, `--format csv`, `--position` and `--output`; verify the CSV bytes are written as received, the Ledger Position is reported, `--format xlsx` exits 2, and two runs at the same position give the same bytes (CLI-06, CLI-11)
- [ ] 3.5 Document the commands, the setup of both tokens (an Agent gets its own Agent Token, never a Personal CLI Token) and the exit codes in the README; verify each documented example runs against the fake API as written
- [ ] 3.6 Implement `--dry-run` for `receipts ingest`; verify the fake API receives only hash lookups and no upload, and tests for a new file (`would_create`), an uploaded file (`existing`), a text file in a folder (`skipped`) and two files with the same bytes (CLI-16)

## 4. Integration

- [ ] 4.1 Once `application-api` and the core are running under `docker compose up`, run `receipts ingest` with `--wait` twice on a folder of five CORD `dev` images, then `receipts review list --json` and `ledger export`; verify the first run reports a decision for each, the second creates no Receipt, the actor of every upload is Agent with interface `cli` with an Agent Token and the Reviewer with a Personal CLI Token, a confirmation sent to the API with the Personal CLI Token is refused (REV-07, CLI-15), and the export's Ledger Position reproduces it (CLI-01, CLI-09, CLI-11, CLI-13)

## Workflow follow-up

- Archive this change after the core-flow change, so that the CLI requirements are archived with the requirements they cite.
