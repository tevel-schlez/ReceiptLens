# ReceiptLens M1, Issue #2: Claude Code conversation, 2026-12-04 to 2026-12-05

Tevel Schlezinger's Claude Code sessions for [Issue #2](https://github.com/tevel-schlez/ReceiptLens/issues/2) (Architecture & Decisions): the three standalone ADRs, through the creation of [PR #7](https://github.com/tevel-schlez/ReceiptLens/pull/7) and the final journal update. Times are local (UTC+2), as in [docs/journal.md](../docs/journal.md).

**Sources.** All three sessions ran in one Claude Code conversation. Most of this file is the text of the `/export` files made at the time, unchanged. Two parts that no export contained were recovered from the local raw transcript and are marked **Reconstructed** (between `BEGIN RECONSTRUCTED` and `END RECONSTRUCTED` comments). Overlap between exports appears once.

| Section | Source |
| --- | --- |
| [1. Asynchronous Receipt Processing ADR](#1-asynchronous-receipt-processing-adr) | `/export` file `history/2026-12-04-tevel-issue2.md`, then a reconstructed final check |
| [2. Shared Extractor Interface ADR](#2-shared-extractor-interface-adr) | Reconstructed opening (before the conversation was compacted), then `/export` file `history/2026-12-05-tevel-issue2-full.md` |
| [3. Event-Sourced Ledger ADR](#3-event-sourced-ledger-adr) | `/export` file `history/2026-12-05-tevel-issue2-full.md` |

**Left out:** the model's internal reasoning, system reminders, file-attachment and IDE metadata in reconstructed parts, and the automatic summary Claude Code wrote when it compacted the conversation. In `/export` text, long tool output is already shortened by the export (for example `… +20 lines`).

---

## 1. Asynchronous Receipt Processing ADR

2026-12-04, 19:19 – 23:14 (journal times). [Journal entry](../docs/journal.md#2026-12-04--draft-asynchronous-receipt-processing-adr).

> A first attempt at 19:14 sent the same opening prompt in a separate Claude Code session, which ended at once with the error "Credit balance is too low". No work was done in it; the prompt was sent again at 19:19, below.


❯ <ide_opened_file>The user opened the file /home/tevel/projects/software-engin
  eering-with-llms/llms-project/history/2026-12-02-shay-issue3.md in the IDE.
  This may or may not be related to the current task.</ide_opened_file>

❯ @docs/adr/asynchronous-receipt-processing.md @docs/journal.md
  I am Tevel Schlezinger, working on ReceiptLens Milestone 1, Issue #2
  (Architecture & Decisions). ReceiptLens turns uploaded receipt images into
  expense records. A receipt is accepted first, then processed in the
  background before the system decides whether to post it or send it for
  review.

  The goal of this session is to draft the Asynchronous Receipt Processing
  ADR in the existing file I attached. This is an architecture documentation
  task for M1.

  1. Open a session entry in docs/journal.md

  Follow the existing journal template. Add the entry above the previous
  session entries.

  Title: 2026-12-04 — Draft asynchronous receipt processing ADR
  Date: 2026-12-04
  Start: <local start time>
  End: leave blank until the session ends
  Members: Tevel Schlezinger (individual session)
  Type: Architecture design

  Under Planned, include these goals:
  - Review the ingestion requirements and existing architecture notes.
  - Define what must be saved before the API acknowledges a receipt upload.
  - Document how the API hands off work to the worker and how the system
    handles worker crashes and repeated job delivery.
  - Compare the queue alternatives and draft the standalone async ADR.

  Leave Achieved, Blockers / Decisions, and Next blank for now. Show me
  the journal entry you added.
  ⎿  Read docs/adr/asynchronous-receipt-processing.md (1 line)
  ⎿  Read docs/journal.md (219 lines)

  Ran 1 shell command (ctrl+o to expand)

● Update(docs/journal.md)
  ⎿  Added 23 lines
       82 
       83  ## Official Jorunal
       84 
       85 +### 2026-12-04 — Draft asynchronous receipt processing ADR    
       86 +                                                              
       87 +| Field | Value |                                             
       88 +| --- | --- |                                                 
       89 +| Date | 2026-12-04 |                                         
       90 +| Start | 19:19 |                                             
       91 +| End | |                                                     
       92 +| Members | Tevel Schlezinger (individual session) |          
       93 +| Type | Architecture design |                                
       94 +                                                              
       95 +#### Planned                                                  
       96 +                                                              
       97 +- Review the ingestion requirements and existing architecture 
          +notes.                                                        
       98 +- Define what must be saved before the API acknowledges a rece
          +ipt upload.                                                   
       99 +- Document how the API hands off work to the worker and how th
          +e system handles worker crashes and repeated job delivery.    
      100 +- Compare the queue alternatives and draft the standalone asyn
          +c ADR.                                                        
      101 +                                                              
      102 +#### Achieved                                                 
      103 +                                                              
      104 +#### Blockers / Decisions                                     
      105 +                                                              
      106 +#### Next                                                     
      107 +                                                              
      108  ### 2026-12-02 - Create initial template for Milestone1, and c
           reate issues
      109  | Field | Value |
      110  | --- | --- |

● I added the session entry to docs/journal.md (docs/journal.md#L85), directly
  under the ## Official Jorunal heading and above the older entries:

  ### 2026-12-04 — Draft asynchronous receipt processing ADR

  | Field | Value |
  | --- | --- |
  | Date | 2026-12-04 |
  | Start | 19:19 |
  | End | |
  | Members | Tevel Schlezinger (individual session) |
  | Type | Architecture design |

  #### Planned

  - Review the ingestion requirements and existing architecture notes.
  - Define what must be saved before the API acknowledges a receipt upload.
  - Document how the API hands off work to the worker and how the system handles
  worker crashes and repeated job delivery.
  - Compare the queue alternatives and draft the standalone async ADR.

  #### Achieved

  #### Blockers / Decisions

  #### Next

  - Start time: 19:19 is your machine's local time when I added the entry.
  - Entry order: The three older entries in that section run oldest to newest.
    Putting the new one on top follows the template rule ("place the new entry
    above older entries"), but the section now has mixed ordering. You may want
    to reverse the three older entries so the newest is first throughout.

  docs/adr/asynchronous-receipt-processing.md is still empty.

❯ my session needs to be at the end of the document, move the block you wrote
  to line  243

● Update(docs/journal.md)
  ⎿  Rejected update to docs/journal.md

● Update(docs/journal.md)
  ⎿  Rejected update to docs/journal.md

❯ my session needs to be at the end of the document, move the block you wrote
  to line  243

● Both of my edits were rejected, so nothing in the file changed. I'll check
  what the file looks like now before trying again.

  Read 1 file (ctrl+o to expand)

● The file hasn't changed and still ends at line 242, so line 243 is the end of
  the document. I'll append the block there first.

● Update(docs/journal.md)
  ⎿  Added 24 lines, removed 1 line
      239  | Address the OpenSpec review findings and align the requireme
           nts with the agreed decisions | Roni Ostrovsky | 2026-12-06 |
      240  | Update the domain model and glossary to reflect the agreed t
           erminology and lifecycle | Shay Hahiashvili | 2026-12-06 |
      241  | Draft the asynchronous processing ADR and review its overlap
            with the proposed ADRs in PR #6 | Tevel Schlezinger | 2026-12
           -06 |
      242 -| Re-review PR #6 and merge once the outstanding comments are 
          -resolved | Tevel Schlezinger | 2026-12-07 |                   
          \ No newline at end of file
      242 +| Re-review PR #6 and merge once the outstanding comments are 
          +resolved | Tevel Schlezinger | 2026-12-07 |                   
      243 +                                                              
      244 +### 2026-12-04 — Draft asynchronous receipt processing ADR    
      245 +                                                              
      246 +| Field | Value |                                             
      247 +| --- | --- |                                                 
      248 +| Date | 2026-12-04 |                                         
      249 +| Start | 19:19 |                                             
      250 +| End | |                                                     
      251 +| Members | Tevel Schlezinger (individual session) |          
      252 +| Type | Architecture design |                                
      253 +                                                              
      254 +#### Planned                                                  
      255 +                                                              
      256 +- Review the ingestion requirements and existing architecture 
          +notes.                                                        
      257 +- Define what must be saved before the API acknowledges a rece
          +ipt upload.                                                   
      258 +- Document how the API hands off work to the worker and how th
          +e system handles worker crashes and repeated job delivery.    
      259 +- Compare the queue alternatives and draft the standalone asyn
          +c ADR.                                                        
      260 +                                                              
      261 +#### Achieved                                                 
      262 +                                                              
      263 +#### Blockers / Decisions                                     
      264 +                                                              
      265 +#### Next                                                     
          \ No newline at end of file

● Next I'll remove the original copy from the top of the section.

● Update(docs/journal.md)
  ⎿  Removed 23 lines
       82 
       83  ## Official Jorunal
       84 
       85 -### 2026-12-04 — Draft asynchronous receipt processing ADR    
       86 -                                                              
       87 -| Field | Value |                                             
       88 -| --- | --- |                                                 
       89 -| Date | 2026-12-04 |                                         
       90 -| Start | 19:19 |                                             
       91 -| End | |                                                     
       92 -| Members | Tevel Schlezinger (individual session) |          
       93 -| Type | Architecture design |                                
       94 -                                                              
       95 -#### Planned                                                  
       96 -                                                              
       97 -- Review the ingestion requirements and existing architecture 
          -notes.                                                        
       98 -- Define what must be saved before the API acknowledges a rece
          -ipt upload.                                                   
       99 -- Document how the API hands off work to the worker and how th
          -e system handles worker crashes and repeated job delivery.    
      100 -- Compare the queue alternatives and draft the standalone asyn
          -c ADR.                                                        
      101 -                                                              
      102 -#### Achieved                                                 
      103 -                                                              
      104 -#### Blockers / Decisions                                     
      105 -                                                              
      106 -#### Next                                                     
      107 -                                                              
       85  ### 2026-12-02 - Create initial template for Milestone1, and c
           reate issues
       86  | Field | Value |
       87  | --- | --- |

● I moved the 2026-12-04 session entry to the end of docs/journal.md
  (docs/journal.md#L244), after the 2026-12-03 entry, and deleted the copy at
  the top of the Official Journal section. Line 243 is the blank line that
  separates the two entries, so the heading starts on line 244. The entry's
  content is the same as before, and End, Achieved, Blockers / Decisions and
  Next are still blank.

  Your earlier edits: your first request ran as two edits at once, and both were
  rejected, so nothing changed then. I ran them again one after the other.

  Memory: the template says to put new entries at the top, but your team adds
  them at the end. I can save that as a memory so future sessions append by
  default. Just say if you want it.

❯ Before planning the async ADR, read the P1 — ReceiptLens section of
  the official course project brief:
  https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md

  Focus on the receipt processing flow, the boundary between AI extraction
  and deterministic validation, and the automatic posting and human review
  outcomes.

  Then read our repository's relevant OpenSpec specs, domain model,
  glossary, and existing ADRs. Use PR #6 for the team's preliminary design:
  https://github.com/tevel-schlez/ReceiptLens/pull/6

  In your ADR outline, distinguish:
  - What the course brief specifies about asynchronous processing.
  - What our team has already agreed or documented as proposed.
  - What this ADR proposes, including the database-backed queue and
    saving the Receipt and ProcessingJob in the same transaction.

  If the sources disagree or a link is inaccessible, tell me explicitly.

● I'll start by reading the course brief, PR #6, and the repo docs.

  Read 3 files, ran 2 shell commands (ctrl+o to expand)

● The course brief is readable, and the two ADR files already on this branch are
  empty. Next I'll read the PR #6 files from its branch.

  Read 3 files, ran 2 shell commands (ctrl+o to expand)

● Now our merged domain model and glossary, searching for anything about jobs,
  queues, workers or acknowledgement.

  Searched for 1 pattern, read 1 file, ran 2 shell commands (ctrl+o to expand)

● I read all the sources. None were inaccessible, but several disagree or leave
  gaps; I list those after the outline.

  What I read

  - Course brief, P1 section: read in full through the GitHub API.
  - PR #6: still open. Its branch roni/specs was last updated 2026-12-04 15:33.
    I read m1-decisions.md, design.md, proposal.md, tasks.md and the specs for
    ingestion, extraction, repair, posting policy and ledger.
  - Our branch: domain-model.md and glossary.md, both merged from PR #5.
  - Empty files: docs/adr/event-sourced-ledger.md,
    docs/adr/shared-extractor-interface.md and docs/verifiability.md have no
    content. openspec/ on main is also empty, so every requirement ID below
    (ING-03, LED-04 and so on) exists only in PR #6.

  ADR outline: Asynchronous Receipt Processing

  1. Context: what the course brief specifies

  - Pipeline: "Async pipeline: upload → object store → job queue → VLM
    extraction worker → validator → auto-post or human review queue."
  - Deployable units (§1.3): the API (with an OpenAPI contract), the AI
    component or worker, persistence and the GUI are separate. The domain core
    has no import of an LLM SDK.
  - Retries: "defined retry, fallback and degradation behaviour" at the model
    boundary (§1.1).
  - CLI (§1.4): the CLI is "idempotent where possible" and has --dry-run on
    every mutation. The interface examples include receipts ingest
    ./photos/*.jpg --json and ingest_receipt.
  - Load and thresholds: M4 measures "throughput and cost for 1,000 receipts",
    and latency thresholds are set in M1.
  - What the brief does not say: what must be saved before the upload is
    acknowledged, how work is handed off, how deliveries behave, how worker
    crashes are handled, or which queue technology to use. These are the
    decisions this ADR makes.

  2. Context: what the team has agreed or proposed

  Merged on main (PR #5):
  - received covers Extraction, Repair Attempts, Arithmetic Validation and the
    Ledger write (domain-model §3).
  - INV-9: the status change and the posting entry are written in one
    transaction. INV-7: at most one active posting per Receipt. Running posting
    again is safe because of INV-7.
  - Q4 (proposed): Duplicates are detected with a SHA-256 hash of the image
    bytes, decided in #2.
  - The glossary has no term for a job or a queue.

  Proposed in PR #6 (not yet accepted):
  - ING-03: the upload returns only after the image is stored and the job is
    queued, and does not wait for Extraction. If either step fails, it returns a
    structured error and creates no Receipt.
  - ING-04: if a job is delivered twice, the Receipt still has at most one
    active posting.
  - ING-05: the SHA-256 Duplicate check runs at upload.
  - LED-04: a failed posting write is retried up to a configured number of
    times.
  - design.md: the worker produces results and the domain core decides. Letting
    the worker post directly was rejected.
  - ADR 11 (Pending) covers the event store, queue and object store. Its
    starting suggestion is "Postgres for events and queue, if load allows". ADR
    16 (stack) is also Pending.
  - Tasks 5.3 and 5.4: implement the queue and hand-off, and add the services to
    compose.yaml.

  3. Decision: what this ADR proposes

  1. Save before acknowledging:
  - Write the image bytes to the object store first, under a key derived from
    the receipt id or content hash.
  - Then, in one database transaction, insert the Receipt (received, with its
    content hash and Duplicate reference) and its ProcessingJob.
  - Return 202 with the receipt id only after the transaction commits.
  - If the database write fails, no Receipt exists and the stored image is an
    orphan for later cleanup.

  2. Database-backed queue:
  - The job is a row in the same database. Workers claim jobs with SELECT … FOR
    UPDATE SKIP LOCKED, which takes a lease with an expiry time.
  - There is no separate broker. The queue is part of the persistence unit the
    brief already requires.

  3. Worker crashes:
  - If a lease expires, the job can be claimed again.
  - Each job has a delivery attempt count and a maximum. When the maximum is
    reached, the Receipt becomes needs_review with reason extraction_failed, so
    it never stays received forever.

  4. Repeated delivery:
  - Each step is safe to repeat. INV-7 is backed by a database constraint, so a
    second delivery cannot create a second posting.
  - Extractions are recorded per delivery attempt, so the token cost of a
    redelivery is visible.

  5. Keep the limits separate:
  - Job delivery attempts, the LED-04 posting retries and the Repair Limit are
    three different counters.

  4. Alternatives

  ┌─────────────────────┬───────────────────────────────────────────────────┐
  │       Option        │            Reason it is not preferred             │
  ├─────────────────────┼───────────────────────────────────────────────────┤
  │ Redis with RQ or    │ Adds a deployable unit, and saving the Receipt    │
  │ Celery              │ and enqueuing the job are not atomic, so it needs │
  │                     │  an outbox.                                       │
  ├─────────────────────┼───────────────────────────────────────────────────┤
  │ RabbitMQ or a cloud │ Same problem with atomicity, and it adds          │
  │  queue              │ operational weight beyond what a 1,000-receipt    │
  │                     │ load needs.                                       │
  ├─────────────────────┼───────────────────────────────────────────────────┤
  │ Processing inside   │ Breaks the brief's separate worker unit, and jobs │
  │ the API process     │  are lost when the process crashes.               │
  ├─────────────────────┼───────────────────────────────────────────────────┤
  │ Synchronous         │ Contradicts the brief's async pipeline and        │
  │ processing          │ ING-03.                                           │
  └─────────────────────┴───────────────────────────────────────────────────┘

  5. Consequences

  - Benefits: the upload is atomic, there is one fewer service, and the job
    state can be queried with SQL.
  - Costs: polling load on the database, no fan-out, an orphan-image cleanup
    job, and a throughput ceiling that M4 must measure.

  6. Open points

  Listed under item 6 of the disagreements below.

  Disagreements and gaps

  1. ING-03 assumes a queue separate from the database. Its scenario "image is
     stored but the job cannot be queued" describes a broker that can fail on
     its own. Under this ADR, the Receipt and the ProcessingJob commit together,
     so that failure becomes "database unavailable", and the only partial state
     left is an orphan image. The intent of ING-03 still holds, but Roni will
     need to reword the scenario.
  2. Exhausted retries leave a Receipt stuck. LED-04 says that when every
     posting run fails, the Receipt stays in its previous status (received).
     Nothing in the merged docs or PR #6 says what happens when the worker
     itself keeps failing. I propose needs_review with extraction_failed, but
     that changes the lifecycle and needs Shay (domain model) and Roni (specs)
     to agree.
  3. ADR 11 in PR #6 overlaps with this ADR. ADR 11 covers the event store,
     queue and object store together. This ADR takes over the queue and hand-off
     part. That should be recorded in m1-decisions.md (task 1.7) so the two
     documents don't disagree.
  4. ProcessingJob is not in the glossary. AGENTS.md requires proposing a
     glossary entry in the same PR. There are also two wording traps:
     - The glossary lists "transaction" under Avoid for Ledger Entry, so the ADR
       must always say "database transaction".
     - "Retry" alone is under Avoid for Repair Attempt, so job redelivery should
       be called a "delivery attempt".
  5. Validation is in a different place in the brief. The brief puts "validator"
     as a step after the worker. PR #6 runs Arithmetic Validation inside the
     worker and has the domain core decide. This is not a conflict, but the ADR
     should say which unit runs which step.
  6. Still open:
     - Values for the lease expiry and the maximum number of delivery attempts.
     - Whether a Duplicate is still processed or goes straight to Needs Review.
     - The final queue choice, which depends on ADR 16 (stack). Postgres is
       assumed.

  Should I write this into docs/adr/asynchronous-receipt-processing.md? If so,
  tell me which ADR format to use: the one in m1-decisions.md or a standard
  Context / Decision / Alternatives / Consequences layout.

❯ Yes, write it using the standard ADR format

  Ran 1 shell command (ctrl+o to expand)

● The glossary defines extraction_failed as "no output (error or timeout)",
  which fits a job whose delivery attempts all fail. I'll use that reason rather
  than invent a new one. Writing the ADR now.

● Write(docs/adr/asynchronous-receipt-processing.md)
  ⎿  Wrote 204 lines to docs/adr/asynchronous-receipt-processing.md
      1 # ADR: Asynchronous Receipt Processing
      2
      3 | Field | Value |
      4 | --- | --- |
      5 | Status | Proposed |
      6 | Date | 2026-12-04 |
      7 | Author | Tevel Schlezinger ([#2](https://github.com/tevel-schle
        z/ReceiptLens/issues/2)) |
      8 | Deciders | Whole team |
      9 | Related | [domain-model.md](../domain-model.md) (§3, INV-7, INV
     … +196 lines (~13 KB) (ctrl+o to expand)

● I wrote the ADR to docs/adr/asynchronous-receipt-processing.md with status
  Proposed. Its Context keeps three things apart: what the course brief
  specifies, what is merged on main, and what PR #6 only proposes.

  The design works like this:

  - Before acknowledging an upload: the API writes the image to the object store
    first. It then inserts the Receipt and its ProcessingJob in one database
    transaction and returns 202 after the commit. A failed write leaves no
    Receipt; the worst case is a leftover image that a cleanup task removes.
  - Hand-off and crashes: the queue is a processing_jobs table in the same
    Postgres database. Workers claim jobs with FOR UPDATE SKIP LOCKED and hold a
    lease. If a worker crashes, the lease expires and another worker picks the
    job up.
  - Repeated delivery: the final write only goes through if the Receipt is still
    received, so a second delivery can't create a second posting.
  - Jobs that keep failing: after 3 delivery attempts the Receipt goes to Needs
    Review with the existing reason extraction_failed, so no Receipt stays
    received forever. Model output that fails the schema or the arithmetic
    counts as a normal outcome, not a job failure.
  - Starting values: a 5-minute lease and 3 delivery attempts. Both are marked
    to tune on dev.

  Some of this affects other people's work, so they will need to agree:

  - Roni (PR #6): the ING-03 scenario "the image is stored but the job cannot be
    queued" needs rewording, and LED-04 needs a new end state.
  - Shay (domain model): §3 needs a new transition, received → needs_review for
    a job whose attempts all failed.
  - ADR 11 in m1-decisions.md: this ADR takes over its queue part.
  - Glossary: I proposed entries for ProcessingJob and delivery attempt at the
    end of the ADR. Per AGENTS.md they belong in the glossary in the same PR,
    but I haven't edited glossary.md.

  Nothing is committed. The journal entry's Achieved, Blockers / Decisions, Next
  and End time are still blank. I can fill those in, and add the glossary
  entries, when you're ready to close the session.

❯ Update the ReceiptLens async ADR and align the relevant OpenSpec,
  domain model, and glossary sections with the decisions below.
  Treat only decisions explicitly confirmed by the team as Accepted.
  Keep numeric settings as starting values pending dev measurements.

  1. Use a PostgreSQL-backed ProcessingJob queue and a separate worker.
     Store the original image first. For receipts that require processing,
     commit the Receipt and its job together before acknowledging the upload.
     Run deterministic validation inside the worker process. Keep the
     posting decision and persistence in the application layer.
  2. For exact-byte SHA-256 duplicates, create a new Receipt linked to the
     original and set it to needs_review with reason duplicate. Return its
     actual status. Skip extraction and do not create a ProcessingJob.
     Handle concurrent identical uploads consistently. Defer upload
     idempotency keys and matching different photos of the same receipt.
  3. Make job claims and retry limits safe across worker crashes. Check that
     the worker still owns the current claim before it can save the final
     result or update the job. Once the job-attempt limit is exhausted, use
     processing_failed for technical processing failures and preserve the
     underlying error. Keep extraction_failed for actual extraction failures.
  4. Enforce one shared per-receipt budget for Blind Extractions and
     feedback-guided Repair Attempts. The initial extraction is outside
     this budget. Persist the consumed attempts across job redelivery.
     Keep job delivery attempts and ledger write retries separate.

  Align the documents:
  - OpenSpec: update ingestion and duplicate scenarios, the repair budget,
    and the behavior after failed ledger writes and exhausted job attempts.
    Add observable Given/When/Then scenarios for the changed behavior.
  - Domain model: update the receipt lifecycle for immediate duplicate
    review and terminal processing failures. Keep ProcessingJob as an
    infrastructure concept and preserve the single-active-posting invariant.
  - Glossary: align Duplicate, Needs Review, Repair Limit, and the review
    reasons. Define ProcessingJob and Delivery Attempt as technical terms.
  - ADRs: link the async decision from ADR 11 and align the PostgreSQL
    choice with ADR 16. Replace machine-local VS Code URLs with relative links.

  Keep database implementation details in the ADR and observable guarantees
  in OpenSpec. Leave unrelated proposed decisions, such as provisional
  posting and per-item categorization, outside this change. Show me the
  diff by file and report any remaining inconsistencies before committing.
● The OpenSpec specs and m1-decisions.md exist only on PR #6's branch, so I need
  to check how that branch relates to ours before editing.

  Ran 3 shell commands (ctrl+o to expand)

● Two things need your decision before I edit anything: the OpenSpec specs,
  m1-decisions.md (ADRs 11 and 16) and Roni's 23 glossary entries exist only on
  roni/specs (PR #6), and merging that branch gives one conflict in
  docs/journal.md. I found no machine-local VS Code URLs on either branch, so if
  you saw some, such as in a PR comment, please point me to them. · summary

● Answered Claude's questions:
  ⎿  · The OpenSpec specs and m1-decisions.md (ADR 11, ADR 16) exist only on
     Roni's PR #6 branch (roni/specs). How should I get them onto a branch I can
     edit? → Merge PR #6 into mine (Recommended)
     · You said to mark only team-confirmed decisions as Accepted. Have the four
     decisions in your message (Postgres queue, duplicate handling, claim
     ownership and processing_failed, shared repair budget) been confirmed by
     the team? → All four are confirmed

● I'll merge PR #6 into this branch. First I'll set my uncommitted ADR and
  journal edits aside so the merge starts from a clean tree.

  Searched for 1 pattern, read 1 file, ran 1 shell command (ctrl+o to expand)

● The only conflict is in the journal, where both branches added entries, so I'm
  keeping all of them in date order, with Roni's 2026-12-04 entry after your
  2026-12-03 one. · summary

  Ran 2 shell commands (ctrl+o to expand)
  ⎿  7 skills available

● The journal now reads cleanly. Next I'll commit the merge, then bring back my
  stashed edits.

  Ran 1 shell command (ctrl+o to expand)

● Restoring the stash hit the same journal overlap, which I expected. I'll take
  the merged journal and append your session entry exactly as it was in the
  stash, since you may have edited it.

  Ran 1 shell command (ctrl+o to expand)

● All my uncommitted edits are back. Now I'll read the remaining sections I need
  to change, starting with the repair and ledger specs.

  Read 2 files, ran 2 shell commands (ctrl+o to expand)

● Next, the glossary entries I need to change, including the ones Roni proposed.

  Read 1 file, ran 1 shell command (ctrl+o to expand)

● I have everything I need. I'll start with the ADR, rewritten around the four
  confirmed decisions and marked Accepted.

● Write(docs/adr/asynchronous-receipt-processing.md)
  ⎿  Added 156 lines, removed 113 lines
       2 
       3  | Field | Value |
       4  | --- | --- |
       5 -| Status | Proposed |                                          
       5 +| Status | Accepted |                                          
       6  | Date | 2026-12-04 |
       7  | Author | Tevel Schlezinger ([#2](https://github.com/tevel-sch
          lez/ReceiptLens/issues/2)) |
       8  | Deciders | Whole team |
       9 -| Related | [domain-model.md](../domain-model.md) (§3, INV-7, I
         -NV-9), [glossary.md](../glossary.md), [PR #6](https://github.co
         -m/tevel-schlez/ReceiptLens/pull/6) (ING-01 to ING-05, LED-04, `
         -design.md`, ADR 11 and ADR 16 in `m1-decisions.md`) |          
       9 +| Supersedes | The queue and upload hand-off part of ADR 11 in 
         +[m1-decisions.md](m1-decisions.md#adrs-9-16-pending). ADR 11 ke
         +eps the event store and the object store. |                    
      10 +| Constrains | ADR 16 (stack): the database is PostgreSQL. |   
      11 +| Related | [domain-model.md](../domain-model.md) (§3, INV-7, I
         +NV-9), [glossary.md](../glossary.md), OpenSpec change [receiptl
         +ens-core-flow](../../openspec/changes/receiptlens-core-flow/) (
         +ING-01 to ING-06, REP-02, LED-04) |                            
      12 
      11 -Terms follow [glossary.md](../glossary.md). **ProcessingJob** a
         -nd **delivery attempt** are new terms, proposed in [Glossary pr
         -oposal](#glossary-proposal). In this ADR, "database transaction
         -" always means a database transaction. It never means a Ledger 
         -Entry.                                                         
      13 +Terms follow [glossary.md](../glossary.md). **ProcessingJob** a
         +nd **Delivery Attempt** are technical terms defined there. In t
         +his ADR, "database transaction" always means a PostgreSQL trans
         +action, never a Ledger Entry.                                  
      14 
      15 +This ADR holds the database design. The OpenSpec specs state on
         +ly the observable guarantees.                                  
      16 +                                                               
      17 +**Numbers:** every numeric setting here is a starting value, to
         + be tuned on `dev` together with the latency threshold (ADR 7).
         + The table is in [Starting values](#starting-values).          
      18 +                                                               
      19  ## Context
      20 
      21  ### What the course brief specifies
     ...
       25  - **Pipeline:** "Async pipeline: upload → object store → job q
           ueue → VLM extraction worker → validator → auto-post or human
           review queue."
       26  - **Deployable units (§1.3):** `docker compose up` starts sepa
           rate units for the API (with an OpenAPI contract), the AI comp
           onent or worker, persistence and the GUI. The domain core has
           no import dependency on any LLM SDK.
       27  - **Model boundary (§1.1):** model calls have "defined retry,
           fallback and degradation behaviour".
       22 -- **Interfaces (§1.4):** the CLI is "idempotent where possible
          -", and mutations support `--dry-run`. The P1 examples include 
          -`receipts ingest ./photos/*.jpg --json` and the agent tool `in
          -gest_receipt`.                                                
       23 -- **Measurement:** latency thresholds are drafted in M1 (§1.2)
          -. M4 measures "throughput and cost for 1,000 receipts".       
       28 +- **Interfaces (§1.4):** the CLI is "idempotent where possible
          +". The P1 examples include `receipts ingest ./photos/*.jpg --j
          +son` and the agent tool `ingest_receipt`.                     
       29 +- **Measurement:** latency thresholds are drafted in M1 (§1.2)
          +. M4 measures "throughput and cost for 1,000 receipts". The ho
          +ok measures what the Repair Loop buys against what it costs in
          + tokens.                                                      
       30 
       25 -The brief does **not** say what must be saved before an upload
          - is acknowledged, how the API hands work to the worker, how wo
          -rker crashes are handled, how often a job may be delivered, or
          - which queue technology to use. This ADR decides those points.
       31 +The brief does **not** say what is saved before an upload is a
          +cknowledged, how work reaches the worker, how worker crashes a
          +re handled, or which queue technology to use.                 
       32 
       27 -### What the team has agreed or proposed                      
       33 +### What the team documents said before this decision         
       34 
       29 -**Merged on `main` (PR #5, domain model and glossary):**      
       35 +- **Domain model (merged, PR #5):** a Receipt is `received` du
          +ring Extraction, Repair Attempts, Arithmetic Validation and th
          +e Ledger write (§3). INV-9 writes the status change and the po
          +sting Ledger Entry together. INV-7 allows at most one active p
          +osting. Q4 proposed hashing the image bytes for Duplicate dete
          +ction.                                                        
       36 +- **Preliminary specs (PR #6):**                              
       37 +  - ING-03 returned only after the image was stored and a job 
          +was queued.                                                   
       38 +  - ING-04 required at most one active posting after a repeate
          +d delivery.                                                   
       39 +  - ING-05 marked a Duplicate at upload, but the Duplicate was
          + still processed.                                             
       40 +  - REP-02 had separate limits for Blind Extractions and Repai
          +r Attempts.                                                   
       41 +  - LED-04 left a Receipt `received` when every posting run fa
          +iled.                                                         
       42 +  - ADR 11 (Pending) suggested "Postgres for events and queue,
          + if load allows".                                             
       43 
       31 -- A Receipt is `received` while Extraction, Repair Attempts, A
          -rithmetic Validation and the Ledger write happen (domain-model
          - §3).                                                         
       32 -- **INV-9:** the Receipt Status change and the posting Ledger 
          -Entry are written in one database transaction, both or neither
          -.                                                             
       33 -- **INV-7:** at most one active `posting` Ledger Entry per Rec
          -eipt. Running posting again is therefore safe.                
       34 -- A Duplicate is a Receipt whose SHA-256 content hash matches 
          -an earlier Receipt. It Needs Review with reason `duplicate`. H
          -ashing the image bytes is proposed in Q4, to be decided in #2.
       35 -- The review reason `extraction_failed` means "no output (erro
          -r or timeout)".                                               
       36 -- The glossary has no term for a job or a queue.              
       37 -                                                              
       38 -**Proposed in PR #6 (open, not yet accepted by the team):**   
       39 -                                                              
       40 -- **ING-03 Upload hand-off:** the upload returns only after th
          -e image is stored and a processing job is queued. It does not 
          -wait for Extraction. If storing or queuing fails, the system r
          -eturns a structured error and creates no Receipt.             
       41 -- **ING-04 Processing is safe to repeat:** a job delivered twi
          -ce leaves at most one active posting.                         
       42 -- **ING-05 Duplicate detection:** SHA-256 of the image bytes, 
          -computed at upload.                                           
       43 -- **LED-04 Ledger write errors:** a failed posting write is ru
          -n again up to a configured number of times. If every run fails
          -, the Receipt keeps its previous status.                      
       44 -- **`design.md`:** the worker produces results and the domain 
          -core decides. Letting the worker post directly was rejected.  
       45 -- **ADR 11 (Pending):** event store, queue and object store, w
          -ith the starting suggestion "Postgres for events and queue, if
          - load allows". **ADR 16 (Pending):** the stack.               
       46 -                                                              
       44  ### Forces
       45 
       49 -- An acknowledged upload must never be lost, and a failed uplo
          -ad must leave no Receipt behind (ING-03).                     
       46 +- An acknowledged upload must never be lost, and a failed uplo
          +ad must leave no Receipt behind.                              
       47  - The object store and the database cannot share a database tr
           ansaction.
       51 -- Model calls are slow and can fail. A worker can crash while 
          -a job is running.                                             
       52 -- Every queue that is not part of the database delivers a job 
          -**at least once**, so the same job can arrive twice (ING-04). 
       53 -- The expected load is small: the M4 measurement is 1,000 rece
          -ipts.                                                         
       54 -- The team is four students, and every added service has to ru
          -n under `docker compose up` and in CI.                        
       48 +- Model calls are slow and cost tokens. A worker can stop at a
          +ny point, including during a model call.                      
       49 +- A lease-based queue can deliver the same ProcessingJob more 
          +than once, and two workers can briefly both believe they own i
          +t.                                                            
       50 +- Two identical uploads can arrive at the same moment.        
       51 +- The expected load is small: the M4 measurement is 1,000 rece
          +ipts. The team is four students, and every service has to run 
          +under `docker compose up` and in CI.                          
       52 
       53  ## Decision
       54 
       58 -### 1. What is saved before the upload is acknowledged        
       55 +### 1. Units and responsibilities                             
       56 
       60 -The API handles an upload in this order:                      
       57 +| Unit | Does | Never does |                                  
       58 +| --- | --- | --- |                                           
       59 +| API | Validates the upload, stores the image, creates the Re
          +ceipt and, if needed, its ProcessingJob | Calls a model |     
       60 +| Worker (separate deployable unit) | Claims ProcessingJobs. R
          +uns Extraction, schema validation, normalisation, Arithmetic V
          +alidation, the Repair Loop and categorization **in its own pro
          +cess**. Hands the results to the application layer. | Writes a
          + Receipt Status or a Ledger Entry itself |                    
       61 +| Application layer | Runs the Posting Policy and writes the d
          +ecision: the Receipt Status, review reasons, the posting Ledge
          +r Entry and the job state | Calls a model |                   
       62 +| PostgreSQL | Receipts, ProcessingJobs, Extractions, the Ledg
          +er | |                                                        
       63 +| Object store | Original images | |                          
       64 
       65 +The worker process calls the application layer as a library, s
          +o deterministic validation runs next to the model calls, but o
          +nly the application layer decides and persists. The domain cor
          +e and the application layer import no LLM SDK; the model adapt
          +ers live in the worker only.                                  
       66 +                                                              
       67 +### 2. Upload: what is saved before the acknowledgement       
       68 +                                                              
       69  1. Check the format and size (ING-02). Reject invalid uploads
           before anything is written.
       70  2. Compute the SHA-256 content hash of the image bytes and gen
           erate the `receipt_id`.
       64 -3. Write the image bytes, unchanged, to the object store under
          - a key derived from the `receipt_id`.                         
       71 +3. Store the image bytes, unchanged, in the object store under
          + the content-addressed key `images/sha256/<hash>`. Writing the
          + same bytes twice writes the same object, so this step is safe
          + to repeat.                                                   
       72  4. In **one database transaction**:
       66 -   - insert the Receipt with status `received`, its content ha
          -sh, its image key and, if an earlier Receipt has the same hash
          -, a reference to it (ING-05);                                 
       67 -   - insert its ProcessingJob in state `queued`.              
       68 -5. After the commit, return `202 Accepted` with the `receipt_i
          -d` and status `received`.                                     
       73 +   1. `INSERT INTO receipt_content_hashes (content_hash, origi
          +nal_receipt_id) VALUES (…) ON CONFLICT (content_hash) DO NOTHI
          +NG RETURNING original_receipt_id`.                            
       74 +   2. **If a row was inserted**, this Receipt is the original.
          + Insert the Receipt with status `received`, and insert its Pro
          +cessingJob in state `queued`.                                 
       75 +   3. **If the hash already existed**, this Receipt is a Dupli
          +cate. Read `original_receipt_id`, insert the Receipt with stat
          +us `needs_review`, review reason `duplicate` and `duplicate_of
          + = original_receipt_id`. Insert **no** ProcessingJob.         
       76 +5. After the commit, return the `receipt_id` and the Receipt's
          + **actual** status: `202 Accepted` with `received` for an orig
          +inal, `201 Created` with `needs_review` for a Duplicate.      
       77 
       78  | Failure | Result |
       79  | --- | --- |
       80  | Object store write fails (step 3) | Structured error. Nothin
           g in the database. No Receipt. |
       73 -| Database transaction fails (step 4) | Structured error. No R
          -eceipt and no ProcessingJob. The stored image is an orphan, re
          -moved by a cleanup task. |                                    
       74 -| Response lost after commit (step 5) | The Receipt exists and
          - will be processed. If the user uploads the same file again, t
          -he new Receipt is a Duplicate. |                              
       81 +| Database transaction fails (step 4) | Structured error. No R
          +eceipt, no ProcessingJob, no hash row. A new upload of the sam
          +e file is therefore not a Duplicate. An image with no Receipt 
          +is removed by the orphan cleanup task. |                      
       82 +| Response lost after commit (step 5) | The Receipt exists. If
          + the user uploads the same file again, the new Receipt is a Du
          +plicate. Upload idempotency keys are deferred. |              
       83 
       76 -A Receipt therefore exists **if and only if** its ProcessingJo
          -b exists. No Receipt can be acknowledged and then never proces
          -sed.                                                          
       84 +**Concurrent identical uploads.** The primary key on `receipt_
          +content_hashes.content_hash` makes exactly one of them the ori
          +ginal. The other waits on the conflicting insert, sees the com
          +mitted row, and becomes a Duplicate linked to that original. I
          +f the first transaction rolls back, the waiting insert succeed
          +s and that upload becomes the original instead. Either way, ex
          +actly one Receipt per hash is processed.                      
       85 
       78 -### 2. Database-backed queue                                  
       86 +**Guarantee.** A Receipt with status `received` exists if and 
          +only if its ProcessingJob exists. No Receipt is acknowledged w
          +ithout either being processed or already being in the Review Q
          +ueue.                                                         
       87 
       80 -The job queue is a `processing_jobs` table in the same databas
          -e as the Receipts. There is no separate message broker.       
       88 +### 3. Database-backed queue                                  
       89 
       90 +`processing_jobs`:                                            
       91 +                                                              
       92  | Column | Meaning |
       93  | --- | --- |
       94  | `job_id` | Identifier |
       85 -| `receipt_id` | The Receipt to process. Unique: one Processin
          -gJob per Receipt. |                                           
       95 +| `receipt_id` | The Receipt to process. Unique: at most one P
          +rocessingJob per Receipt. |                                   
       96  | `state` | `queued`, `running`, `done` or `dead` |
       87 -| `attempt_count` | Delivery attempts started so far |        
       88 -| `max_attempts` | Delivery attempts allowed (configured) |   
       89 -| `available_at` | Earliest time the job can be claimed (used 
          -for backoff) |                                                
       90 -| `lease_expires_at` | When a `running` job counts as abandone
          -d |                                                           
       91 -| `last_error` | Error from the last failed delivery attempt |
       97 +| `attempt_count` | Delivery Attempts started so far |        
       98 +| `max_attempts` | Delivery Attempts allowed |                
       99 +| `available_at` | Earliest time the job can be claimed (backo
          +ff) |                                                         
      100 +| `claim_id` | Random identifier of the current claim. A new v
          +alue on every claim. |                                        
      101 +| `lease_expires_at` | When the current claim counts as abando
          +ned |                                                         
      102 +| `last_error` | Error of the most recent failed Delivery Atte
          +mpt |                                                         
      103 +| `error_history` | Every failed Delivery Attempt's error, wit
          +h its attempt number and time |                               
      104 
       93 -**Claiming a job.** A worker claims one job in a short databas
          -e transaction:                                                
      105 +**Claiming.** A worker claims one job in a short database tran
          +saction:                                                      
      106 
      107  ```sql
       96 -SELECT job_id FROM processing_jobs                            
       97 -WHERE (state = 'queued' AND available_at <= now())            
       98 -   OR (state = 'running' AND lease_expires_at < now())        
      108 +SELECT job_id, attempt_count, max_attempts FROM processing_job
          +s                                                             
      109 +WHERE (state = 'queued'  AND available_at     <= now())       
      110 +   OR (state = 'running' AND lease_expires_at <  now())       
      111  ORDER BY available_at
      112  LIMIT 1
      113  FOR UPDATE SKIP LOCKED;
      102 --- then: state = 'running', attempt_count = attempt_count + 1,
      103 ---       lease_expires_at = now() + lease duration            
      114  ```
      115 
      106 -`SKIP LOCKED` lets several workers claim different jobs withou
          -t blocking each other. The worker polls at a short interval. P
          -ostgres `LISTEN/NOTIFY` can wake it sooner, but correctness ne
          -ver depends on the notification.                              
      116 +- If the selected job was `running`, its previous claim expire
          +d. The worker appends "lease expired" to `error_history` first
          +.                                                             
      117 +- If `attempt_count < max_attempts`: set `state = 'running'`, 
          +`attempt_count = attempt_count + 1`, a new `claim_id`, and `le
          +ase_expires_at = now() + lease`. Commit. The increment is comm
          +itted **before** any work starts, so a crash still uses up the
          + attempt.                                                     
      118 +- If `attempt_count >= max_attempts`: finish the job as `dead`
          + in the same database transaction (see [§5](#5-failures-and-ex
          +hausted-delivery-attempts)).                                  
      119 
      108 -**During processing.** The worker runs Extraction, schema vali
          -dation, normalisation, Arithmetic Validation, the Repair Loop 
          -and categorization, as in PR #6 `design.md`. It extends its le
          -ase while a long model call runs. Model calls happen **outside
          -** any database transaction.                                  
      120 +`SKIP LOCKED` lets several workers claim different jobs withou
          +t blocking each other. Workers poll at a short interval. `LIST
          +EN/NOTIFY` may wake them sooner, but correctness never depends
          + on it.                                                       
      121 
      110 -### 3. The final write                                        
      122 +### 4. Claim ownership                                        
      123 
      112 -The worker hands its validated results to the application serv
          -ice, which runs the Posting Policy. The decision and its conse
          -quences are written in **one database transaction**:          
      124 +Every write a worker causes after claiming is guarded by its c
          +laim:                                                         
      125 
      114 -- Receipt Status change, guarded by `WHERE receipt_id = ? AND 
          -status = 'received'`;                                         
      115 -- the posting Ledger Entry, for a Receipt that is posted (INV-
          -9);                                                           
      116 -- review reasons, for a Receipt that Needs Review;            
      117 -- ProcessingJob state `done`.                                 
      126 +```sql                                                        
      127 +... WHERE job_id = :job_id AND claim_id = :claim_id AND state 
          += 'running'                                                   
      128 +```                                                           
      129 
      119 -If the guard updates no row, the Receipt was already decided b
          -y an earlier delivery attempt. The database transaction is rol
          -led back, the job is marked `done`, and nothing else is writte
          -n. This guard, together with INV-9, enforces INV-7 under repea
          -ted delivery (ING-04).                                        
      130 +- **Lease extension:** while it works, the worker extends `lea
          +se_expires_at` with this guard. If no row matches, the worker 
          +has lost its claim and stops.                                 
      131 +- **Repair accounting:** the row that reserves a Blind Extract
          +ion or Repair Attempt is inserted with this guard (see [§6](#6
          +-repair-limit-across-delivery-attempts)).                     
      132 +- **Final write:** in one database transaction, the applicatio
          +n layer:                                                      
      133 +  1. updates the job to `done` with the claim guard;          
      134 +  2. updates the Receipt Status with `WHERE receipt_id = :id A
          +ND status = 'received'`;                                      
      135 +  3. appends the posting Ledger Entry if the Receipt is posted
          + (INV-9), or stores the review reasons if it Needs Review.    
      136 
      121 -### 4. Worker crashes and failed delivery attempts            
      137 +  If step 1 or step 2 matches no row, the whole database trans
          +action is rolled back and the worker discards its result. Step
          + 1 stops a worker whose claim was taken over. Step 2 stops any
          + write to a Receipt that is already decided. Together with INV
          +-9, they keep INV-7 under every redelivery.                   
      138 
      123 -| Situation | Handling |                                      
      124 -| --- | --- |                                                 
      125 -| Worker crashes or hangs | The lease expires and another work
          -er claims the job. This counts as a new delivery attempt. |   
      126 -| Transient error (provider timeout, rate limit, Ledger write 
          -error after the LED-04 runs) | The job goes back to `queued` w
          -ith exponential backoff in `available_at`. |                  
      127 -| Model output fails schema validation, or arithmetic still fa
          -ils at the Repair Limit | **Not** a job failure. It is a norma
          -l outcome: the Receipt Needs Review (`schema_invalid`, `arithm
          -etic_failed`) and the job is `done`. |                        
      128 -| `attempt_count` reaches `max_attempts` | In one database tra
          -nsaction: the job becomes `dead`, and the Receipt becomes `nee
          -ds_review` with review reason `extraction_failed`. |          
      139 +A worker whose lease expired but whose job has not been claime
          +d again still owns the claim, because `claim_id` has not chang
          +ed. It may finish normally.                                   
      140 
      130 -No Receipt stays `received` forever. A Receipt with a `dead` j
          -ob is visible in the Review Queue, and the error is kept in `l
          -ast_error`.                                                   
      141 +### 5. Failures and exhausted Delivery Attempts               
      142 
      132 -### 5. Repeated work and its cost                             
      143 +| Situation | Handling | Review reason if terminal |          
      144 +| --- | --- | --- |                                           
      145 +| Model returns an error or times out after the configured tri
          +es and fallback (EXT-04) | Normal outcome, not a job failure. 
          +Job `done`. | `extraction_failed` |                           
      146 +| Model output fails schema validation (EXT-04) | Normal outco
          +me. Job `done`. | `schema_invalid` |                          
      147 +| Arithmetic still fails at the Repair Limit | Normal outcome.
          + Job `done`. | `arithmetic_failed` |                          
      148 +| Worker crash or hang | The lease expires and the job is clai
          +med again. The crash uses up one Delivery Attempt. | `processi
          +ng_failed` once exhausted |                                   
      149 +| Technical error: database, object store, or every LED-04 pos
          +ting run failed | The worker records the error and releases th
          +e job to `queued` with backoff in `available_at`, under its cl
          +aim guard. | `processing_failed` once exhausted |             
      150 
      134 -- Each Extraction and Repair Attempt is stored with the delive
          -ry attempt that produced it (EXT-07, REP-10). A redelivered jo
          -b runs its model calls again, and the extra tokens are recorde
          -d, not hidden.                                                
      135 -- Only the final write changes the Receipt Status or the Ledge
          -r, so repeating the earlier steps has no effect on the Ledger.
      151 +**When the Delivery Attempts are exhausted**, one database tra
          +nsaction, guarded by the claim (or done by the claiming worker
          + in §3):                                                      
      152 
      137 -### 6. Three separate limits                                  
      153 +- sets the job `dead`, keeping `last_error` and `error_history
          +`;                                                            
      154 +- sets the Receipt `needs_review` with review reason `processi
          +ng_failed`, guarded by `status = 'received'`;                 
      155 +- stores the underlying error with the Receipt, so a Reviewer 
          +can see it.                                                   
      156 
      139 -| Limit | Counts | Defined in |                               
      157 +If the database itself is down, this write fails too. The Rece
          +ipt stays `received` until the database is back, and the next 
          +claim makes the terminal write. No Receipt stays `received` in
          +definitely once the database is available.                    
      158 +                                                              
      159 +`extraction_failed` is kept for real Extraction failures. `pro
          +cessing_failed` is only for technical failures of the processi
          +ng itself.                                                    
      160 +                                                              
      161 +### 6. Repair Limit across Delivery Attempts                  
      162 +                                                              
      163 +The Repair Limit is **one shared limit per Receipt** on Blind 
          +Extractions and Repair Attempts together:                     
      164 +                                                              
      165 +- The initial Extraction does not count.                      
      166 +- The configured number of Blind Extractions counts against th
          +e Repair Limit. They run first (REP-03). The rest of the Repai
          +r Limit is available for Repair Attempts.                     
      167 +- The four evaluation arms are configurations of the same limi
          +t: Repair Limit 0 (off), 0 Blind Extractions (Repair Attempts 
          +only), Blind Extractions equal to the Repair Limit (Blind Extr
          +actions only), and anything in between (both).                
      168 +                                                              
      169 +**Persistence.** Each Blind Extraction and Repair Attempt is a
          + row, stored per Receipt (REP-10). Before its model call, the 
          +worker **reserves** the row in a database transaction that:   
      170 +                                                              
      171 +1. locks the Receipt row (`SELECT … FOR UPDATE`);             
      172 +2. counts the Receipt's existing Blind Extraction and Repair A
          +ttempt rows;                                                  
      173 +3. inserts a row in state `started` only if the count is below
          + the Repair Limit, under the claim guard.                     
      174 +                                                              
      175 +The row is completed with the model output after the call. A r
          +ow left `started` by a crash still counts. A redelivered job t
          +herefore never exceeds the Repair Limit, even if the previous 
          +worker stopped during a model call.                           
      176 +                                                              
      177 +On redelivery, the worker reuses every completed Extraction al
          +ready stored for the Receipt, including the initial Extraction
          +, and recomputes the deterministic steps from them. Only calls
          + that have no completed row are made again: an interrupted ini
          +tial Extraction, or repair calls still within the Repair Limit
          +.                                                             
      178 +                                                              
      179 +### 7. Three separate limits                                  
      180 +                                                              
      181 +| Limit | Counts | Scope |                                    
      182  | --- | --- | --- |
      141 -| Repair Limit | Repair Attempts within one delivery attempt |
          - Repair-loop ADR (Q3) |                                       
      142 -| Posting runs | Runs of a failed Ledger write within one deli
          -very attempt | LED-04 (PR #6) |                               
      143 -| `max_attempts` | Delivery attempts of one ProcessingJob | Th
          -is ADR |                                                      
      183 +| Repair Limit | Blind Extractions plus Repair Attempts | One 
          +Receipt, across every Delivery Attempt |                      
      184 +| Posting runs (LED-04) | Runs of a failed Ledger write | One 
          +Delivery Attempt |                                            
      185 +| `max_attempts` | Delivery Attempts | One ProcessingJob |    
      186 
      187 +A failure of one never consumes another. A crash does not cons
          +ume repair calls that were not reserved, and a failed Repair A
          +ttempt does not use up a Delivery Attempt.                    
      188 +                                                              
      189  ### Starting values
      190 
      147 -These are starting points, to be tuned on `dev` together with 
          -the latency threshold (ADR 7):                                
      148 -                                                              
      191  | Setting | Starting value |
      192  | --- | --- |
      151 -| Lease duration | 5 minutes, extended while a model call runs
          - |                                                            
      152 -| `max_attempts` | 3 |                                        
      153 -| Backoff | 30 s, then 2 min |                                
      193 +| Lease duration | 5 minutes |                                
      194 +| Lease extension | Every 1 minute while working |            
      195 +| `max_attempts` (Delivery Attempts) | 3 |                    
      196 +| Backoff after a technical error | 30 s, then 2 min |        
      197  | Poll interval | 1 s |
      155 -| Orphan image cleanup | Images with no Receipt that are older
          - than 24 hours |                                              
      198 +| Posting runs per Delivery Attempt (LED-04) | 3 |            
      199 +| Repair Limit | 4, of which up to 3 are Blind Extractions (AD
          +R 3, ADR 10) |                                                
      200 +| Orphan image cleanup | Images referenced by no Receipt and o
          +lder than 24 hours |                                          
      201 
      202  ## Alternatives
      203 
      204  | Option | Why not chosen |
      205  | --- | --- |
      161 -| **Redis with RQ or Celery** | Adds a deployable unit. Insert
          -ing the Receipt and enqueuing the job cannot be atomic, so it 
          -needs an outbox table anyway, which is most of this design plu
          -s a broker. |                                                 
      162 -| **RabbitMQ or a cloud queue (for example SQS)** | Same atomi
          -city problem as Redis, and more operational weight than a load
          - of 1,000 receipts needs. A cloud queue also does not run unde
          -r `docker compose up` without an emulator. |                  
      163 -| **Background task inside the API process** | Breaks the brie
          -f's separate worker unit. A job is lost if the API process sto
          -ps before it finishes. |                                      
      164 -| **Synchronous processing in the upload request** | Contradic
          -ts the brief's async pipeline and ING-03. An upload would wait
          - for model calls and the Repair Loop. |                       
      165 -| **Insert the Receipt, then enqueue in a second step** | A cr
          -ash between the two steps leaves an acknowledged Receipt that 
          -is never processed. |                                         
      206 +| **Redis with RQ or Celery** | Adds a deployable unit. Insert
          +ing the Receipt and enqueuing the job cannot be one database t
          +ransaction, so an outbox table is needed anyway. |            
      207 +| **RabbitMQ or a cloud queue (for example SQS)** | Same atomi
          +city problem, and more weight than 1,000 receipts need. A clou
          +d queue does not run under `docker compose up` without an emul
          +ator. |                                                       
      208 +| **Background task inside the API process** | Breaks the brie
          +f's separate worker unit. A job is lost if the API process sto
          +ps. |                                                         
      209 +| **Synchronous processing in the upload request** | Contradic
          +ts the brief's async pipeline. An upload would wait for model 
          +calls and the Repair Loop. |                                  
      210 +| **Insert the Receipt, then enqueue in a second step** | A cr
          +ash between the two leaves an acknowledged Receipt that is nev
          +er processed. |                                               
      211 +| **Process Duplicates like other Receipts** | Spends model ca
          +lls on bytes already processed, and the Duplicate Needs Review
          + anyway. |                                                    
      212 +| **Duplicate check with `SELECT` before `INSERT`** | Two conc
          +urrent identical uploads both see no original, and both are pr
          +ocessed. |                                                    
      213 +| **Guard the final write only by Receipt Status** | A worker 
          +whose claim was taken over could still update the job, or rese
          +rve repair calls after a newer claim started. |               
      214 +| **Separate limits for Blind Extractions and Repair Attempts*
          +* | The total number of repair calls per Receipt would depend 
          +on two settings, and the hook's token cost would be harder to 
          +compare across arms. |                                        
      215 +| **Count repair calls in memory per Delivery Attempt** | Each
          + redelivery would start from zero, so a crash loop could excee
          +d the Repair Limit. |                                         
      216 
      217  ## Consequences
      218 
      219  ### Positive
      220 
      221  - An upload is either fully accepted or leaves no Receipt. The
            only partial state is an orphan image, which is harmless and
           cleaned up.
      172 -- One fewer service to run, configure and monitor. The queue i
          -s backed up, restored and inspected with the rest of the data.
      173 -- Job state can be queried with SQL, which helps the CLI, the 
          -agent interface and debugging.                                
      174 -- Repeated delivery is safe because the final write is guarded
          - and atomic, not because delivery happens only once.          
      222 +- Duplicates cost no model calls and reach the Review Queue im
          +mediately.                                                    
      223 +- One fewer service to run. The queue is backed up and inspect
          +ed with the rest of the data, and job state can be queried wit
          +h SQL.                                                        
      224 +- A stale worker cannot overwrite a newer result, and redelive
          +ry never creates a second posting.                            
      225 +- The Repair Limit holds per Receipt whatever happens to the w
          +orker, so the token cost per Receipt is bounded.              
      226 +- Every technical failure is visible to a Reviewer with its un
          +derlying error, and is counted separately from real Extraction
          + failures.                                                    
      227 
      228  ### Negative
      229 
      178 -- Polling adds load to the database. This is acceptable at the
          - expected volume but has to be measured in M4.                
      179 -- No fan-out, routing or priority queues. Adding them later me
          -ans a migration to a broker.                                  
      180 -- A redelivered job repeats its model calls, which costs token
          -s. The cost is visible in the stored Extractions.             
      181 -- The orphan image cleanup task is one more component to test.
      182 -- The design depends on `SELECT … FOR UPDATE SKIP LOCKED`, so 
          -it assumes Postgres (ADR 16).                                 
      230 +- Polling adds load to the database. Acceptable at this volume
          +; measured in M4.                                             
      231 +- No fan-out, routing or priorities. Adding them later means a
          + migration to a broker.                                       
      232 +- A crash during a model call wastes that call, and it still c
          +ounts against the Repair Limit.                               
      233 +- An interrupted initial Extraction is repeated, at most once 
          +per Delivery Attempt.                                         
      234 +- The design depends on `FOR UPDATE SKIP LOCKED` and `ON CONFL
          +ICT`, so it requires PostgreSQL.                              
      235 +- Upload idempotency keys are deferred: a client that resends 
          +after a lost response creates a Duplicate.                    
      236 +- Two different photos of the same paper receipt are not detec
          +ted (deferred).                                               
      237 
      184 -### Effect on other documents                                 
      238 +## Deferred                                                   
      239 
      186 -- **ING-03 (PR #6):** the scenario "the image is stored but th
          -e job cannot be queued" assumes a queue that can fail separate
          -ly from the database. Under this ADR it becomes "the database 
          -transaction fails". The requirement keeps its intent; the scen
          -ario needs rewording.                                         
      187 -- **LED-04 (PR #6):** "if every run fails, the Receipt stays i
          -n its previous status" leaves the Receipt `received`. Under th
          -is ADR the delivery attempt fails instead, and after `max_atte
          -mpts` the Receipt Needs Review with `extraction_failed`.      
      188 -- **Domain model §3:** add the transition `received → needs_re
          -view` for a `dead` job, with reason `extraction_failed`.      
      189 -- **ADR 11 (`m1-decisions.md`):** this ADR covers the queue an
          -d the upload hand-off. ADR 11 keeps the event store and the ob
          -ject store.                                                   
      240 +- Upload idempotency keys.                                    
      241 +- Matching different photos of the same paper receipt (ADR 15)
          +.                                                             
      242 
      243  ## Open points
      244 
      193 -- Should a Duplicate still run Extraction, or go straight to N
          -eeds Review with `duplicate`?                                 
      194 -- Should the upload accept an optional idempotency key, so tha
          -t a client can resend an upload after a lost response without 
          -creating a Duplicate?                                         
      195 -- Final values for the lease duration and `max_attempts`, meas
          -ured on `dev` against the latency threshold.                  
      196 -- Confirm Postgres as the database and the stack in ADR 16.   
      197 -- Should `validator` run in the worker unit or in a separate u
          -nit? The brief lists it as a separate pipeline step; PR #6 run
          -s Arithmetic Validation inside the worker.                    
      198 -                                                              
      199 -## Glossary proposal                                          
      200 -                                                              
      201 -Per [AGENTS.md](../../AGENTS.md), these terms need glossary en
          -tries before they are used in specs or code:                  
      202 -                                                              
      203 -- **ProcessingJob:** the unit of background work for one Recei
          -pt. It is created in the same database transaction as the Rece
          -ipt and finishes in state `done` (the Receipt was decided) or 
          -`dead` (every delivery attempt failed). *Avoid:* task, message
          -.                                                             
      204 -- **Delivery attempt:** one claim of a ProcessingJob by a work
          -er. Not a Repair Attempt. *Avoid:* retry (alone), re-run.     
      245 +- Final values of every [starting value](#starting-values), me
          +asured on `dev`.                                              
      246 +- ADR 11 still has to decide the event store and the object st
          +ore product.                                                  
      247 +- ADR 16 still has to decide the rest of the stack. PostgreSQL
          + is fixed by this ADR.                                        

● Now the ingestion spec, which is the largest change.

● Write(openspec/changes/receiptlens-core-flow/specs/receipt-ingestion/spec.md)
  ⎿  Error: The user doesn't want to proceed with this tool use. The tool use
     was rejected (eg. if it was a file edit, the new_string was NOT written to
     the file). The user provided the following reason for the rejection:
     Before you write it, I’d like you to make ING-03: Upload hand-off more
     specific. You wrote that the upload is acknowledged “only after the image
     is stored and the Receipt is recorded together with everything needed to
     process it.” Please spell out what “everything needed” means in this
     workflow.

     For a receipt that requires background processing, the image must already
     be available in object storage. The Receipt must be saved with its
     receipt_id, image reference, and received status. A durable processing job
     linked to that receipt_id must be saved in the same database transaction as
     the Receipt. The API should return 202 Accepted only after that
     transaction commits, without waiting for a worker to claim the job or
     complete extraction.

     Please update the Given/When/Then scenarios to cover both a successful
     hand-off and a failed transaction. If the transaction fails, the API should
     return a structured error, and neither the Receipt nor its processing job
     should be saved. Scope the job requirement to receipts that need background
     processing, and keep the decision about whether exact duplicates skip
     processing explicit.

● Update(openspec/changes/receiptlens-core-flow/specs/extraction-repair/spec.md)
  ⎿  Added 22 lines, removed 8 lines
      24  - **THEN** repair does not start
      25 
      26  ### Requirement: REP-02 Repair is bounded
      27 -The system SHALL NOT exceed the configured number of Blind Extr
         -actions or the Repair Limit for one Receipt. Each limit SHALL b
         -e configurable separately, including 0. Setting both to 0 SHALL
         - turn repair off.                                              
      27 +The Blind Extractions and Repair Attempts of one Receipt togeth
         +er SHALL NOT exceed the Repair Limit. The first Extraction SHAL
         +L NOT count against it. The configured number of Blind Extracti
         +ons SHALL count against the Repair Limit, and the rest of the R
         +epair Limit SHALL be available for Repair Attempts. A Repair Li
         +mit of 0 SHALL turn repair off. The count SHALL hold for the Re
         +ceipt as a whole: a repair call that was started counts even if
         + processing stopped before its result was saved, and processing
         + the Receipt again SHALL NOT reset the count.                  
      28 
      29  **Type:** constraint (course brief).
      30 
      31  #### Scenario: Limit reached
      32 -- **WHEN** the Repair Limit is reached and the arithmetic resul
         -ts are unchanged                                               
      32 +- **GIVEN** a Repair Limit of 2 and 0 Blind Extractions        
      33 +- **WHEN** a Receipt still fails after 2 Repair Attempts       
      34  - **THEN** no further model call is made for repair and the Pos
          ting Policy uses the current Rule Results
      35 
      36 +#### Scenario: Shared limit                                    
      37 +- **GIVEN** a Repair Limit of 4 and 3 configured Blind Extracti
         +ons                                                            
      38 +- **WHEN** a Receipt still fails after its 3 Blind Extractions 
      39 +- **THEN** it gets at most 1 Repair Attempt                    
      40 +                                                               
      41  #### Scenario: Repair off
      36 -- **WHEN** both limits are 0                                   
      37 -- **THEN** a failing Receipt reaches the Posting Policy without
         - further Extractions                                           
      42 +- **GIVEN** a Repair Limit of 0                                
      43 +- **WHEN** a Receipt fails a rule                              
      44 +- **THEN** it reaches the Posting Policy without further Extrac
         +tions                                                          
      45 
      46  #### Scenario: Repair Attempts only
      40 -- **WHEN** the Blind Extraction limit is 0 and the Repair Limit
         - is greater than 0                                             
      41 -- **THEN** a failing Receipt gets Repair Attempts and no Blind 
         -Extraction                                                     
      47 +- **GIVEN** a Repair Limit greater than 0 and 0 Blind Extractio
         +ns                                                             
      48 +- **WHEN** a Receipt fails a rule                              
      49 +- **THEN** it gets Repair Attempts and no Blind Extraction     
      50 
      51  #### Scenario: Blind Extractions only
      44 -- **WHEN** the Repair Limit is 0 and the Blind Extraction limit
         - is greater than 0                                             
      45 -- **THEN** a failing Receipt gets Blind Extractions and no Repa
         -ir Attempt                                                     
      52 +- **GIVEN** a number of Blind Extractions equal to the Repair L
         +imit                                                           
      53 +- **WHEN** a Receipt fails a rule                              
      54 +- **THEN** it gets Blind Extractions and no Repair Attempt     
      55 
      56 +#### Scenario: Processing restarts during repair               
      57 +- **GIVEN** a Repair Limit of 4, and a Receipt whose processing
         + stopped after 3 repair calls were started                     
      58 +- **WHEN** the Receipt is processed again                      
      59 +- **THEN** at most 1 more repair call is made for it, and the f
         +irst Extraction is not counted                                 
      60 +                                                               
      61  ### Requirement: REP-03 Blind Extractions come before Repair At
          tempts
      62  When Blind Extractions are configured, the system SHALL make th
          em before any Repair Attempt. A Blind Extraction SHALL NOT tell
           the model which rule failed or what it returned before.
      63 

● Update(openspec/changes/receiptlens-core-flow/specs/expense-ledger/spec.md)
  ⎿  Added 10 lines, removed 4 lines
      42  - **THEN** it has exactly one active posting while it waits in
          the Review Queue
      43 
      44  ### Requirement: LED-04 Ledger write errors
      45 -If a posting write fails, nothing SHALL be written and the Rece
         -ipt SHALL keep its previous status. Posting SHALL run again up 
         -to the configured number of times. If every run fails, the Rece
         -ipt SHALL stay in its previous status and the failure SHALL be 
         -recorded with it.                                              
      45 +If a posting write fails, nothing SHALL be written and the Rece
         +ipt SHALL keep its previous status. Posting SHALL run again up 
         +to the configured number of times. If every run fails during au
         +tomatic processing, the failure SHALL count as a technical proc
         +essing failure (ING-06): the Receipt SHALL stay `received` whil
         +e it is processed again, and SHALL get status `needs_review` wi
         +th review reason `processing_failed` when the configured number
         + of processing tries is used up. The posting runs and the proce
         +ssing tries SHALL be counted separately.                       
      46 
      47  **Type:** quality attribute (reliability).
      48 
     ...
      50  - **WHEN** the Posting Policy decides a Receipt is eligible for
           Auto-posted and the Ledger write fails
      51  - **THEN** no Ledger Entry is appended, the Receipt stays `rece
          ived`, and posting runs again
      52 
      53 -#### Scenario: Every run fails                                 
      54 -- **WHEN** posting has failed the configured number of times   
      55 -- **THEN** the Receipt stays `received`, has no Ledger Entry, a
         -nd the failure is recorded with the Receipt                    
      53 +#### Scenario: Every run fails once                            
      54 +- **GIVEN** the Ledger write fails for every posting run of one
         + processing try, and the configured number of processing tries 
         +is greater than 1                                              
      55 +- **WHEN** the posting runs are used up                        
      56 +- **THEN** the Receipt stays `received`, has no Ledger Entry, a
         +nd is processed again                                          
      57 
      58 +#### Scenario: Every run fails every time                      
      59 +- **GIVEN** the Ledger write fails for every posting run of eve
         +ry processing try                                              
      60 +- **WHEN** the configured number of processing tries is used up
      61 +- **THEN** the Receipt has status `needs_review` with reason `p
         +rocessing_failed`, has no Ledger Entry, and the Ledger write er
         +ror can be read with the Receipt                               
      62 +                                                               
      63  #### Scenario: Posting runs again after a lost reply
      64  - **WHEN** a posting was written but its success was not seen,
          and posting runs again
      65  - **THEN** no second active posting is created and the status i
          s unchanged

● I'm rewording ING-03 so the pre-202 saves are explicit, and the ProcessingJob
  requirement will cover only Receipts that need background work. The repair and
  ledger spec edits from this batch are already in. · summary

● Write(openspec/changes/receiptlens-core-flow/specs/receipt-ingestion/spec.md)
  ⎿  Added 99 lines, removed 15 lines
       2 
       3  ## Purpose
       4 
       5 -Accepts receipt images, stores them unchanged, detects Duplicat
         -es and starts processing, so that every Receipt can be traced t
         -o its source image.                                            
       5 +Accepts receipt images, stores them unchanged, detects Duplicat
         +es and starts processing, so that every Receipt can be traced t
         +o its source image and every accepted Receipt is either process
         +ed or already in the Review Queue.                             
       6 
       7 +The database design (the PostgreSQL-backed ProcessingJob queue,
         + claims and leases) is in the [asynchronous receipt processing 
         +ADR](../../../../../docs/adr/asynchronous-receipt-processing.md
         +). These requirements state what can be observed.              
       8 +                                                               
       9  ## ADDED Requirements
      10 
      11  ### Requirement: ING-01 Receipt upload
      10 -The system SHALL accept one JPEG or PNG image per Receipt, stor
         -e its bytes unchanged, and create a Receipt with a unique ident
         -ifier and status `received`.                                   
      12 +The system SHALL accept one JPEG or PNG image per Receipt, stor
         +e its bytes unchanged, and create a Receipt with a unique ident
         +ifier. A Receipt that is not a Duplicate SHALL have status `rec
         +eived`.                                                        
      13 
      14  **Type:** functional.
      15 
      16  #### Scenario: Valid image
      17 +- **GIVEN** no earlier Receipt has the same image bytes        
      18  - **WHEN** a user uploads a JPEG or PNG image within the config
          ured size limit
      19  - **THEN** the system stores the image and returns a new receip
          t identifier with status `received`
      20 
     ...
       36  - **THEN** the system returns a size-limit error and no Receip
           t exists for it
       37 
       38  ### Requirement: ING-03 Upload hand-off
       36 -The upload request SHALL return only after the image is stored
          - and a processing job for the Receipt is queued. It SHALL NOT 
          -wait for Extraction. If storing the image or queuing the job f
          -ails, the system SHALL return a structured error and SHALL NOT
          - create a Receipt. The current receipt status SHALL be availab
          -le at any time.                                               
       39 +A Receipt requires background processing unless it is a Duplic
          +ate. **Exact-byte Duplicates skip processing** (ING-05): they 
          +get no ProcessingJob.                                         
       40 
       41 +For a Receipt that requires background processing, the system 
          +SHALL acknowledge the upload with `202 Accepted` only when all
          + of the following hold:                                       
       42 +                                                              
       43 +1. The image bytes are stored in the object store and can be r
          +ead back.                                                     
       44 +2. The Receipt is saved with its `receipt_id`, a reference to 
          +the stored image, and status `received`.                      
       45 +3. A durable ProcessingJob that refers to the `receipt_id` is 
          +saved **in the same database transaction** as the Receipt.    
       46 +4. That database transaction has committed.                   
       47 +                                                              
       48 +The acknowledgement SHALL contain the `receipt_id` and the sta
          +tus `received`. It SHALL NOT wait for a worker to claim the Pr
          +ocessingJob or for Extraction to finish.                      
       49 +                                                              
       50 +If storing the image fails, or the database transaction does n
          +ot commit, the system SHALL return a structured error, and nei
          +ther the Receipt nor its ProcessingJob SHALL be saved. Every R
          +eceipt with status `received` SHALL be processed without anoth
          +er upload. The current receipt status SHALL be available at an
          +y time.                                                       
       51 +                                                              
       52  **Type:** quality attribute (reliability, responsiveness).
       53 
       40 -#### Scenario: Upload does not wait for Extraction            
       41 -- **WHEN** an upload is accepted                              
       42 -- **THEN** the receipt identifier is returned with status `rec
          -eived` once the job is queued, without waiting for Extraction 
          -to finish                                                     
       54 +#### Scenario: Successful hand-off                            
       55 +- **GIVEN** no earlier Receipt has the same image bytes, and n
          +o worker has claimed any ProcessingJob yet                    
       56 +- **WHEN** a user uploads a valid image                       
       57 +- **THEN** the system returns `202 Accepted` with a new `recei
          +pt_id` and status `received`                                  
       58 +- **AND** the Receipt is saved with status `received` and an i
          +mage reference whose bytes equal the uploaded bytes           
       59 +- **AND** exactly one ProcessingJob refers to that `receipt_id
          +`                                                             
       60 +- **AND** no Extraction is stored for the Receipt yet         
       61 
       44 -#### Scenario: Queue unavailable                              
       45 -- **WHEN** the image is stored but the processing job cannot b
          -e queued                                                      
       46 -- **THEN** the system returns a structured error, no Receipt e
          -xists for the upload, and the user can upload it again        
       62 +#### Scenario: Database transaction fails                     
       63 +- **GIVEN** the image can be stored, but the database transact
          +ion that saves the Receipt and its ProcessingJob fails        
       64 +- **WHEN** a user uploads a valid image that is not a Duplicat
          +e                                                             
       65 +- **THEN** the system returns a structured error and no `recei
          +pt_id`                                                        
       66 +- **AND** no Receipt and no ProcessingJob exist for the upload
       67 +- **AND** uploading the same file again, once the database is 
          +available, is acknowledged with `202 Accepted` and is not a Du
          +plicate                                                       
       68 
       69 +#### Scenario: Image storage fails                            
       70 +- **GIVEN** the object store rejects the write                
       71 +- **WHEN** a user uploads a valid image                       
       72 +- **THEN** the system returns a structured error, and no Recei
          +pt and no ProcessingJob exist for the upload                  
       73 +                                                              
       74 +#### Scenario: Exact Duplicate is not handed off              
       75 +- **GIVEN** a Receipt exists for the same image bytes         
       76 +- **WHEN** a user uploads those bytes again                   
       77 +- **THEN** the response contains the new Receipt's actual stat
          +us, `needs_review`, not `202 Accepted` with `received`        
       78 +- **AND** no ProcessingJob refers to the new Receipt          
       79 +                                                              
       80 +#### Scenario: Accepted while no worker runs                  
       81 +- **GIVEN** no worker is running                              
       82 +- **WHEN** an upload is acknowledged with `202 Accepted`, and 
          +a worker is started later                                     
       83 +- **THEN** the Receipt leaves `received` without another uploa
          +d                                                             
       84 +                                                              
       85  #### Scenario: Status query
       49 -- **WHEN** a user requests a Receipt that is still being proce
          -ssed                                                          
       86 +- **GIVEN** a Receipt is still being processed                
       87 +- **WHEN** a user requests it                                 
       88  - **THEN** the system returns status `received`
       89 
       90  ### Requirement: ING-04 Processing is safe to repeat
       53 -The system SHALL NOT create a second active posting when proce
          -ssing of the same Receipt is started more than once.          
       91 +The system SHALL give every processed Receipt exactly one deci
          +sion and SHALL NOT create a second active posting when process
          +ing of the same Receipt starts more than once, or when a worke
          +r stops part-way. A result from a worker that no longer owns t
          +he current claim on the ProcessingJob SHALL NOT be saved, and 
          +SHALL NOT change the ProcessingJob.                           
       92 
       93  **Type:** quality attribute (reliability).
       94 
       95 +#### Scenario: Worker stops during processing                 
       96 +- **GIVEN** a worker stops while it is processing a Receipt   
       97 +- **WHEN** the configured claim time passes                   
       98 +- **THEN** another worker processes the Receipt, and the Recei
          +pt ends with one decision and at most one active posting      
       99 +                                                              
      100 +#### Scenario: Late result from a replaced worker             
      101 +- **GIVEN** a worker was too slow, and another worker claimed 
          +its ProcessingJob and decided the Receipt                     
      102 +- **WHEN** the first worker finishes and tries to save its res
          +ult                                                           
      103 +- **THEN** its result is discarded, and the Receipt Status, re
          +view reasons, Ledger and ProcessingJob are unchanged          
      104 +                                                              
      105  #### Scenario: Repeated delivery
       58 -- **WHEN** the same processing job is delivered twice         
      106 +- **WHEN** processing of the same Receipt is started twice    
      107  - **THEN** the Receipt has at most one active posting
      108 
      109  ### Requirement: ING-05 Duplicate detection
       62 -The system SHALL compute a SHA-256 content hash of the uploade
          -d image bytes and SHALL mark the Receipt as a Duplicate when a
          -n earlier Receipt has the same hash. Detection SHALL NOT use A
          -I.                                                            
      110 +The system SHALL compute a SHA-256 content hash of the uploade
          +d image bytes. When an earlier Receipt has the same hash, the 
          +system SHALL create a new Receipt that refers to the original 
          +Receipt, with status `needs_review` and review reason `duplica
          +te`, and SHALL return that status in the upload response. It S
          +HALL NOT create a ProcessingJob for it, and SHALL NOT run Extr
          +action or any other model call on it. Of several uploads with 
          +the same bytes, exactly one SHALL be the original, also when t
          +hey arrive at the same time. Detection SHALL NOT use AI.      
      111 
      112 +Out of scope for this change: upload idempotency keys, and mat
          +ching different photos of the same paper receipt.             
      113 +                                                              
      114  **Type:** functional.
      115 
      116  #### Scenario: Same file uploaded twice
       67 -- **WHEN** the same image bytes are uploaded a second time    
       68 -- **THEN** the second Receipt is marked as a Duplicate and ref
          -ers to the first                                              
      117 +- **GIVEN** a Receipt exists for the image bytes of `IMG_0042.
          +jpg`                                                          
      118 +- **WHEN** a user uploads `IMG_0042.jpg` again                
      119 +- **THEN** the response contains a new `receipt_id` with statu
          +s `needs_review`                                              
      120 +- **AND** the new Receipt refers to the first one and carries 
          +the review reason `duplicate`                                 
      121 +- **AND** no Extraction is ever stored for it                 
      122 
      123 +#### Scenario: Identical uploads at the same time             
      124 +- **GIVEN** no Receipt exists for some image bytes            
      125 +- **WHEN** two uploads of those bytes arrive at the same time 
      126 +- **THEN** exactly one Receipt has status `received` and a Pro
          +cessingJob                                                    
      127 +- **AND** the other has status `needs_review` with reason `dup
          +licate`, refers to the first, and has no ProcessingJob        
      128 +                                                              
      129  #### Scenario: Two photos of one receipt
      130  - **WHEN** two different photos of the same paper receipt are
           uploaded
      131  - **THEN** neither is marked as a Duplicate
      132 +                                                              
      133 +### Requirement: ING-06 Terminal processing failure           
      134 +When processing of a Receipt fails for a technical reason, suc
          +h as a stopped worker, a storage error or repeated Ledger writ
          +e errors (LED-04), the system SHALL process it again up to the
          + configured number of Delivery Attempts. When those are used u
          +p, the Receipt SHALL get status `needs_review` with review rea
          +son `processing_failed`, and the underlying error SHALL be rec
          +orded with it. The review reason `extraction_failed` SHALL be 
          +used only when the model fails (EXT-04), never for a technical
          + failure.                                                     
      135 +                                                              
      136 +**Type:** quality attribute (reliability).                    
      137 +                                                              
      138 +#### Scenario: Processing fails every time                    
      139 +- **GIVEN** processing of a Receipt fails with a storage error
          + on every Delivery Attempt                                    
      140 +- **WHEN** the configured number of Delivery Attempts is used 
          +up                                                            
      141 +- **THEN** the Receipt has status `needs_review` with reason `
          +processing_failed`, has no Ledger Entry, and the storage error
          + can be read with the Receipt                                 
      142 +                                                              
      143 +#### Scenario: Recovered after one failure                    
      144 +- **GIVEN** processing of a Receipt fails once with a storage 
          +error, and the configured number of Delivery Attempts is great
          +er than 1                                                     
      145 +- **WHEN** it is processed again and succeeds                 
      146 +- **THEN** the Receipt gets its decision as usual and does not
          + carry `processing_failed`                                    
      147 +                                                              
      148 +#### Scenario: Model failure is not a processing failure      
      149 +- **GIVEN** the model returns an error for every request      
      150 +- **WHEN** a Receipt is processed                             
      151 +- **THEN** the Receipt Needs Review with reason `extraction_fa
          +iled`, not `processing_failed`                                
      152 +                                                              
      153 +#### Scenario: Worker stops every time                        
      154 +- **GIVEN** the worker stops each time it processes a particul
          +ar Receipt                                                    
      155 +- **WHEN** the configured number of Delivery Attempts is used 
          +up                                                            
      156 +- **THEN** the Receipt has status `needs_review` with reason `
          +processing_failed`, and the recorded error says that processin
          +g was interrupted                                             

● ING-06 now says "Delivery Attempts", so I'll use the same term in LED-04
  instead of "processing tries".

  Ran 1 shell command (ctrl+o to expand)

● Next, the posting-policy spec. Duplicates no longer reach the Posting Policy,
  so the two scenarios that combine a Duplicate with rule results need to
  change.

● Update(openspec/changes/receiptlens-core-flow/specs/posting-policy/spec.md)
  ⎿  Added 1 line, removed 1 line
       9  ## ADDED Requirements
      10 
      11  ### Requirement: POL-01 Deterministic decision
      12 -The Posting Policy SHALL use only recorded validation, repair, 
         -currency, category and Duplicate results. It SHALL NOT call a m
         -odel or use model confidence.                                  
      12 +The Posting Policy SHALL use only recorded validation, repair, 
         +currency and category results. It SHALL NOT call a model or use
         + model confidence. It runs only for Receipts that are processed
         +: a Duplicate Needs Review at upload and never reaches it (ING-
         +05).                                                           
      13 
      14  **Type:** constraint (AGENTS.md).
      15 

● Update(openspec/changes/receiptlens-core-flow/specs/posting-policy/spec.md)
  ⎿  Added 2 lines, removed 2 lines
      25  **Open decision:** ADR 2 (conflict 1), group decision.
      26 
      27  #### Scenario: Two conditions
      28 -- **WHEN** a Receipt is a Duplicate and has one Line Item that 
         -is `uncategorized`                                             
      29 -- **THEN** it Needs Review and carries both `duplicate` and `no
         -_category`                                                     
      28 +- **WHEN** a Receipt has no total and has one Line Item that is
         + `uncategorized`                                               
      29 +- **THEN** it Needs Review and carries both `missing_total` and
         + `no_category`                                                 
      30 
      31  ### Requirement: POL-03 Eligible for Auto-posted
      32  A Receipt SHALL be eligible for Auto-posted if and only if no c
          ondition for Needs Review or Provisionally Posted applies. Bein
          g eligible is the decision. The Receipt becomes `auto_posted` o
          nly when its posting is written (LED-03). How the arithmetic re
          sults were reached, by the first Extraction or by a repair, SHA
          LL NOT matter except through the repair classification. The rec
          eipt date SHALL NOT affect eligibility.

● Update(openspec/changes/receiptlens-core-flow/specs/posting-policy/spec.md)
  ⎿  Error: The user doesn't want to proceed with this tool use. The tool use
     was rejected (eg. if it was a file edit, the new_string was NOT written to
     the file). The user provided the following reason for the rejection:  In
     Scenario: Duplicate, you need to be more specific: - **GIVEN** the system
     detected that an uploaded receipt image has the same SHA-256 hash as a
     previously uploaded image
     - **WHEN** the status of the duplicate Receipt is requested
     - **THEN** the response returns status `needs_review` with reason
     `duplicate`
● Update(openspec/changes/receiptlens-core-flow/specs/posting-policy/spec.md)
  ⎿  Added 4 lines, removed 3 lines
      83  - **THEN** the Receipt Needs Review with reason `unreadable_lin
          e_amount`
      84 
      85  ### Requirement: POL-05 Other conditions for Needs Review
      86 -A Receipt SHALL Need Review when any of `extraction_failed`, `s
         -chema_invalid`, `missing_total`, `duplicate`, `currency_conflic
         -t` or `total_out_of_range` applies, or when its repair is class
         -ified `risky`.                                                 
      86 +A Receipt SHALL Need Review when any of `extraction_failed`, `s
         +chema_invalid`, `missing_total`, `currency_conflict` or `total_
         +out_of_range` applies, or when its repair is classified `risky`
         +. Two reasons are set outside the Posting Policy: `duplicate` a
         +t upload (ING-05) and `processing_failed` when processing canno
         +t finish (ING-06).                                             
      87 
      88  **Type:** functional.
      89 
      90  **Open decision:** ADR 2 (conflict 1), group decision.
      91 
      92  #### Scenario: Duplicate
      93 -- **WHEN** a Receipt is a Duplicate and all rules pass         
      94 -- **THEN** it Needs Review with reason `duplicate`             
      93 +- **GIVEN** the system detected that an uploaded receipt image 
         +has the same SHA-256 hash as a previously uploaded image       
      94 +- **WHEN** the status of the duplicate Receipt is requested    
      95 +- **THEN** the response returns status `needs_review` with reas
         +on `duplicate`                                                 
      96 
      97  #### Scenario: Total changed by repair
      98  - **WHEN** repair changed the total and all rules then pass

● Now design.md: the pipeline diagram, the hand-off paragraph and the repair
  order.

● Update(openspec/changes/receiptlens-core-flow/design.md)
  ⎿  Error: The user doesn't want to proceed with this tool use. The tool use
     was rejected (eg. if it was a file edit, the new_string was NOT written to
     the file). The user provided the following reason for the rejection:
     Update the Asynchronous Receipt Processing ADR and the relevant OpenSpec,
     domain model, and glossary sections to reflect the upload workflow below.

     1. Validate the image, compute SHA-256 over the original bytes, and store
        the image unchanged in object storage. If image storage fails, return
        a structured error before creating a Receipt or ProcessingJob.

     2. In one database transaction, check for an exact-byte duplicate and
        persist the appropriate outcome:
        - Duplicate: create a new Receipt linked to the original Receipt,
     … +42 lines (ctrl+o to expand)

● Update(openspec/changes/receiptlens-core-flow/design.md)
  ⎿  Added 5 lines, removed 2 lines
      49       | + new Receipt Status       |
      50       +----------------------------+
      51         fails: nothing written, Receipt stays received,
      52 -       posting runs again (LED-04)                             
      52 +       posting runs again (LED-04); after the Delivery         
      53 +       Attempts are used up: needs_review, processing_failed (I
         +NG-06)                                                         
      54  ```
      55 
      55 -The upload request waits only for the image to be stored and th
         -e job to be queued, not for the model (ING-03). The worker prod
         -uces results and the domain core decides. **Alternative:** let 
         -the worker post directly. Rejected because untrusted output wou
         -ld reach the Ledger without the anti-corruption layer.         
      56 +The upload request waits only for the image to be stored and fo
         +r the Receipt and its ProcessingJob to commit together, not for
         + the model (ING-03). An exact-byte Duplicate gets no Processing
         +Job and is never processed (ING-05). The worker is a separate d
         +eployable unit. It runs the model calls and the deterministic v
         +alidation in its own process, and hands the results to the appl
         +ication layer, which runs the Posting Policy and writes the out
         +come. **Alternative:** let the worker post directly. Rejected b
         +ecause untrusted output would reach the Ledger without the anti
         +-corruption layer.                                             
      57 
      58 +The PostgreSQL-backed queue, claim ownership, Delivery Attempts
         + and how the Repair Limit survives redelivery are decided in th
         +e [asynchronous receipt processing ADR](../../../docs/adr/async
         +hronous-receipt-processing.md).                                
      59 +                                                               
      60  ### Decision and status are separate
      61 
      62  The Posting Policy returns a decision. Only the Ledger module c
          hanges a Receipt Status to `auto_posted`, `provisionally_posted
          ` or `posted`, in the same atomic write as the posting Ledger E
          ntry (INV-9, LED-03). A Receipt is therefore never `auto_posted
          ` without its posting. A failed write leaves it `received`, and
           running posting again is safe because only one posting can be
          active (INV-7). **Alternative:** set the status first and post
          later. Rejected because a crash between the two writes breaks I
          NV-9.

● Update(openspec/changes/receiptlens-core-flow/design.md)
  ⎿  Added 3 lines, removed 3 lines
      88 
      89  ### Repair order and evidence
      90 
      91 -The brief's Repair Loop is the Repair Attempt. Blind Extraction
         -s are an optional first step with their own limit:             
      91 +The brief's Repair Loop is the Repair Attempt. Blind Extraction
         +s are an optional first step. Both share one Repair Limit per R
         +eceipt; the first Extraction does not count (REP-02):          
      92 
      93 -1. Blind Extractions, if their limit is above 0.               
      93 +1. Blind Extractions, up to the configured number, which counts
         + against the Repair Limit.                                     
      94  2. Search for one unique single-Field change among Candidate Va
          lues.
      95 -3. Repair Attempts, up to the Repair Limit.                    
      95 +3. Repair Attempts, with what is left of the Repair Limit.     
      96  4. Classify by comparison with the first Extraction.
      97 
      98  A repair is classified by the evidence for what it changed (`tw
          o_rules`, `one_rule`, and so on), not by the step that produced
           the value. The step is stored separately as the repair source.
           A value from a Repair Attempt that two independent rules confi
          rm can therefore be Auto-posted, and Auto-post Precision can be
           reported per source. That is what the hook asks for. **Alterna
          tive:** make every Repair Attempt value Provisionally Posted. R
          ejected because no repaired Receipt could then be Auto-posted i
          n the "Repair Attempts only" arm, so the hook could not be meas
          ured.

● I'm adding the upload diagram to the ADR and spec, marking the Duplicate's
  HTTP code as an open question, and noting that a worker can claim the job
  before the response reaches the client, starting with the ADR's upload
  section. · summary

● Update(docs/adr/asynchronous-receipt-processing.md)
  ⎿  Added 49 lines, removed 10 lines
       66 
       67  ### 2. Upload: what is saved before the acknowledgement
       68 
       69 +```mermaid                                                    
       70 +flowchart TD                                                  
       71 +    A[Upload] --> B{Valid JPEG or PNG<br/>within size limit?} 
       72 +    B -- no --> E1[Structured error<br/>nothing stored]       
       73 +    B -- yes --> C[SHA-256 over the original bytes<br/>new rec
          +eipt_id]                                                      
       74 +    C --> D[Store image unchanged in object store]            
       75 +    D -- fails --> E2[Structured error<br/>no Receipt, no Proc
          +essingJob]                                                    
       76 +    D -- ok --> T                                             
       77 +                                                              
       78 +    subgraph T [One database transaction]                     
       79 +        H{Hash already<br/>in receipt_content_hashes?}        
       80 +        H -- no: this upload is the original --> O[Insert hash
          + row<br/>Receipt status received<br/>ProcessingJob queued]    
       81 +        H -- yes: exact-byte Duplicate --> P[Receipt status ne
          +eds_review<br/>reason duplicate<br/>duplicate_of = original<br
          +/>no ProcessingJob]                                           
       82 +    end                                                       
       83 +                                                              
       84 +    T -- commit fails --> E3[Structured error<br/>nothing comm
          +itted<br/>image left for cleanup]                             
       85 +    O -- commit --> R1[202 Accepted<br/>receipt_id, status rec
          +eived]                                                        
       86 +    P -- commit --> R2[Response with receipt_id<br/>status nee
          +ds_review<br/>HTTP code: open question]                       
       87 +    O -. after commit .-> W[Worker may claim the job<br/>befor
          +e the client reads the response]                              
       88 +```                                                           
       89 +                                                              
       90 +Steps:                                                        
       91 +                                                              
       92  1. Check the format and size (ING-02). Reject invalid uploads
           before anything is written.
       70 -2. Compute the SHA-256 content hash of the image bytes and gen
          -erate the `receipt_id`.                                       
       71 -3. Store the image bytes, unchanged, in the object store under
          - the content-addressed key `images/sha256/<hash>`. Writing the
          - same bytes twice writes the same object, so this step is safe
          - to repeat.                                                   
       93 +2. Compute the SHA-256 content hash over the original image by
          +tes and generate the `receipt_id`.                            
       94 +3. Store the image bytes, unchanged, in the object store under
          + the content-addressed key `images/sha256/<hash>`. Writing the
          + same bytes twice writes the same object, so this step is safe
          + to repeat. If it fails, return a structured error before any 
          +Receipt or ProcessingJob exists.                              
       95  4. In **one database transaction**:
       73 -   1. `INSERT INTO receipt_content_hashes (content_hash, origi
          -nal_receipt_id) VALUES (…) ON CONFLICT (content_hash) DO NOTHI
          -NG RETURNING original_receipt_id`.                            
       74 -   2. **If a row was inserted**, this Receipt is the original.
          - Insert the Receipt with status `received`, and insert its Pro
          -cessingJob in state `queued`.                                 
       75 -   3. **If the hash already existed**, this Receipt is a Dupli
          -cate. Read `original_receipt_id`, insert the Receipt with stat
          -us `needs_review`, review reason `duplicate` and `duplicate_of
          - = original_receipt_id`. Insert **no** ProcessingJob.         
       76 -5. After the commit, return the `receipt_id` and the Receipt's
          - **actual** status: `202 Accepted` with `received` for an orig
          -inal, `201 Created` with `needs_review` for a Duplicate.      
       96 +   1. `INSERT INTO receipt_content_hashes (content_hash, origi
          +nal_receipt_id) VALUES (:hash, :receipt_id) ON CONFLICT (conte
          +nt_hash) DO NOTHING RETURNING original_receipt_id`.           
       97 +   2. **If a row was returned**, this upload is the original. 
          +Insert the Receipt with status `received` and its image key, a
          +nd insert its ProcessingJob in state `queued`, linked to the `
          +receipt_id`.                                                  
       98 +   3. **If no row was returned**, this upload is an exact-byte
          + Duplicate. Read `original_receipt_id`, insert the Receipt wit
          +h status `needs_review`, review reason `duplicate`, its image 
          +key and `duplicate_of = original_receipt_id`. Insert **no** Pr
          +ocessingJob. Neither Extraction nor the Posting Policy ever ru
          +ns for it.                                                    
       99 +5. Commit. Only after the commit, return a successful response
          + in either case:                                              
      100 +   - original: `202 Accepted` with the `receipt_id` and status
          + `received`;                                                  
      101 +   - Duplicate: the new `receipt_id` and its actual status, `n
          +eeds_review`. The HTTP status code is an [open point](#open-po
          +ints).                                                        
      102 
      103  | Failure | Result |
      104  | --- | --- |
       80 -| Object store write fails (step 3) | Structured error. Nothin
          -g in the database. No Receipt. |                              
       81 -| Database transaction fails (step 4) | Structured error. No R
          -eceipt, no ProcessingJob, no hash row. A new upload of the sam
          -e file is therefore not a Duplicate. An image with no Receipt 
          -is removed by the orphan cleanup task. |                      
      105 +| Validation fails (step 1) | Structured error. Nothing is sto
          +red. |                                                        
      106 +| Object store write fails (step 3) | Structured error. No Rec
          +eipt and no ProcessingJob. Nothing in the database. |         
      107 +| Database transaction fails (step 4 or the commit) | Structur
          +ed error. No Receipt, no ProcessingJob and no hash row from th
          +is upload are committed. A new upload of the same file is ther
          +efore not a Duplicate. The image stays in the object store, be
          +cause the object store is outside the database transaction. If
          + no Receipt refers to it, the orphan cleanup task removes it. 
          +|                                                             
      108  | Response lost after commit (step 5) | The Receipt exists. If
            the user uploads the same file again, the new Receipt is a Du
           plicate. Upload idempotency keys are deferred. |
      109 
       84 -**Concurrent identical uploads.** The primary key on `receipt_
          -content_hashes.content_hash` makes exactly one of them the ori
          -ginal. The other waits on the conflicting insert, sees the com
          -mitted row, and becomes a Duplicate linked to that original. I
          -f the first transaction rolls back, the waiting insert succeed
          -s and that upload becomes the original instead. Either way, ex
          -actly one Receipt per hash is processed.                      
      110 +**Claimed before the client sees the response.** The Processin
          +gJob is visible to workers as soon as the database transaction
          + commits. A worker may claim it, and even finish the Receipt, 
          +before the `202 Accepted` reaches the client. The `received` s
          +tatus in the response is the status at commit. Clients read th
          +e current status with a status query. The API never waits for 
          +a claim or for Extraction.                                    
      111 
       86 -**Guarantee.** A Receipt with status `received` exists if and 
          -only if its ProcessingJob exists. No Receipt is acknowledged w
          -ithout either being processed or already being in the Review Q
          -ueue.                                                         
      112 +**Concurrent identical uploads.** `content_hash` is the primar
          +y key of `receipt_content_hashes`, so PostgreSQL lets only one
          + database transaction insert a given hash:                    
      113 
      114 +- The first upload inserts the row and becomes the original.  
      115 +- A second upload with the same hash, running at the same time
          +, blocks on the conflicting insert until the first database tr
          +ansaction ends.                                               
      116 +  - If the first commits, `ON CONFLICT DO NOTHING` returns no 
          +row. The second upload reads `original_receipt_id` from the co
          +mmitted row and becomes a Duplicate linked to it, with no Proc
          +essingJob.                                                    
      117 +  - If the first rolls back, the second insert succeeds and th
          +e second upload becomes the original instead.                 
      118 +                                                              
      119 +Either way, exactly one Receipt per hash is the original and h
          +as a ProcessingJob. A `SELECT` before the insert would not giv
          +e this guarantee (see [Alternatives](#alternatives)).         
      120 +                                                              
      121 +**Guarantees.**                                               
      122 +                                                              
      123 +- Only Receipts that require background processing have a Proc
          +essingJob: a Receipt has a ProcessingJob if and only if it is 
          +not a Duplicate.                                              
      124 +- Every Receipt with status `received` has a ProcessingJob.   
      125 +- No upload is acknowledged unless its Receipt is either going
          + to be processed or already in the Review Queue.              
      126 +                                                              
      127  ### 3. Database-backed queue
      128 
      129  `processing_jobs`:

● Update(docs/adr/asynchronous-receipt-processing.md)
  ⎿  Added 1 line
      281 
      282  ## Open points
      283 
      284 +- **HTTP status code for a Duplicate upload.** The response ca
          +rries the new `receipt_id` and status `needs_review`, and the 
          +upload is complete, so `202 Accepted` would be misleading. Can
          +didates: `201 Created`, or `200 OK`. Decide with the OpenAPI c
          +ontract.                                                      
      285  - Final values of every [starting value](#starting-values), me
           asured on `dev`.
      286  - ADR 11 still has to decide the event store and the object st
           ore product.
      287  - ADR 16 still has to decide the rest of the stack. PostgreSQL
            is fixed by this ADR.

● Update(openspec/changes/receiptlens-core-flow/specs/receipt-ingestion/spec.md)
  ⎿  Added 2 lines, removed 2 lines
      45  3. A durable ProcessingJob that refers to the `receipt_id` is s
          aved **in the same database transaction** as the Receipt.
      46  4. That database transaction has committed.
      47 
      48 -The acknowledgement SHALL contain the `receipt_id` and the stat
         -us `received`. It SHALL NOT wait for a worker to claim the Proc
         -essingJob or for Extraction to finish.                         
      48 +The acknowledgement SHALL contain the `receipt_id` and the stat
         +us `received`, which is the status at commit. It SHALL NOT wait
         + for a worker to claim the ProcessingJob or for Extraction to f
         +inish. A worker MAY claim the ProcessingJob before the client r
         +eceives the acknowledgement.                                   
      49 
      50 -If storing the image fails, or the database transaction does no
         -t commit, the system SHALL return a structured error, and neith
         -er the Receipt nor its ProcessingJob SHALL be saved. Every Rece
         -ipt with status `received` SHALL be processed without another u
         -pload. The current receipt status SHALL be available at any tim
         -e.                                                             
      50 +If storing the image fails, the system SHALL return a structure
         +d error before any Receipt or ProcessingJob exists. If the data
         +base transaction does not commit, the system SHALL return a str
         +uctured error, and no Receipt and no ProcessingJob from that up
         +load SHALL be saved. The stored image MAY remain until it is cl
         +eaned up. Every Receipt with status `received` SHALL be process
         +ed without another upload. The current receipt status SHALL be 
         +available at any time.                                         
      51 
      52  **Type:** quality attribute (reliability, responsiveness).
      53 

● Update(openspec/changes/receiptlens-core-flow/specs/receipt-ingestion/spec.md)
  ⎿  Added 1 line, removed 1 line
      74  #### Scenario: Exact Duplicate is not handed off
      75  - **GIVEN** a Receipt exists for the same image bytes
      76  - **WHEN** a user uploads those bytes again
      77 -- **THEN** the response contains the new Receipt's actual statu
         -s, `needs_review`, not `202 Accepted` with `received`          
      77 +- **THEN** the response contains the new `receipt_id` and its a
         +ctual status, `needs_review`, and the status is never `received
         +`                                                              
      78  - **AND** no ProcessingJob refers to the new Receipt
      79 
      80  #### Scenario: Accepted while no worker runs

● Next I'll state in ING-05 that the Posting Policy never runs for a Duplicate,
  and redo the design.md diagram so both paths commit before returning.

● Update(openspec/changes/receiptlens-core-flow/specs/receipt-ingestion/spec.md)
  ⎿  Added 1 line, removed 1 line
      107  - **THEN** the Receipt has at most one active posting
      108 
      109  ### Requirement: ING-05 Duplicate detection
      110 -The system SHALL compute a SHA-256 content hash of the uploade
          -d image bytes. When an earlier Receipt has the same hash, the 
          -system SHALL create a new Receipt that refers to the original 
          -Receipt, with status `needs_review` and review reason `duplica
          -te`, and SHALL return that status in the upload response. It S
          -HALL NOT create a ProcessingJob for it, and SHALL NOT run Extr
          -action or any other model call on it. Of several uploads with 
          -the same bytes, exactly one SHALL be the original, also when t
          -hey arrive at the same time. Detection SHALL NOT use AI.      
      110 +The system SHALL compute a SHA-256 content hash of the uploade
          +d image bytes. When an earlier Receipt has the same hash, the 
          +system SHALL create a new Receipt that refers to the original 
          +Receipt, with status `needs_review` and review reason `duplica
          +te`, and SHALL return that status in the upload response. It S
          +HALL NOT create a ProcessingJob for it, SHALL NOT run Extracti
          +on or any other model call on it, and SHALL NOT run the Postin
          +g Policy for it. The Duplicate Receipt and its link to the ori
          +ginal SHALL be committed before the response is returned. Of s
          +everal uploads with the same bytes, exactly one SHALL be the o
          +riginal, also when they arrive at the same time. Detection SHA
          +LL NOT use AI.                                                
      111 
      112  Out of scope for this change: upload idempotency keys, and mat
           ching different photos of the same paper receipt.
      113 

● Update(openspec/changes/receiptlens-core-flow/design.md)
  ⎿  Added 15 lines, removed 3 lines
      25  ### Pipeline
      26 
      27  ```
      28 -upload --> store image --> queue job --> return receipt id (sta
         -tus received)                                                  
      29 -                                |              or a structured 
         -error (ING-03)                                                 
      30 -                                v                              
      28 +upload --> validate --> SHA-256 --> store image (fails: error, 
         +no Receipt)                                                    
      29 +                                        |                      
      30 +              one database transaction: exact-byte Duplicate?  
      31 +              |                                          |     
      32 +        yes (ING-05)                               no (ING-03) 
      33 +   Receipt needs_review, reason            Receipt received    
      34 +   duplicate, linked to original,          + ProcessingJob     
      35 +   no ProcessingJob                                |           
      36 +              |                                    |           
      37 +           commit --> new receipt id,           commit --> 202 
         +Accepted,                                                      
      38 +                      status needs_review                  stat
         +us received                                                    
      39 +                                                   |           
      40 +                                (transaction fails: error, noth
         +ing committed)                                                 
      41 +                                                   |           
      42 +                                                   v  worker cl
         +aims the ProcessingJob                                         
      43                +------- worker --------+
      44                | extraction       [AI] |
      45                | schema validation     |

● Now the domain model: the lifecycle, an infrastructure note for ProcessingJob,
  and answers to Q3 and Q4.

● Update(docs/domain-model.md)
  ⎿  Added 3 lines, removed 1 line
       95 
       96  ```mermaid
       97  stateDiagram-v2
       98 -    [*] --> received : receipt upload                         
       98 +    [*] --> received : receipt upload (not a Duplicate)       
       99 +    [*] --> needs_review : Duplicate upload (reason duplicate,
          + never processed)                                             
      100      received --> auto_posted : all Auto-posted conditions hold
            and the posting entry is appended
      101      received --> needs_review : any condition fails
      102 +    received --> needs_review : Delivery Attempts used up (rea
          +son processing_failed)                                        
      103      needs_review --> posted : Reviewer confirms (with or witho
           ut Corrections)
      104      needs_review --> rejected : Reviewer rejects (not a receip
           t, unreadable, Duplicate)
      105      auto_posted --> auto_posted : Correction (reversal + new p
           osting)

● Update(docs/domain-model.md)
  ⎿  Added 5 lines, removed 1 line
      106      posted --> posted : Correction (reversal + new posting)
      107  ```
      108 
      109 -`received` covers Extraction, Repair Attempts, Arithmetic Vali
          -dation and the Ledger write. A receipt becomes `auto_posted` o
          -nly when its posting Ledger Entry has been appended (INV-9). I
          -f the append fails, nothing is written: the receipt stays `rec
          -eived` and posting is retried. The retry is safe because INV-7
          - allows only one active posting. The decision is made once, af
          -ter the last Repair Attempt, so a receipt never moves from `au
          -to_posted` back to `needs_review`. A posted receipt is fixed w
          -ith a Correction, not by reopening it.                        
      109 +`received` covers Extraction, Repair Attempts, Arithmetic Vali
          +dation and the Ledger write. A receipt becomes `auto_posted` o
          +nly when its posting Ledger Entry has been appended (INV-9). I
          +f the append fails, nothing is written: the receipt stays `rec
          +eived` and posting runs again. Running it again is safe becaus
          +e INV-7 allows only one active posting. The decision is made o
          +nce, after the last Repair Attempt, so a receipt never moves f
          +rom `auto_posted` back to `needs_review`. A posted receipt is 
          +fixed with a Correction, not by reopening it.                 
      110 
      111 +A **Duplicate** never enters `received`. It is created directl
          +y as `needs_review` with reason `duplicate`, linked to the ori
          +ginal Receipt, in the same database transaction as the upload.
          + It is never extracted and the Posting Policy never runs for i
          +t. Only Receipts that require background processing (every Rec
          +eipt that is not a Duplicate) have a ProcessingJob.           
      112 +                                                              
      113 +If processing fails for a technical reason (a stopped worker, 
          +a storage error, Ledger writes that keep failing) on every all
          +owed Delivery Attempt, the receipt moves to `needs_review` wit
          +h reason `processing_failed`, and the underlying error is kept
          + with it. This is distinct from `extraction_failed`, which mea
          +ns the model itself failed. Redelivery never breaks INV-7: the
          + final write only applies while the receipt is still `received
          +` and the worker still owns the job. The mechanism is in the [
          +asynchronous receipt processing ADR](adr/asynchronous-receipt-
          +processing.md).                                               
      114 +                                                              
      115  `auto_posted` and `posted` are kept as separate statuses on pu
           rpose. The project hook asks *what precision auto-posted recei
           pts actually reach*. That can only be measured if receipts pos
           ted by the system and receipts confirmed by a human stay disti
           nguishable. An `auto_posted` receipt keeps that status after a
            Correction. The Correction itself is the evidence that the au
           tomatic posting was wrong, which is how auto-post precision ca
           n be counted from the Ledger.
      116 
      117  ## 4. DDD building blocks

● Update(docs/domain-model.md)
  ⎿  Added 2 lines
      151  | **Extraction** | Yes: VLM for Fields, LLM for Expense Catego
           ry | Raw model output, Repair Attempts | Output is **untrusted
           **: it is a proposal |
      152  | **Ledger** | No | Receipt status, Ledger Entries, Correction
           s, Duplicate detection, currency normalisation | Deterministic
            and auditable |
      153 
      154 +**ProcessingJob** and **Delivery Attempt** are infrastructure 
          +concepts, not domain entities. They belong to neither context 
          +and appear in no invariant. They only decide *when* the worker
          + runs. The domain rules (INV-1 to INV-9) hold whatever happens
          + to a ProcessingJob. See the [asynchronous receipt processing 
          +ADR](adr/asynchronous-receipt-processing.md).                 
      155 +                                                              
      156  An **anti-corruption layer** sits between them: schema validat
           ion (Pydantic) of the model output, then Arithmetic Validation
           . Model output reaches the Ledger only through this layer. Ins
           ide the Extraction context, labels may follow the VLM's or COR
           D's names (`menu.nm`, `total.total_price`). The layer maps the
           m to our terms (`LineItem.description`, `Receipt.total`), so n
           ames from the dataset and from the model's training data do no
           t leak into the domain. The domain core has no import of an LL
           M SDK (course requirement 1.3).
      157 
      158  ## 7. Where AI is and is not used (domain view)

● Update(docs/domain-model.md)
  ⎿  Added 2 lines, removed 2 lines
      184  | --- | --- | --- | --- |
      185  | Q1 | How should discounts and tax-inclusive prices be handle
           d? | Add an optional `discount` Amount and subtract it. Also a
           ccept receipts whose line prices already include tax and servi
           ce (Σ lines = subtotal + tax). Evidence in §10: 8 of 66 correc
           tly labelled receipts with a subtotal fail INV-1 only because
           of tax-inclusive prices, and 6 of 100 have a discount. Void li
           nes: none in the dev split. | OpenSpec [#1](https://github.com
           /tevel-schlez/ReceiptLens/issues/1) |
      186  | Q2 | Is equality exact, or is a tolerance allowed for roundi
           ng? | Allow a tolerance of 1 (rupiah) in the arithmetic rules.
            Amounts like `Rp 5272.73` exist, and a tolerance of 1 adds 2
           passing receipts over exact equality (§10). Amounts themselves
            stay integers. | OpenSpec [#1](https://github.com/tevel-schle
           z/ReceiptLens/issues/1) |
      187 -| Q3 | What is the Repair Limit? | Set in the repair-loop ADR.
          - The glossary refers to it by name only. | ADR [#2](https://gi
          -thub.com/tevel-schlez/ReceiptLens/issues/2) |                 
      188 -| Q4 | Should duplicates be detected by a hash of the image by
          -tes or a hash of the extracted Fields? | Image bytes (SHA-256)
          -, as in the project brief. It only catches re-uploads of the s
          -ame file. | ADR [#2](https://github.com/tevel-schlez/ReceiptLe
          -ns/issues/2) |                                                
      187 +| Q3 | What is the Repair Limit? | **Decided (shape):** one sh
          +ared limit per Receipt on Blind Extractions and Repair Attempt
          +s together; the first Extraction does not count; the count sur
          +vives redelivery. **Value:** starting value 4 (up to 3 Blind E
          +xtractions), measured on `dev`. | [Async ADR](adr/asynchronous
          +-receipt-processing.md) §6, value in ADR 10 ([m1-decisions.md]
          +(adr/m1-decisions.md)) |                                      
      188 +| Q4 | Should duplicates be detected by a hash of the image by
          +tes or a hash of the extracted Fields? | **Decided:** image by
          +tes (SHA-256), as in the project brief. It only catches re-upl
          +oads of the same file. A Duplicate goes straight to `needs_rev
          +iew` and is not processed. Matching different photos of one re
          +ceipt is deferred. | [Async ADR](adr/asynchronous-receipt-proc
          +essing.md) §2 |                                               
      189  | Q5 | Which date does the monthly export use when a receipt h
           as no date? | `receipt_date` if present, else `posted_at` | Op
           enSpec [#1](https://github.com/tevel-schlez/ReceiptLens/issues
           /1) |
      190  | Q6 | What is the closed list of Expense Categories? | A shor
           t closed list, including `other`. It is labelled by the team (
           team-labelled dimension). | OpenSpec [#1](https://github.com/t
           evel-schlez/ReceiptLens/issues/1) |
      191  | Q7 | What if the receipt prints no subtotal? | Use Σ line am
           ounts as the subtotal. 33 of 100 dev receipts have no subtotal
           , and 32 of those satisfy Σ lines + tax + service = total. Und
           er the brief's rules, all 33 would always Need Review. | OpenS
           pec [#1](https://github.com/tevel-schlez/ReceiptLens/issues/1)
            |

● Now the glossary, starting with Duplicate and the new Delivery Attempt entry,
  which goes just before it in alphabetical order.

● Update(docs/glossary.md)
  ⎿  Added 22 lines, removed 6 lines
      276 
      277  **Source / decision:** [P1 project brief](https://github.com/m
           elhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--
           receiptlens-receipts-to-an-auditable-expense-ledger-vlm) ("cor
           rections are events"), domain-model.md INV-6. Storage is decid
           ed in the ADR ([#2](https://github.com/tevel-schlez/ReceiptLen
           s/issues/2)).
      278 
      279 +### Delivery Attempt                                          
      280 +                                                              
      281 +**Definition:** *Technical term.* One claim of a ProcessingJob
          + by a worker. A claim that ends in a crash or a technical erro
          +r still counts. When the configured number of Delivery Attempt
          +s is used up, the Receipt Needs Review with reason `processing
          +_failed`.                                                     
      282 +                                                              
      283 +**Not to be confused with:** *Repair Attempt* — a Repair Attem
          +pt is a model call because a rule failed, and counts against t
          +he Repair Limit. A Delivery Attempt is the worker running the 
          +whole job again because processing failed. Neither counts agai
          +nst the other.                                                
      284 +                                                              
      285 +**Avoid:** retry (alone), re-run, redelivery count            
      286 +                                                              
      287 +**Code name:** `processing_jobs.attempt_count`, `processing_jo
          +bs.max_attempts` (proposed)                                   
      288 +                                                              
      289 +**Example:** The worker stops during Extraction. The claim exp
          +ires, another worker claims the job, and that is Delivery Atte
          +mpt 2.                                                        
      290 +                                                              
      291 +**Related:** [[ProcessingJob]], [[Needs Review]], [[Repair Att
          +empt]]                                                        
      292 +                                                              
      293 +**Source / decision:** [Asynchronous receipt processing ADR](a
          +dr/asynchronous-receipt-processing.md) §3–§5                  
      294 +                                                              
      295  ### Duplicate
      296 
      281 -**Definition:** A Receipt whose content hash (SHA-256 of the u
          -ploaded image bytes) equals the content hash of a Receipt uplo
          -aded earlier. Detection is deterministic.                     
      297 +**Definition:** A Receipt whose content hash (SHA-256 of the u
          +ploaded image bytes) equals the content hash of an earlier Rec
          +eipt, the original. Detection is deterministic and happens at 
          +upload. A Duplicate is created directly with status `needs_rev
          +iew` and review reason `duplicate`, refers to the original, an
          +d is never processed: it has no ProcessingJob, no Extraction a
          +nd no Posting Policy decision. Of several identical uploads, e
          +ven simultaneous ones, exactly one is the original.           
      298 
      283 -**Not to be confused with:** *Two purchases from the same shop
          -* — two different photos are never Duplicates, even if every F
          -ield matches.                                                 
      299 +**Not to be confused with:** *Two purchases from the same shop
          +* — two different photos are never Duplicates, even if every F
          +ield matches. Matching different photos of one paper receipt i
          +s deferred.                                                   
      300 
      301  **Avoid:** copy, repeat, double
      302 
      287 -**Code name:** `Receipt.content_hash` (proposed), review reaso
          -n `duplicate`                                                 
      303 +**Code name:** `Receipt.content_hash`, `Receipt.duplicate_of` 
          +(proposed), review reason `duplicate`                         
      304 
      289 -**Example:** The same file `IMG_0042.jpg` is uploaded twice. T
          -he second upload is a Duplicate and Needs Review.             
      305 +**Example:** The same file `IMG_0042.jpg` is uploaded twice. T
          +he second upload returns a new receipt id with status `needs_r
          +eview`, reason `duplicate`, and refers to the first.          
      306 
      291 -**Related:** [[Receipt]], [[Needs Review]]                    
      307 +**Related:** [[Receipt]], [[Needs Review]], [[ProcessingJob]] 
      308 
      293 -**Source / decision:** [P1 project brief](https://github.com/m
          -elhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--
          -receiptlens-receipts-to-an-auditable-expense-ledger-vlm) ("dup
          -licate detection (content hash)"). Hashing the image bytes vs.
          - the Fields is open (Q4, [#2](https://github.com/tevel-schlez/
          -ReceiptLens/issues/2)).                                       
      309 +**Source / decision:** [P1 project brief](https://github.com/m
          +elhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--
          +receiptlens-receipts-to-an-auditable-expense-ledger-vlm) ("dup
          +licate detection (content hash)"). Image bytes, not Fields (Q4
          +), and immediate review: [asynchronous receipt processing ADR]
          +(adr/asynchronous-receipt-processing.md) §2.                  
      310 
      311  ### Expense Category
      312 

● Update(docs/glossary.md)
  ⎿  Added 12 lines, removed 9 lines
      456 
      457  ### Needs Review
      458 
      459 -**Definition:** The status of a Receipt where at least one Aut
          -o-posted condition (AP-1 to AP-5) is false. The Receipt waits 
          -in the Review Queue, and every failed condition is stored as a
          - review reason.                                               
      459 +**Definition:** The status of a Receipt where at least one Aut
          +o-posted condition (AP-1 to AP-5) is false, or could not be ev
          +aluated because processing failed. The Receipt waits in the Re
          +view Queue, and every reason is stored as a review reason.    
      460 
      461 -| Review reason | Failed condition |                          
      462 -| --- | --- |                                                 
      463 -| `extraction_failed` | AP-1: no output (error or timeout) |  
      464 -| `schema_invalid` | AP-1: output does not pass schema validat
          -ion |                                                         
      465 -| `missing_total` | AP-2 |                                    
      466 -| `arithmetic_failed` | AP-3: a rule is still violated when th
          -e Repair Limit is reached |                                   
      467 -| `duplicate` | AP-4 |                                        
      468 -| `no_category` | AP-5 |                                      
      461 +| Review reason | Failed condition | Set by |                 
      462 +| --- | --- | --- |                                           
      463 +| `extraction_failed` | AP-1: the model returned no output (er
          +ror or timeout) after the configured tries and fallback | Post
          +ing Policy |                                                  
      464 +| `schema_invalid` | AP-1: output does not pass schema validat
          +ion | Posting Policy |                                        
      465 +| `missing_total` | AP-2 | Posting Policy |                   
      466 +| `arithmetic_failed` | AP-3: a rule is still violated when th
          +e Repair Limit is reached | Posting Policy |                  
      467 +| `duplicate` | AP-4: set at upload. The Receipt is never proc
          +essed. | Ingestion |                                          
      468 +| `no_category` | AP-5 | Posting Policy |                     
      469 +| `processing_failed` | None could be evaluated: every Deliver
          +y Attempt failed for a technical reason (stopped worker, stora
          +ge error, Ledger writes that keep failing). The underlying err
          +or is stored with the Receipt. | Processing, after the last De
          +livery Attempt |                                              
      470 
      471 +`extraction_failed` is only for a failure of the model. A tech
          +nical failure of the processing itself is always `processing_f
          +ailed`.                                                       
      472 +                                                              
      473  **Not to be confused with:** *Human Review* — see that entry.
      474 
      475  **Avoid:** flagged, rejected, failed, pending, escalated, manu
           al

● Update(docs/glossary.md)
  ⎿  Added 7 lines, removed 7 lines
      702 
      703  ### Repair Limit
      704 
      705 -**Definition:** The maximum number of Repair Attempts for one 
          -Receipt. When it is reached and a rule is still violated, the 
          -Receipt Needs Review with reason `arithmetic_failed`.         
      705 +**Definition:** The maximum number of Blind Extractions and Re
          +pair Attempts together for one Receipt: one shared limit. The 
          +first Extraction does not count. The configured number of Blin
          +d Extractions counts against it, and what is left is available
          + for Repair Attempts. The count holds for the Receipt as a who
          +le: a repair call that was started counts even if the worker s
          +topped before saving it, and a new Delivery Attempt does not r
          +eset it. When the limit is reached and a rule is still violate
          +d, the Receipt Needs Review with reason `arithmetic_failed`.  
      706 
      707 -**Not to be confused with:** *Token budget* — the Repair Limit
          - counts attempts. Token cost is measured separately for the ho
          -ok evaluation.                                                
      707 +**Not to be confused with:** *Token budget* — the Repair Limit
          + counts model calls. Token cost is measured separately for the
          + hook evaluation. *Delivery Attempts* — those count how often 
          +the whole job ran, not repair calls.                          
      708 
      709 -**Avoid:** retry limit, max retries, repair budget            
      709 +**Avoid:** retry limit, max retries, repair budget, Blind Extr
          +action limit                                                  
      710 
      711 -**Code name:** `REPAIR_LIMIT` config value (proposed)         
      711 +**Code name:** `REPAIR_LIMIT` and `BLIND_EXTRACTIONS` config v
          +alues (proposed)                                              
      712 
      713 -**Example:** With a Repair Limit of 2, a receipt gets at most 
          -3 Extraction calls: the first one and 2 repairs.              
      713 +**Example:** With a Repair Limit of 4 and 3 Blind Extractions,
          + a failing receipt gets at most 5 Extraction calls: the first 
          +one, 3 Blind Extractions and 1 Repair Attempt. If the worker s
          +tops after the third Blind Extraction, the next Delivery Attem
          +pt may make only that 1 Repair Attempt.                       
      714 
      715 -**Related:** [[Repair Attempt]], [[Repair Loop]], [[Needs Revi
          -ew]]                                                          
      715 +**Related:** [[Repair Attempt]], [[Blind Extraction]], [[Repai
          +r Loop]], [[Needs Review]], [[Delivery Attempt]]              
      716 
      717 -**Source / decision:** [#1](https://github.com/tevel-schlez/Re
          -ceiptLens/issues/1) ("repair limit"). The value is set in the 
          -repair-loop ADR ([#2](https://github.com/tevel-schlez/ReceiptL
          -ens/issues/2)) (Q3).                                          
      717 +**Source / decision:** [#1](https://github.com/tevel-schlez/Re
          +ceiptLens/issues/1) ("repair limit"). Shared limit and persist
          +ence across redelivery: [asynchronous receipt processing ADR](
          +adr/asynchronous-receipt-processing.md) §6. The value starts a
          +t 4 and is measured on `dev` (Q3, ADR 10 in [m1-decisions.md](
          +adr/m1-decisions.md)).                                        
      718 
      719  ### Repair Loop
      720 

● Update(docs/glossary.md)  ⎿  Added 1 line, removed 1 line
      688 
      689  **Definition:** One retry of Extraction after Arithmetic Valid
           ation fails. The worker re-prompts the VLM with the same image
            and the violated rule, and runs Arithmetic Validation again o
           n the new output. Each attempt is counted, and its tokens are
           recorded.
      690 
      691 -**Not to be confused with:** *Correction* — see that entry. A 
          -retry after a network error is also not a Repair Attempt, beca
          -use no rule was violated.                                     
      691 +**Not to be confused with:** *Correction* — see that entry. A 
          +retry after a network error is also not a Repair Attempt, beca
          +use no rule was violated. Nor is a *Delivery Attempt* — see th
          +at entry. Repair Attempts and Blind Extractions share the Repa
          +ir Limit.                                                     
      692 
      693  **Avoid:** retry (alone), re-extraction, self-correction, fix
      694 

● Update(docs/glossary.md)
  ⎿  Added 1 line, removed 1 line
      210 
      211  **Status:** Proposed, pending team decision.
      212 
      213 -**Definition:** An additional Extraction of the same image, ma
          -de after a rule fails, where the model is not told which rule 
          -failed or what it returned before.                            
      213 +**Definition:** An additional Extraction of the same image, ma
          +de after a rule fails, where the model is not told which rule 
          +failed or what it returned before. Blind Extractions count aga
          +inst the Repair Limit, which they share with Repair Attempts. 
      214 
      215  **Not to be confused with:** *Repair Attempt* — a Repair Attem
           pt tells the model which rule was violated. A Blind Extraction
            does not.
      216 

● Update(docs/glossary.md)
  ⎿  Added 4 lines, removed 2 lines
      672 
      673  ### Receipt Status
      674 
      675 -**Definition:** Where a Receipt is in its lifecycle. It is exa
          -ctly one of `received`, `auto_posted`, `needs_review`, `posted
          -` or `rejected`. `received` lasts until the posting decision i
          -s made and, for a posted receipt, its Ledger Entry is written.
          - The diagram is in domain-model.md §3.                        
      675 +**Definition:** Where a Receipt is in its lifecycle. It is exa
          +ctly one of `received`, `auto_posted`, `needs_review`, `posted
          +` or `rejected`. `received` lasts until the posting decision i
          +s made and, for a posted receipt, its Ledger Entry is written.
          + A Duplicate skips `received` and starts as `needs_review`. A 
          +Receipt whose Delivery Attempts are all used up moves from `re
          +ceived` to `needs_review` with reason `processing_failed`. The
          + diagram is in domain-model.md §3.                            
      676 
      677 +**Not to be confused with:** *ProcessingJob state* — `queued`,
          + `running`, `done` and `dead` describe the background job, not
          + the Receipt.                                                 
      678 +                                                              
      679  **Avoid:** state, stage, phase
      680 
      681  **Code name:** `ReceiptStatus` (enum, proposed)
      682 
      681 -**Example:** After upload and Extraction a Receipt is `receive
          -d`, then becomes `auto_posted` or `needs_review`.             
      683 +**Example:** After upload a Receipt is `received`, then become
          +s `auto_posted` or `needs_review`. A Duplicate upload is `need
          +s_review` from the start.                                     
      684 
      685  **Related:** [[Auto-posted]], [[Needs Review]], [[Human Review
           ]]
      686 

● Update(docs/glossary.md)
  ⎿  Added 16 lines
      606 
      607  **Source / decision:** [ADR 2](adr/m1-decisions.md)
      608 
      609 +### ProcessingJob                                             
      610 +                                                              
      611 +**Definition:** *Technical term.* The durable record of backgr
          +ound work for one Receipt that requires processing. It is save
          +d in the same database transaction as the Receipt, before the 
          +upload is acknowledged. Only Receipts that are not Duplicates 
          +have one. Its state is `queued`, `running`, `done` (the Receip
          +t was decided) or `dead` (every Delivery Attempt failed). It i
          +s an infrastructure concept, not a domain entity.             
      612 +                                                              
      613 +**Not to be confused with:** *Receipt Status* — the Processing
          +Job's state describes the job. The Receipt Status describes th
          +e Receipt.                                                    
      614 +                                                              
      615 +**Avoid:** task, message, job (alone, in specs)               
      616 +                                                              
      617 +**Code name:** `processing_jobs` table (proposed)             
      618 +                                                              
      619 +**Example:** An upload of a new image commits a Receipt `recei
          +ved` and a ProcessingJob `queued`, then returns `202 Accepted`
          +. A worker claims the job and the job ends `done`.            
      620 +                                                              
      621 +**Related:** [[Delivery Attempt]], [[Receipt Status]], [[Dupli
          +cate]]                                                        
      622 +                                                              
      623 +**Source / decision:** [Asynchronous receipt processing ADR](a
          +dr/asynchronous-receipt-processing.md) §2–§3                  
      624 +                                                              
      625  ### Proposed Correction
      626 
      627  **Status:** Proposed, pending team decision.

  Ran 1 shell command (ctrl+o to expand)

● I took "job (alone)" off the ProcessingJob Avoid list, because the brief and
  tasks.md both say "job queue". Next, m1-decisions.md: ADR 3's limits and the
  rows for ADRs 10, 11 and 16.

  Read 1 file (ctrl+o to expand)

● Update(docs/adr/m1-decisions.md)
  ⎿  Error: The user doesn't want to proceed with this tool use. The tool use
     was rejected (eg. if it was a file edit, the new_string was NOT written to
     the file). The user provided the following reason for the rejection:  No,
     you can delete m1-decisions.md, we wont need it since we are specifying our
     decisions in the other 3 files in adr

● Update(docs/adr/m1-decisions.md)
  ⎿  Rejected update to docs/adr/m1-decisions.md

● Update(docs/adr/m1-decisions.md)
  ⎿  Rejected update to docs/adr/m1-decisions.md

● Update(docs/adr/m1-decisions.md)
  ⎿  Rejected update to docs/adr/m1-decisions.md

● Update(docs/adr/m1-decisions.md)
  ⎿  Rejected update to docs/adr/m1-decisions.md

● Update(docs/adr/m1-decisions.md)
  ⎿  Rejected update to docs/adr/m1-decisions.md

❯ keep the edit

● Your two messages conflict, and deleting m1-decisions.md can't be undone, so
  I'm checking with you first. All six of my edits to that file were rejected,
  and my other changes today (ADR, specs, design.md, domain model, glossary) are
  still in place. · summary

● Answered Claude's questions:
  ⎿  · What should happen to docs/adr/m1-decisions.md (Roni's file from PR #6)?
     Note: ~25 links point to it — every '[ADR n](adr/m1-decisions.md)' in the
     glossary, plus proposal.md, design.md, tasks.md and the journal — so
     deleting it breaks those links unless they are repointed. → Delete it,
     repoint links

● I'll delete the file and repoint the links. First, every reference to it:

  Searched for 1 pattern, ran 1 shell command (ctrl+o to expand)

● There are 39 references outside history/: I'll link the async-ADR decisions to
  that ADR, point ADRs 1–8 at PR #6's commit 6d76b4f since they have no file
  yet, and leave the history/ transcripts untouched. · summary

  Ran 1 shell command (ctrl+o to expand)

● The only remaining mentions are plain text in historical journal entries and
  in task 1.7, which records that the file was removed. Now tasks.md and
  proposal.md, to match the new behaviour.

  Ran 1 shell command (ctrl+o to expand)

● openspec validate --strict now fails because it treats warnings as errors, and
  the new requirement texts exceed the 500-character limit. I'm measuring them
  first. · summary

  Ran 1 shell command (ctrl+o to expand)

● I'm splitting the five longest requirements (ING-03, ING-05, REP-02, LED-04,
  ING-06) so each states one behaviour, and adding new ING-07, ING-08, ING-09
  and REP-11 for the hand-off, processing, uniqueness and repair-count cases.
  · summary

  Ran 1 shell command (ctrl+o to expand)

● Only ING-03 is still a little over. I'll tighten its first sentence without
  dropping any of the four conditions.

  Ran 1 shell command (ctrl+o to expand)

● Strict validation passes. Now a consistency sweep for stale wording and
  requirement counts.

  Ran 1 shell command (ctrl+o to expand)
● Those matches are all intentional: history in the Context section, the
  Alternatives table, and the Avoid list. One fix left: the ADR's Related row
  still says ING-01 to ING-06.

  Ran 1 shell command (ctrl+o to expand)

● Last check before showing the diff: every relative link in the changed files
  should resolve.

  Ran 1 shell command (ctrl+o to expand)

● Now the diff by file. The merge with PR #6 is already committed (3e47612), so
  this shows only today's uncommitted changes.

  Ran 4 shell commands (ctrl+o to expand)

● The repair spec has a stray double blank line where I moved the restart
  scenario out. Fixing that:

  Ran 1 shell command (ctrl+o to expand)

● The ADR and the aligned OpenSpec, domain model and glossary sections are
  updated, and m1-decisions.md is deleted. Nothing from this round is committed.
  The one commit I made is the merge of PR #6 into this branch (3e47612), which
  you chose earlier. openspec validate receiptlens-core-flow --strict passes
  (81 requirements, 177 scenarios), and every relative link in the changed files
  resolves.

  Changes by file

  File: docs/adr/asynchronous-receipt-processing.md (new)
  Change: Marked Accepted. Covers the separate worker and what it owns, an
    upload flowchart in which both successful paths commit before responding
    and only the original upload gets a ProcessingJob, and the failure cases.
    Explains how PostgreSQL keeps concurrent identical uploads safe (ON
    CONFLICT on the content hash), how a worker must still own its claim
    before saving anything, and when processing_failed is used. Also records
    the shared Repair Limit that survives redelivery, the three separate
    limits and the starting values.
  ────────────────────────────────────────
  File: docs/adr/m1-decisions.md
  Change: Deleted. ADRs 1–8 and the conflicts table are still linked, at PR
    #6's commit 6d76b4f on GitHub.
  ────────────────────────────────────────
  File: receipt-ingestion/spec.md
  Change: ING-03 lists the four conditions for 202 Accepted and says exact
    Duplicates skip processing. ING-05 covers Duplicates. New ING-06
    (processing failures that end in Needs Review), ING-07 (a failed hand-off
    saves nothing), ING-08 (every accepted Receipt gets processed) and ING-09
    (exactly one original per image). The new and changed scenarios use
    Given/When/Then.
  ────────────────────────────────────────
  File: extraction-repair/spec.md
  Change: REP-02 is now one shared Repair Limit. New REP-11 says the repair
    count survives restarts.
  ────────────────────────────────────────
  File: expense-ledger/spec.md
  Change: LED-04: posting writes that fail every time count as a failed
    Delivery Attempt, so the Receipt ends in Needs Review with
    processing_failed.
  ────────────────────────────────────────
  File: posting-policy/spec.md
  Change: POL-01 and POL-05 now say ingestion routes Duplicates, not the
    Posting Policy. Your Duplicate scenario is in POL-05. The POL-02 example
    no longer uses a Duplicate.
  ────────────────────────────────────────
  File: design.md, tasks.md, proposal.md
  Change: Updated the pipeline diagram, worker and application-layer roles,
    repair order, tasks 1.2/1.5/1.7/4.2/5.2/5.3/7.2, the out-of-scope list and
    the links.
  ────────────────────────────────────────
  File: docs/domain-model.md
  Change: Lifecycle now shows Duplicates going straight to needs_review and
    the processing_failed end state. ProcessingJob is described as
    infrastructure, not a domain entity. INV-7 is unchanged, with a note on
    how redelivery keeps it. Q3 and Q4 are marked decided.
  ────────────────────────────────────────
  File: docs/glossary.md
  Change: Updated Duplicate, Needs Review (adds processing_failed and a "Set
    by" column), Repair Limit, Repair Attempt, Blind Extraction and Receipt
    Status. Added ProcessingJob and Delivery Attempt as technical terms. Links
    to ADRs 1–8 repointed.
  ────────────────────────────────────────
  File: docs/journal.md
  Change: Roni's links to the deleted file are repointed; nothing else
    changed. Your session entry is still blank.

  The history/ session exports still mention m1-decisions.md. I left them as
  they are because they are verbatim transcripts.

  Remaining inconsistencies and open decisions

  1. HTTP status code for a Duplicate upload is open. The ADR lists 201 or 200,
     and the spec only requires the actual status, needs_review.
  2. Most proposed ADRs now have no file. ADRs 2–8, 10 and 12–16 are linked only
     to PR #6's commit, and the async ADR mentions ADRs 3, 7, 10, 11, 15 and 16
     by number with no link. event-sourced-ledger.md and
     shared-extractor-interface.md are still empty. Three files can't hold ADR 2
     (rules), 4 (dates), 5 (Reviewer), 6 (currency), 7 (split and thresholds)
     or 8 (categories), so the team needs to decide where those go.
  3. Roni's open PR overlaps this branch. PR #6 is merged here and I edited its
     spec files. Any further commits Roni pushes to roni/specs will conflict
     with these changes, and our PR will contain PR #6's diff until #6 is
     merged.
  4. Starting values are written down but not measured. These are the Repair
     Limit (4, of which up to 3 are Blind Extractions), 3 Delivery Attempts, a
     5-minute lease and 3 posting runs. All are marked as starting values to
     tune on dev.
  5. One Duplicate edge case is unspecified. A Duplicate of an original that was
     later rejected is still a Duplicate.
  6. No VS Code URLs found. I searched every file on both branches and found
     none to replace.

  Your journal entry (Achieved, Decisions, Next, End time) and the session
  export to history/ are still to do.

❯ Before committing, revise the current documentation changes.

  - Restore docs/adr/m1-decisions.md and the repository links redirected
    to the old PR commit. Add a cross-reference to the standalone async
    ADR for the queue decision. Preserve the other proposed ADRs.
  - Use Accepted only if team approval is documented. Otherwise use Proposed.
  - Scope ING-08 to accepted receipts that require background processing.
    Exact duplicates go directly to needs_review with reason duplicate
    and have no ProcessingJob.
  - Show the exact uniqueness constraint used with ON CONFLICT. It must
    allow the original and duplicate Receipt rows to store the same hash
    while ensuring concurrent identical uploads create only one original
    and one ProcessingJob.
  - Clarify LED-04 and ING-06. Exhausting ledger-write retries fails the
    current Delivery Attempt. Requeue the job if delivery attempts remain.
    Move the receipt to needs_review with processing_failed only when
    the job's delivery attempts are exhausted.
  - Keep one shared per-receipt repair budget across Blind Extractions
    and feedback-guided Repair Attempts, including across job redelivery.
    Keep the initial extraction outside the budget. Treat numeric values
    as proposed defaults and remove the separate Blind Extraction cap
    unless the team explicitly approved it.
  - Keep the duplicate HTTP status and the rejected-original edge case
    open unless I explicitly confirm a decision.

  Show me the revised diff, especially the restored ADR file and the
  ingestion, ledger, and repair scenarios. Run OpenSpec strict validation
  if available. Wait for my review before committing or pushing.

● I'll start by restoring m1-decisions.md and putting back the links I had
  pointed at the old PR commit.

  Ran 1 shell command (ctrl+o to expand)

● The file and links are restored, and no 6d76b4f links remain. Next I'll add
  the cross-reference in ADR 11 of m1-decisions.md and leave every other ADR as
  it is.

● Update(docs/adr/m1-decisions.md)
  ⎿  Added 1 line, removed 1 line
      588  | --- | --- | --- |
      589  | 9 | Provider, model and fallback | Choose on `dev` quality,
           cost and latency |
      590  | 10 | Repair Limit and Blind Extraction limit | Compare value
           s on `dev`, with token cost |
      591 -| 11 | Event store, queue and object store | Postgres for even
          -ts and queue, if load allows |                                
      591 +| 11 | Event store, queue and object store | Postgres for even
          +ts and queue, if load allows. The queue and upload hand-off ar
          +e proposed in the standalone [asynchronous receipt processing 
          +ADR](asynchronous-receipt-processing.md). |                   
      592  | 12 | Changing a posted Receipt (**likely to change**) | See
           below |
      593  | 13 | Re-process old Receipts when the model changes? | No; s
           tore model and prompt version |
      594  | 14 | Image retention and third-party API privacy | None yet
           |

● Now the async ADR. I'll re-read it before reworking it, since several sections
  change.

  Read 1 file (ctrl+o to expand)

● I'm rewriting the ADR to mark it Proposed, switch to a partial unique index on
  receipts in place of the hash table, and treat failed posts as failing the
  attempt with a requeue. The Repair Limit becomes one shared cap, with the
  split left as an open point. · summary

● Write(docs/adr/asynchronous-receipt-processing.md)
  ⎿  Error: The user doesn't want to proceed with this tool use. The tool use
     was rejected (eg. if it was a file edit, the new_string was NOT written to
     the file). The user provided the following reason for the rejection:  Do
     not turn in into a proposal right now, Ill give you a final answer later.
     For now keep it as accepted/

● I'll keep the status as Accepted and remove the "approval not recorded"
  wording and the matching open point. Everything else in the rewrite stays the
  same.

● Write(docs/adr/asynchronous-receipt-processing.md)
  ⎿  Added 124 lines, removed 51 lines
       6  | Date | 2026-12-04 |
       7  | Author | Tevel Schlezinger ([#2](https://github.com/tevel-sch
          lez/ReceiptLens/issues/2)) |
       8  | Deciders | Whole team |
       9 -| Supersedes | The queue and upload hand-off part of ADR 11, pr
         -oposed in [m1-decisions.md](m1-decisions.md#adrs-9-16-pending).
         - The event store and the object store are not decided here. |  
      10 -| Constrains | ADR 16 (stack): the database is PostgreSQL. |   
       9 +| Refines | The queue and upload hand-off part of ADR 11 in [m1
         +-decisions.md](m1-decisions.md#adrs-9-16-pending). The event st
         +ore and the object store are not decided here. |               
      10 +| Constrains | ADR 16 (stack): the database must be PostgreSQL.
         + |                                                             
      11  | Related | [domain-model.md](../domain-model.md) (§3, INV-7, I
          NV-9), [glossary.md](../glossary.md), OpenSpec change [receiptl
          ens-core-flow](../../openspec/changes/receiptlens-core-flow/) (
          ING-01 to ING-09, REP-02, REP-11, LED-04, POL-01, POL-05) |
      12 
      13  Terms follow [glossary.md](../glossary.md). **ProcessingJob** a
          nd **Delivery Attempt** are technical terms defined there. In t
          his ADR, "database transaction" always means a PostgreSQL trans
          action, never a Ledger Entry.
      14 
      15  This ADR holds the database design. The OpenSpec specs state on
          ly the observable guarantees.
      16 
      17 -**Numbers:** every numeric setting here is a starting value, to
         - be tuned on `dev` together with the latency threshold (ADR 7).
         - The table is in [Starting values](#starting-values).          
      17 +**Numbers:** every numeric setting here is a proposed default, 
         +to be measured on `dev` together with the latency threshold (AD
         +R 7). The table is in [Proposed defaults](#proposed-defaults). 
      18 
      19  ## Context
      20 
     ...
      30 
      31  The brief does **not** say what is saved before an upload is ac
          knowledged, how work reaches the worker, how worker crashes are
           handled, or which queue technology to use.
      32 
      33 -### What the team documents said before this decision          
      33 +### What the team documents say                                
      34 
      35  - **Domain model (merged, PR #5):** a Receipt is `received` dur
          ing Extraction, Repair Attempts, Arithmetic Validation and the
          Ledger write (§3). INV-9 writes the status change and the posti
          ng Ledger Entry together. INV-7 allows at most one active posti
          ng. Q4 proposed hashing the image bytes for Duplicate detection
          .
      36 -- **Preliminary specs (PR #6):**                               
      36 +- **Preliminary specs and ADRs (PR #6), before this ADR:**     
      37    - ING-03 returned only after the image was stored and a job w
          as queued.
      38    - ING-04 required at most one active posting after a repeated
           delivery.
      39    - ING-05 marked a Duplicate at upload, but the Duplicate was
          still processed.
      40 -  - REP-02 had separate limits for Blind Extractions and Repair
         - Attempts.                                                     
      40 +  - REP-02 had separate limits for Blind Extractions and Repair
         + Attempts (ADR 3).                                             
      41    - LED-04 left a Receipt `received` when every posting run fai
          led.
      42    - ADR 11 (Pending) suggested "Postgres for events and queue,
          if load allows".
      43 
     ...
      56 
      57  | Unit | Does | Never does |
      58  | --- | --- | --- |
      59 -| API | Validates the upload, stores the image, creates the Rec
         -eipt and, if needed, its ProcessingJob | Calls a model |       
      59 +| API | Validates the upload, stores the image, creates the Rec
         +eipt and, only for a Receipt that requires background processin
         +g, its ProcessingJob | Calls a model |                         
      60  | Worker (separate deployable unit) | Claims ProcessingJobs. Ru
          ns Extraction, schema validation, normalisation, Arithmetic Val
          idation, the Repair Loop and categorization **in its own proces
          s**. Hands the results to the application layer. | Writes a Rec
          eipt Status or a Ledger Entry itself |
      61  | Application layer | Runs the Posting Policy and writes the de
          cision: the Receipt Status, review reasons, the posting Ledger
          Entry and the job state | Calls a model |
      62  | PostgreSQL | Receipts, ProcessingJobs, Extractions, the Ledge
          r | |
     ...
       76      D -- ok --> T
       77 
       78      subgraph T [One database transaction]
       79 -        H{Hash already<br/>in receipt_content_hashes?}        
       80 -        H -- no: this upload is the original --> O[Insert hash
          - row<br/>Receipt status received<br/>ProcessingJob queued]    
       81 -        H -- yes: exact-byte Duplicate --> P[Receipt status ne
          -eds_review<br/>reason duplicate<br/>duplicate_of = original<br
          -/>no ProcessingJob]                                           
       79 +        I[INSERT Receipt as original<br/>ON CONFLICT on the on
          +e-original-per-hash index<br/>DO NOTHING]                     
       80 +        I -- row inserted: original --> O[Receipt status recei
          +ved<br/>+ ProcessingJob queued]                               
       81 +        I -- conflict: exact-byte Duplicate --> P[SELECT the o
          +riginal<br/>INSERT Receipt status needs_review<br/>reason dupl
          +icate, duplicate_of = original<br/>no ProcessingJob]          
       82      end
       83 
       84      T -- commit fails --> E3[Structured error<br/>nothing comm
           itted<br/>image left for cleanup]
       85      O -- commit --> R1[202 Accepted<br/>receipt_id, status rec
           eived]
       86 -    P -- commit --> R2[Response with receipt_id<br/>status nee
          -ds_review<br/>HTTP code: open question]                       
       86 +    P -- commit --> R2[Response with receipt_id<br/>status nee
          +ds_review<br/>HTTP code: open point]                          
       87      O -. after commit .-> W[Worker may claim the job<br/>befor
           e the client reads the response]
       88  ```
       89 
       90 -Steps:                                                        
       90 +#### Schema                                                   
       91 
       92 +The uniqueness rule is a **partial** unique index. The origina
          +l and every Duplicate store the same `content_hash`, but only 
          +one row per hash may have `duplicate_of IS NULL`:             
       93 +                                                              
       94 +```sql                                                        
       95 +CREATE TABLE receipts (                                       
       96 +    receipt_id     uuid        PRIMARY KEY,                   
       97 +    content_hash   bytea       NOT NULL CHECK (octet_length(co
          +ntent_hash) = 32),  -- SHA-256                                
       98 +    duplicate_of   uuid        NULL REFERENCES receipts (recei
          +pt_id),                                                       
       99 +    status         text        NOT NULL,                      
      100 +    review_reasons text[]      NOT NULL DEFAULT '{}',         
      101 +    image_key      text        NOT NULL,                      
      102 +    created_at     timestamptz NOT NULL DEFAULT now(),        
      103 +    -- a Duplicate is never processed, so it is never 'receive
          +d'                                                            
      104 +    CHECK (duplicate_of IS NULL OR status <> 'received')      
      105 +);                                                            
      106 +                                                              
      107 +-- exactly one original per hash; Duplicates may share the has
          +h                                                             
      108 +CREATE UNIQUE INDEX receipts_one_original_per_hash            
      109 +    ON receipts (content_hash)                                
      110 +    WHERE duplicate_of IS NULL;                               
      111 +                                                              
      112 +CREATE TABLE processing_jobs (                                
      113 +    job_id     uuid PRIMARY KEY,                              
      114 +    receipt_id uuid NOT NULL UNIQUE REFERENCES receipts (recei
          +pt_id),  -- at most one job per Receipt                       
      115 +    ...        -- see §3                                      
      116 +);                                                            
      117 +```                                                           
      118 +                                                              
      119 +#### Steps                                                    
      120 +                                                              
      121  1. Check the format and size (ING-02). Reject invalid uploads
           before anything is written.
      122  2. Compute the SHA-256 content hash over the original image by
           tes and generate the `receipt_id`.
      123  3. Store the image bytes, unchanged, in the object store under
            the content-addressed key `images/sha256/<hash>`. Writing the
            same bytes twice writes the same object, so this step is safe
            to repeat. If it fails, return a structured error before any
           Receipt or ProcessingJob exists.
       95 -4. In **one database transaction**:                           
       96 -   1. `INSERT INTO receipt_content_hashes (content_hash, origi
          -nal_receipt_id) VALUES (:hash, :receipt_id) ON CONFLICT (conte
          -nt_hash) DO NOTHING RETURNING original_receipt_id`.           
       97 -   2. **If a row was returned**, this upload is the original. 
          -Insert the Receipt with status `received` and its image key, a
          -nd insert its ProcessingJob in state `queued`, linked to the `
          -receipt_id`.                                                  
       98 -   3. **If no row was returned**, this upload is an exact-byte
          - Duplicate. Read `original_receipt_id`, insert the Receipt wit
          -h status `needs_review`, review reason `duplicate`, its image 
          -key and `duplicate_of = original_receipt_id`. Insert **no** Pr
          -ocessingJob. Neither Extraction nor the Posting Policy ever ru
          -ns for it.                                                    
      124 +4. In **one database transaction**, at the `READ COMMITTED` is
          +olation level (PostgreSQL's default):                         
      125 +                                                              
      126 +   ```sql                                                     
      127 +   -- 4a. try to become the original                          
      128 +   INSERT INTO receipts (receipt_id, content_hash, duplicate_o
          +f, status, image_key)                                         
      129 +   VALUES (:receipt_id, :hash, NULL, 'received', :image_key)  
      130 +   ON CONFLICT (content_hash) WHERE duplicate_of IS NULL DO NO
          +THING                                                         
      131 +   RETURNING receipt_id;                                      
      132 +   ```                                                        
      133 +                                                              
      134 +   - **4b. A row was returned: this upload is the original.** 
          +Insert its ProcessingJob:                                     
      135 +                                                              
      136 +     ```sql                                                   
      137 +     INSERT INTO processing_jobs (job_id, receipt_id, state, a
          +ttempt_count, max_attempts, available_at)                     
      138 +     VALUES (:job_id, :receipt_id, 'queued', 0, :max_attempts,
          + now());                                                      
      139 +     ```                                                      
      140 +                                                              
      141 +   - **4c. No row was returned: this upload is an exact-byte D
          +uplicate.** Find the original and insert the Duplicate, with *
          +*no** ProcessingJob:                                          
      142 +                                                              
      143 +     ```sql                                                   
      144 +     SELECT receipt_id AS original_id FROM receipts           
      145 +     WHERE content_hash = :hash AND duplicate_of IS NULL;     
      146 +                                                              
      147 +     INSERT INTO receipts (receipt_id, content_hash, duplicate
          +_of, status, review_reasons, image_key)                       
      148 +     VALUES (:receipt_id, :hash, :original_id, 'needs_review',
          + '{duplicate}', :image_key);                                  
      149 +     ```                                                      
      150 +                                                              
      151 +     Neither Extraction nor the Posting Policy ever runs for i
          +t.                                                            
      152  5. Commit. Only after the commit, return a successful response
            in either case:
      153     - original: `202 Accepted` with the `receipt_id` and status
            `received`;
      154     - Duplicate: the new `receipt_id` and its actual status, `n
           eeds_review`. The HTTP status code is an [open point](#open-po
           ints).
     ...
      157  | --- | --- |
      158  | Validation fails (step 1) | Structured error. Nothing is sto
           red. |
      159  | Object store write fails (step 3) | Structured error. No Rec
           eipt and no ProcessingJob. Nothing in the database. |
      107 -| Database transaction fails (step 4 or the commit) | Structur
          -ed error. No Receipt, no ProcessingJob and no hash row from th
          -is upload are committed. A new upload of the same file is ther
          -efore not a Duplicate. The image stays in the object store, be
          -cause the object store is outside the database transaction. If
          - no Receipt refers to it, the orphan cleanup task removes it. 
          -|                                                             
      160 +| Database transaction fails (step 4 or the commit) | Structur
          +ed error. No Receipt and no ProcessingJob from this upload are
          + committed. A new upload of the same file is therefore not a D
          +uplicate. The image stays in the object store, because the obj
          +ect store is outside the database transaction. If no Receipt r
          +efers to it, the orphan cleanup task removes it. |            
      161  | Response lost after commit (step 5) | The Receipt exists. If
            the user uploads the same file again, the new Receipt is a Du
           plicate. Upload idempotency keys are deferred. |
      162 
      163  **Claimed before the client sees the response.** The Processin
           gJob is visible to workers as soon as the database transaction
            commits. A worker may claim it, and even finish the Receipt,
           before the `202 Accepted` reaches the client. The `received` s
           tatus in the response is the status at commit. Clients read th
           e current status with a status query. The API never waits for
           a claim or for Extraction.
      164 
      112 -**Concurrent identical uploads.** `content_hash` is the primar
          -y key of `receipt_content_hashes`, so PostgreSQL lets only one
          - database transaction insert a given hash:                    
      165 +**Concurrent identical uploads.** Two uploads A and B with the
          + same hash run step 4 at the same time:                       
      166 
      114 -- The first upload inserts the row and becomes the original.  
      115 -- A second upload with the same hash, running at the same time
          -, blocks on the conflicting insert until the first database tr
          -ansaction ends.                                               
      116 -  - If the first commits, `ON CONFLICT DO NOTHING` returns no 
          -row. The second upload reads `original_receipt_id` from the co
          -mmitted row and becomes a Duplicate linked to it, with no Proc
          -essingJob.                                                    
      117 -  - If the first rolls back, the second insert succeeds and th
          -e second upload becomes the original instead.                 
      167 +- A's insert in 4a takes the slot in `receipts_one_original_pe
          +r_hash`.                                                      
      168 +- B's insert in 4a finds A's uncommitted row in the same uniqu
          +e index and **waits** until A's database transaction ends.    
      169 +  - **A commits:** B's `ON CONFLICT … DO NOTHING` returns no r
          +ow. B runs 4c. Under `READ COMMITTED` each statement takes a n
          +ew snapshot, so B's `SELECT` sees A's committed row. B becomes
          + a Duplicate of A, with no ProcessingJob.                     
      170 +  - **A rolls back:** B's insert succeeds. B becomes the origi
          +nal and gets the only ProcessingJob.                          
      171 
      119 -Either way, exactly one Receipt per hash is the original and h
          -as a ProcessingJob. A `SELECT` before the insert would not giv
          -e this guarantee (see [Alternatives](#alternatives)).         
      172 +Either way, exactly one Receipt per hash has `duplicate_of IS 
          +NULL`, and only that Receipt gets a ProcessingJob, because 4b 
          +is the only place a ProcessingJob is inserted and `processing_
          +jobs.receipt_id` is unique. Under `REPEATABLE READ` or `SERIAL
          +IZABLE`, B would instead get a serialization error and must re
          +try the whole database transaction. A `SELECT` before the inse
          +rt would not give this guarantee (see [Alternatives](#alternat
          +ives)).                                                       
      173 
      174  **Guarantees.**
      175 
      176  - Only Receipts that require background processing have a Proc
           essingJob: a Receipt has a ProcessingJob if and only if it is
           not a Duplicate.
      124 -- Every Receipt with status `received` has a ProcessingJob.   
      177 +- Every Receipt with status `received` has a ProcessingJob. Th
          +e `CHECK` constraint keeps Duplicates out of `received`.      
      178  - No upload is acknowledged unless its Receipt is either going
            to be processed or already in the Review Queue.
      179 
      180  ### 3. Database-backed queue
      181 
      129 -`processing_jobs`:                                            
      182 +`processing_jobs`, continued:                                 
      183 
      184  | Column | Meaning |
      185  | --- | --- |
     ...
      207 
      208  - If the selected job was `running`, its previous claim expire
           d. The worker appends "lease expired" to `error_history` first
           .
      209  - If `attempt_count < max_attempts`: set `state = 'running'`,
           `attempt_count = attempt_count + 1`, a new `claim_id`, and `le
           ase_expires_at = now() + lease`. Commit. The increment is comm
           itted **before** any work starts, so a crash still uses up the
            attempt.
      157 -- If `attempt_count >= max_attempts`: finish the job as `dead`
          - in the same database transaction (see [§5](#5-failures-and-ex
          -hausted-delivery-attempts)).                                  
      210 +- If `attempt_count >= max_attempts`: make the terminal write 
          +in the same database transaction (see [§5](#5-failed-delivery-
          +attempts)).                                                   
      211 
      212  `SKIP LOCKED` lets several workers claim different jobs withou
           t blocking each other. Workers poll at a short interval. `LIST
           EN/NOTIFY` may wake them sooner, but correctness never depends
            on it.
      213 
     ...
      221 
      222  - **Lease extension:** while it works, the worker extends `lea
           se_expires_at` with this guard. If no row matches, the worker
           has lost its claim and stops.
      223  - **Repair accounting:** the row that reserves a Blind Extract
           ion or Repair Attempt is inserted with this guard (see [§6](#6
           -repair-limit-across-delivery-attempts)).
      224 +- **Requeue after a failed Delivery Attempt:** guarded the sam
          +e way (see [§5](#5-failed-delivery-attempts)).                
      225  - **Final write:** in one database transaction, the applicatio
           n layer:
      226    1. updates the job to `done` with the claim guard;
      227    2. updates the Receipt Status with `WHERE receipt_id = :id A
           ND status = 'received'`;
     ...
      231 
      232  A worker whose lease expired but whose job has not been claime
           d again still owns the claim, because `claim_id` has not chang
           ed. It may finish normally.
      233 
      180 -### 5. Failures and exhausted Delivery Attempts               
      234 +### 5. Failed Delivery Attempts                               
      235 
      182 -| Situation | Handling | Review reason if terminal |          
      183 -| --- | --- | --- |                                           
      184 -| Model returns an error or times out after the configured tri
          -es and fallback (EXT-04) | Normal outcome, not a job failure. 
          -Job `done`. | `extraction_failed` |                           
      185 -| Model output fails schema validation (EXT-04) | Normal outco
          -me. Job `done`. | `schema_invalid` |                          
      186 -| Arithmetic still fails at the Repair Limit | Normal outcome.
          - Job `done`. | `arithmetic_failed` |                          
      187 -| Worker crash or hang | The lease expires and the job is clai
          -med again. The crash uses up one Delivery Attempt. | `processi
          -ng_failed` once exhausted |                                   
      188 -| Technical error: database, object store, or every LED-04 pos
          -ting run failed | The worker records the error and releases th
          -e job to `queued` with backoff in `available_at`, under its cl
          -aim guard. | `processing_failed` once exhausted |             
      236 +**Normal outcomes are not failures.** These end the job as `do
          +ne` with a decision:                                          
      237 
      190 -**When the Delivery Attempts are exhausted**, one database tra
          -nsaction, guarded by the claim (or done by the claiming worker
          - in §3):                                                      
      238 +| Situation | Review reason |                                 
      239 +| --- | --- |                                                 
      240 +| Model returns an error or times out after the configured tri
          +es and fallback (EXT-04) | `extraction_failed` |              
      241 +| Model output fails schema validation (EXT-04) | `schema_inva
          +lid` |                                                        
      242 +| Arithmetic still fails at the Repair Limit | `arithmetic_fai
          +led` |                                                        
      243 
      192 -- sets the job `dead`, keeping `last_error` and `error_history
          -`;                                                            
      193 -- sets the Receipt `needs_review` with review reason `processi
          -ng_failed`, guarded by `status = 'received'`;                 
      194 -- stores the underlying error with the Receipt, so a Reviewer 
          -can see it.                                                   
      244 +**Technical failures fail the current Delivery Attempt:**     
      245 
      196 -If the database itself is down, this write fails too. The Rece
          -ipt stays `received` until the database is back, and the next 
          -claim makes the terminal write. No Receipt stays `received` in
          -definitely once the database is available.                    
      246 +- the worker crashes or hangs (the lease expires);            
      247 +- a database or object store error;                           
      248 +- **every posting run of LED-04 fails.** Within one Delivery A
          +ttempt the application layer runs a failed posting write again
          + up to the configured number of posting runs. When those are u
          +sed up, the Delivery Attempt fails. The posting runs do not co
          +ntinue into the next Delivery Attempt; that attempt starts its
          + own count.                                                   
      249 
      198 -`extraction_failed` is kept for real Extraction failures. `pro
          -cessing_failed` is only for technical failures of the processi
          -ng itself.                                                    
      250 +**What happens next** depends on the job's Delivery Attempts: 
      251 
      252 +| Delivery Attempts left? | Write, in one database transaction
          + under the claim guard | Receipt |                            
      253 +| --- | --- | --- |                                           
      254 +| Yes (`attempt_count < max_attempts`) | Append the error to `
          +error_history` and `last_error`; set the job back to `queued` 
          +with backoff in `available_at`. | Stays `received` and is proc
          +essed again. |                                                
      255 +| No (`attempt_count >= max_attempts`) | Append the error; set
          + the job `dead`; set the Receipt `needs_review` with review re
          +ason `processing_failed`, guarded by `status = 'received'`; st
          +ore the underlying error with the Receipt. | `needs_review`, r
          +eason `processing_failed`, with the error visible to a Reviewe
          +r. |                                                          
      256 +                                                              
      257 +A crashed worker cannot write anything, so its failure is reco
          +rded by the next claim (§3): that claim either starts the next
          + Delivery Attempt or, if none are left, makes the terminal wri
          +te.                                                           
      258 +                                                              
      259 +If the database itself is down, these writes fail too. The Rec
          +eipt stays `received` until the database is back, and the next
          + claim records the failure. No Receipt stays `received` indefi
          +nitely once the database is available.                        
      260 +                                                              
      261 +`extraction_failed` is kept for real Extraction failures. `pro
          +cessing_failed` is only for technical failures, and only once 
          +the Delivery Attempts are exhausted.                          
      262 +                                                              
      263  ### 6. Repair Limit across Delivery Attempts
      264 
      265  The Repair Limit is **one shared limit per Receipt** on Blind
           Extractions and Repair Attempts together:
      266 
      267  - The initial Extraction does not count.
      205 -- The configured number of Blind Extractions counts against th
          -e Repair Limit. They run first (REP-03). The rest of the Repai
          -r Limit is available for Repair Attempts.                     
      206 -- The four evaluation arms are configurations of the same limi
          -t: Repair Limit 0 (off), 0 Blind Extractions (Repair Attempts 
          -only), Blind Extractions equal to the Repair Limit (Blind Extr
          -actions only), and anything in between (both).                
      268 +- Every Blind Extraction and every Repair Attempt counts, whic
          +hever step made it.                                           
      269 +- There is no separate limit for Blind Extractions.           
      270 +- The four evaluation arms switch steps on or off, under the s
          +ame Repair Limit: Repair Limit 0 (repair off), Blind Extractio
          +ns off (Repair Attempts only), Repair Attempts off (Blind Extr
          +actions only), and both on.                                   
      271 
      272 +How the Repair Limit is divided between Blind Extractions and 
          +Repair Attempts when both are on is an [open point](#open-poin
          +ts). This ADR only guarantees the shared total.               
      273 +                                                              
      274  **Persistence.** Each Blind Extraction and Repair Attempt is a
            row, stored per Receipt (REP-10). Before its model call, the
           worker **reserves** the row in a database transaction that:
      275 
      276  1. locks the Receipt row (`SELECT … FOR UPDATE`);
     ...
      289  | Posting runs (LED-04) | Runs of a failed Ledger write | One
           Delivery Attempt |
      290  | `max_attempts` | Delivery Attempts | One ProcessingJob |
      291 
      226 -A failure of one never consumes another. A crash does not cons
          -ume repair calls that were not reserved, and a failed Repair A
          -ttempt does not use up a Delivery Attempt.                    
      292 +Using up the posting runs fails one Delivery Attempt. Using up
          + the Delivery Attempts ends in `processing_failed`. Using up t
          +he Repair Limit ends in a decision, not a failure. A failed Re
          +pair Attempt does not use up a Delivery Attempt.              
      293 
      228 -### Starting values                                           
      294 +### Proposed defaults                                         
      295 
      230 -| Setting | Starting value |                                  
      296 +None of these values is decided. Each is to be measured on `de
          +v`.                                                           
      297 +                                                              
      298 +| Setting | Proposed default |                                
      299  | --- | --- |
      300  | Lease duration | 5 minutes |
      301  | Lease extension | Every 1 minute while working |
      302  | `max_attempts` (Delivery Attempts) | 3 |
      235 -| Backoff after a technical error | 30 s, then 2 min |        
      303 +| Backoff after a failed Delivery Attempt | 30 s, then 2 min |
      304  | Poll interval | 1 s |
      305  | Posting runs per Delivery Attempt (LED-04) | 3 |
      238 -| Repair Limit | 4, of which up to 3 are Blind Extractions (AD
          -R 3, ADR 10) |                                                
      306 +| Repair Limit (Blind Extractions and Repair Attempts together
          +) | 4 |                                                       
      307  | Orphan image cleanup | Images referenced by no Receipt and o
           lder than 24 hours |
      308 
      309  ## Alternatives
     ...
      317  | **Insert the Receipt, then enqueue in a second step** | A cr
           ash between the two leaves an acknowledged Receipt that is nev
           er processed. |
      318  | **Process Duplicates like other Receipts** | Spends model ca
           lls on bytes already processed, and the Duplicate Needs Review
            anyway. |
      319  | **Duplicate check with `SELECT` before `INSERT`** | Two conc
           urrent identical uploads both see no original, and both are pr
           ocessed. |
      320 +| **`UNIQUE (content_hash)` on `receipts`** | The Duplicate co
          +uld not be stored with the same hash. A partial index allows t
          +hat. |                                                        
      321 +| **A separate `content_hash → original` table** | Works too, 
          +but adds a table and a deferred foreign key for the same guara
          +ntee as the partial index. |                                  
      322  | **Guard the final write only by Receipt Status** | A worker
           whose claim was taken over could still update the job, or rese
           rve repair calls after a newer claim started. |
      323  | **Separate limits for Blind Extractions and Repair Attempts*
           * | The total number of repair calls per Receipt would depend
           on two settings, and the hook's token cost would be harder to
           compare across arms. |
      324  | **Count repair calls in memory per Delivery Attempt** | Each
            redelivery would start from zero, so a crash loop could excee
           d the Repair Limit. |
      325 +| **`processing_failed` as soon as the posting runs are used u
          +p** | Gives up on a Receipt after one bad moment of the databa
          +se, although Delivery Attempts remain. |                      
      326 
      327  ## Consequences
      328 
     ...
      341  - No fan-out, routing or priorities. Adding them later means a
            migration to a broker.
      342  - A crash during a model call wastes that call, and it still c
           ounts against the Repair Limit.
      343  - An interrupted initial Extraction is repeated, at most once
           per Delivery Attempt.
      273 -- The design depends on `FOR UPDATE SKIP LOCKED` and `ON CONFL
          -ICT`, so it requires PostgreSQL.                              
      344 +- The design depends on `FOR UPDATE SKIP LOCKED`, partial uniq
          +ue indexes and `ON CONFLICT`, so it requires PostgreSQL, and t
          +he upload transaction must run at `READ COMMITTED` or retry on
          + serialization errors.                                        
      345  - Upload idempotency keys are deferred: a client that resends
           after a lost response creates a Duplicate.
      346  - Two different photos of the same paper receipt are not detec
           ted (deferred).
      347 
     ...
      352 
      353  ## Open points
      354 
      284 -- **HTTP status code for a Duplicate upload.** The response ca
          -rries the new `receipt_id` and status `needs_review`, and the 
          -upload is complete, so `202 Accepted` would be misleading. Can
          -didates: `201 Created`, or `200 OK`. Decide with the OpenAPI c
          -ontract.                                                      
      285 -- Final values of every [starting value](#starting-values), me
          -asured on `dev`.                                              
      355 +- **HTTP status code for a Duplicate upload.** The response ca
          +rries the new `receipt_id` and status `needs_review`, and the 
          +upload is complete, so `202 Accepted` would be misleading. Can
          +didates include `201 Created` and `200 OK`. Not decided.      
      356 +- **Duplicate of a rejected original.** If the original Receip
          +t was rejected by a Reviewer, is a new upload of the same byte
          +s still a Duplicate, or a new original? Not decided. The schem
          +a above treats it as a Duplicate, because the original keeps `
          +duplicate_of IS NULL`.                                        
      357 +- **Dividing the Repair Limit.** When both Blind Extractions a
          +nd Repair Attempts are on, how many of the shared Repair Limit
          + go to each (ADR 3, ADR 10).                                  
      358 +- Final values of every [proposed default](#proposed-defaults)
          +, measured on `dev`.                                          
      359  - ADR 11 still has to decide the event store and the object st
           ore product.
      287 -- ADR 16 still has to decide the rest of the stack. PostgreSQL
          - is fixed by this ADR.                                        
      360 +- ADR 16 still has to decide the rest of the stack. This ADR r
          +equires PostgreSQL.                                           

● Now the specs. I'll re-read the current ING-06, ING-08, REP-02 and LED-04 text
  before editing.

  Ran 3 shell commands (ctrl+o to expand)

● ING-06 and ING-08 are slightly over 500 characters. I'll tighten the wording
  without changing what they require.

  Ran 1 shell command (ctrl+o to expand)

● Validation passes. Next I'll remove the Blind Extraction cap and the "starting
  value" wording from the glossary, domain model and design.md.

  Searched for 1 pattern, ran 2 shell commands (ctrl+o to expand)

● No cap or "starting value" wording is left. Final checks: validation, links,
  and that m1-decisions.md is back with only the ADR 11 cross-reference added.

  Ran 1 shell command (ctrl+o to expand)

● The ADR 11 cross-reference says "proposed", but you asked me to keep the ADR
  at Accepted. I'll make the wording neutral so it stays correct whichever
  status you settle on.

  Ran 1 shell command (ctrl+o to expand)

● The documentation is revised and the change still passes openspec validate
  receiptlens-core-flow --strict, now with 81 requirements and 180 scenarios.
  All relative links resolve, and nothing is committed or pushed. The spec diffs
  for ingestion, ledger and repair are in the output above.

  Restored m1-decisions.md: the file is back exactly as it was in PR #6, except
  one cell in ADR 11, which now says the queue and upload hand-off are covered
  by the async ADR. Every link I had pointed at commit 6d76b4f points to the
  local file again, and tasks.md 1.2, 1.5 and 1.7 have their original wording.

  ADR status: it stays Accepted, as you asked, until you give a final answer.
  The team's approval isn't recorded anywhere in the repo.

  Uniqueness constraint: the ADR's §2 now shows the actual schema and
  statements:

  CREATE UNIQUE INDEX receipts_one_original_per_hash
      ON receipts (content_hash) WHERE duplicate_of IS NULL;
  -- original:  INSERT ... ON CONFLICT (content_hash) WHERE duplicate_of IS NULL
  DO NOTHING RETURNING receipt_id
  -- also:      processing_jobs.receipt_id UNIQUE
  --            CHECK (duplicate_of IS NULL OR status <> 'received')

  - Because the index is partial, the original and its Duplicates can store the
    same hash, but only one row per hash can be the original.
  - When two identical uploads arrive together, the second insert waits for the
    first. If the first commits, the second becomes a Duplicate with no
    ProcessingJob. If the first rolls back, the second becomes the original.
  - A ProcessingJob is created in only one place (when the insert succeeds as
    the original), and receipt_id is unique on processing_jobs.
  - The upload must run at READ COMMITTED, PostgreSQL's default; at stricter
    isolation levels it must retry on serialization errors.
  - This replaces my earlier separate hash table.

  Spec changes:
  - ING-08 now applies only to Receipts that were accepted with 202 for
    background processing. A new scenario checks that an exact Duplicate stays
    needs_review with reason duplicate, with no ProcessingJob and no Extraction.
  - ING-06 and LED-04: when every posting write in a Delivery Attempt fails,
    that Delivery Attempt fails. If attempts remain, the job is requeued and the
    Receipt stays received. Only after the last attempt does it get
    processing_failed with the error stored. There are three new LED-04
    scenarios: requeue, recovery on the next attempt, and failure on the last
    attempt.
  - REP-02: one shared Repair Limit per Receipt, with no separate Blind
    Extraction limit. Each step can be switched off, and the initial Extraction
    doesn't count. A new scenario checks that it doesn't count. REP-11 keeps the
    count across redelivery.
  - Removed the separate Blind Extraction limit from the glossary (definition,
    code name, example), the domain model's Q3 and design.md.
  - All numbers are now labelled "proposed defaults".

  Remaining inconsistencies

  1. m1-decisions.md contradicts REP-02. ADR 3 and ADR 10 still describe a
     separate Blind Extraction limit and "3 Blind Extractions". I kept those
     ADRs unchanged as you asked.
  2. How the shared Repair Limit is split between Blind Extractions and Repair
     Attempts, when both are on, is undecided. It's listed as an open point in
     the ADR.
  3. Duplicate HTTP status code and the rejected-original case are still open in
     the ADR. The schema as written would treat a re-upload of a rejected
     original as a Duplicate. That is noted, not decided.
  4. The domain model and glossary call Q3 and Q4 "Decided". That matches
     Accepted but will need changing if the ADR goes back to Proposed.
  5. Your journal entry is still blank, and the session export to history/
     hasn't been done.

  I'll wait for your review before committing or pushing.

❯ The team has approved the Asynchronous Receipt Processing ADR as a
  final decision. Keep its status Accepted and record the team approval
  in the ADR. Keep the current statuses of the other ADRs.

  The repair budget decision is also final: each Receipt has exactly
  one shared budget for additional extraction attempts. Every Blind
  Extraction and every feedback-guided Repair Attempt consumes one
  attempt from that same budget. The initial Extraction is outside
  the budget, and job redelivery does not reset it.

  Update ADR 3 and ADR 10 in m1-decisions.md to remove references to
  separate limits, including the cap of three Blind Extractions.
  Check that REP-02, REP-11, the design, the domain model, and the
  glossary all describe the same rule. In Q3, record the shared-budget
  decision as decided. Keep the numeric default and the rule for
  switching from blind to feedback-guided attempts open.

  Show me the diff and rerun strict OpenSpec validation. Wait for
  my review before committing or pushing.

  Searched for 1 pattern (ctrl+o to expand)

● Four places in m1-decisions.md describe separate limits: ADR 3 at lines 239,
  273, 295 and 299, plus the ADR 10 row. I'll change only those and leave every
  status as it is.

  Ran 1 shell command (ctrl+o to expand)

● That remaining match is a false positive, since "Known limitation" just
  contains the pattern. I'm recording the approval in the async ADR and renaming
  the open point in the ADR, the domain model's Q3, and design.md. · summary

  Ran 1 shell command (ctrl+o to expand)
● Now I'll put the rule from each document side by side to check they agree.

  Ran 1 shell command (ctrl+o to expand)

● I'm aligning the REP-02 wording with the ADR and Q3 phrasing, and adding a
  note about the open switching rule to the Repair Limit glossary entry.
  · summary

  Ran 2 shell commands (ctrl+o to expand)

● The repair rule is now the same in the ADR, m1-decisions.md, REP-02, REP-11,
  design.md, the domain model and the glossary. openspec validate
  receiptlens-core-flow --strict passes, all relative links resolve, and nothing
  is committed or pushed. The diff is in the output above.

  Async ADR: the status stays Accepted, and a new Approval row records that the
  whole team approved it as a final decision on 2026-12-04, including the shared
  Repair Limit. Numeric values remain proposed defaults.

  m1-decisions.md: six lines changed, and no ADR status changed.
  - ADR 3: it now says Blind Extractions and Repair Attempts consume one shared
    Repair Limit, with a link to the async ADR. I removed "their own limit",
    "Either limit can be 0", the cap of 3 Blind Extractions, and the open point
    asking for a separate Blind Extraction limit. "Sets the Blind Extraction
    limit to 0" is now "switches Blind Extractions off".
  - ADR 10: this row now covers the Repair Limit value and when to switch from
    Blind Extractions to Repair Attempts, and notes that the limit is shared by
    both steps.

  The rule as every document now states it: each Receipt has exactly one shared
  Repair Limit, and every Blind Extraction and every Repair Attempt consumes one
  call from it. The first Extraction is outside it, job redelivery doesn't
  reset it, and there is no separate Blind Extraction limit.
  - REP-02 now uses the same wording as the ADR and Q3.
  - Q3 in the domain model is marked Decided, with two things still open: the
    value (proposed default 4) and the rule for switching from Blind Extractions
    to Repair Attempts.
  - The ADR's open point, design.md and the glossary's Repair Limit entry all
    name that switching rule as open.

  Two inconsistencies remain:
  1. ADR 3 is still Proposed. Its Repair Limit wording now matches the approved
     async ADR, but the rest of ADR 3 (Blind Extractions, the Candidate Value
     threshold, classifying repairs by evidence) has not been approved.
  2. The Blind Extraction glossary entry is still "Proposed, pending team
     decision". Its sentence about the shared Repair Limit describes an approved
     rule. I kept the status because it follows ADR 3.

  Your journal entry and the history/ session export are still to do. I'll wait
  for your review before committing or pushing.

❯ Keep the Async ADR Accepted. Keep ADR 3 and the Blind Extraction
  glossary entry Proposed. The team approved the single shared Repair
  Limit. Whether to adopt Blind Extraction is still open.

  Clarify this in the Blind Extraction glossary entry: "If enabled,
  each Blind Extraction consumes one attempt from the approved shared
  Repair Limit."

  Then complete my existing journal entry for the async ADR session.
  Record what we achieved, what the team approved, and what remains open.
  Use 23:14 as the session end time. Show me the final diff and
  leave the changes uncommitted.

  Searched for 1 pattern, ran 2 shell commands (ctrl+o to expand)

● I updated the Blind Extraction glossary entry and completed your journal
  entry; the journal diff is above. openspec validate receiptlens-core-flow
  --strict still passes, and everything is uncommitted.

  Statuses: the Async ADR stays Accepted, and ADR 3 and the Blind Extraction
  glossary entry stay Proposed.

  Blind Extraction entry: the Definition now ends with your sentence, followed
  by one I added: "If enabled, each Blind Extraction consumes one attempt from
  the approved shared Repair Limit. Whether to adopt Blind Extraction at all is
  still open (ADR 3)." Remove the second sentence if you only want yours.

  Journal entry (2026-12-04, 19:19 to 23:14):
  - Achieved: the review of the sources, the merge of PR #6 (3e47612), the async
    ADR, the spec changes, and the updates to the domain model, glossary and
    m1-decisions.md.
  - Not done: the commit and PR, the history/ export, and the two empty ADR
    files.
  - Team approved: the Async ADR as final, and the single shared Repair Limit.
  - Still open:
    - whether to adopt Blind Extraction, and if so when to switch from Blind
      Extractions to Repair Attempts;
    - the Repair Limit value and the other numeric defaults;
    - the HTTP status code for a Duplicate upload;
    - whether an upload matching a rejected original counts as a Duplicate;
    - the rest of ADR 11 and ADR 16.
  - Coordination note: new commits on roni/specs may conflict with this branch.
  - Next: each task has an owner and a target date.

  Please check the Next table before you commit. I chose those owners and target
  dates myself:
  - You, 2026-12-05: commit and open the PR, and export the session to history/.
  - Roni and Shay, 2026-12-06: review the spec changes (Roni) and the domain
    model and glossary changes (Shay).
  - Whole team, 2026-12-08: decide on Blind Extraction, the Duplicate HTTP
    status code and the rejected-original case.
  - You, 2026-12-08: draft the event-sourced ledger and shared extractor
    interface ADRs.

  docs/adr/event-sourced-ledger.md and docs/adr/shared-extractor-interface.md
  are still empty and untracked, so git add -A would commit them as empty files.

❯ <ide_opened_file>The user opened the file
  /home/tevel/projects/software-engineering-with-llms/llms-project/2026-12-04-2
  31553-docsadrasynchronous-receipt-processingmd-doc.txt in the IDE. This may
  or may not be related to the current task.</ide_opened_file>

❯ Look at the existing session exports in history/ and follow their filename
  format. Use today's date, my name (tevel), and issue number 2. Give me the
  exact /export command to save this conversation as a new Markdown file in
  history/. Check that the filename is not already in use.

  Listed 1 directory · 1 failed (ctrl+o to expand)

● Run this:

  /export history/2026-12-04-tevel-issue2.md

  - Format: the three exports in history/ don't share one pattern.
    2026-12-02-shay-issue3.md is the one that matches date, name and issue
    number, so I followed it with lowercase tevel and issue2. Roni's two files
    use a free-text description instead of an issue number.
  - Filename check: history/ holds only those three files, so
    2026-12-04-tevel-issue2.md isn't in use.
  - Path: the path is relative to the project root, which is the session's
    working directory, so the file lands in history/.

### Final check (after the export)

Tevel's last prompt of this session was sent at 23:19, after the export above was saved and after the journal's end time of 23:14.

> **Reconstructed from the raw transcript** (transcript lines 1086–1140, 23:19 – 00:08). Rendered from the local Claude Code transcript, not by `/export`: prompts and replies are complete; tool calls show their name or description and the first lines of their result.

<!-- BEGIN RECONSTRUCTED: Async final check -->

❯ now please check that everything is done and that there is no ambiguity.

● I'll check the repository state, the export, and the documents for anything contradictory or unresolved.

● Bash(Check export, stray files, git state and validation)
  ⎿  == history
     total 840
     drwxr-xr-x  2 tevel tevel   4096 Dec  4 23:18 .
     drwxr-xr-x 10 tevel tevel   4096 Dec  4 23:18 ..
     -rw-r--r--  1 tevel tevel 227731 Dec  4 22:22 2026-12-02-Roni-perliminary_specs.md
     -rw-r--r--  1 tevel tevel 144127 Dec  4 10:59 2026-12-02-shay-issue3.md
     … +24 lines

● Bash(Check links, anchors, glossary links and stale wording)
  ⎿  broken links: 0
     missing ADR anchors: 0
     unresolved [[links]]: 0
     == stale wording
     docs/adr/asynchronous-receipt-processing.md:41:  - REP-02 had separate limits for Blind Extractions and Repair Attempts (ADR 3).
     docs/adr/asynchronous-receipt-processing.md:324:| **Separate limits for Blind Extractions and Repair Attempts** | The total number of repair calls per Receipt w
     … +5 lines

● Bash(Fix Blind Extraction ambiguity and update journal export item)
  ⎿  ⚠ [WARNING] extraction-repair/spec.md: ADDED "REP-02 Repair is bounded": Requirement text is very long (>500 characters). Move examples and edge cases into scen
     openspec/changes/receiptlens-core-flow/specs/extraction-repair/spec.md:27:Each Receipt SHALL have exactly one shared Repair Limit. Every Bli

● The marker counts toward REP-02's length, which pushes it past 500 characters. I'll tighten REP-02 and make it say "if adopted" for Blind Extractions, so it matches the other documents.

● Bash(Shorten REP-02, re-validate, show result)
  ⎿  Change 'receiptlens-core-flow' is valid
     ### Requirement: REP-02 Repair is bounded
     Each Receipt SHALL have exactly one shared Repair Limit. Every Repair Attempt, and every Blind Extraction if adopted, SHALL consume one call from it, and togeth

     **Type:** constraint (course brief).

     … +7 lines

● One more place: the "Decisions still open" table in `proposal.md` lists every requirement that depends on ADR 3, so REP-02 needs to be added there.

● Bash(Add REP-02 to the ADR 3 open-decision row)
  ⎿  61:| Conflict 6: Blind Extractions and a Repair Attempt that withholds the target (ADR 3) | REP-03 to REP-06, REP-08, REP-09 |
     61:| Conflict 6: Blind Extractions and a Repair Attempt that withholds the target (ADR 3) | REP-02 (Blind Extractions only; the shared Repair Limit is decided),
     Change 'receiptlens-core-flow' is valid
     [This command modified 1 file you've previously read: openspec/changes/receiptlens-core-flow/proposal.md. Call Read before editing.]

● The work is done, and I fixed the ambiguities I found. Strict OpenSpec validation passes, and every relative link, ADR anchor and glossary `[[link]]` resolves. Nothing is committed or pushed.

  **What I fixed:**
  1. **Blind Extraction no longer reads as adopted.** Several places said "every Blind Extraction consumes a call from the Repair Limit" as if Blind Extraction were adopted. They now say "if adopted (still open, ADR 3)". That covers ADR §6 and its open point, REP-02, Q3 in the domain model, the glossary's Repair Limit entry and your journal's decision line. Only the shared Repair Limit is stated as decided.
  2. **REP-02 now carries "Open decision: ADR 3"**, like REP-03 to REP-09. I added it to the "Decisions still open" table in `proposal.md`, with a note that the shared Repair Limit itself is decided.
  3. **The journal now marks the export as done**, links to `history/2026-12-04-tevel-issue2.md`, and no longer lists the export under Next.
  4. **The journal no longer says "Q3 and Q4 are decided".** Q4 is decided, and Q3 is decided only for the shared limit; its value and the Blind Extraction questions stay open.

  **Before you commit:**
  - **Untracked files:** the export `history/2026-12-04-tevel-issue2.md` is untracked, so add it explicitly. The two empty ADR files, `event-sourced-ledger.md` and `shared-extractor-interface.md`, are untracked as well; leave them out unless you want empty files committed.
  - **Two edits after the export:** I made the fixes above after you exported, so the export doesn't contain this last check. It says the journal export item was "not done", which is now out of date. Re-run the same `/export` command if you want them included.
  - **Approval date:** the ADR records the team approval as "2026-12-04" with no link to where it happened. If it was in a meeting or chat, you could add a link or the date it actually happened.

  **Still open, as recorded in the ADR and journal:**
  - whether to adopt Blind Extraction, and if so when to switch to Repair Attempts;
  - the Repair Limit value and the other numeric defaults;
  - the HTTP status code for a Duplicate upload;
  - whether an upload matching a rejected original counts as a Duplicate;
  - the rest of ADR 11 and ADR 16.

<!-- END RECONSTRUCTED: Async final check -->

---

## 2. Shared Extractor Interface ADR

2026-12-05, 00:08 – 00:36 (journal times). [Journal entry](../docs/journal.md#2026-12-05--draft-the-shared-extractor-interface-adr).

> **Reconstructed from the raw transcript** (transcript lines 1141–1224, 00:08 – 00:13). Rendered from the local Claude Code transcript, not by `/export`: prompts and replies are complete; tool calls show their name or description and the first lines of their result.

<!-- BEGIN RECONSTRUCTED: Shared Extractor opening -->

❯ @docs/journal.md @docs/adr/shared-extractor-interface.md  I am Tevel Schlezinger, working on ReceiptLens Milestone 1, Issue #2
  (Architecture & Decisions). In this session, I plan to draft the
  standalone Shared Extractor Interface ADR in the existing file
  docs/adr/shared-extractor-interface.md.

  ReceiptLens uses a VLM to extract structured receipt data from an image
  and Tesseract with regex as its baseline. The goal is to document a
  shared extraction contract so the worker can use either extractor and
  interpret its output consistently.

  Start by adding a new entry to docs/journal.md above the previous
  session entries. Follow the existing journal template and use:

  Title: 2026-12-05 — Draft the Shared Extractor Interface ADR
  Date: 2026-12-05
  Start: 00:08
  Members: Tevel Schlezinger (individual session)
  Type: Architecture design

  Under Planned, record these goals:
  - Review the extraction and repair requirements, the domain model,
    the glossary, and the accepted Async ADR.
  - Define the shared input, output, and failure behavior for the VLM
    and Tesseract baseline.
  - Document how the result distinguishes Not Extracted, Not Printed,
    and Unreadable, and how validation handles each state.
  - Explain how the basic extraction interface relates to feedback-guided
    Repair Attempts and to Blind Extraction if the team adopts it.
    Preserve the approved shared per-receipt Repair Limit.
  - Draft the standalone ADR and align the affected OpenSpec requirements,
    domain model, glossary, and design documentation. Flag any behavior
    that still needs a team decision.

  Leave End, Achieved, Blockers / Decisions, and Next blank until the
  session ends. For now, edit only docs/journal.md. Show me the entry
  you added and wait for my next instruction before drafting the ADR.

● Bash(Check how the journal file ends)
  ⎿  ecide the Duplicate HTTP status code and the rejected-original case | Whole team | 2026-12-08 |$
     | Draft the event-sourced ledger and shared extractor interface ADRs | Tevel Schlezinger | 2026-12-08 |$

● Bash(Append the new session entry to the journal)
  ⎿  index 4074d86..a76e3c7 100644
     --- a/docs/journal.md
     +++ b/docs/journal.md
     @@ -382,0 +383,24 @@ All decisions below are Roni's proposals and need a team decision. Links to alte
     +
     +### 2026-12-05 — Draft the Shared Extractor Interface ADR
     … +22 lines

● I added the entry at the **end** of [docs/journal.md](docs/journal.md#L384), after your 2026-12-04 async ADR entry, not above the previous entries as you wrote. Last session you had me move an entry to the end because the team keeps the journal oldest-first, so I did the same here. If you do want it above the older entries this time, I'll move it.

  ```markdown
  ### 2026-12-05 — Draft the Shared Extractor Interface ADR

  | Field | Value |
  | --- | --- |
  | Date | 2026-12-05 |
  | Start | 00:08 |
  | End | |
  | Members | Tevel Schlezinger (individual session) |
  | Type | Architecture design |

  #### Planned

  - Review the extraction and repair requirements, the domain model, the glossary, and the accepted Async ADR.
  - Define the shared input, output, and failure behavior for the VLM and Tesseract baseline.
  - Document how the result distinguishes Not Extracted, Not Printed, and Unreadable, and how validation handles each state.
  - Explain how the basic extraction interface relates to feedback-guided Repair Attempts and to Blind Extraction if the team adopts it. Preserve the approved shared per-receipt Repair Limit.
  - Draft the standalone ADR and align the affected OpenSpec requirements, domain model, glossary, and design documentation. Flag any behavior that still needs a team decision.

  #### Achieved

  #### Blockers / Decisions

  #### Next
  ```

  I changed only `docs/journal.md`. End, Achieved, Blockers / Decisions and Next are blank, and I won't start the ADR until you tell me to.

❯ @docs/adr/shared-extractor-interface.md  


  Proceed with the Shared Extractor Interface ADR for ReceiptLens M1,
  Issue #2. The session entry is already open in docs/journal.md.
  Fill in the existing docs/adr/shared-extractor-interface.md in English.

  Read the current OpenSpec extraction, validation, and repair specs,
  the domain model, the glossary, the accepted Async ADR, and the
  relevant sections of m1-decisions.md. Use the current requirement IDs
  and glossary terms.

  Document the following:

  1. Shared contract
     Describe how the worker calls either the VLM or the Tesseract + regex
     baseline through the same basic extraction operation. Specify the
     common image input, typed result, and how the worker distinguishes
     a usable partial result from an execution or schema validation failure.
     The extractor returns what it reads. Normalization, arithmetic
     validation, and the posting decision remain outside the extractor.

  2. Field states
     Explain Not Printed, Unreadable, and Not Extracted. Each extractor
     declares the fields it attempts to extract. Deterministic code assigns
     Not Extracted to fields outside that declaration.
     Include an example where Tesseract extracts the total but does not
     inspect line items. Represent those items as Not Extracted. Do not
     represent them as an empty list or use them as zero in arithmetic.
     A rule that needs those fields is uncheckable.

  3. Repair
     Keep feedback-guided Repair Attempts as a separate capability that
     the Tesseract baseline does not need to support. If Blind Extraction
     is adopted, explain how it can reuse the basic extraction operation
     without prior values or rule feedback. Preserve the approved shared
     per-receipt Repair Limit. The initial extraction is outside the limit,
     and job redelivery does not reset it. Leave Blind Extraction adoption,
     the switching rule, and the final numeric limit open.

  Use Status, Context, Decision, Alternatives, Consequences, Open Questions,
  and References. Set this new ADR to Proposed. Preserve the accepted
  decisions from the Async ADR.

  Update any directly conflicting wording in OpenSpec, design.md,
  domain-model.md, glossary.md, and m1-decisions.md. Reuse existing scenarios
  where they already cover the intended behavior. If resolving a conflict
  requires a new team decision, document it in Open Questions.

  Run `openspec validate receiptlens-core-flow --strict`, check the links
  you changed, and show me the diff by file. Summarize what you aligned
  and what remains open. Keep this change to documentation and specs.
  Leave the journal entry open and wait for my review before committing
  or pushing.

● I'll start with the extraction and validation specs, then the related glossary and domain-model sections.

● Read(/home/tevel/projects/software-engineering-with-llms/llms-project/openspec/changes/receiptlens-core-flow/specs/receipt-extraction/spec.md)
  ⎿  1	# Spec Delta
     2	
     3	## Purpose
     4	
     5	Reads the Fields of a Receipt from its image with a VLM and returns typed output that the rest of the system treats as untrusted.
     6	
     … +85 lines

● Bash(Check git state and list validation requirements)
  ⎿  M docs/journal.md
     2635f76 implemented the asynchronic receipt processing decisions file in adr
     3e47612 Merge PR #6 branch roni/specs into #2 branch
     6d76b4f added history file
     11:### Requirement: VAL-01 Deterministic validation
     20:### Requirement: VAL-02 Amount normalisation
     … +11 lines

● I've read the extraction spec, and the earlier async work is now committed (`2635f76`). Next, the validation rules for absent Fields and the related glossary entries.

● Bash(Read VAL-07/VAL-08 and posting-policy uses of uncheckable)
  ⎿  ### Requirement: VAL-07 Rule Results
     Every arithmetic rule SHALL give one Rule Result: `pass` or `fail` when it can be computed, `not_applicable` when the receipt does not print what it needs, or `

     **Type:** functional.

     **Open decision:** ADR 2 (conflict 4), group decision.
     … +56 lines

● Bash(Print the relevant glossary entries)
  ⎿  ### Baseline
     **Status:** Proposed, pending team decision.
     **Definition:** The simplest credible implementation that the AI must beat. For Extraction it is Tesseract OCR with regular expressions, behind the same Extract
     **Not to be confused with:** *Regression gate* — the gate compares a new version with an earlier one. The Baseline is a different approach.
     **Avoid:** benchmark, reference model
     **Code name:** baseline extractor (proposed)
     … +54 lines

● Bash(Find extraction references in domain model and m1-decisions)
  ⎿  9:A user uploads a photo of a **Receipt**. During **Extraction**, a VLM reads the photo and returns the receipt's **Fields**: the **Merchant**, the date, the **
     72:        field_path
     84:    Correction "0..*" --> "1" Receipt : changes a Field of
     91:- `[0..1]` means the field can be missing. CORD v2 has no merchant or date labels, and real receipts are often unreadable, so these fields are optional.
     109:`received` covers Extraction, Repair Attempts, Arithmetic Validation and the Ledger write. A receipt becomes `auto_posted` only when its posting Ledger Entr
     111:A **Duplicate** never enters `received`. It is created directly as `needs_review` with reason `duplicate`, linked to the original Receipt, in the same datab
     … +20 lines

<!-- END RECONSTRUCTED: Shared Extractor opening -->

> At 00:14 the conversation ran out of context and Claude Code compacted it. The compaction summary is not included. The text below is the `/export` file, which starts after that point.

● I've found five conflicts between the extraction spec and the baseline,
  including that EXT-01 requires fields the baseline doesn't read, so I'm
  writing the ADR to resolve them. · summary

● Write(docs/adr/shared-extractor-interface.md)
  ⎿  Error: The user doesn't want to proceed with this tool use. The tool use
     was rejected (eg. if it was a file edit, the new_string was NOT written to
     the file). The user provided the following reason for the rejection:
     Review and revise the Shared Extractor Interface ADR before we approve it.

     1. Clarify the raw-versus-completed output contract. The baseline returns
        only its declared fields, but the current ExtractionResult requires
        every field before the worker fills in Not Extracted. Define what is
        validated at the adapter boundary and what is validated after
     deterministic
        completion. Include both steps in the Tesseract example.

     2. Align RepairRequest with REP-06. The prose allows a violated rule or an
        Unreadable Field, but the type always requires violated_rule. If both
     … +20 lines (ctrl+o to expand)
  ⎿  Referenced file docs/journal.md
  ⎿  Referenced file docs/adr/asynchronous-receipt-processing.md
  ⎿  Referenced file docs/adr/m1-decisions.md
  ⎿  Read openspec/changes/receiptlens-core-flow/specs/extraction-repair/spec.md
     (187 lines)
  ⎿  Read openspec/changes/receiptlens-core-flow/specs/receipt-ingestion/spec.md
     (165 lines)

● I'll check the design text, glossary, domain-model and Async ADR wording that
  the revision touches before rewriting.

  Searched for 3 patterns, read 3 files, ran 2 shell commands (ctrl+o to expand)

● Revising the ADR per your five notes; checking the ADR 9/10 and Summary
  references first.

  Searched for 1 pattern, ran 1 shell command (ctrl+o to expand)

● I'm writing the revised ADR next, covering raw versus completed output, the
  RepairRequest with both REP-06 triggers, per-call accounting, and the example
  scoped to the shown result. · summary

● Write(docs/adr/shared-extractor-interface.md)
  ⎿  Error: The user doesn't want to proceed with this tool use. The tool use
     was rejected (eg. if it was a file edit, the new_string was NOT written to
     the file). The user provided the following reason for the rejection:  Make
     a final consistency pass on the Shared Extractor Interface ADR.

     - In the field-state table, clarify that Not Printed counts as zero
       only for fields explicitly covered by VAL-08. Keep missing subtotal,
       date, and total behavior governed by their own rules.
     - In section 7, mark retention of the last schema-valid result and the
       review-reason behavior after a failed repair call as proposed, matching
       Open Question 2. Preserve the accepted rule that failed repair calls
       count against the shared Repair Limit.
     - Revise the timeout consequence. A timeout consumes the repair budget
     … +4 lines (ctrl+o to expand)

● Applying the three corrections and writing the file.

● Write(docs/adr/shared-extractor-interface.md)
  ⎿  Wrote 357 lines to docs/adr/shared-extractor-interface.md
       1 # ADR: Shared Extractor Interface
       2
       3 | Field | Value |
       4 | --- | --- |
       5 | Status | Proposed |
       6 | Date | 2026-12-05 |
       7 | Author | Tevel Schlezinger ([#2](https://github.com/tevel-schl
         ez/ReceiptLens/issues/2)) |
       8 | Deciders | Whole team |
       9 | Depends on | [Asynchronous receipt processing ADR](asynchronou
     … +349 lines (~27 KB) (ctrl+o to expand)

● ADR written. Now aligning the specs, beginning with the extraction spec.

● Update(openspec/changes/receiptlens-core-flow/specs/receipt-extraction/spec.md
        )
  ⎿  Added 1 line, removed 1 line
      2 
      3  ## Purpose
      4 
      5 -Reads the Fields of a Receipt from its image with a VLM and retu
        -rns typed output that the rest of the system treats as untrusted
        -.                                                               
      5 +Reads the Fields of a Receipt from its image through the shared 
        +Extractor interface, implemented by the VLM extractor and by the
        + Baseline, and returns typed output that the rest of the system 
        +treats as untrusted. The interface, its raw and completed schema
        +s, and how repair calls are counted are in the [Shared Extractor
        + Interface ADR](../../../../../docs/adr/shared-extractor-interfa
        +ce.md) (Proposed).                                              
      6 
      7  ## ADDED Requirements
      8 

● Update(openspec/changes/receiptlens-core-flow/specs/receipt-extraction/spec.md
        )
  ⎿  Added 1 line, removed 1 line
      29  - **THEN** the unit price is Not Printed
      30 
      31  ### Requirement: EXT-03 Absent values have three states
      32 -Every Field without a value SHALL be in exactly one of three st
         -ates. The model SHALL mark a Field it was asked for as either N
         -ot Printed or Unreadable. Each extractor SHALL declare which Fi
         -elds it extracts, and deterministic code SHALL mark every other
         - Field as Not Extracted. Model output that marks a Field Not Ex
         -tracted SHALL be treated as invalid.                           
      32 +Every Field without a value SHALL be in exactly one of three st
         +ates. Each extractor SHALL declare which Fields it extracts, an
         +d its output SHALL contain exactly those Fields, each read, Not
         + Printed or Unreadable. Deterministic code SHALL then mark ever
         +y other Field as Not Extracted. Extractor output that marks a F
         +ield Not Extracted, omits a declared Field or contains an undec
         +lared one SHALL be treated as invalid.                         
      33 
      34  **Type:** functional.
      35 

● Update(openspec/changes/receiptlens-core-flow/specs/receipt-extraction/spec.md
        )
  ⎿  Added 5 lines
      49  - **WHEN** the VLM output marks a declared Field as Not Extract
          ed
      50  - **THEN** the output does not pass schema validation
      51 
      52 +#### Scenario: Output does not match the declaration           
      53 +- **GIVEN** an extractor that declares only the total and the r
         +eceipt date                                                    
      54 +- **WHEN** its output also contains a subtotal, or does not con
         +tain the receipt date                                          
      55 +- **THEN** the output does not pass schema validation and no Fi
         +eld from it is used                                            
      56 +                                                               
      57  ### Requirement: EXT-04 Output is validated at the model bounda
          ry
      58  The system SHALL validate model output against a typed schema b
          efore any other component uses it.
      59 

● Update(openspec/changes/receiptlens-core-flow/specs/receipt-extraction/spec.md
        )
  ⎿  Added 1 line, removed 1 line
      55  - **THEN** the output does not pass schema validation and no Fi
          eld from it is used
      56 
      57  ### Requirement: EXT-04 Output is validated at the model bounda
          ry
      58 -The system SHALL validate model output against a typed schema b
         -efore any other component uses it.                             
      58 +The system SHALL validate extractor output against a typed sche
         +ma before any other component uses it. The configured tries and
         + fallback after an error, timeout or schema failure SHALL belon
         +g to the first Extraction and SHALL NOT consume the Repair Limi
         +t. Every repair call consumes it, whatever its outcome (REP-02)
         +.                                                              
      59 
      60  **Type:** constraint (course brief, AGENTS.md).
      61 

● Now the repair spec: REP-02 accounting and its scenarios, and an
  Unreadable-Field scenario for REP-06.

● Update(openspec/changes/receiptlens-core-flow/specs/extraction-repair/spec.md)
  ⎿  Added 1 line, removed 1 line
      24  - **THEN** repair does not start
      25 
      26  ### Requirement: REP-02 Repair is bounded
      27 -Each Receipt SHALL have exactly one shared Repair Limit. Every 
         -Repair Attempt, and every Blind Extraction if adopted, SHALL co
         -nsume one call from it, and together they SHALL NOT exceed it. 
         -The first Extraction SHALL NOT count. There SHALL be no separat
         -e Blind Extraction limit. Each step SHALL be possible to switch
         - off, and a Repair Limit of 0 SHALL turn repair off.           
      27 +Each Receipt SHALL have exactly one shared Repair Limit. Every 
         +Repair Attempt, and every Blind Extraction if adopted, SHALL co
         +nsume one call from it, also when the call times out or fails s
         +chema validation, and together they SHALL NOT exceed it. The fi
         +rst Extraction, including its tries (EXT-04), SHALL NOT count. 
         +There SHALL be no separate Blind Extraction limit. Each step SH
         +ALL be possible to switch off, and a Repair Limit of 0 SHALL tu
         +rn repair off.                                                 
      28 
      29  **Type:** constraint (course brief).
      30 

● Update(openspec/changes/receiptlens-core-flow/specs/extraction-repair/spec.md)
  ⎿  Added 8 lines, removed 3 lines
      36  - **THEN** no further model call is made for repair and the Pos
          ting Policy uses the current Rule Results
      37 
      38  #### Scenario: First Extraction is not counted
      39 -- **GIVEN** a Repair Limit of 2                                
      40 -- **WHEN** a Receipt fails every rule after every Extraction   
      41 -- **THEN** at most 3 Extraction calls are made for it: the firs
         -t Extraction and 2 repair calls                                
      39 +- **GIVEN** a Repair Limit of 2, and a first Extraction that ti
         +mes out once and succeeds on its second try                    
      40 +- **WHEN** the Receipt fails every rule after every Extraction 
      41 +- **THEN** at most 2 repair calls are made after the first Extr
         +action, and neither try of the first Extraction is counted     
      42 
      43 +#### Scenario: Failed repair calls still count                 
      44 +- **GIVEN** a Repair Limit of 2, with Blind Extractions switche
         +d off                                                          
      45 +- **WHEN** the first Repair Attempt times out and the second fa
         +ils schema validation                                          
      46 +- **THEN** no further repair call is made, both calls are store
         +d, and no Field from either is used                            
      47 +                                                               
      48  #### Scenario: Shared limit
      49  - **GIVEN** a Repair Limit of 4, with both steps switched on
      50  - **WHEN** a Receipt still fails after 3 Blind Extractions

● Update(openspec/changes/receiptlens-core-flow/specs/extraction-repair/spec.md)
  ⎿  Added 9 lines
      117  - **WHEN** a Repair Attempt is made because the subtotal and t
           he line amounts differ
      118  - **THEN** the request names the rule and the Fields involved,
            and contains neither the required value nor the difference
      119 
      120 +#### Scenario: Unreadable Field is named                      
      121 +- **WHEN** a Repair Attempt is made because the subtotal is Un
          +readable and the Subtotal Rule is `uncheckable`               
      122 +- **THEN** the request names the subtotal and contains no extr
          +acted value                                                   
      123 +                                                              
      124 +#### Scenario: Extractor without Repair Attempts              
      125 +- **GIVEN** the configured extractor is the Baseline, which do
          +es not support Repair Attempts                                
      126 +- **WHEN** a Receipt fails a rule                             
      127 +- **THEN** no Repair Attempt is made, and the Posting Policy u
          +ses the current Rule Results                                  
      128 +                                                              
      129  ### Requirement: REP-07 Changes are found deterministically
      130  The system SHALL determine what a repair changed by comparing
           it with the first Extraction, and SHALL NOT rely on the model'
           s description of the change.
      131 

● Update(openspec/changes/receiptlens-core-flow/specs/receipt-ingestion/spec.md)
  ⎿  Added 1 line, removed 1 line
      139  - **AND** the other has status `needs_review` with reason `dup
           licate`, refers to the first, and has no ProcessingJob
      140 
      141  ### Requirement: ING-06 Terminal processing failure
      142 -A technical failure (a stopped worker, a storage error, or use
          -d-up Ledger write runs, LED-04) SHALL fail the current Deliver
          -y Attempt and record its error. If Delivery Attempts remain, t
          -he Receipt SHALL stay `received` and be processed again. Only 
          -when they are exhausted SHALL it get status `needs_review`, re
          -ason `processing_failed` and the underlying error. `extraction
          -_failed` is only for model failures (EXT-04).                 
      142 +A technical failure (a stopped worker, a storage error, or use
          +d-up Ledger write runs, LED-04) SHALL fail the current Deliver
          +y Attempt and record its error. If Delivery Attempts remain, t
          +he Receipt SHALL stay `received` and be processed again. Only 
          +when they are exhausted SHALL it get status `needs_review`, re
          +ason `processing_failed` and the underlying error. `extraction
          +_failed` is only for extractor failures (EXT-04).             
      143 
      144  **Type:** quality attribute (reliability).
      145 

● Update(openspec/changes/receiptlens-core-flow/design.md)  ⎿  Added 1 line, removed 1 line
      79 
      80  ### Model calls behind two interfaces
      81 
      82 -An Extractor and a categorizer interface hide providers. The VL
         -M extractor and the Baseline implement the same Extractor, and 
         -each declares the Fields it extracts. Blind Extraction reuses t
         -he normal extraction request, so it cannot leak a Rule Result. 
         -A Repair Attempt uses a separate request type that has no field
         - for a target value.                                           
      82 +An Extractor and a categorizer interface hide providers. Catego
         +rization is a separate LLM call behind the categorizer interfac
         +e, not part of the Extractor. The VLM extractor and the Baselin
         +e implement the same Extractor, and each declares the Fields it
         + extracts. Its raw output holds exactly the declared Fields and
         + is validated at the boundary; deterministic code then complete
         +s it with Not Extracted for every other Field. Blind Extraction
         + reuses the normal extraction request, which carries only the i
         +mage, so it cannot leak a Rule Result. A Repair Attempt uses a 
         +separate, optional operation whose request names the violated r
         +ule or the Unreadable Field and has no field for any value. The
         + Baseline does not support Repair Attempts. Details are in the 
         +[Shared Extractor Interface ADR](../../../docs/adr/shared-extra
         +ctor-interface.md) (Proposed).                                 
      83 
      84  ### Fields carry a state
      85 

● Update(openspec/changes/receiptlens-core-flow/design.md)
  ⎿  Added 3 lines, removed 3 lines
      87 
      88  | State | Set by | Meaning | In arithmetic rules |
      89  | --- | --- | --- | --- |
      90 -| read | model | A value was extracted | Its Amount |          
      91 -| Not Printed | model | Not on the receipt | 0, except the tota
         -l |                                                            
      92 -| Unreadable | model | On the receipt, cannot be read | `unchec
         -kable` |                                                       
      90 +| read | extractor | A value was extracted | Its Amount |      
      91 +| Not Printed | extractor | Not on the receipt | 0 only for the
         + Fields VAL-08 lists; the subtotal, date and total follow their
         + own rules |                                                   
      92 +| Unreadable | extractor | On the receipt, cannot be read | `un
         +checkable` |                                                   
      93  | Not Extracted | deterministic code | The extractor does not e
          xtract this Field | `uncheckable`, like Unreadable |
      94 
      95  **Alternative:** nullable values. Rejected because null merges
          the absent states, which lead to different outcomes. **Alternat
          ive for the Baseline:** mark Fields it does not extract as Unre
          adable. Rejected because it would describe the image wrongly an
          d inflate `unreadable_line_amount`.

● Update(openspec/changes/receiptlens-core-flow/design.md)
  ⎿  Added 1 line, removed 1 line
      104 
      105  1. Blind Extractions, if switched on. Each one counts against
           the Repair Limit; there is no separate limit for them.
      106  2. Search for one unique single-Field change among Candidate V
           alues.
      107 -3. Repair Attempts, if switched on, with what is left of the R
          -epair Limit. The rule for switching from Blind Extractions to 
          -Repair Attempts is open (async ADR); job redelivery does not r
          -eset the count (REP-11).                                      
      107 +3. Repair Attempts, if switched on, with what is left of the R
          +epair Limit. The rule for switching from Blind Extractions to 
          +Repair Attempts is open (async ADR); job redelivery does not r
          +eset the count (REP-11). Every repair call counts, also one th
          +at times out or fails schema validation; the tries of the firs
          +t Extraction do not (REP-02, EXT-04).                         
      108  4. Classify by comparison with the first Extraction.
      109 
      110  A repair is classified by the evidence for what it changed (`t
           wo_rules`, `one_rule`, and so on), not by the step that produc
           ed the value. The step is stored separately as the repair sour
           ce. A value from a Repair Attempt that two independent rules c
           onfirm can therefore be Auto-posted, and Auto-post Precision c
           an be reported per source. That is what the hook asks for. **A
           lternative:** make every Repair Attempt value Provisionally Po
           sted. Rejected because no repaired Receipt could then be Auto-
           posted in the "Repair Attempts only" arm, so the hook could no
           t be measured.

● Specs and design done. Now the glossary entries.

● Update(docs/glossary.md)
  ⎿  Added 1 line, removed 1 line
      192 
      193  **Status:** Proposed, pending team decision.
      194 
      195 -**Definition:** The simplest credible implementation that the 
          -AI must beat. For Extraction it is Tesseract OCR with regular 
          -expressions, behind the same Extractor interface.             
      195 +**Definition:** The simplest credible implementation that the 
          +AI must beat. For Extraction it is Tesseract OCR with regular 
          +expressions, behind the same Extractor interface. It declares 
          +only the total and the receipt date, so every other Field is N
          +ot Extracted. It does not support Repair Attempts.            
      196 
      197  **Not to be confused with:** *Regression gate* — the gate comp
           ares a new version with an earlier one. The Baseline is a diff
           erent approach.
      198 

● Update(docs/glossary.md)
  ⎿  Added 2 lines, removed 2 lines
      202 
      203  **Example:** The Baseline finds the total on an image with one
            regular expression.
      204 
      205 -**Related:** [[Extraction]]                                   
      205 +**Related:** [[Extraction]], [[Not Extracted]]                
      206 
      207 -**Source / decision:** [ADR 8](adr/m1-decisions.md)           
      207 +**Source / decision:** Course brief (P1: "Tesseract OCR + rege
          +x for total and date"), [Shared Extractor Interface ADR](adr/s
          +hared-extractor-interface.md) (Proposed)                      
      208 
      209  ### Blind Extraction
      210 

● Update(docs/glossary.md)
  ⎿  Added 1 line, removed 1 line
      210 
      211  **Status:** Proposed, pending team decision.
      212 
      213 -**Definition:** An additional Extraction of the same image, ma
          -de after a rule fails, where the model is not told which rule 
          -failed or what it returned before. If enabled, each Blind Extr
          -action consumes one attempt from the approved shared Repair Li
          -mit. Whether to adopt Blind Extraction at all is still open (A
          -DR 3).                                                        
      213 +**Definition:** An additional Extraction of the same image, ma
          +de after a rule fails, where the model is not told which rule 
          +failed or what it returned before. It uses the same extraction
          + request as the first Extraction: the image only. If enabled, 
          +each Blind Extraction consumes one attempt from the approved s
          +hared Repair Limit, also when it times out or fails schema val
          +idation. Whether to adopt Blind Extraction at all is still ope
          +n (ADR 3).                                                    
      214 
      215  **Not to be confused with:** *Repair Attempt* — a Repair Attem
           pt tells the model which rule was violated. A Blind Extraction
            does not.
      216 

● Update(docs/glossary.md)
  ⎿  Added 2 lines, removed 2 lines
      326 
      327  ### Extraction
      328 
      329 -**Definition:** The AI step in which a VLM reads a Receipt ima
          -ge and returns its Fields as structured, typed output. The out
          -put is untrusted until it passes schema validation and Arithme
          -tic Validation.                                               
      329 +**Definition:** The step in which an extractor reads a Receipt
          + image and returns its Fields as structured, typed output. In 
          +production the extractor is a VLM; the Baseline is a second im
          +plementation of the same Extractor interface. The output is un
          +trusted until it passes schema validation and Arithmetic Valid
          +ation. Further tries of the first Extraction after an error, a
          + timeout or a schema failure belong to it and do not count aga
          +inst the Repair Limit.                                        
      330 
      331 -**Not to be confused with:** *OCR* — OCR returns text only. Ex
          -traction returns typed Fields. The Tesseract + regex baseline 
          -is a second implementation of the same Extraction interface.  
      331 +**Not to be confused with:** *OCR* — OCR returns text only. Ex
          +traction returns typed Fields. *Expense Category assignment* —
          + a separate LLM step outside the extractor.                   
      332 
      333  **Avoid:** parsing, reading, scanning, recognition
      334 

● Update(docs/glossary.md)
  ⎿  Added 1 line, removed 1 line
      338 
      339  **Related:** [[Field]], [[Repair Attempt]], [[Arithmetic Valid
           ation]]
      340 
      341 -**Source / decision:** [#1](https://github.com/tevel-schlez/Re
          -ceiptLens/issues/1) ("field extraction"), domain-model.md §6  
      341 +**Source / decision:** [#1](https://github.com/tevel-schlez/Re
          +ceiptLens/issues/1) ("field extraction"), domain-model.md §6, 
          +[Shared Extractor Interface ADR](adr/shared-extractor-interfac
          +e.md) (Proposed)                                              
      342 
      343  ### Field
      344 

● Update(docs/glossary.md)
  ⎿  Added 1 line, removed 1 line
      486 
      487  **Status:** Proposed, pending team decision.
      488 
      489 -**Definition:** The state of a Field that the extractor does n
          -ot extract at all, so nothing is known about it. Each extracto
          -r declares the Fields it extracts, and deterministic code mark
          -s every other Field Not Extracted. The model never sets this s
          -tate. In arithmetic rules a Not Extracted Field is treated lik
          -e an Unreadable one, and field-level F1 counts it as a miss.  
      489 +**Definition:** The state of a Field that the extractor does n
          +ot extract at all, so nothing is known about it. Each extracto
          +r declares the Fields it extracts, and deterministic code mark
          +s every other Field Not Extracted. The extractor never sets th
          +is state: output that sets it fails schema validation. Line It
          +ems that are Not Extracted are never an empty list. In arithme
          +tic rules a Not Extracted Field is treated like an Unreadable 
          +one, and field-level F1 counts it as a miss.                  
      490 
      491  **Not to be confused with:** *Not Printed* — a Not Printed Fie
           ld is known to be absent from the receipt. *Unreadable* — an U
           nreadable Field is on the receipt, and the extractor tried to
           read it.
      492 

● Update(docs/glossary.md)
  ⎿  Added 1 line, removed 1 line
      498 
      499  **Related:** [[Not Printed]], [[Unreadable]], [[Baseline]], [[
           Field]]
      500 
      501 -**Source / decision:** PR [#6](https://github.com/tevel-schlez
          -/ReceiptLens/pull/6) review, [ADR 2](adr/m1-decisions.md)     
      501 +**Source / decision:** PR [#6](https://github.com/tevel-schlez
          +/ReceiptLens/pull/6) review, [ADR 2](adr/m1-decisions.md), [Sh
          +ared Extractor Interface ADR](adr/shared-extractor-interface.m
          +d) (Proposed)                                                 
      502 
      503  ### Not Printed
      504 

● Update(docs/glossary.md)
  ⎿  Added 1 line, removed 1 line
      504 
      505  **Status:** Proposed, pending team decision.
      506 
      507 -**Definition:** The state of a Field that does not appear on t
          -he receipt. A Not Printed Amount counts as 0 in arithmetic rul
          -es, except the total.                                         
      507 +**Definition:** The state of a Field that does not appear on t
          +he receipt. In arithmetic rules it counts as 0 only for a disc
          +ount, tax, service charge, other charge, printed rounding or l
          +ine amount (VAL-08). A Not Printed subtotal, date or total fol
          +lows its own rule; the total never counts as 0.               
      508 
      509  **Not to be confused with:** *Unreadable* — an Unreadable Fiel
           d is on the receipt but cannot be read. *Not Extracted* — the
           extractor did not look for the Field.
      510 

● Update(docs/glossary.md)
  ⎿  Added 2 lines, removed 2 lines
      704 
      705  ### Repair Attempt
      706 
      707 -**Definition:** One retry of Extraction after Arithmetic Valid
          -ation fails. The worker re-prompts the VLM with the same image
          - and the violated rule, and runs Arithmetic Validation again o
          -n the new output. Each attempt is counted, and its tokens are 
          -recorded.                                                     
      707 +**Definition:** One feedback-guided model call after Arithmeti
          +c Validation fails. The worker re-prompts the VLM with the sam
          +e image and the violated rule, or the Unreadable Field, withou
          +t the value that would make the rule pass, and runs Arithmetic
          + Validation again on the new output. Each attempt consumes one
          + call from the Repair Limit, also when it times out or fails s
          +chema validation; repeating it is another Repair Attempt. Its 
          +tokens are recorded.                                          
      708 
      709 -**Not to be confused with:** *Correction* — see that entry. A 
          -retry after a network error is also not a Repair Attempt, beca
          -use no rule was violated. Nor is a *Delivery Attempt* — see th
          -at entry. Repair Attempts and Blind Extractions share the Repa
          -ir Limit.                                                     
      709 +**Not to be confused with:** *Correction* — see that entry. A 
          +further try of the first Extraction after an error is also not
          + a Repair Attempt, because no rule was violated. Nor is a *Del
          +ivery Attempt* — see that entry. Repair Attempts and Blind Ext
          +ractions share the Repair Limit.                              
      710 
      711  **Avoid:** retry (alone), re-extraction, self-correction, fix
      712 

● Update(docs/glossary.md)
  ⎿  Added 1 line, removed 1 line
      712 
      713  **Code name:** `RepairAttempt` (proposed), `Receipt.repair_att
           empts`
      714 
      715 -**Example:** Attempt 1: "Line amounts add up to Rp 54,500 but 
          -you gave subtotal Rp 45,500. Re-read the line items and the su
          -btotal."                                                      
      715 +**Example:** Attempt 1: "The line amounts do not add up to the
          + subtotal. Re-read the line items and the subtotal." The promp
          +t states no amount, because the sum of the line amounts would 
          +give away the value the rule needs (REP-06).                  
      716 
      717  **Related:** [[Repair Loop]], [[Repair Limit]], [[Arithmetic V
           alidation]]
      718 

● Update(docs/glossary.md)
  ⎿  Added 1 line, removed 1 line
      728 
      729  **Code name:** `REPAIR_LIMIT` config value (proposed)
      730 
      731 -**Example:** With a Repair Limit of 4, a failing receipt gets 
          -at most 5 Extraction calls: the first one and 4 repair calls, 
          -in any mix of Blind Extractions and Repair Attempts. If the wo
          -rker stops after the third repair call, the next Delivery Atte
          -mpt may make only 1 more.                                     
      731 +**Example:** With a Repair Limit of 4, a failing receipt gets 
          +at most 4 repair calls after its first Extraction, in any mix 
          +of Blind Extractions and Repair Attempts. A repair call that t
          +imes out still counts; further tries of the first Extraction d
          +o not. If the worker stops after the third repair call, the ne
          +xt Delivery Attempt may make only 1 more.                     
      732 
      733  **Related:** [[Repair Attempt]], [[Blind Extraction]], [[Repai
           r Loop]], [[Needs Review]], [[Delivery Attempt]]
      734 

● Glossary done. Now domain-model.md and m1-decisions.md.

● Update(docs/domain-model.md)
  ⎿  Added 1 line, removed 1 line
      159 
      160  | Step | AI? | Reason |
      161  | --- | --- | --- |
      162 -| Reading Fields from the image | Yes (VLM) | Layouts vary too
          - much for rules. This is what the baseline (Tesseract + regex)
          - is compared against. |                                       
      162 +| Reading Fields from the image | Yes (VLM) | Layouts vary too
          + much for rules. This is what the baseline (Tesseract + regex)
          + is compared against; both implement the same Extractor interf
          +ace ([Shared Extractor Interface ADR](adr/shared-extractor-int
          +erface.md), Proposed). |                                      
      163  | Assigning an Expense Category | Yes (LLM) | It needs world k
           nowledge of what shops sell. |
      164  | Arithmetic Validation | **No** | LLMs are unreliable at arit
           hmetic, and a check must not be produced by the system it chec
           ks. |
      165  | Currency normalisation (text → Amount) | **No** | Parsing `"
           45,500"` is a deterministic function and can be fully tested.
           |

● Update(docs/adr/m1-decisions.md)
  ⎿  Added 1 line, removed 1 line
      240 
      241  1. If configured, run **Blind Extractions**: extract the image
            again **without** telling the model what failed.
      242  2. Deterministic code looks for exactly one single-Field chang
           e, using Candidate Values seen in enough Extractions, that mak
           es all rules needed for posting pass.
      243 -3. If none is found, make a **Repair Attempt**: re-prompt with
          - the violated rule. The prompt does not state the number that 
          -would make the rule pass.                                     
      243 +3. If none is found, make a **Repair Attempt**: re-prompt with
          + the violated rule, or the Unreadable Field. The prompt does n
          +ot state the number that would make the rule pass. The request
          + types, and which calls count against the Repair Limit, are in
          + the [Shared Extractor Interface ADR](shared-extractor-interfa
          +ce.md) (Proposed).                                            
      244  4. If it is still unresolved at the Repair Limit, ADR 2 outcom
           es apply.
      245 
      246  A repair is classified by the **evidence** for what it changed
           , whichever step produced the new value. The step is recorded
           as the **repair source** (`blind_extraction` or `repair_attemp
           t`) and does not change the outcome. This keeps the hook measu
           rable: a Repair Attempt can lead to an Auto-posted Receipt, an
           d its precision is reported per source.

● Update(docs/adr/m1-decisions.md)
  ⎿  Added 1 line, removed 1 line
      586 
      587  | ADR | Question | Starting suggestion |
      588  | --- | --- | --- |
      589 -| 9 | Provider, model and fallback | Choose on `dev` quality, 
          -cost and latency |                                            
      589 +| 9 | Provider, model and fallback | Choose on `dev` quality, 
          +cost and latency. The interface they implement is in the [Shar
          +ed Extractor Interface ADR](shared-extractor-interface.md) (Pr
          +oposed). |                                                    
      590  | 10 | Repair Limit value, and when to switch from Blind Extra
           ctions to Repair Attempts | Compare values on `dev`, with toke
           n cost. The limit is shared by both steps ([async ADR](asynchr
           onous-receipt-processing.md#6-repair-limit-across-delivery-att
           empts)). |
      591  | 11 | Event store, queue and object store | Postgres for even
           ts and queue, if load allows. The queue and upload hand-off ar
           e covered by the standalone [asynchronous receipt processing A
           DR](asynchronous-receipt-processing.md). |
      592  | 12 | Changing a posted Receipt (**likely to change**) | See
           below |

● Now checking for leftover conflicting wording, running strict validation, and
  checking links.

  Ran 1 shell command (ctrl+o to expand)

● REP-02 is now over 500 characters. Tightening its wording without changing
  meaning:

● Update(openspec/changes/receiptlens-core-flow/specs/extraction-repair/spec.md)
  ⎿  Added 1 line, removed 1 line
      24  - **THEN** repair does not start
      25 
      26  ### Requirement: REP-02 Repair is bounded
      27 -Each Receipt SHALL have exactly one shared Repair Limit. Every 
         -Repair Attempt, and every Blind Extraction if adopted, SHALL co
         -nsume one call from it, also when the call times out or fails s
         -chema validation, and together they SHALL NOT exceed it. The fi
         -rst Extraction, including its tries (EXT-04), SHALL NOT count. 
         -There SHALL be no separate Blind Extraction limit. Each step SH
         -ALL be possible to switch off, and a Repair Limit of 0 SHALL tu
         -rn repair off.                                                 
      27 +Each Receipt SHALL have exactly one shared Repair Limit. Every 
         +Repair Attempt, and every Blind Extraction if adopted, SHALL co
         +nsume one call from it, even if the call times out or fails sch
         +ema validation; together they SHALL NOT exceed it. The first Ex
         +traction and its tries (EXT-04) SHALL NOT count. There SHALL be
         + no separate Blind Extraction limit. Each step SHALL be switcha
         +ble off; a Repair Limit of 0 turns repair off.                 
      28 
      29  **Type:** constraint (course brief).
      30 
  Ran 1 shell command (ctrl+o to expand)

● Still over the limit, so I'll split it: REP-02 goes back to its original text,
  and the counting of failed repair calls becomes its own requirement, REP-12,
  which takes the scenario I added.

  Searched for 1 pattern (ctrl+o to expand)

● Update(openspec/changes/receiptlens-core-flow/specs/extraction-repair/spec.md)
  ⎿  Added 1 line, removed 1 line
      24  - **THEN** repair does not start
      25 
      26  ### Requirement: REP-02 Repair is bounded
      27 -Each Receipt SHALL have exactly one shared Repair Limit. Every 
         -Repair Attempt, and every Blind Extraction if adopted, SHALL co
         -nsume one call from it, even if the call times out or fails sch
         -ema validation; together they SHALL NOT exceed it. The first Ex
         -traction and its tries (EXT-04) SHALL NOT count. There SHALL be
         - no separate Blind Extraction limit. Each step SHALL be switcha
         -ble off; a Repair Limit of 0 turns repair off.                 
      27 +Each Receipt SHALL have exactly one shared Repair Limit. Every 
         +Repair Attempt, and every Blind Extraction if adopted, SHALL co
         +nsume one call from it, and together they SHALL NOT exceed it. 
         +The first Extraction SHALL NOT count. There SHALL be no separat
         +e Blind Extraction limit. Each step SHALL be possible to switch
         + off, and a Repair Limit of 0 SHALL turn repair off.           
      28 
      29  **Type:** constraint (course brief).
      30 

● Update(openspec/changes/receiptlens-core-flow/specs/extraction-repair/spec.md)
  ⎿  Removed 5 lines
      40  - **WHEN** the Receipt fails every rule after every Extraction
      41  - **THEN** at most 2 repair calls are made after the first Extr
          action, and neither try of the first Extraction is counted
      42 
      43 -#### Scenario: Failed repair calls still count                 
      44 -- **GIVEN** a Repair Limit of 2, with Blind Extractions switche
         -d off                                                          
      45 -- **WHEN** the first Repair Attempt times out and the second fa
         -ils schema validation                                          
      46 -- **THEN** no further repair call is made, both calls are store
         -d, and no Field from either is used                            
      47 -                                                               
      43  #### Scenario: Shared limit
      44  - **GIVEN** a Repair Limit of 4, with both steps switched on
      45  - **WHEN** a Receipt still fails after 3 Blind Extractions

● Update(openspec/changes/receiptlens-core-flow/specs/extraction-repair/spec.md)
  ⎿  Added 12 lines
      194  - **GIVEN** a Repair Limit of 4, and a Receipt whose processin
           g stopped after 3 repair calls were started
      195  - **WHEN** the Receipt is processed again
      196  - **THEN** at most 1 more repair call is made for it, and the
           first Extraction is not counted
      197 +                                                              
      198 +### Requirement: REP-12 Every repair call counts              
      199 +Every Repair Attempt, and every Blind Extraction if adopted, S
          +HALL consume one call from the Repair Limit whatever its outco
          +me, including an error, a timeout or a schema failure. Repeati
          +ng a failed repair call SHALL consume another call. The tries 
          +of the first Extraction (EXT-04) SHALL NOT consume the Repair 
          +Limit. No Field from a failed repair call SHALL be used.      
      200 +                                                              
      201 +**Type:** constraint (course brief: bounded budget).          
      202 +                                                              
      203 +**Open decision:** review reason and Delivery Attempt after a 
          +failed repair call ([Shared Extractor Interface ADR](../../../
          +../../docs/adr/shared-extractor-interface.md), open question 2
          +).                                                            
      204 +                                                              
      205 +#### Scenario: Failed repair calls still count                
      206 +- **GIVEN** a Repair Limit of 2, with Blind Extractions switch
          +ed off                                                        
      207 +- **WHEN** the first Repair Attempt times out and the second f
          +ails schema validation                                        
      208 +- **THEN** no further repair call is made, both calls are stor
          +ed, and no Field from either is used                          

● Updating cross-references to the new REP-12.

  Searched for 1 pattern, ran 2 shell commands (ctrl+o to expand)

● REP-12 is too long too, because the Open decision link counts toward the
  limit. Shortening it:

  Read 1 file, ran 1 shell command (ctrl+o to expand)

● Strict validation passes. Here is the full diff:

  Ran 1 shell command (ctrl+o to expand)

● The Shared Extractor Interface ADR is written at
  docs/adr/shared-extractor-interface.md with status Proposed. openspec validate
  receiptlens-core-flow --strict passes. All 92 relative links in the changed
  files resolve, anchors included.

  The ADR. The file is the version you last reviewed, with your three final
  corrections applied and two references to REP-12 added (in the header and in
  §7).
  - Not Printed: counts as 0 only for the Fields VAL-08 lists. A missing
    subtotal, date or total follows its own rule (VAL-12, ADR 4, VAL-08).
  - Failed repair calls: in §7, keeping the last schema-valid result and the
    review reason after a failed repair call are marked as proposed and tied to
    Open Question 2. That a failed call counts against the Repair Limit is
    stated as settled.
  - Timeouts: a timed-out repair call uses one call from the Repair Limit and
    adds to processing latency. Its tokens and cost are recorded as the provider
    reports them, or as unknown if it reports nothing, never as 0.

  Other changes, by file:

  File: receipt-extraction spec
  Change: The Purpose now covers both extractors. EXT-03: an extractor's
    output must contain exactly its declared Fields. New scenario "Output does
    not match the declaration". EXT-04: tries of the first Extraction don't
    count against the Repair Limit.
  ────────────────────────────────────────
  File: extraction-repair spec
  Change: The REP-02 scenario "First Extraction is not counted" now includes a
    timed-out try. Two new REP-06 scenarios: an Unreadable Field as the
    trigger, and the Baseline making no Repair Attempt. New REP-12 "Every
    repair call counts", with the "Failed repair calls still count" scenario.
  ────────────────────────────────────────
  File: receipt-ingestion spec
  Change: ING-06 now says "extractor failures" instead of "model failures".
  ────────────────────────────────────────
  File: design.md
  Change: Categorization is a separate LLM call, not part of the Extractor.
    Added the raw-then-completed output, both Repair Attempt triggers, and the
    call counting rule. The Field-state table says "extractor" instead of
    "model", and gives the narrower Not Printed rule.
  ────────────────────────────────────────
  File: tasks.md
  Change: Task 7.2 now also tests that failed repair calls count.
  ────────────────────────────────────────
  File: glossary.md
  Change: Updated Baseline, Blind Extraction, Extraction, Not Extracted, Not
    Printed, Repair Attempt and Repair Limit. Two fixes: the Baseline source
    cited ADR 8 (that's Expense Categories), and the Repair Attempt example
    gave a sum that revealed the target value, which REP-06 forbids.
  ────────────────────────────────────────
  File: domain-model.md
  Change: §7 links the new ADR.
  ────────────────────────────────────────
  File: m1-decisions.md
  Change: ADR 3 step 3 adds the Unreadable Field trigger. The ADR 9 row links
    the new ADR. No status changed.

  REP-12 is a new requirement. I first added the failed-call rule to REP-02, but
  that pushed REP-02 over the 500-character limit --strict enforces, so REP-02
  keeps its original text. Check that you're happy with REP-12 being separate.

  Open:
  - Whether the Baseline reports a Field it can't find as Unreadable; the
    glossary definition says Unreadable means printed.
  - What happens to a Receipt after a failed repair call: its review reason and
    whether the Delivery Attempt fails.
  - Which trigger a Repair Attempt names when several rules fail or several
    Fields are Unreadable.
  - Whether a Repair Attempt may include the model's own earlier values.
  - Whether Blind Extraction should run with the Baseline.
  - Whether the Baseline can be the fallback, and whether repair calls use any
    fallback.
  - Still open from before: adopting Blind Extraction, the switching rule and
    the Repair Limit value (ADR 3, ADR 10), and provider and model choice
    (ADR 9).

  The accepted Async ADR is unchanged. Nothing is committed or pushed, and the
  journal entry is still open for your review.

❯ Keep REP-12 as a separate requirement. Before closing the session, show
  me the current wording of REP-02, REP-11, and REP-12 together. Verify
  that they specify one shared per-Receipt budget, persistence across
  redelivery, and that failed additional calls count.

  Check docs/verifiability.md if present. If it covers the affected
  requirements, flag or fix any mismatch with partial baseline output
  or failed repair call counting. Keep unresolved behavior marked as
  Proposed and preserve the accepted Async ADR.

  Then complete the existing Shared Extractor session entry in
  docs/journal.md using <HH:MM> as the end time. Record what was achieved,
  which checks passed, and what remains open. Show me the final diff
  before committing or pushing.

  Ran 1 shell command (ctrl+o to expand)

● The three requirements cover all three properties. docs/verifiability.md
  exists but had no hits for those terms, so I'll read it in full.

  Searched for 1 pattern (ctrl+o to expand)

● docs/verifiability.md is empty, so there's nothing to compare. Now the journal
  entry:

  Read 1 file, ran 3 shell commands (ctrl+o to expand)

● Update(docs/journal.md)
  ⎿  Added 1 line, removed 1 line
      387  | --- | --- |
      388  | Date | 2026-12-05 |
      389  | Start | 00:08 |
      390 -| End | |                                                     
      390 +| End | 00:36 |                                               
      391  | Members | Tevel Schlezinger (individual session) |
      392  | Type | Architecture design |
      393 

● Update(docs/journal.md)
  ⎿  Added 39 lines
      401 
      402  #### Achieved
      403 
      404 +- [x] Reviewed the extraction, validation, repair, ingestion a
          +nd posting-policy specs, the domain model, the glossary, the a
          +ccepted [Async ADR](adr/asynchronous-receipt-processing.md) an
          +d the relevant sections of [m1-decisions.md](adr/m1-decisions.
          +md).                                                          
      405 +- [x] Wrote the [Shared Extractor Interface ADR](adr/shared-ex
          +tractor-interface.md) (Proposed):                             
      406 +  - one `extract` operation whose request carries only the ima
          +ge;                                                           
      407 +  - a raw output that must hold exactly the extractor's declar
          +ed Fields, validated in the adapter, then deterministically co
          +mpleted with Not Extracted for every other Field and validated
          + again;                                                       
      408 +  - usable partial results kept apart from `schema_invalid`, `
          +extraction_failed` and technical failures;                    
      409 +  - Not Printed, Unreadable and Not Extracted, with a Baseline
          + example (total and date read; Line Items Not Extracted, not a
          +n empty list) scoped to that one result;                      
      410 +  - categorization placed outside the extractor as a separate 
          +LLM step;                                                     
      411 +  - Repair Attempts as a separate, optional `repair` operation
          + whose request names the violated rule or the Unreadable Field
          + and holds no values; the Baseline does not support it;       
      412 +  - Blind Extraction, if adopted, reusing `extract`;          
      413 +  - call counting: tries of the first Extraction are outside t
          +he Repair Limit; every repair call counts, including a failed 
          +one or a repeat; counts survive redelivery.                   
      414 +- [x] Aligned the OpenSpec change `receiptlens-core-flow`:    
      415 +  - receipt-extraction: Purpose, EXT-03 (with a new scenario f
          +or output that does not match the declaration) and EXT-04;    
      416 +  - extraction-repair: the REP-02 "First Extraction is not cou
          +nted" scenario, two new REP-06 scenarios, and new requirement 
          +REP-12 "Every repair call counts", kept separate from REP-02; 
      417 +  - receipt-ingestion: ING-06 wording;                        
      418 +  - `design.md` and `tasks.md`.                               
      419 +- [x] Updated [glossary.md](glossary.md): Baseline (its source
          + wrongly cited ADR 8), Blind Extraction, Extraction, Not Extra
          +cted, Not Printed, Repair Attempt (the example revealed the ta
          +rget value, against REP-06) and Repair Limit. Updated [domain-
          +model.md](domain-model.md) §7, and ADR 3 step 3 and the ADR 9 
          +row in [m1-decisions.md](adr/m1-decisions.md). No ADR status w
          +as changed, and the Async ADR was not edited.                 
      420 +- [x] Checks:                                                 
      421 +  - `openspec validate receiptlens-core-flow --strict` passes 
          +(82 requirements, 184 scenarios);                             
      422 +  - all 92 relative links in the changed files resolve, anchor
          +s included;                                                   
      423 +  - REP-02, REP-11 and REP-12 together state one shared Repair
          + Limit per Receipt, persistence across redelivery, and that fa
          +iled repair calls count.                                      
      424 +- [ ] Check against `docs/verifiability.md` — not done: the fi
          +le is empty.                                                  
      425 +- [ ] Commit and push — not done: waiting for review.         
      426 +- [ ] Export this session to `history/` — not done: export aft
          +er closing the session.                                       
      427 +                                                              
      428  #### Blockers / Decisions
      429 
      430 +- Decision (Tevel): REP-12 stays a separate requirement. Addin
          +g its rule to REP-02 would push REP-02 over the 500-character 
          +limit of `--strict`.                                          
      431 +- Decision (Tevel): every repair call consumes the shared Repa
          +ir Limit, including one that times out, returns an error or fa
          +ils schema validation, and a repeat of it. Tries of the first 
          +Extraction do not.                                            
      432 +- Open (Proposed in the ADR): the ADR itself, which is awaitin
          +g team review.                                                
      433 +- Open (Proposed in the ADR): what happens after a failed repa
          +ir call. The proposal is that the Receipt keeps its last schem
          +a-valid result, gets no review reason of its own and does not 
          +fail the Delivery Attempt (open question 2).                  
      434 +- Open (Proposed in the ADR): whether the Baseline reports a d
          +eclared Field it does not find as Unreadable, which would need
          + a change to the glossary's Unreadable definition (open questi
          +on 1).                                                        
      435 +- Open: which trigger a Repair Attempt names when several appl
          +y; whether a Repair Attempt may include earlier values; Blind 
          +Extraction with the Baseline; the Baseline as fallback, and fa
          +llback during repair.                                         
      436 +- Open (unchanged): adopting Blind Extraction and the switchin
          +g rule (ADR 3), the Repair Limit value (ADR 10), and provider,
          + model and fallback (ADR 9).                                  
      437 +                                                              
      438  #### Next
      439 +                                                              
      440 +| Task | Owner | Target date |                                
      441 +| --- | --- | --- |                                           
      442 +| Review the changes, commit, push and open the PR for #2 | Te
          +vel Schlezinger | 2026-12-05 |                                
      443 +| Review the Shared Extractor Interface ADR and decide its ope
          +n questions 1 to 6 | Whole team | 2026-12-08 |                
      444 +| Review the extraction and repair spec changes (EXT-03, EXT-0
          +4, REP-02, REP-06, REP-12) against PR #6 | Roni Ostrovsky | 20
          +26-12-06 |                                                    
      445 +| Draft the event-sourced ledger ADR | Tevel Schlezinger | 202
          +6-12-08 |                                                     

  Ran 1 shell command (ctrl+o to expand)

● The session is closed in the journal; nothing is committed or pushed.

  I set the end time to 00:36, the system clock time when I wrote the entry.
  Your message had <HH:MM> as a placeholder, so change it if you meant a
  different time.

  REP-02, REP-11 and REP-12 cover all three properties:

  ▎ REP-02 Repair is bounded. Each Receipt SHALL have exactly one shared Repair
  ▎ Limit. Every Repair Attempt, and every Blind Extraction if adopted, SHALL
  ▎ consume one call from it, and together they SHALL NOT exceed it. The first
  ▎ Extraction SHALL NOT count. There SHALL be no separate Blind Extraction
  ▎ limit. Each step SHALL be possible to switch off, and a Repair Limit of 0
  ▎ SHALL turn repair off.
  ▎
  ▎ REP-11 The repair count survives restarts. The count of Blind Extractions
  ▎ and Repair Attempts SHALL hold for the Receipt across processing restarts. A
  ▎ repair call that was started SHALL count even if processing stopped before
  ▎ its result was saved, and processing the Receipt again SHALL NOT reset the
  ▎ count.
  ▎
  ▎ REP-12 Every repair call counts. Every Repair Attempt, and every Blind
  ▎ Extraction if adopted, SHALL consume one call from the Repair Limit even if
  ▎ it fails with an error, a timeout or a schema failure, and a repeat SHALL
  ▎ consume another. The tries of the first Extraction (EXT-04) SHALL NOT. No
  ▎ Field from a failed repair call SHALL be used.
  ▎ Open decision: outcome of a failed repair call (Shared Extractor Interface
  ▎ ADR, question 2).

  - One shared limit per Receipt: REP-02 states it, and its "Shared limit"
    scenario (4 calls, 3 Blind Extractions, then at most 1 Repair Attempt) shows
    it.
  - Survives redelivery: REP-11, with a scenario where processing restarts after
    3 of 4 calls were started and only 1 more is allowed.
  - Failed calls count: REP-12, with a scenario where one call times out, the
    next fails schema validation, and no third call is made. The first
    Extraction's own tries stay outside the limit.
  - Still Proposed: what happens to the Receipt after a failed repair call.
    REP-12 marks it as an open decision, and the ADR marks it as proposed.

  docs/verifiability.md is an empty file, so there was nothing to compare with
  partial Baseline output or failed-call counting. The journal records this as
  not done.

  Checks: openspec validate receiptlens-core-flow --strict passes (82
  requirements, 184 scenarios). All 92 relative links in the changed files
  resolve, anchors included. The accepted Async ADR was not edited.

  Final diff: 10 files changed. The journal diff is shown above. The other nine
  files are unchanged since the diff in my previous message, apart from the end
  time, which is in the journal.

  Journal entry:
  - Achieved: the ADR contents, the alignment by file, and the checks above.
  - Not done: the docs/verifiability.md check (file empty), commit and push
    (waiting for your review), and the session export.
  - Decisions: REP-12 stays separate, and every repair call counts.
  - Open: the ADR's questions 1 to 6 and the unchanged ADR 3, 9 and 10 items.
  - Next: each task has an owner and a target date.

  When you're ready, export the session with /export
  history/2026-12-05-tevel-issue2.md. Then tell me whether to commit and push.

---

## 3. Event-Sourced Ledger ADR

2026-12-05, 00:42 – 01:09 (journal times). [Journal entry](../docs/journal.md#2026-12-05--draft-the-event-sourced-ledger-adr).

❯ I am Tevel Schlezinger, working on ReceiptLens M1, Issue #2
  (Architecture & Decisions). This session focuses on the third standalone
  ADR, Event-Sourced Ledger, in docs/adr/event-sourced-ledger.md.

  ReceiptLens converts receipt images into auditable expense records.
  The Ledger must preserve the original posting and the history of changes.
  The goal of this session is to document how postings, human corrections,
  and reversals affect the Ledger and how they are saved consistently.

  Start by adding one session entry to docs/journal.md above the previous
  entries, using the existing journal template.

  Title: 2026-12-05 — Draft the Event-Sourced Ledger ADR
  Date: 2026-12-05
  Start: 00:42
  Members: Tevel Schlezinger (individual session)
  Type: Architecture design

  Under Planned, include these goals:
  - Review the P1 project brief, the ledger and human-review specs,
    the domain model, the glossary, and ADR 12 in m1-decisions.md.
  - Compare reversal plus replacement with the amendment alternative
    documented in ADR 12.
  - Define which human corrections affect a posting, what history remains
    visible, and which changes must be saved in one transaction.
  - Draft the standalone ADR, align related project documents, and identify
    decisions the team still needs to make.

  Leave End, Achieved, Blockers / Decisions, and Next blank for now.
  For this step, edit only docs/journal.md. Show me the entry and wait
  for my next instruction before drafting the ADR.

● Earlier in Issue #2 you asked for session entries at the end of
  docs/journal.md, even though the template says "above". I'll do the same here
  and add this entry after the Shared Extractor entry.

  Read 1 file (ctrl+o to expand)

● Update(docs/journal.md)
  ⎿  Added 23 lines
      443  | Review the Shared Extractor Interface ADR and decide its ope
           n questions 1 to 6 | Whole team | 2026-12-08 |
      444  | Review the extraction and repair spec changes (EXT-03, EXT-0
           4, REP-02, REP-06, REP-12) against PR #6 | Roni Ostrovsky | 20
           26-12-06 |
      445  | Draft the event-sourced ledger ADR | Tevel Schlezinger | 202
           6-12-08 |
      446 +                                                              
      447 +### 2026-12-05 — Draft the Event-Sourced Ledger ADR           
      448 +                                                              
      449 +| Field | Value |                                             
      450 +| --- | --- |                                                 
      451 +| Date | 2026-12-05 |                                         
      452 +| Start | 00:42 |                                             
      453 +| End | |                                                     
      454 +| Members | Tevel Schlezinger (individual session) |          
      455 +| Type | Architecture design |                                
      456 +                                                              
      457 +#### Planned                                                  
      458 +                                                              
      459 +- Review the P1 project brief, the ledger and human-review spe
          +cs, the domain model, the glossary, and ADR 12 in m1-decisions
          +.md.                                                          
      460 +- Compare reversal plus replacement with the amendment alterna
          +tive documented in ADR 12.                                    
      461 +- Define which human corrections affect a posting, what histor
          +y remains visible, and which changes must be saved in one tran
          +saction.                                                      
      462 +- Draft the standalone ADR, align related project documents, a
          +nd identify decisions the team still needs to make.           
      463 +                                                              
      464 +#### Achieved                                                 
      465 +                                                              
      466 +#### Blockers / Decisions                                     
      467 +                                                              
      468 +#### Next                                                     

● The journal had changed on disk since I last read it, so I'm checking that the
  new entry sits correctly.

  Ran 1 shell command (ctrl+o to expand)

● I added the new session entry at the end of docs/journal.md
  (docs/journal.md#L447), after the Shared Extractor entry. Earlier in Issue #2
  you asked for entries at the end, despite the template's "above". If you want
  this one at the top this time, I'll move it.

  ### 2026-12-05 — Draft the Event-Sourced Ledger ADR

  | Field | Value |
  | --- | --- |
  | Date | 2026-12-05 |
  | Start | 00:42 |
  | End | |
  | Members | Tevel Schlezinger (individual session) |
  | Type | Architecture design |

  #### Planned

  - Review the P1 project brief, the ledger and human-review specs, the domain
  model, the glossary, and ADR 12 in m1-decisions.md.
  - Compare reversal plus replacement with the amendment alternative documented
  in ADR 12.
  - Define which human corrections affect a posting, what history remains
  visible, and which changes must be saved in one transaction.
  - Draft the standalone ADR, align related project documents, and identify
  decisions the team still needs to make.

  #### Achieved

  #### Blockers / Decisions

  #### Next

  End, Achieved, Blockers / Decisions and Next are blank. This step changed only
  docs/journal.md.

  Two other uncommitted changes are already in the working tree, and I didn't
  touch either:
  - In the Shared Extractor entry, the "Commit and push" and "Export" items are
    ticked.
  - history/2026-12-05-tevel-issue2.md has changed.

  I'm waiting for your instruction before drafting the ADR.

❯ Proceed with the Event-Sourced Ledger ADR. Fill in the existing
  docs/adr/event-sourced-ledger.md in English. Use Status, Context,
  Decision, Alternatives, Consequences, Open Questions, and References.
  Keep the ADR Proposed unless the team has explicitly accepted it.

  Read the P1 ReceiptLens brief:
  https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md

  Then review the current branch's expense-ledger, human-review, and
  posting-policy OpenSpec specs, the domain model, the glossary, the
  accepted Async ADR, and ADR 12 in m1-decisions.md. Use the current
  requirement and invariant IDs.

  Document the proposed ledger design:
  - The Ledger is append-only. Explain what a posting records, what a
    reversal references, and how the system identifies the active posting.
    Preserve the invariant of at most one active posting per Receipt.
  - A human Correction records the field, old and new values, Reviewer,
    and timestamp. Explain when a Correction changes information recorded
    in the active posting and when recording the Correction alone is enough.
  - If a Correction requires replacing an active posting, append a reversal
    and a replacement posting together. Document which writes must commit
    atomically, including the Correction and any affected receipt data,
    so a failure cannot leave only part of the correction saved.
  - Give an example: an original posting of 100 ILS is corrected to 110 ILS.
    Show what remains in the audit history and what the expense report counts.
  - Explain how a retry or concurrent request preserves the audit history
    and the single-active-posting invariant.
  - Compare reversal plus replacement with the amendment alternative in
    ADR 12. Explain why this ADR proposes reversal plus replacement.

  Check the repository for contradictions related to the ledger. For each
  conflict, identify the file and requirement or section, and explain what
  each passage says. Check in particular whether the domain model and
  glossary imply that every Correction on a posted Receipt creates new
  Ledger Entries, while OpenSpec does so only for changes that affect the
  posting. Align requirements, scenarios, diagrams, glossary entries,
  design notes, and verification references wherever the agreed behavior
  determines the answer. Where a behavior depends on an open team decision,
  label it as proposed and report the conflict.

  Keep provisional posting and per-item category allocations open if the
  team has not approved them. Distinguish replacing a posting after a
  Correction from any standalone reversal allowed by the current policy.
  Preserve the accepted Async ADR. Cross-reference the standalone ADR
  from ADR 12 and preserve unrelated decisions in m1-decisions.md.

  Keep the work limited to documentation and OpenSpec. Run
  openspec validate receiptlens-core-flow --strict, check affected links,
  and show me the diff by file. Report what you aligned and what remains
  open. Leave the journal entry open and the changes uncommitted.

● I'll fetch the P1 brief and read the ledger-related specs, docs and ADR 12 in
  parallel.

● web-fetch(Fetch P1 brief ledger parts)
  ⎿  Received 3.9KB
  Read 3 files, listed 1 directory (ctrl+o to expand)

● Next, the domain model's invariants, classes, lifecycle and Correction text,
  plus the glossary's ledger entries.

  Ran 3 shell commands (ctrl+o to expand)

● Next I'm checking the posting-policy spec, design.md, tasks.md, proposal.md
  and the Async ADR for ledger, reversal and Correction references.

  Searched for 1 pattern, ran 2 shell commands (ctrl+o to expand)

● I've finished reading the material, and I'm drafting the ADR now: reversal
  plus replacement, a shared Ledger position order, one transaction per Reviewer
  command, and idempotency and version checks. · summary

● Write(docs/adr/event-sourced-ledger.md)
  ⎿  Error: The user doesn't want to proceed with this tool use. The tool use
     was rejected (eg. if it was a file edit, the new_string was NOT written to
     the file). The user provided the following reason for the rejection:  Make
     one final review pass on the Event-Sourced Ledger ADR.

     1. In §1, clarify what enforces INV-7. A UNIQUE constraint on
        receipts.active_posting_id prevents two receipts from referencing the
        same posting. It does not by itself prevent two unreversed postings for
        one receipt. Describe how automatic posting, human confirmation, and
        correction coordinate writes for the same receipt and atomically
        maintain its active posting. Align this with the accepted Async ADR.

     2. In §2 and the related domain-model wording, describe a replacement
     … +12 lines (ctrl+o to expand)

● Your three corrections are applied: INV-7 now rests on a per-Receipt lock,
  state-checked writes and a commit-time check, matching the Async ADR's final
  write. A replacement posting counts as audit evidence of changed content
  rather than a precision measure, and current monthly reports are kept separate
  from saved exports reproduced at a Ledger position. · summary

● Write(docs/adr/event-sourced-ledger.md)
  ⎿  Wrote 293 lines to docs/adr/event-sourced-ledger.md
       1 # ADR: Event-Sourced Ledger
       2
       3 | Field | Value |
       4 | --- | --- |
       5 | Status | Proposed |
       6 | Date | 2026-12-05 |
       7 | Author | Tevel Schlezinger ([#2](https://github.com/tevel-schl
         ez/ReceiptLens/issues/2)) |
       8 | Deciders | Whole team |
       9 | Decides | [ADR 12](m1-decisions.md#adr-12-position) (changing
     … +285 lines (~29 KB) (ctrl+o to expand)

● ADR written. Next, the expense-ledger spec: LED-09's atomic set and scenarios,
  a date-move scenario for LED-14, and a new LED-16 for retries and races.

● Update(openspec/changes/receiptlens-core-flow/specs/expense-ledger/spec.md)
  ⎿  Added 3 lines, removed 1 line
      125  - **THEN** every posting, reversal, Correction, confirmation a
           nd rejection is returned in order with its actor, interface, t
           ime and source proposal, if any
      126 
      127  ### Requirement: LED-09 Changing a posted Receipt
      128 -When a Correction changes the total, currency, receipt date, a
          - category or a Category Allocation of a posted Receipt, the sy
          -stem SHALL append a reversal of the active posting and a new p
          -osting in one atomic write. A Correction that changes none of 
          -these SHALL append no Ledger Entry. The Receipt Status SHALL N
          -OT change.                                                    
      128 +When a Correction changes the total, currency, receipt date, a
          + category or a Category Allocation of a posted Receipt, the sy
          +stem SHALL append a reversal of the active posting and a new p
          +osting. The Correction, the corrected Receipt Fields and both 
          +Ledger Entries SHALL be written in one atomic write: all or no
          +ne. A Correction that changes none of these SHALL append no Le
          +dger Entry. The Receipt Status SHALL NOT change.              
      129 
      130  **Type:** functional.
      131 
      132 +**Open decision:** ADR 12, mechanism (Event-Sourced Ledger ADR
          +, Proposed).                                                  
      133 +                                                              
      134  #### Scenario: Corrected total
      135  - **WHEN** a Reviewer corrects the total of a posted Receipt f
           rom 54.500 to 45.500
      136  - **THEN** a reversal of 54.500 and a posting of 45.500 are ap
           pended, and only the new posting is active

● Update(openspec/changes/receiptlens-core-flow/specs/expense-ledger/spec.md)
  ⎿  Added 16 lines
      143  - **WHEN** a Reviewer adds the date of an Undated Receipt
      144  - **THEN** its new posting belongs to that month
      145 
      146 +#### Scenario: Corrected total in the history and the report  
      147 +- **GIVEN** an Auto-posted Receipt dated in March whose active
          + posting is 100.00 ILS                                        
      148 +- **WHEN** a Reviewer corrects its total to 110.00 ILS        
      149 +- **THEN** its history shows the posting of 100.00 ILS, the Co
          +rrection, a reversal of 100.00 ILS and a posting of 110.00 ILS
          +, in that order                                               
      150 +- **AND** only the posting of 110.00 ILS is active, the Receip
          +t stays `auto_posted`, and the current March report counts 110
          +.00 ILS for it                                                
      151 +                                                              
      152 +#### Scenario: Correction write fails                         
      153 +- **GIVEN** a posted Receipt whose active posting is 100.00 IL
          +S                                                             
      154 +- **WHEN** a Reviewer corrects its total to 110.00 ILS and the
          + write fails                                                  
      155 +- **THEN** the Reviewer gets a structured error, no Correction
          + and no Ledger Entry are stored, the total is still 100.00 ILS
          +, and the posting of 100.00 ILS is still active               
      156 +                                                              
      157 +#### Scenario: Line amount that leaves the posting unchanged  
      158 +- **GIVEN** a posted Receipt whose Line Items all have the sam
          +e category                                                    
      159 +- **WHEN** a Reviewer corrects one line amount and not the tot
          +al                                                            
      160 +- **THEN** the Correction is stored and no Ledger Entry is app
          +ended                                                         
      161 +                                                              
      162  ### Requirement: LED-10 Reversal
      163  A reversal SHALL cancel exactly one posting, with the same tot
           al and Category Allocations. A reversal SHALL be appended only
            as part of a Correction or of a Reviewer's rejection. An Agen
           t SHALL NOT reverse a posting.
      164 

● Update(openspec/changes/receiptlens-core-flow/specs/expense-ledger/spec.md)
  ⎿  Added 6 lines
      218  - **WHEN** a posting is corrected after an export and the expo
           rt is requested again at its recorded position
      219  - **THEN** the result equals the original export
      220 
      221 +#### Scenario: Corrected date moves the expense               
      222 +- **GIVEN** a March export was saved at a Ledger position whil
          +e a Receipt dated in March had an active posting of 110.00 ILS
      223 +- **WHEN** a Reviewer later corrects that Receipt's date to a 
          +day in April                                                  
      224 +- **THEN** the current March report no longer counts the Recei
          +pt, and the current April report counts 110.00 ILS for it     
      225 +- **AND** the March export requested again at its recorded pos
          +ition still counts 110.00 ILS for the Receipt in March        
      226 +                                                              
      227  ### Requirement: LED-15 Safe CSV export
      228  CSV exports SHALL NOT contain receipt text that a spreadsheet
           program would run as a formula.
      229 

● Update(openspec/changes/receiptlens-core-flow/specs/expense-ledger/spec.md)
  ⎿  Added 21 lines
      232  #### Scenario: Formula in a Merchant name
      233  - **WHEN** a Merchant name is `=HYPERLINK("http://example.com"
           )`
      234  - **THEN** the exported cell is stored as text
      235 +                                                              
      236 +### Requirement: LED-16 Repeated and concurrent Reviewer actio
          +ns                                                            
      237 +A Reviewer's Correction, confirmation or rejection that is sen
          +t again SHALL be applied at most once. An action made from an 
          +outdated view of the Receipt SHALL be refused with a structure
          +d error, and nothing from it SHALL be written. No combination 
          +of automatic posting and Reviewer actions SHALL leave a Receip
          +t with more than one active posting (INV-7).                  
      238 +                                                              
      239 +**Type:** quality attribute (data integrity).                 
      240 +                                                              
      241 +**Open decision:** Event-Sourced Ledger ADR (Proposed).       
      242 +                                                              
      243 +#### Scenario: Correction sent twice                          
      244 +- **WHEN** the same Correction request of a Reviewer arrives t
          +wice, because the first reply was lost                        
      245 +- **THEN** one Correction is stored, at most one reversal and 
          +one new posting are appended, and the second request returns t
          +he first result                                               
      246 +                                                              
      247 +#### Scenario: Two Reviewers correct the same total           
      248 +- **GIVEN** two Reviewers open a posted Receipt whose active p
          +osting is 100.00 ILS                                          
      249 +- **WHEN** the first corrects the total to 110.00 ILS, and the
          +n the second, still seeing 100.00 ILS, corrects it to 120.00 I
          +LS                                                            
      250 +- **THEN** the first Correction is applied, the second is refu
          +sed with a conflict error, and the posting of 110.00 ILS is th
          +e only active posting                                         
      251 +                                                              
      252 +#### Scenario: Confirmation sent from two windows             
      253 +- **GIVEN** a Receipt that Needs Review                       
      254 +- **WHEN** a Reviewer confirms it from two windows at the same
          + time                                                         
      255 +- **THEN** it has exactly one active posting and one recorded 
          +confirmation                                                  

● Next: design.md, tasks.md, the domain model, the glossary and ADR 12.

● Update(openspec/changes/receiptlens-core-flow/design.md)
  ⎿  Added 1 line, removed 1 line
      154 
      155  ### Changing a posted Receipt (ADR 12)
      156 
      157 -Follows the team documents: a reversal and a new posting in on
          -e atomic write. Only the Ledger module knows this. Other modul
          -es ask it to apply a Correction, so switching to amendments ch
          -anges one module and the two matching requirements in `expense
          --ledger`.                                                     
      157 +Follows the team documents: a reversal and a new posting, only
          + when the Correction changes what the active posting records (
          +LED-09). The Correction, the corrected Receipt Fields, the rev
          +ersal and the new posting are written in one database transact
          +ion. Every Ledger write for a Receipt (automatic posting, conf
          +irmation, Correction, rejection) locks that Receipt's row and 
          +checks its expected status, active posting and version, so a r
          +epeated or concurrent action cannot create a second active pos
          +ting (LED-16). Only the Ledger module knows this. Other module
          +s ask it to apply a Correction, so switching to amendments cha
          +nges one module and the two matching requirements in `expense-
          +ledger`. Details, including the 100 ILS to 110 ILS example, ar
          +e in the [Event-Sourced Ledger ADR](../../../docs/adr/event-so
          +urced-ledger.md) (Proposed).                                  
      158 
      159  ### Who can decide (ADR 5)
      160 

● Update(openspec/changes/receiptlens-core-flow/tasks.md)
  ⎿  Added 2 lines, removed 2 lines
      30  - [ ] 4.1 Implement the append-only Ledger with postings and re
          versals; verify tests show entries cannot be updated or deleted
           and at most one posting is active
      31  - [ ] 4.2 Write the Receipt Status and the posting in one atomi
          c write; verify a forced write failure leaves the Receipt `rece
          ived` with no Ledger Entry, that posting runs again without a s
          econd active posting, and that failures on every Delivery Attem
          pt end in `needs_review` with `processing_failed` and the error
           recorded (LED-03, LED-04, ING-06)
      32  - [ ] 4.3 Implement Category Allocations; verify tests with ran
          dom line amounts always add up exactly to the total
      33 -- [ ] 4.4 Apply Corrections to posted Receipts; verify changed 
         -posted values append a reversal and posting, other changes appe
         -nd none, and an Agent cannot reverse a posting                 
      34 -- [ ] 4.5 Implement monthly queries, the Undated list and CSV e
         -xport; verify Undated, provisional, per-currency, reproducible-
         -export and formula scenarios                                   
      33 +- [ ] 4.4 Apply Corrections to posted Receipts; verify changed 
         +posted values append a reversal and posting, other changes appe
         +nd none, a forced write failure stores neither the Correction n
         +or any Ledger Entry, a repeated or outdated Reviewer action wri
         +tes nothing new, concurrent writers never leave two active post
         +ings, and an Agent cannot reverse a posting (LED-09, LED-10, LE
         +D-16)                                                          
      34 +- [ ] 4.5 Implement monthly queries, the Undated list and CSV e
         +xport; verify Undated, provisional, per-currency, reproducible-
         +export (including a receipt date corrected after the export) an
         +d formula scenarios                                            
      35 
      36  ## 5. Ingestion
      37 

● Update(docs/domain-model.md)
  ⎿  Added 1 line, removed 1 line
      82      Ledger "1" o-- "0..*" LedgerEntry : appends
      83      LedgerEntry "0..*" --> "1" Receipt : records
      84      Correction "0..*" --> "1" Receipt : changes a Field of
      85 -    Correction "0..1" --> "0..2" LedgerEntry : causes (reversal
         - + new posting)                                                
      85 +    Correction "0..*" --> "0..2" LedgerEntry : causes (reversal
         + + new posting)                                                
      86  ```
      87 
      88  **Reading the diagram:**

● Update(docs/domain-model.md)
  ⎿  Added 1 line, removed 1 line
      89 
      90  - `*--` (filled diamond) means composition. A **Line Item** has
           no life outside its **Receipt**.
      91  - `[0..1]` means the field can be missing. CORD v2 has no merch
          ant or date labels, and real receipts are often unreadable, so
          these fields are optional.
      92 -- A **Correction** made on an already-posted receipt produces u
         -p to two Ledger Entries: a `reversal` of the old entry and a ne
         -w `posting`. A Correction made before posting produces none.   
      92 +- A **Correction** made on an already-posted receipt produces t
         +wo Ledger Entries, a `reversal` of the active posting and a new
         + `posting`, only when it changes what the posting records: the 
         +total, currency, receipt date or category. A Correction that ch
         +anges only evidence, such as a quantity, produces none, and so 
         +does a Correction made before posting. Several Corrections appl
         +ied together produce at most one such pair (proposed, [Event-So
         +urced Ledger ADR](adr/event-sourced-ledger.md)).               
      93 
      94  ## 3. Receipt lifecycle
      95 

● Update(docs/domain-model.md)
  ⎿  Added 2 lines, removed 2 lines
      102      received --> needs_review : Delivery Attempts used up (rea
           son processing_failed)
      103      needs_review --> posted : Reviewer confirms (with or witho
           ut Corrections)
      104      needs_review --> rejected : Reviewer rejects (not a receip
           t, unreadable, Duplicate)
      105 -    auto_posted --> auto_posted : Correction (reversal + new p
          -osting)                                                       
      106 -    posted --> posted : Correction (reversal + new posting)   
      105 +    auto_posted --> auto_posted : Correction (reversal + new p
          +osting if the posting changes)                                
      106 +    posted --> posted : Correction (reversal + new posting if 
          +the posting changes)                                          
      107  ```
      108 
      109  `received` covers Extraction, Repair Attempts, Arithmetic Vali
           dation and the Ledger write. A receipt becomes `auto_posted` o
           nly when its posting Ledger Entry has been appended (INV-9). I
           f the append fails, nothing is written: the receipt stays `rec
           eived` and posting runs again. Running it again is safe becaus
           e INV-7 allows only one active posting. The decision is made o
           nce, after the last Repair Attempt, so a receipt never moves f
           rom `auto_posted` back to `needs_review`. A posted receipt is
           fixed with a Correction, not by reopening it.

● Update(docs/domain-model.md)
  ⎿  Added 1 line, removed 1 line
      112 
      113  If processing fails for a technical reason (a stopped worker,
           a storage error, Ledger writes that keep failing) on every all
           owed Delivery Attempt, the receipt moves to `needs_review` wit
           h reason `processing_failed`, and the underlying error is kept
            with it. This is distinct from `extraction_failed`, which mea
           ns the model itself failed. Redelivery never breaks INV-7: the
            final write only applies while the receipt is still `received
           ` and the worker still owns the job. The mechanism is in the [
           asynchronous receipt processing ADR](adr/asynchronous-receipt-
           processing.md).
      114 
      115 -`auto_posted` and `posted` are kept as separate statuses on pu
          -rpose. The project hook asks *what precision auto-posted recei
          -pts actually reach*. That can only be measured if receipts pos
          -ted by the system and receipts confirmed by a human stay disti
          -nguishable. An `auto_posted` receipt keeps that status after a
          - Correction. The Correction itself is the evidence that the au
          -tomatic posting was wrong, which is how auto-post precision ca
          -n be counted from the Ledger.                                 
      115 +`auto_posted` and `posted` are kept as separate statuses on pu
          +rpose. The project hook asks *what precision auto-posted recei
          +pts actually reach*. That can only be measured if receipts pos
          +ted by the system and receipts confirmed by a human stay disti
          +nguishable. An `auto_posted` receipt keeps that status after a
          + Correction. A reversal and new posting caused by a Correction
          + are audit evidence that the posted content changed; a Correct
          +ion to evidence only, such as a quantity, leaves the posting u
          +nchanged. Auto-post Precision itself is measured against label
          +led data, as its glossary entry defines, not from the Ledger a
          +lone.                                                         
      116 
      117  ## 4. DDD building blocks
      118 

● Update(docs/glossary.md)
  ⎿  Added 1 line, removed 1 line
      262 
      263  ### Correction
      264 
      265 -**Definition:** A recorded change by a Reviewer to one extract
          -ed Field of a Receipt, storing the old value, the new value, w
          -ho changed it and when. It is never edited or deleted. If the 
          -Receipt is already posted, the Correction causes a reversal Le
          -dger Entry and a new posting Ledger Entry.                    
      265 +**Definition:** A recorded change by a Reviewer to one extract
          +ed Field of a Receipt, storing the old value, the new value, w
          +ho changed it and when. It is never edited or deleted. If the 
          +Receipt is already posted and the Correction changes what its 
          +active posting records (the total, currency, receipt date, a c
          +ategory or a Category Allocation), it causes a reversal Ledger
          + Entry and a new posting Ledger Entry, written together with t
          +he Correction. A Correction that changes only evidence, such a
          +s a quantity, causes no Ledger Entry.                         
      266 
      267  **Not to be confused with:** *Repair Attempt* — a Repair Attem
           pt is the system asking the VLM again. A Correction is a human
           's decision.
      268 

● Update(docs/glossary.md)
  ⎿  Added 1 line, removed 1 line
      274 
      275  **Related:** [[Ledger Entry]], [[Reviewer]], [[Field]]
      276 
      277 -**Source / decision:** [P1 project brief](https://github.com/m
          -elhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--
          -receiptlens-receipts-to-an-auditable-expense-ledger-vlm) ("cor
          -rections are events"), domain-model.md INV-6. Storage is decid
          -ed in the ADR ([#2](https://github.com/tevel-schlez/ReceiptLen
          -s/issues/2)).                                                 
      277 +**Source / decision:** [P1 project brief](https://github.com/m
          +elhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--
          +receiptlens-receipts-to-an-auditable-expense-ledger-vlm) ("cor
          +rections are events"), domain-model.md INV-6, OpenSpec LED-09.
          + Storage is proposed in the [Event-Sourced Ledger ADR](adr/eve
          +nt-sourced-ledger.md) (Proposed, [#2](https://github.com/tevel
          +-schlez/ReceiptLens/issues/2)).                               
      278 
      279  ### Delivery Attempt
      280 

● Update(docs/glossary.md)
  ⎿  Added 1 line, removed 1 line
      390 
      391  ### Ledger Entry
      392 
      393 -**Definition:** One immutable record in the Ledger. It is eith
          -er a `posting` (records a Receipt's total as an expense) or a 
          -`reversal` (cancels an earlier posting).                      
      393 +**Definition:** One immutable record in the Ledger. It is eith
          +er a `posting` (records a Receipt's total as an expense) or a 
          +`reversal` (cancels an earlier posting, which it references). 
          +A posting is active until a reversal cancels it; a Receipt has
          + at most one active posting. *Proposed ([Event-Sourced Ledger 
          +ADR](adr/event-sourced-ledger.md)): a posting appended with a 
          +reversal after a Correction is a replacement posting and refer
          +ences the posting it replaces.*                               
      394 
      395  **Not to be confused with:** *Line Item* — a Line Item is one
           line printed on a receipt. A Ledger Entry is one record in our
            books for a whole Receipt.
      396 

● Update(docs/glossary.md)  ⎿  Added 1 line, removed 1 line
      556 
      557  ### Posting
      558 
      559 -**Definition:** Appending a `posting` Ledger Entry for a Recei
          -pt. The system does it for Auto-posted receipts (automatic pos
          -ting). A Reviewer does it when confirming a receipt in Human R
          -eview. The entry and the new Receipt status are written in one
          - transaction (INV-9).                                         
      559 +**Definition:** Appending a `posting` Ledger Entry for a Recei
          +pt. The system does it for Auto-posted receipts (automatic pos
          +ting). A Reviewer does it when confirming a receipt in Human R
          +eview, and when a Correction changes what the active posting r
          +ecords (together with a reversal). The entry and the new Recei
          +pt status are written in one transaction (INV-9).             
      560 
      561  **Not to be confused with:** *Upload* — uploading creates a Re
           ceipt. Posting records it in the Ledger.
      562 

● Update(docs/adr/m1-decisions.md)
  ⎿  Added 3 lines, removed 1 line
      599 
      600  ADRs 1, 2 and 4 rely on changing a posting after review, so th
           is should be decided early.
      601 
      602 -**Preliminary specs follow the team documents:** a Correction 
          -that changes a posted value (total, allocation, category or da
          -te) appends a `reversal` and a new `posting`. A Correction tha
          -t changes only evidence, such as a quantity, appends no Ledger
          - Entry. The glossary can be read as requiring a reversal and p
          -osting for every Correction on a posted Receipt, so this needs
          - confirming.                                                  
      602 +**Preliminary specs follow the team documents:** a Correction 
          +that changes a posted value (total, allocation, category or da
          +te) appends a `reversal` and a new `posting`. A Correction tha
          +t changes only evidence, such as a quantity, appends no Ledger
          + Entry. The glossary and domain model now say the same (they c
          +ould earlier be read as requiring a reversal and posting for e
          +very Correction on a posted Receipt).                         
      603 
      604 +**Standalone ADR:** the [Event-Sourced Ledger ADR](event-sourc
          +ed-ledger.md) (Proposed) works this position out: what posting
          +s and reversals record, which writes commit together, how retr
          +ies and concurrent Reviewer actions keep one active posting, a
          +nd the comparison with amendment below. It proposes reversal p
          +lus replacement. The choice between the two stays a team decis
          +ion.                                                          
      605 +                                                              
      606  **Roni's leaning, kept as the alternative:**
      607 
      608  > Stored events are never changed or deleted. An entry's curre
           nt values may change by adding an `EntryAmended` event with th
           e old values, new values, actor and reason. Reversal is only f
           or an entry that should not exist, such as a duplicate or reje
           cted receipt.

  Ran 1 shell command (ctrl+o to expand)

● Those matches are only quotes in the ADR's conflict table. LED-09 is now over
  500 characters, so I'm tightening its wording and the Open decision line.

  Ran 1 shell command (ctrl+o to expand)

● Validation passes. Here is the diff for the aligned files:

  Ran 1 shell command (ctrl+o to expand)

● The Event-Sourced Ledger ADR is written at docs/adr/event-sourced-ledger.md
  with status Proposed, and the related documents are aligned. openspec validate
  receiptlens-core-flow --strict passes (83 requirements, 191 scenarios), and
  all 93 relative links in the changed files resolve, anchors included. Nothing
  is committed, and the journal entry is still open.

  Your three review points in the ADR:
  1. INV-7: you were right that the unique pointer alone doesn't enforce it.
     Every Ledger write for a Receipt locks that Receipt's row and checks the
     state it expects, and a check at commit rejects any write that slipped
     past. §1 has a table of the expected state for each writer: automatic
     posting, confirmation, Correction and rejection. For automatic posting this
     is the accepted Async ADR's existing guard (status = 'received'), which
     now also sets the active-posting pointer. The Async ADR file itself is
     unchanged.
  2. Precision: a replacement posting is described only as audit evidence that
     the posted content changed. The claim about measuring Auto-post Precision
     from the Ledger is removed from the ADR and from domain-model.md §3.
     Precision is measured against labels, as its glossary entry defines;
     docs/verifiability.md is still empty, so I couldn't point to a verification
     definition there.
  3. Current reports versus saved exports: §5 shows both. If the receipt date is
     corrected from March to April, current reports move the expense to April.
     A March export saved before the Correction still reproduces with it in
     March.

  Conflicts found and aligned: none of these depend on the choice between
  reversal and amendment.
  - Glossary, Correction: said every Correction on a posted Receipt creates a
    reversal and a new posting. OpenSpec (LED-09) does so only when the
    Correction changes posting content (total, currency, date or category).
    Aligned to LED-09.
  - domain-model.md §2 and §3: the lifecycle arrows and the note under the class
    diagram had the same problem. The class-diagram multiplicity now allows
    several Corrections to cause one reversal and posting.
  - domain-model.md §3: the Auto-post Precision claim, as in point 2.
  - ADR 12 in m1-decisions.md: its "needs confirming" sentence is updated and it
    now links the new ADR. Nothing unrelated in that file changed.
  - LED-09: now names everything that commits together: the Correction, the
    corrected Fields, the reversal and the new posting.

  Other changes:
  - expense-ledger spec: LED-09 has three new scenarios (the 100 ILS to 110 ILS
    example, a failed write, and a line amount Correction that leaves the
    posting unchanged). LED-14 has a new scenario for the date moving to April.
    New LED-16 covers a repeated or out-of-date Reviewer action and keeps one
    active posting; it is labelled Proposed.
  - design.md and tasks.md (tasks 4.4 and 4.5) are updated to match.
  - Glossary: Correction, Ledger, Ledger Entry and Posting are updated.
    "Replacement posting" is marked Proposed.

  Conflicts reported but not changed:
  - domain-model.md INV-9 and the glossary's Receipt Status don't include
    provisionally_posted, while LED-03 and REV-06 do. This depends on ADR 2.
  - The domain model gives a posting a single expense_category, while LED-07 and
    LED-10 use Category Allocations. This depends on ADR 1; the ADR's rule for
    which Corrections change the posting works either way.

  Still open:
  - ADR 12 itself: reversal plus replacement, as proposed, or amendment.
  - Provisionally Posted (ADR 2) and per-item Category Allocations (ADR 1).
  - Removing an auto_posted or posted Receipt that should not be in the Ledger.
    The current policy allows a reversal without a replacement only when
    rejecting a Provisionally Posted Receipt.
  - Several Corrections sent together producing a single reversal and posting.
  - Whether a Correction that makes a rule fail should return the Receipt to the
    Review Queue.
  - Merchant names in exports reproduced at a saved position.
  - How a Reviewer is identified (ADR 5).
  - Measuring Auto-post Precision (docs/verifiability.md is empty).
  - The storage choice (ADR 11).

  The working tree also has your earlier edits to docs/journal.md (the ticked
  items) and to history/2026-12-05-tevel-issue2.md; I didn't touch them.
  Separately, the glossary's Human Review example uses "flagged", which
  AGENTS.md lists as a word to avoid. It's unrelated to the Ledger, so I left
  it.

❯ Keep the Event-Sourced Ledger ADR Proposed. Check that LED-09 clearly
  marks reversal plus replacement as the proposed mechanism pending ADR 12.
  Keep the atomicity guarantee explicit. Leave ADR 1 and ADR 2 open.

  Complete my existing Event-Sourced Ledger entry in docs/journal.md.
  Use 00:55 as the end time. Record the ADR draft, the consistency fixes,
  the strict OpenSpec validation result, and the decisions that remain open.
  Add a follow-up for Issue #4 to document Auto-post Precision verification.

  Preserve my existing journal edits and session export. Mark the export
  complete only if the existing file contains this Ledger session. Show
  me the final diff and leave the changes uncommitted.

  Ran 2 shell commands (ctrl+o to expand)

● The session export only mentions the Ledger ADR as a future task. It doesn't
  contain this session, so the export stays unchecked. Now completing the
  journal entry:

  Ran 2 shell commands (ctrl+o to expand)

● Checking that your earlier journal edits are still there:

  Ran 1 shell command (ctrl+o to expand)

● I've completed the Event-Sourced Ledger journal entry with 00:55 as the end
  time. Nothing is committed.

  LED-09 keeps its atomicity guarantee: the reversal and new posting are written
  "in one atomic write with the Correction and the corrected Fields". Its
  open-decision line now reads: "ADR 12. Reversal plus new posting is the
  proposed mechanism; amendment is the alternative." The ADR stays Proposed, and
  ADR 1 and ADR 2 stay open; nothing that depends on them was changed. Strict
  validation still passes (83 requirements, 191 scenarios).

  Session export: history/2026-12-05-tevel-issue2.md doesn't contain this Ledger
  session. It only mentions "Draft the event-sourced ledger ADR" as a future
  task from the Shared Extractor session. So the export item is left unchecked,
  and the first follow-up includes exporting this session.

  Journal entry (full text above):
  - Achieved: the ADR draft, the fixes to the glossary, domain model, ADR 12,
    OpenSpec, design.md and tasks.md, and the checks (strict validation and
    links). Three items are left unchecked: docs/verifiability.md (empty),
    commit and push, and the session export.
  - Blockers / Decisions: your decision on LED-09 and on keeping the ADR
    Proposed; the two conflicts left unchanged because they depend on ADR 1 and
    ADR 2; and the open decisions.
  - Next: includes Document Auto-post Precision verification in
    docs/verifiability.md (#4), assigned to you for 2026-12-08. Change the owner
    if someone else on #4 should take it.

  Final diff (9 files):

  File: docs/adr/event-sourced-ledger.md
  Change: +293, the new ADR (Proposed)
  ────────────────────────────────────────
  File: docs/journal.md
  Change: +64/−3: your earlier ticked items in the Shared Extractor entry,
    plus the completed Ledger entry
  ────────────────────────────────────────
  File: history/2026-12-05-tevel-issue2.md
  Change: −2: your edit, untouched
  ────────────────────────────────────────
  File: expense-ledger spec
  Change: LED-09 wording, its open-decision line and three scenarios; a new
    LED-14 scenario; new LED-16
  ────────────────────────────────────────
  File: docs/glossary.md, docs/domain-model.md, docs/adr/m1-decisions.md,
    design.md, tasks.md
  Change: As in the diff I showed in my previous message

  Your edits are preserved: the two ticked items at docs/journal.md:425-426
  (docs/journal.md#L425-L426) and the 2-line change to the export file.

  To finish, export this session to history/. For example, run /export
  history/2026-12-05-tevel-issue2-ledger.md to keep the existing file intact.
  Then tick the export item, and tell me if you want me to commit.

❯ <ide_opened_file>The user opened the file /home/tevel/projects/software-engin
  eering-with-llms/llms-project/history/2026-12-05-tevel-issue2.md in the IDE.
  This may or may not be related to the current task.</ide_opened_file>

❯ ok so now @"history/2026-12-05-tevel-issue2-ledger (2).md"  holds some of the
  same context as other exports, can you delete everything that is already
  written?
  ⎿  Referenced history/2026-12-05-tevel-issue2-ledger (2).md (not read: too
     large, 102.9KB)

● I'll compare the new export with the existing ones to find exactly where the
  overlap ends.

  Searched for 1 pattern, ran 1 shell command (ctrl+o to expand)

● Both exports begin the same way. Next I'll check where the shared part ends.

  Ran 1 shell command (ctrl+o to expand)

● Lines 1–1069 of the new export duplicate the Shared Extractor session already
  held in the tevel-issue2 file, while the Ledger session begins at line 1070.
  I'll back up the untracked file to the scratchpad before trimming it.
  · summary

  Ran 1 shell command (ctrl+o to expand)

● I trimmed history/2026-12-05-tevel-issue2-ledger (2).md down to the Ledger
  session only. It now starts with your message "I am Tevel Schlezinger, working
  on ReceiptLens M1, Issue #2 … Event-Sourced Ledger" and runs to the end of
  the session (830 lines, was 1,899).

  The deleted part was lines 1 to 1069. They repeated the Shared Extractor
  session already in history/2026-12-05-tevel-issue2.md; the only differences
  were your small edits to that file. None of the Ledger session was in an
  earlier export.

  The file wasn't tracked by git, so I saved a copy of the untrimmed version at
  /tmp/claude-1000/s/307285633042/scratchpad/ledger-export-before-trim.md. The
  scratchpad can be cleared, so keep that copy elsewhere if you might need it.

  Two things I didn't change:
  - The file name has " (2)" and a space in it. If you'd like, I can rename it
    to history/2026-12-05-tevel-issue2-ledger.md, which matches the other names.
  - The journal's export item is still unchecked. I can tick it and point it to
    this file now that the export holds the Ledger session.

  Nothing is committed.

❯ <ide_opened_file>The user opened the file /home/tevel/projects/software-engin
  eering-with-llms/llms-project/history/2026-12-05-tevel-issue2-ledger (2).md
  in the IDE. This may or may not be related to the current
  task.</ide_opened_file>

❯ Rename history/2026-12-05-tevel-issue2-ledger (2).md to
  history/2026-12-05-tevel-issue2-ledger.md if the destination is available.

  In the existing Event-Sourced Ledger entry in docs/journal.md, mark the
  export as done and link to the renamed file. Note that it contains the
  Ledger portion of the conversation and that the earlier Shared Extractor
  portion is preserved in history/2026-12-05-tevel-issue2.md.

  Verify that the journal link resolves and that the renamed file starts
  with my Event-Sourced Ledger opening prompt. Leave the other exports
  unchanged. Show me git status and the journal diff before committing
  or pushing.

  Ran 1 shell command (ctrl+o to expand)

● Update(docs/journal.md)
  ⎿  Added 1 line, removed 1 line
      483  - [x] Checks: `openspec validate receiptlens-core-flow --stric
           t` passes (83 requirements, 191 scenarios); all 93 relative li
           nks in the changed files resolve, anchors included.
      484  - [ ] Check against `docs/verifiability.md` — not done: the fi
           le is empty.
      485  - [ ] Commit and push — not done: waiting for review.
      486 -- [ ] Export this session to `history/` — not done: `history/2
          -026-12-05-tevel-issue2.md` does not contain this session yet. 
      486 +- [x] Exported this session to [history/2026-12-05-tevel-issue
          +2-ledger.md](../history/2026-12-05-tevel-issue2-ledger.md). It
          + contains the Ledger portion of the conversation; the earlier 
          +Shared Extractor portion is preserved in [history/2026-12-05-t
          +evel-issue2.md](../history/2026-12-05-tevel-issue2.md).       
      487 
      488  #### Blockers / Decisions
      489 

● Update(docs/journal.md)
  ⎿  Added 1 line, removed 1 line
      498 
      499  | Task | Owner | Target date |
      500  | --- | --- | --- |
      501 -| Review the Ledger changes, export this session, commit, push
          - and open the PR for #2 | Tevel Schlezinger | 2026-12-05 |    
      501 +| Review the Ledger changes, commit, push and open the PR for 
          +#2 | Tevel Schlezinger | 2026-12-05 |                         
      502  | Decide ADR 12 (reversal plus replacement or amendment) and t
           he Event-Sourced Ledger ADR's open questions | Whole team | 20
           26-12-08 |
      503  | Review the expense-ledger spec changes (LED-09, LED-14, LED-
           16) against PR #6 | Roni Ostrovsky | 2026-12-06 |
      504  | Review the domain model and glossary changes on Corrections
           and Ledger Entries | Shay Hahiashvili | 2026-12-06 |

  Ran 1 shell command (ctrl+o to expand)

● I renamed the export to history/2026-12-05-tevel-issue2-ledger.md; that name
  was free. It starts with your Event-Sourced Ledger opening prompt: "I am Tevel
  Schlezinger, working on ReceiptLens M1, Issue #2 … the third standalone ADR,
  Event-Sourced Ledger".

  In the Ledger entry of docs/journal.md:
  - Export item: now ticked. It links the renamed file, notes that it holds the
    Ledger part of the conversation, and links
    history/2026-12-05-tevel-issue2.md as the place the Shared Extractor part is
    kept. Both links resolve.
  - Next table: I also removed "export this session" from the first follow-up,
    since that's done. The row now reads "Review the Ledger changes, commit,
    push and open the PR for #2".

  The other exports are unchanged. The only diff in history/ besides the new
  file is your own 2-line edit to 2026-12-05-tevel-issue2.md.

  git status:
   M docs/adr/event-sourced-ledger.md
   M docs/adr/m1-decisions.md
   M docs/domain-model.md
   M docs/glossary.md
   M docs/journal.md
   M history/2026-12-05-tevel-issue2.md
   M openspec/changes/receiptlens-core-flow/design.md
   M openspec/changes/receiptlens-core-flow/specs/expense-ledger/spec.md
   M openspec/changes/receiptlens-core-flow/tasks.md
  ?? history/2026-12-05-tevel-issue2-ledger.md

  The journal diff is shown above. Its first hunk is your earlier edit ticking
  two items in the Shared Extractor entry; the rest is the completed Ledger
  entry. The new export is untracked, so it needs a git add. Nothing is
  committed or pushed. Tell me when to commit.

❯ <ide_opened_file>The user opened the file /home/tevel/projects/software-engin
  eering-with-llms/llms-project/history/2026-12-04-tevel-issue2.md in the IDE.
  This may or may not be related to the current task.</ide_opened_file>

❯ Finish my ReceiptLens M1 Issue #2 session by opening a pull request,
  updating the existing Ledger journal entry, and preparing one complete
  export of this Claude Code conversation.

  1. Create the pull request

  Check the current branch, working tree, and diff against origin/main.
  Confirm this is my Issue #2 branch. Verify which changes from Roni's
  PR #6 are already included and identify any changes from its latest
  revision that are still missing. If the branch does not include the
  current scope of PR #6, report the gap before calling it superseded.

  Run openspec validate receiptlens-core-flow --strict, review the
  changes to be committed, commit the intended files, push my branch,
  and create a pull request targeting main.

  Suggested title:
  M1: Document ReceiptLens architecture decisions and align OpenSpec

  In the PR description, summarize the work:
  - Asynchronous Receipt Processing: the accepted queue and worker design,
    upload hand-off, duplicate routing, retry behavior, and shared Repair
  Limit.
  - Shared Extractor Interface: the proposed VLM and Tesseract contract,
    field states, typed results, and repair capability.
  - Event-Sourced Ledger: the proposed posting, reversal, correction,
    atomic-write, and audit-history design.
  - Related changes to OpenSpec, the domain model, the glossary, and the
    journal. State the actual validation result and list open decisions.

  Link Issue #2 and PR #6. If you verified that this branch contains
  PR #6's current changes with the relevant review fixes, state that this
  PR supersedes PR #6 and that PR #6 does not need separate approval or
  merging. Keep PR #6 open for the team's review. Do not merge either PR.

  2. Update the existing Event-Sourced Ledger journal entry

  Edit the existing entry in docs/journal.md. Set End to 01:09 local time
  and keep its existing date and start time. Add the new PR link under
  Achieved and summarize what it contains, including the verified overlap
  with PR #6 and the review fixes. Record the checks that actually ran.
  Update Next to show what is still pending, such as PR review and team
  decisions. Remove PR creation from Next once it is done.

  3. Consolidate the history

  I want one complete export of this conversation covering both Shared
  Extractor and Ledger. Give me the exact /export command to save it to
  a temporary filename in history/ after the journal update. I will run
  the slash command myself in this chat.

  After I export, verify that the new file contains both portions through
  the final PR and journal updates. Compare it with the existing Shared
  Extractor and Ledger exports before removing either one. If any unique
  content is missing, tell me and retain the existing files.

  If the export is complete, keep it as
  history/2026-12-05-tevel-issue2.md, update both journal entries to link
  to it, and remove only the redundant Ledger export. Preserve the separate
  Async export and the other team members' exports. Commit and push the
  journal and history updates to the same branch so they appear in the
  same PR. Report the PR URL, the final history file, and git status.

● I'll start with the branch, the remote state and PR #6.

  Ran 1 shell command (ctrl+o to expand)

● The working tree is clean, and you've already committed the Ledger work as
  cc760e6. Next I'm checking what's pushed and comparing this branch with PR
  #6's latest revision.
  Ran 1 shell command (ctrl+o to expand)

● PR #6's head is already in this branch, so nothing is missing. I'm now
  checking for review comments posted after the fix commit, since its review
  still says changes requested. · summary

  Ran 1 shell command (ctrl+o to expand)

● All seven inline review comments on PR #6 have replies from Roni, and the fix
  commit 252fb11 is on this branch. I'm running validation and the diff against
  origin/main next. · summary

  Ran 1 shell command (ctrl+o to expand)

● The branch is already committed, pushed and clean, and validation passes with
  no secrets found. I'm opening the PR now. · summary

  Ran 1 shell command (ctrl+o to expand)

● I created PR #7. Next is the journal update; the file changed on disk, so I'm
  re-reading the Ledger entry first.

  Ran 2 shell commands (ctrl+o to expand)

● I created PR #7 (https://github.com/tevel-schlez/ReceiptLens/pull/7) and
  updated the Event-Sourced Ledger journal entry.

  Branch and PR #6:
  - You're on your Issue #2 branch,
    2-m1-document-architecture-decisions-and-the-repair-loop.
  - The working tree was clean and everything was already pushed, including your
    Ledger commit cc760e6. So there was nothing new to commit before opening
    the PR.
  - The branch is 14 commits ahead of origin/main.
  - It contains PR #6's current head, 6d76b4f, including Roni's review fixes
    07429e3 and 252fb11. Those fixes answer all seven of your inline comments.
  - No PR #6 commit is missing, and PR #6 has had no activity since then. Your
    "changes requested" review on #6 is still formally on record.

  PR #7:
  - It targets main, uses your title, and its description has the summary,
    validation result and open decisions.
  - It states that it supersedes #6, which is left open for the team's review. I
    merged nothing.
  - I wrote "Closes #2", so merging #7 will close Issue #2 automatically. Change
    that line if you'd rather close it by hand.

  Checks that ran:
  - openspec validate receiptlens-core-flow --strict is valid (83 requirements,
    191 scenarios).
  - The branch was in sync with its upstream and the working tree was clean.
  - There are no secrets or .env files in the diff against main.

  Journal:
  - End is now 01:09; the date and Start are unchanged.
  - Under Achieved: the commit, PR #7 with what it contains, the verified
    overlap with #6 and its review fixes, and the checks.
  - In Next, opening the PR is replaced by "Review and approve PR #7; close PR
    #6 as superseded once the team agrees". Team decisions and #4 stay listed.
  - This journal change is not committed yet; it goes into the commit after the
    history step.

  Next step for you: export this conversation to a temporary file in history/ by
  running:

  /export history/2026-12-05-tevel-issue2-full.md

  When it's saved, tell me. I'll check that it covers both the Shared Extractor
  and Ledger sessions through this PR and journal update, and compare it with
  the two existing exports before removing anything. Then I'll make it
  history/2026-12-05-tevel-issue2.md, update both journal entries to link it,
  remove only the redundant Ledger export, and commit and push to the same
  branch.
