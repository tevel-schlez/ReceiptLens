# Tasks

Draft. Groups 1 and 2 are decisions and documents. Groups 3 to 6 are implementation and belong to M3. They need the decisions of group 1 and the `application-api` change. Until the API exists, tests run against a fake API server. Requirement IDs refer to [specs/agent-tools/spec.md](specs/agent-tools/spec.md), and the IDs of decisions to the [proposal](proposal.md#basis-of-each-requirement).

## 1. Decisions

- [x] 1.1 Get Roni's answers on R1 to R5, S1 and the CLI command names (Tevel; all approved on 2026-12-30); verify each answer is linked in the proposal and its Open decision line is removed or changed
- [ ] 1.2 Get the whole team's answers on W1 to W4 (Tevel; Roni and Shay approved them on 2026-12-30, Aviel has not answered, so they are provisional and this change is merged without that answer); verify each answer is linked in the proposal and its Open decision line is removed or changed
- [x] 1.3 Decide S2, whether `ingest_receipt` skips an uploaded image (Tevel, 2026-12-30: yes, as CLI-09); verify AGT-16 has no Open decision line
- [ ] 1.4 After W3 is approved and before group 3 starts, record the MCP server's language, folder and transport in ADR 16 or in a new ADR, with the alternatives and the condition for switching (Tevel with Shay, who owns ADR 16 and asked for this in PR #28 on 2026-12-30); verify the ADR index lists it as Accepted
- [ ] 1.5 Assign an owner to the `application-api` change at the start of M3 (whole team, W4); verify an issue names the owner and links the list in the design
- [x] 1.6 Review the reasons, alternatives and conditions for switching that the coding agent drafted in the design (Tevel, target 2026-12-30); verify each is confirmed or rewritten, and the line that says they are not reviewed is removed. Approved by Tevel on 2026-12-30, with changes. This settles no pending decision
- [ ] 1.7 Decide S3, what counts as incompatible, after ADR 12 question 3 is resolved and before task 4.4 (Tevel with Roni); verify AGT-25 states it with a scenario for a Receipt on which only another value changed
- [x] 1.8 Decide S4, whether an Agent can propose values for a Receipt without a successful Extraction (Tevel with Roni, 2026-12-30: no, until the core requirements define this); verify AGT-09 has a scenario for a Duplicate and for a failed Extraction

## 2. Follow-ups in other documents

This change edits only the glossary (task 2.1) and one row of the `cli` proposal, which now says "Agent Tools in MCP" and "Agent commands in the CLI". Roni approved both in PR #28. Task 2.7 was done in PR #27. Every other task is done by, or with, the owner of the document.

- [x] 2.1 Add the entry Agent Tool to the glossary, let *Proposed Correction* name one or more changes, and let *Correction* name the Expense Category beside a Field (Tevel with Roni, 2026-12-30); **required before this change is merged**, in the same pull request, as AGENTS.md asks; verify each entry has a status and a source
- [ ] 2.2 Update the core-flow requirements that R1 to R4 touch: LED-02 (`rejected`, R4), REV-03 (the Expense Category beside a Field, R2), REV-09 (status, several changes that give one Correction each, and an incompatible change; R1, R2 and S1) and LED-08 (Proposed Corrections that were not applied, R3), and the domain model, which describes a Correction as a change of one Field (R2) (Roni; the decisions are approved, the new wording is not written); verify `openspec validate receiptlens-core-flow --strict` passes
- [ ] 2.3 State in ING-01 that an Agent gets a copy without metadata while the stored image keeps its bytes (Roni asked for this text in PR #28 on 2026-12-30; it is added when W2 is approved by the whole team); verify AGT-13 and ING-01 agree
- [ ] 2.4 Update the `web-gui` change: GUI-09 shows several changes, the Expense Category and an incompatible change (R2, S1), and says how they are applied once ADR 12 question 3 is answered, GUI-06 lets a Reviewer change the Expense Category while the Receipt Needs Review (needed for parity with R2, and for a Receipt with `no_category`), and the parity table has the four Agent commands, with `post_to_ledger` as a report and not as posting (Roni); verify each command of the design has a row
- [x] 2.5 Confirm the CLI names `receipts get`, `receipts review propose`, `ledger posting-status` and `ledger query` with Roni (approved on 2026-12-30); verify the design uses the same names. The parity table follows in task 2.4
- [ ] 2.6 Update the core-flow proposal: US-A1 gets the priority Must, links AGT-12 to AGT-14 and drops "everything a Reviewer sees except people" if W1 is approved, `agent-tools` leaves the list of later changes, stories are added for upload, outcome and monthly totals, and the `cli` design ("Review Queue listing") gets the scope of W1 (Roni); verify the traceability table names the AGT requirements, and no document still calls the wider scope agreed
- [x] 2.7 Record the approved answer in ADR 12, question 9 (Tevel, 2026-12-30, 152d527 in PR #27); verify it no longer says that `post_to_ledger` is open. Question 3 stays open: this change does not answer it, and task 2.4 waits for it
- [ ] 2.8 Close the open point of ADR 14 about what an Agent reads, with a link to AGT-12 and AGT-13 (Roni, after W1 and W2); verify the link works
- [ ] 2.9 Add claims for AGT-01 to AGT-25 to `docs/verifiability.md`, and extend the LED-02 claim to every Receipt Status (Aviel); verify each ID has a verification method

## 3. Shared contracts and MCP server (M3)

- [ ] 3.1 Write the JSON Schemas of every input, result and error in the design; verify a test validates one example of each type, and refuses an input that a schema does not name (AGT-20)
- [ ] 3.2 Create the MCP server package with the six Agent Tools and their descriptions; verify a test checks that the tool list holds no name outside the six, checks the read-only marks, and checks that the description of `post_to_ledger` says it never posts (AGT-01, AGT-06, AGT-19)
- [ ] 3.3 Read the API address and the Agent Token; verify tests for no token, a refused token and only a Personal CLI Token configured (no request sent), and a test on the dependency list (AGT-02, AGT-04)
- [ ] 3.4 Return structured errors, and keep the server running after each; verify a table test covers every kind in the design, and that no error contains the token, a stack trace or a proposed text (AGT-21, AGT-23)
- [ ] 3.5 Decide the MCP library and its version, and the values of the output bounds in the design (Tevel); verify the design records them
- [ ] 3.6 Decide whether the application API limits how many uploads and Proposed Corrections one Agent sends (owner of `application-api`); verify that change states the answer
- [ ] 3.7 Decide whether `ingest_receipt` accepts only configured folders (Tevel, with the security review of M3); verify the design records the answer

## 4. Outcome and Proposed Corrections (M3)

- [ ] 4.1 Implement `post_to_ledger` in MCP and in the CLI; verify tests for every Receipt Status and an unknown `receipt_id`, each with the Ledger and the Receipt compared before and after (AGT-05, AGT-06, LED-02)
- [ ] 4.2 Implement the preview and storage of a Proposed Correction with several changes; verify every scenario of AGT-07 and AGT-08, including the Expense Category, that `dry_run` writes nothing, and that no model is called
- [ ] 4.3 Implement the status check, the version check and the repeated call; verify every scenario of AGT-09 and AGT-11, including a Duplicate and a failed Extraction
- [ ] 4.4 Validate a change again before it is applied, and refuse an incompatible one (after task 1.7); verify every scenario of AGT-25
- [ ] 4.5 Keep every Proposed Correction in the Receipt's history with its actor and interface; verify tests after a confirmation and a rejection, and for actor and interface with both kinds of token (AGT-03, AGT-05, AGT-10)

## 5. Reading and upload (M3)

- [ ] 5.1 Implement `get_receipt` with pages of Line Items; verify a test with a Receipt that holds a Reviewer's Correction, Proposed Correction and reason, and that searches the whole result for the account, the email address, the token name and the reason (AGT-12, AGT-22)
- [ ] 5.2 Implement the image on request; verify tests for a JPEG with GPS metadata (none in the copy, stored bytes unchanged), no request for the image, a deleted image and an image over the size limit (AGT-13, AGT-22)
- [ ] 5.3 Implement `list_review_queue` with the filter and pages; verify every scenario of AGT-14 and the page scenarios of AGT-22 and AGT-24
- [ ] 5.4 Implement `ingest_receipt`; verify every scenario of AGT-15 to AGT-17, and that the fake API receives no image in a dry-run
- [ ] 5.5 Implement `query_ledger`; verify every scenario of AGT-18
- [ ] 5.6 Test Receipts with printed instructions, JSON-like text and very long text; verify the text appears only in its own values and nothing changes (AGT-23)

## 6. Integration (M3)

- [ ] 6.1 Write the conformance test that runs each Agent Tool and its CLI command on the same state; verify it fails when one of them is changed on purpose (AGT-24)
- [ ] 6.2 Run the MCP server with an external Agent against the system under `docker compose up`: upload an image, read it, preview and store a Proposed Correction, and ask for the outcome; verify the Receipt is unchanged until a Reviewer acts in the GUI

## Workflow follow-up

- M3 writes the agent skill and the agent task suite of at least 20 tasks as separate work (T4).
- Archive this change after the core-flow and `cli` changes, so that the requirements it cites are archived first.
