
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