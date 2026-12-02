# ReceiptLens Team Activity Journal

## Team task

Add one entry at the end of each work session, including meetings, pairing sessions, reviews, and demo preparation. Copy the entry template, replace the placeholders, and place the new entry above older entries.

## Writing guidelines

- Record the date, start and end times, attendees, absences, and session type.
- Under **Planned**, list what you intended to accomplish during the session.
- Under **Achieved**, record what actually happened. Mark unfinished items and explain why they remain open.
- Link to the relevant GitHub issues, pull requests, commits, and OpenSpec changes. Link architectural decisions to their ADRs when available.
- Under **Blockers / Decisions**, summarize anything that blocked progress and any decisions the team made.
- Give each **Next** task an owner and a target date. Start the next session by reviewing these tasks.

## Entry template

### YYYY-MM-DD — <Short session title>

| Field | Value |
| --- | --- |
| Date | YYYY-MM-DD |
| Start | HH:MM |
| End | HH:MM |
| Members | <Attendees> (absent: <names, if applicable>) |
| Type | <meeting / pairing / review / demo prep> |

#### Planned

- <What you intended to accomplish>

#### Achieved

- [x] <Completed task> (<link to PR, issue, commit, or spec change>)
- [ ] <Unfinished task> — not done: <reason>

#### Blockers / Decisions

- Decision: <What the team decided> (<link to ADR, if available>)
- Blocker: <What blocked progress>

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| <Specific next action> | <Name> | YYYY-MM-DD |

## Example entry — ReceiptLens scope review

### 2026-12-03 — Receipt processing scope review

| Field | Value |
| --- | --- |
| Date | 2026-12-03 |
| Start | 16:00 |
| End | 16:45 |
| Members | Dana, Noa, Amir (absent: Yossi) |
| Type | review |

#### Planned

- Review where ReceiptLens uses AI in its receipt processing flow.
- Agree on the maximum number of repair attempts before sending a receipt to human review.

#### Achieved

- [x] Agreed that the VLM extracts receipt fields and deterministic code checks the arithmetic. Updated the scope draft (<link to OpenSpec PR>).
- [ ] Finalize the repair limit — not done: the team still needs to agree on the token budget.

#### Blockers / Decisions

- Decision: A receipt is routed to human review if arithmetic validation still fails after the allowed repair attempts (<link to ADR>).
- Blocker: The maximum number of repair attempts is pending a token budget decision.

#### Next

| Task | Owner | Target date |
| --- | --- | --- |
| Propose a token budget and a maximum number of repair attempts | Amir | 2026-12-05 |
| Add the human review scenario to the OpenSpec draft | Dana | 2026-12-05 |


## Official Jorunal 