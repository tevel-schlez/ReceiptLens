
> /openspec-update-change look at my issue on the repo and lets update

● I'll start by looking at your open GitHub issues and the active OpenSpec
  changes.

∷ Interrupted · What should Claude do instead?

> /openspec-update-change look at my issue on the repo and lets update the
following: F4, F6, F11, F14 as listed

  Ran 2 shell commands (ctrl+o to expand)

● Using change: receiptlens-core-flow (the only active one; override with
  openspec-update-change <other>). The issue body didn't print, so I'll fetch it
  again.

  Ran 1 shell command (ctrl+o to expand)

● I've identified the four items to work on: F4, F6, F11 and F14. I'm reading
  the change artifacts and related docs next. · summary

  Ran 5 shell commands (ctrl+o to expand)

● ADR 14 covers image retention and third-party API privacy, and ADR 15 is the
  same receipt photographed twice. Next I'm checking how the specs write their
  requirement headers, types and markers. · summary

  Ran 2 shell commands (ctrl+o to expand)

● I'll check whether the original M1 feedback text (F4, F6, F11, F14) is in the
  repo, along with the contract budget and the user/role definitions.

  Ran 4 shell commands (ctrl+o to expand)

● The contract budget is set at $0.02 mean cost per Receipt and 30 s p95
  latency. I'm checking which Open decision markers have been resolved since
  2026-12-05 before drafting. · summary

  Ran 1 shell command (ctrl+o to expand)

● No decisions are logged after 2026-12-07, so the specs' Open decision markers
  still point to undecided ADRs. I'm also searching the change for looser
  "open", "Proposed" and "pending" wording. · summary

  Ran 3 shell commands (ctrl+o to expand)

● The M2 deadline is 2026-12-30. Issue #18 says it will "decide the open ADRs",
  so I'll check who owns that before I assign owners.

  Ran 1 shell command (ctrl+o to expand)

● Owners for the open decisions are set from the M2 issues: Tevel takes ADRs 3,
  4, 12 and the extractor interface, Shay takes 5 and 6, and you take 14 and 15,
  all due 2026-12-30. I'll draft the edits once you've made the few choices
  that are yours. · summary

● Answered Claude's questions:
  ⎿  · ADR 14 (image retention and VLM privacy, F4): which position should the
     new requirements state? Tevel (#18) still owes you the provider's
     data-retention terms, so the provider clause will point to ADR 9. → Fixed
     retention window
     · ADR 15 (the same paper receipt photographed twice, F6): what should be
     decided? → only matches by SHA-256 hash will be cought, no checking for
     multiple pictures of the same reciept, and no warning on same totals or
     values (match current ADRs)
     · Priority scheme for every requirement (F11)? → MoSCoW: Must/Should/Could
     (Recommended)
     · VAL-09 Exact comparison is typed 'functional' (F14). Which type should it
     have? → Quality attribute (correctness) (Recommended)

● Your fixed retention window (ADR 14) and exact-SHA-256-only duplicate matching
  (ADR 15) are recorded, with ING-05 unchanged and VAL-09 now a correctness
  quality attribute. I'm reading the human-review spec next. · summary

  Ran 2 shell commands (ctrl+o to expand)

● I have enough to draft. Last, I'll check the glossary for the terms the new
  requirements need (provider, retention), and what "conflict 2" in task 1.2
  refers to.

  Ran 1 shell command (ctrl+o to expand)

● I've read all four artifacts (proposal, design, tasks, and the 8 specs), issue
  #20 and the M2 issues #17–#19. Using change: receiptlens-core-flow, the only
  active one; to use another, run /openspec-update-change <name>. Nothing has
  been written yet. Here is the full draft for your confirmation.

  What I found first

  - No Open decision marker is resolved. Nothing has been decided since
    2026-12-07. Every one of the 16 markers still cites an ADR that is Proposed
    or Pending, so F6 means giving each an owner and a date, not removing any.
    The owners come from the M2 issues:
    - Tevel (#18): ADR 3, 4 and 12, the Event-Sourced Ledger ADR, and the Shared
      Extractor Interface ADR question 2.
    - Shay (#17): ADR 5 and 6.
    - You: ADR 14 and 15.
    - Due: 2026-12-30 for all of them.
  - The contract budget is in eval/contract.yaml: mean_cost_per_receipt_usd:
    0.02 and latency_p95_seconds: 30.0.
  - The glossary has no entry for "model provider" or "image retention period".
    AGENTS.md says to propose entries in the same PR rather than invent a term.
    The glossary is yours in M2. Writing it is outside this skill, so I list it
    as a follow-up.

  Proposed revisions

  1. Specs: new requirements (F4, F14)

  receipt-extraction: EXT-08 Data sent to a model provider. Type: quality
  attribute (privacy). Priority: Must.
  - Text: each call to an external model provider sends only:
    - the receipt image, re-encoded without its metadata (EXIF, including GPS
      and device data);
    - the versioned prompt;
    - for a Repair Attempt, the rule and Field names (REP-06);
    - for categorization, the CAT-04 inputs.
  - Never sent: the receipt_id, the content hash, the Reviewer or Agent
    identity, Corrections, Ledger data, or data from another Receipt.
  - No redaction: printed content such as a card number reaches the provider
    (ADR 14).
  - Scenarios:
    - A photo with GPS metadata gives a request with no metadata, and the stored
      image is unchanged.
    - An inspected request contains none of the excluded data.

  receipt-extraction: EXT-09 Approved providers only. Type: quality attribute
  (privacy). Priority: Must. Open decision: ADR 9 and ADR 14, owners Tevel and
  Roni, due 2026-12-30.
  - Text: data goes only to a provider and model whose terms, recorded in ADR
    14, exclude training on inputs and state how long inputs are kept.
  - Scenario: a configuration naming an unrecorded provider is rejected at
    start-up, and no image is sent.

  receipt-extraction: EXT-10 Model cost per Receipt. Type: quality attribute
  (cost). Priority: Must.
  - Text: the mean USD cost of every model call for a Receipt stays within
    budget.mean_cost_per_receipt_usd in eval/contract.yaml (draft: $0.02). That
    covers the first Extraction and its tries, Blind Extractions, Repair
    Attempts and categorization. A call without usage data counts as unknown,
    never 0, and is reported separately.
  - Scenario: a full dev run reports the mean cost, the count of unknown calls,
    and whether the budget is met.

  receipt-ingestion: ING-10 Image retention. Type: quality attribute (privacy).
  Priority: Must. Open decision: the period value in ADR 14, owner Roni, due
  2026-12-30.
  - Text: the stored image is deleted when the configured retention period has
    passed since the Receipt reached auto_posted, posted or rejected.
    - A Receipt that Needs Review keeps its image.
    - Deletion keeps the Receipt, its content hash, Extractions, Corrections and
      Ledger Entries, and is recorded with the Receipt.
  - Scenarios:
    - Deleted after the period.
    - Kept while in the Review Queue, whatever its age.
    - The same bytes uploaded after deletion are still a Duplicate of the
      original.

  receipt-ingestion: ING-11 Processing latency. Type: quality attribute
  (performance). Priority: Must.
  - Text: p95 of the time from the start of the first Extraction to the Posting
    Policy decision, including repair and categorization, is at most
    budget.latency_p95_seconds (draft: 30 s). It is measured from OpenTelemetry
    spans over a full dev or test run.
    - Queue wait is excluded because it depends on load; it is measured in M4.
    - The upload acknowledgement never includes model time (ING-08).
  - Scenario: the report gives p50 and p95 and whether the budget is met.

  2. Specs: edits to existing requirements

  Types (F14):
  - ING-03 and ING-08: "quality attribute (reliability, responsiveness)" becomes
    "quality attribute (reliability)". Responsiveness had no measure; it now
    lives in ING-11 with a number.
  - VAL-09: "functional" becomes "quality attribute (correctness: protects
    Auto-post Precision at the cost of Auto-post Coverage)".

  Retention follow-through:
  - ING-01: the "Original image is kept" scenario now applies "within the
    retention period (ING-10)".
  - Ingestion Purpose: a Receipt is traced to its image until the period ends,
    and to its content hash after that.
  - REV-02: new scenario, "Image deleted under ING-10: the Reviewer is told it
    was deleted, and when".

  ADR 15: ING-05 and the ingestion Purpose cite ADR 15 as decided. Only SHA-256
  matches are Duplicates, and there is no check or warning for re-photographed
  receipts. No behaviour changes.

  All 16 Open decision markers (F6): each gets an owner and a date. For example:
  **Open decision:** ADR 3 (conflict 6). Owner: Tevel Schlezinger (#18), due
  2026-12-30.

  A **Priority:** line under every **Type:** line (F11), MoSCoW:

  ┌──────────┬───────────────────────────────────────────────────────────────┐
  │ Priority │                         Requirements                          │
  ├──────────┼───────────────────────────────────────────────────────────────┤
  │          │ All ING except ING-09; EXT-01 to EXT-10; VAL-01, VAL-02,      │
  │ Must     │ VAL-03 and VAL-07 to VAL-13; REP-01, REP-02 and REP-06 to     │
  │          │ REP-12; CAT-01, CAT-02 and CAT-04 to CAT-06; all POL; REV-01  │
  │          │ to REV-08; LED-01 to LED-10, LED-15 and LED-16                │
  ├──────────┼───────────────────────────────────────────────────────────────┤
  │          │ ING-09; VAL-04, VAL-05 and VAL-06; REP-03, REP-04 and REP-05  │
  │ Should   │ (Blind Extractions and the change search, which are           │
  │          │ optional); CAT-03 and CAT-07; REV-09 and REV-10; LED-11,      │
  │          │ LED-12 and LED-14                                             │
  ├──────────┼───────────────────────────────────────────────────────────────┤
  │ Could    │ None. Everything below Should is already in the "Out of       │
  │          │ scope" column.                                                │
  └──────────┴───────────────────────────────────────────────────────────────┘

  3. proposal.md

  New ## User stories section (F11), each story with acceptance criteria that
  cite requirement IDs:
  - Reviewer:
    - R1 Work the queue: REV-01, POL-07.
    - R2 Check a Receipt against its image: REV-02, EXT-07, ING-10.
    - R3 Correct and re-validate: REV-03, REV-04.
    - R4 Confirm or reject: REV-05, REV-06, REV-08, LED-03, LED-07.
    - R5 Correct a posted Receipt without losing history: LED-08, LED-09,
      LED-16.
    - R6 Monthly totals and a reproducible export: LED-11, LED-12, LED-14,
      LED-15.
  - Agent:
    - A1 Read the queue and a Receipt: REV-01, REV-02.
    - A2 Make and preview a Proposed Correction: REV-09.
    - A3 Never confirm, reject, correct or reverse: REV-07, LED-10.
    - The Agent stories note that they depend on ADR 5.

  Other proposal edits:
  - Type table: add a Priority table that defines Must, Should and Could.
  - Decisions table: add Owner and Due columns, plus rows for ADR 14 (period
    value and provider terms) and ADR 9 (EXT-09).
  - ADR 15: record it as decided.
  - Status paragraph: stop saying "the other ADRs are Proposed" without owners.
  - Numeric targets sentence: now says ING-11 and EXT-10 point to the contract
    budget, while the numbers stay in the contract.
  - Scope table: add "redacting printed content (ADR 14)" to the extraction "Out
    of scope" column.

  4. design.md

  New decision sections:
  - Data sent to providers and image retention (ADR 14):
    - Alternative 1: keep images for the life of the Receipt. Rejected for
      privacy.
    - Alternative 2: redact before sending. Rejected because an OCR pass would
      change the model's input and is hard to verify.
    - Switching condition: real user receipts with payment-card data are
      processed.
  - Same receipt photographed twice (ADR 15):
    - Alternatives: a perceptual hash, or a match warning on Merchant + total +
      date.
    - Switching condition: re-photographed receipts appear in team labels or in
      Reviewer rejections.

  Two new risks:
  - After the retention period, a Reviewer cannot check an old posting against
    its photo.
  - Printed personal data reaches the provider.

  5. tasks.md

  Close 1.2 (F6) by re-scoping it. It becomes [x] 1.2 Give every open decision
  an owner and a due date, with the decisions themselves moved to three new
  tasks:
  - 1.8: Tevel, ADR 3, 4 and 12 and the Shared Extractor Interface ADR.
  - 1.9: Shay, ADR 5 and 6.
  - 1.10: you, ADR 14's period value and provider terms, plus the ADR 15 record.

  Each new task's check is: Accepted or Rejected, with Alternatives considered
  and a switching condition, and the matching markers removed. Caveat: this
  closes 1.2 through new wording. The ADRs themselves are still undecided.

  New implementation tasks:
  - 5.5: image retention (ING-10).
  - 6.6: inspect requests and reject unapproved providers (EXT-08, EXT-09).
  - 9.2: a budget report for cost and latency (EXT-10, ING-11).

  Outside this skill: follow-ups for you

  - Glossary: add entries for Model Provider and Image Retention Period.
  - docs/verifiability.md: its type column (ING-03, ING-08, VAL-09) and the new
    IDs.
  - ADR files: write the ADR 14 and 15 files with Alternatives considered, after
    Tevel's split of m1-decisions.md into numbered files (#18, F5).

  Want me to write these edits to the proposal, the design, the tasks and the 8
  spec files, using 90 days as the proposed retention period (you can name
  another number or change any priority first)?

> write and update 1, 2 and 4.
  afterwards ill work on 3.
  5 is already split in the issues and as long as nothing else is open with no
  owner (via issues) then its fine and doesnt need touching

● I'll apply items 1, 2 and 4 and leave the proposal and tasks alone. I'll start
  with the mechanical part of item 2: a Priority line on every requirement, and
  an owner and due date on every Open decision marker.

  Made 1 scratchpad edit +44, ran 1 shell command · 1 failed (ctrl+o to expand)

● The files use CRLF line endings, so I'll make the script keep them. The python
  command isn't on the PATH, so I'll try the py launcher.

  Made 1 scratchpad edit +1 -1, ran 1 shell command (ctrl+o to expand)

● That added 82 Priority lines and gave owners to 15 markers (there are 15, not
  the 16 I said earlier). Next come the type changes and the new requirements.

  Ran 1 shell command (ctrl+o to expand)

● That sed made no substitution and stripped the CRLF endings from the ingestion
  spec. I'll restore the CRLF endings and use the Edit tool for the rest.

  Ran 1 shell command (ctrl+o to expand)

● Line endings are restored. Now the edits to the ingestion spec: types, the
  retention scenario, the Purpose, and the ADR 15 reference.

  Read 1 file (ctrl+o to expand)
● Update(openspec\changes\receiptlens-core-flow\specs\receipt-ingestion\spec.md)
  ⎿  Added 2 lines, removed 2 lines
       2 
       3  ## Purpose
       4 
       5 -Accepts receipt images, stores them unchanged, detects Duplicat
         -es and starts processing, so that every Receipt can be traced t
         -o its source image and every accepted Receipt is either process
         -ed or already in the Review Queue.                             
       5 +Accepts receipt images, stores them unchanged, detects Duplicat
         +es and starts processing, so that every Receipt can be traced t
         +o its source image until the image retention period ends (ING-1
         +0), and to its content hash after that, and every accepted Rece
         +ipt is either processed or already in the Review Queue.        
       6 
       7 -The database design (the PostgreSQL-backed ProcessingJob queue,
         - claims and leases) is in the [asynchronous receipt processing 
         -ADR](../../../../../docs/adr/asynchronous-receipt-processing.md
         -). These requirements state what can be observed. Upload idempo
         -tency keys and matching different photos of the same paper rece
         -ipt are out of scope.                                          
       7 +The database design (the PostgreSQL-backed ProcessingJob queue,
         + claims and leases) is in the [asynchronous receipt processing 
         +ADR](../../../../../docs/adr/asynchronous-receipt-processing.md
         +). These requirements state what can be observed. Upload idempo
         +tency keys are out of scope. Only exact-byte copies are Duplica
         +tes: different photos of the same paper receipt are not matched
         +, and no warning is given when their Fields match ([ADR 15](../
         +../../../../docs/adr/m1-decisions.md#adrs-9-16-pending)).      
       8 
       9  ## ADDED Requirements
      10 

● Update(openspec\changes\receiptlens-core-flow\specs\receipt-ingestion\spec.md)
  ⎿  Added 1 line, removed 1 line
      21  - **THEN** the system stores the image and returns a new receip
          t identifier with status `received`
      22 
      23  #### Scenario: Original image is kept
      24 -- **WHEN** the image of an existing Receipt is retrieved       
      24 +- **WHEN** the image of an existing Receipt is retrieved before
         + its image retention period ends (ING-10)                      
      25  - **THEN** its bytes are identical to the uploaded bytes
      26 
      27  ### Requirement: ING-02 Invalid uploads are rejected

● Update(openspec\changes\receiptlens-core-flow\specs\receipt-ingestion\spec.md)
  ⎿  Added 1 line, removed 1 line
      42  ### Requirement: ING-03 Upload hand-off
      43  Exact-byte Duplicates skip background processing (ING-05). For
          every other Receipt, the system SHALL return `202 Accepted` wit
          h the `receipt_id` and status `received` only after: (1) the im
          age is stored in the object store; (2) the Receipt is saved wit
          h its `receipt_id`, image reference and status `received`; (3)
          a durable ProcessingJob for that `receipt_id` is saved in the s
          ame database transaction; (4) that transaction commits.
      44 
      45 -**Type:** quality attribute (reliability, responsiveness).     
      45 +**Type:** quality attribute (reliability).                     
      46 
      47  **Priority:** Must.
      48 

● Update(openspec\changes\receiptlens-core-flow\specs\receipt-ingestion\spec.md)
  ⎿  Added 1 line, removed 1 line
      82  ### Requirement: ING-08 Accepted Receipts are processed
      83  For a Receipt that requires background processing and was ackno
          wledged with `202 Accepted`, the upload SHALL NOT wait for a wo
          rker to claim its ProcessingJob or for Extraction, and a worker
           MAY claim it before the client gets the acknowledgement. Every
           such Receipt in `received` SHALL be processed without another
          upload. Exact-byte Duplicates are never processed (ING-05). The
           status SHALL be available at any time.
      84 
      85 -**Type:** quality attribute (reliability, responsiveness).     
      85 +**Type:** quality attribute (reliability). How long processing 
         +may take is bounded in ING-11.                                 
      86 
      87  **Priority:** Must.
      88 

● Update(openspec\changes\receiptlens-core-flow\specs\receipt-ingestion\spec.md)
  ⎿  Added 1 line, removed 1 line
      124  - **THEN** the Receipt has at most one active posting
      125 
      126  ### Requirement: ING-05 Duplicate detection
      127 -The system SHALL compute a SHA-256 hash of the uploaded image 
          -bytes. When an earlier Receipt has the same hash, the system S
          -HALL commit a new Receipt that refers to the original, with st
          -atus `needs_review` and review reason `duplicate`, and SHALL t
          -hen return that status in the upload response. It SHALL NOT cr
          -eate a ProcessingJob, run Extraction or any other model call, 
          -or run the Posting Policy for it. Detection SHALL NOT use AI. 
      127 +The system SHALL compute a SHA-256 hash of the uploaded image 
          +bytes. When an earlier Receipt has the same hash, the system S
          +HALL commit a new Receipt that refers to the original, with st
          +atus `needs_review` and review reason `duplicate`, and SHALL t
          +hen return that status in the upload response. It SHALL NOT cr
          +eate a ProcessingJob, run Extraction or any other model call, 
          +or run the Posting Policy for it. Detection SHALL NOT use AI. 
          +Only an exact match of the hash SHALL make a Receipt a Duplica
          +te: the system SHALL NOT compare images by appearance or Recei
          +pts by their Fields, and SHALL NOT warn when two Receipts have
          + the same values ([ADR 15](../../../../../docs/adr/m1-decision
          +s.md#adrs-9-16-pending)).                                     
      128 
      129  **Type:** functional.
      130 

● The ingestion edits are in. Now I'll append ING-10 and ING-11.

  Ran 1 shell command (ctrl+o to expand)

● Update(openspec\changes\receiptlens-core-flow\specs\receipt-ingestion\spec.md)
  ⎿  Added 41 lines
      181  - **GIVEN** the worker stops each time it processes a particul
           ar Receipt
      182  - **WHEN** the last configured Delivery Attempt fails
      183  - **THEN** the Receipt has status `needs_review` with reason `
           processing_failed`, and the recorded error says that processin
           g was interrupted
      184 +                                                              
      185 +### Requirement: ING-10 Image retention                       
      186 +The system SHALL delete the stored image of a Receipt when the
          + configured image retention period has passed since the Receip
          +t first reached status `auto_posted`, `posted` or `rejected`. 
          +A Receipt that Needs Review SHALL keep its image. Deleting the
          + image SHALL keep the Receipt, its content hash, Fields, Extra
          +ctions, Corrections and Ledger Entries, and SHALL record the d
          +eletion and its time with the Receipt. The period is the same 
          +for every Receipt and is set in ADR 14.                       
      187 +                                                              
      188 +**Type:** quality attribute (privacy).                        
      189 +                                                              
      190 +**Priority:** Must.                                           
      191 +                                                              
      192 +**Open decision:** the length of the image retention period (A
          +DR 14). Owner: Roni Ostrovsky ([#20](https://github.com/tevel-
          +schlez/ReceiptLens/issues/20)), due 2026-12-30.               
      193 +                                                              
      194 +#### Scenario: Image deleted after the period                 
      195 +- **GIVEN** the image retention period is 90 days, and a Recei
          +pt became `posted` 91 days ago                                
      196 +- **WHEN** the image of the Receipt is requested              
      197 +- **THEN** the system returns that the image was deleted under
          + ING-10, with the time of deletion                            
      198 +- **AND** the Receipt, its Fields, Extractions, Corrections an
          +d Ledger Entries are unchanged                                
      199 +                                                              
      200 +#### Scenario: A Receipt in the Review Queue keeps its image  
      201 +- **GIVEN** the image retention period is 90 days, and a Recei
          +pt has Needed Review for 120 days                             
      202 +- **WHEN** its image is requested                             
      203 +- **THEN** its bytes are identical to the uploaded bytes      
      204 +                                                              
      205 +#### Scenario: Duplicate after deletion                       
      206 +- **GIVEN** the image of a Receipt was deleted under ING-10   
      207 +- **WHEN** a user uploads the same image bytes again          
      208 +- **THEN** the new Receipt is a Duplicate that refers to the o
          +riginal (ING-05)                                              
      209 +                                                              
      210 +### Requirement: ING-11 Processing latency                    
      211 +The p95 of the processing time of a Receipt, from the start of
          + its first Extraction to its Posting Policy decision, includin
          +g every repair call and categorization, SHALL be no greater th
          +an `budget.latency_p95_seconds` in [eval/contract.yaml](../../
          +../../../eval/contract.yaml) (draft: 30 s). It SHALL be measur
          +ed from OpenTelemetry spans over a full `dev` or `test` run. T
          +he time a ProcessingJob waits in the queue depends on load and
          + is not included; the upload acknowledgement never includes mo
          +del time (ING-08).                                            
      212 +                                                              
      213 +**Type:** quality attribute (performance).                    
      214 +                                                              
      215 +**Priority:** Must.                                           
      216 +                                                              
      217 +#### Scenario: Latency in an evaluation run                   
      218 +- **WHEN** a full `dev` run is reported                       
      219 +- **THEN** the report gives the p50 and p95 processing time an
          +d states whether the p95 is within `budget.latency_p95_seconds
          +`                                                             
      220 +                                                              
      221 +#### Scenario: Budget exceeded                                
      222 +- **GIVEN** `budget.latency_p95_seconds` is 30                
      223 +- **WHEN** the p95 processing time of a run is 34 seconds     
      224 +- **THEN** the report states that the latency budget is not me
          +t                                                             

● Now the three new extraction requirements, EXT-08 to EXT-10.

● Update(openspec\changes\receiptlens-core-flow\specs\receipt-extraction\spec.md
        )
  ⎿  Added 51 lines
      111  #### Scenario: Audit an extracted value
      112  - **WHEN** a Reviewer inspects a Field of a Receipt
      113  - **THEN** the Extraction that produced its value can be ident
           ified
      114 +                                                              
      115 +### Requirement: EXT-08 Data sent to a model provider         
      116 +For every call to an external model provider (the first Extrac
          +tion and its tries, Blind Extractions, Repair Attempts and cat
          +egorization), the system SHALL send only: the receipt image, r
          +e-encoded without its metadata (EXIF and similar, including lo
          +cation and device data); the versioned prompt; for a Repair At
          +tempt, the rule and Field names that REP-06 allows; and for ca
          +tegorization, the input that CAT-04 allows. It SHALL NOT send 
          +the `receipt_id`, the content hash, the identity of a Reviewer
          + or Agent, Corrections, Ledger data, or data from any other Re
          +ceipt. The printed content of the image SHALL NOT be redacted:
          + anything printed on the receipt, such as a card number or a n
          +ame, reaches the provider (ADR 14). The stored image SHALL sta
          +y unchanged (ING-01).                                         
      117 +                                                              
      118 +**Type:** quality attribute (privacy).                        
      119 +                                                              
      120 +**Priority:** Must.                                           
      121 +                                                              
      122 +#### Scenario: Photo with location data                       
      123 +- **GIVEN** an uploaded JPEG whose metadata holds a GPS locati
          +on                                                            
      124 +- **WHEN** it is sent for Extraction                          
      125 +- **THEN** the request holds the image without any metadata   
      126 +- **AND** the stored image still has its uploaded bytes       
      127 +                                                              
      128 +#### Scenario: Request contents                               
      129 +- **WHEN** any model request made for a Receipt is inspected  
      130 +- **THEN** it contains no `receipt_id`, content hash, Reviewer
          + or Agent identity, Correction, Ledger Entry, or value from an
          +other Receipt                                                 
      131 +                                                              
      132 +#### Scenario: Baseline sends nothing                         
      133 +- **WHEN** the configured extractor is the Baseline           
      134 +- **THEN** Extraction sends no image and no receipt text to an
          + external model provider                                      
      135 +                                                              
      136 +### Requirement: EXT-09 Recorded providers only               
      137 +The system SHALL send Receipt data only to a model provider an
          +d model that ADR 14 lists, with recorded terms that exclude tr
          +aining on the inputs and state how long the provider keeps the
          +m. A configuration that names any other provider or model SHAL
          +L be rejected at start-up.                                    
      138 +                                                              
      139 +**Type:** quality attribute (privacy).                        
      140 +                                                              
      141 +**Priority:** Must.                                           
      142 +                                                              
      143 +**Open decision:** the provider and model (ADR 9). Owner: Teve
          +l Schlezinger ([#18](https://github.com/tevel-schlez/ReceiptLe
          +ns/issues/18)), due 2026-12-30. Their recorded terms (ADR 14).
          + Owner: Roni Ostrovsky ([#20](https://github.com/tevel-schlez/
          +ReceiptLens/issues/20)), due 2026-12-30.                      
      144 +                                                              
      145 +#### Scenario: Unlisted provider                              
      146 +- **GIVEN** the configuration names a provider or model that A
          +DR 14 does not list                                           
      147 +- **WHEN** the worker starts                                  
      148 +- **THEN** it refuses to start, and no image or receipt text i
          +s sent                                                        
      149 +                                                              
      150 +### Requirement: EXT-10 Model cost per Receipt                
      151 +The mean cost in USD of all model calls made for a Receipt (th
          +e first Extraction and its tries, Blind Extractions, Repair At
          +tempts and categorization) SHALL be no greater than `budget.me
          +an_cost_per_receipt_usd` in [eval/contract.yaml](../../../../.
          +./eval/contract.yaml) (draft: $0.02) over a full `dev` or `tes
          +t` run. The cost of a call whose provider reports no usage SHA
          +LL be recorded as `unknown`, never 0, and such calls SHALL be 
          +counted and reported separately.                              
      152 +                                                              
      153 +**Type:** quality attribute (cost).                           
      154 +                                                              
      155 +**Priority:** Must.                                           
      156 +                                                              
      157 +#### Scenario: Cost in an evaluation run                      
      158 +- **WHEN** a full `dev` run is reported                       
      159 +- **THEN** the report gives the mean cost per Receipt, the num
          +ber of calls with `unknown` cost, and whether the mean is with
          +in `budget.mean_cost_per_receipt_usd`                         
      160 +                                                              
      161 +#### Scenario: Usage not reported                             
      162 +- **GIVEN** a Repair Attempt times out and the provider report
          +s no usage                                                    
      163 +- **WHEN** cost is reported                                   
      164 +- **THEN** the cost of that call is `unknown`, is not counted 
          +as 0, and is included in the count of calls with `unknown` cos
          +t                                                             

● Update(openspec\changes\receiptlens-core-flow\specs\receipt-validation\spec.md
        )
  ⎿  Added 1 line, removed 1 line
      173  ### Requirement: VAL-09 Exact comparison
      174  Arithmetic rules SHALL compare Amounts exactly, with no tolera
           nce.
      175 
      176 -**Type:** functional.                                         
      176 +**Type:** quality attribute (correctness). Exact comparison pr
          +otects Auto-post Precision at the cost of Auto-post Coverage (
          +ADR 2).                                                       
      177 
      178  **Priority:** Must.
      179 

● Update(openspec\changes\receiptlens-core-flow\specs\human-review\spec.md)
  ⎿  Added 5 lines
      32  - **WHEN** a Reviewer opens a repaired Receipt
      33  - **THEN** the first extracted value, the repaired value and wh
          ether it came from a Blind Extraction or a Repair Attempt are s
          hown with the image
      34 
      35 +#### Scenario: Image deleted after the retention period        
      36 +- **GIVEN** the image of a posted Receipt was deleted under ING
         +-10                                                            
      37 +- **WHEN** a Reviewer opens the Receipt                        
      38 +- **THEN** the Fields, Rule Results and Corrections are shown, 
         +with a notice that the image was deleted and when              
      39 +                                                               
      40  ### Requirement: REV-03 Corrections
      41  The system SHALL record each change by a Reviewer as a Correcti
          on with the Field, old value, new value, Reviewer, time and opt
          ional reason. A Correction SHALL never be edited or deleted.
      42 

● REV-02's own text still says it always shows the image, so I'll align it with
  ING-10.

● Update(openspec\changes\receiptlens-core-flow\specs\human-review\spec.md)
  ⎿  Added 1 line, removed 1 line
      22  - **THEN** each Receipt shows all its review reasons
      23 
      24  ### Requirement: REV-02 Review information
      25 -The system SHALL show a Reviewer the image, the Fields, Rule Re
         -sults, review reasons, repair changes with their repair source,
         - and any Proposed Corrections of a Receipt.                    
      25 +The system SHALL show a Reviewer the image (or, once it was del
         +eted under ING-10, that it was deleted and when), the Fields, R
         +ule Results, review reasons, repair changes with their repair s
         +ource, and any Proposed Corrections of a Receipt.              
      26 
      27  **Type:** functional.
      28 

● The specs are done. Now design.md (item 4).

● Update(openspec\changes\receiptlens-core-flow\design.md)
  ⎿  Added 1 line, removed 1 line
       6 
       7  - The brief requires separate deployable units, an event-source
          d Ledger, typed model boundaries, and no LLM SDK import in the
          domain core.
       8  - [domain-model.md](../../../docs/domain-model.md) defines two
          bounded contexts, Extraction (untrusted) and Ledger (determinis
          tic), with an anti-corruption layer between them.
       9 -- The decisions below follow [m1-decisions.md](../../../docs/ad
         -r/m1-decisions.md). ADR 2 (two posting outcomes, exact comparis
         -on) and ADR 8 (one Expense Category per Receipt) were decided b
         -y the group on 2026-12-05, and ADR 1 was not adopted. The other
         - ADRs are `Proposed`.                                          
       9 +- The decisions below follow [m1-decisions.md](../../../docs/ad
         +r/m1-decisions.md). ADR 2 (two posting outcomes, exact comparis
         +on) and ADR 8 (one Expense Category per Receipt) were decided b
         +y the group on 2026-12-05, and ADR 1 was not adopted. ADR 15 (s
         +ame receipt photographed twice) and the position of ADR 14 (wha
         +t reaches a model provider, and image retention) are decided be
         +low. The other ADRs are `Proposed`; each requirement that depen
         +ds on one names its owner and its due date.                    
      10 
      11  ## Goals / Non-Goals
      12 

● Update(openspec\changes\receiptlens-core-flow\design.md)
  ⎿  Added 1 line, removed 1 line
      17 
      18  **Non-Goals:**
      19  - Choosing provider, model, storage products or stack (ADRs 9,
          11, 16).
      20 -- Numeric targets (ADR 7).                                     
      20 +- Numeric targets (ADR 7). The latency and cost requirements (I
         +NG-11, EXT-10) point to the budget in `eval/contract.yaml` and 
         +do not repeat its numbers.                                     
      21  - CLI, GUI and MCP design.
      22 
      23  ## Decisions

● Update(openspec\changes\receiptlens-core-flow\design.md)
  ⎿  Added 14 lines
      146 
      147  Integers in the smallest unit, as in the glossary. Each curren
           cy has a configured number of decimal places: 2 for ILS, and 0
            for IDR until the team decides (ADR 6).
      148 
      149 +### What reaches a model provider, and image retention (ADR 14
          +)                                                             
      150 +                                                              
      151 +A model request carries only what the call needs: the image re
          +-encoded without its metadata, the versioned prompt, and the r
          +ule and Field names of a Repair Attempt or the categorizer inp
          +ut of CAT-04 (EXT-08). Identifiers, people, Corrections, Ledge
          +r data and other Receipts never leave the system. Re-encoding 
          +happens only on the way out; the stored image keeps its upload
          +ed bytes, so the content hash and Duplicate detection are unaf
          +fected. Only a provider and model whose terms ADR 14 records, 
          +with no training on inputs, may be configured (EXT-09). The pr
          +ovider is chosen in ADR 9.                                    
      152 +                                                              
      153 +The stored image is deleted a fixed, configured period after t
          +he Receipt first reaches `auto_posted`, `posted` or `rejected`
          + (ING-10). The proposed period is 90 days; ADR 14 fixes it. A 
          +Receipt in the Review Queue keeps its image, because a Reviewe
          +r needs it to decide. The content hash, Fields, Extractions, C
          +orrections and Ledger Entries stay, so the Ledger remains audi
          +table from its stored data and a re-upload of the same bytes i
          +s still a Duplicate.                                          
      154 +                                                              
      155 +**Alternative:** keep every image as long as its Receipt. Reje
          +cted because a receipt photo can show personal data, such as a
          + name or part of a card number, and the Ledger does not need t
          +he photo once the Receipt is decided. **Alternative:** redact 
          +printed personal data before a model call. Rejected for now: i
          +t needs an OCR pass before Extraction, it changes what the mod
          +el reads, so a mask can hide a Field, and whether it found eve
          +rything is hard to verify. **Condition for switching:** redact
          +ion is reconsidered when ReceiptLens processes real users' rec
          +eipts rather than CORD v2, or when a provider's recorded terms
          + allow it to keep inputs.                                     
      156 +                                                              
      157 +### Same receipt photographed twice (ADR 15)                  
      158 +                                                              
      159 +Only an exact match of the SHA-256 hash of the image bytes mak
          +es a Receipt a Duplicate (ING-05). Two photos of one paper rec
          +eipt are two Receipts, and the system gives no warning when th
          +eir Fields match. A Reviewer who notices it rejects one of the
          +m.                                                            
      160 +                                                              
      161 +**Alternative:** a perceptual hash that matches similar-lookin
          +g images. Rejected because two receipts from the same shop loo
          +k alike, so a false match would hide a real expense, and the t
          +hreshold would need its own labelled evaluation. **Alternative
          +:** a warning when Merchant, total and date match an earlier R
          +eceipt. Rejected because repeated purchases from the same shop
          + produce the same values, it would add a review reason without
          + a measured need, and dates are often missing (ADR 4). **Condi
          +tion for switching:** re-photographed receipts appear in the t
          +eam's labelled receipts or in Reviewer rejections.            
      162 +                                                              
      163  ## Risks / Trade-offs
      164 
      165  - **The four Tax Treatments admit wrong Extractions** → Report
            precision per treatment and narrow the list if needed.

● Update(openspec\changes\receiptlens-core-flow\design.md)
  ⎿  Added 3 lines
      172  - **A mixed Receipt is posted under one category** → Documente
           d limit; the highest-sum rule makes it predictable and the sam
           e for labellers.
      173  - **Undated Auto-posted Receipts are never queued** → Reports
           state the Undated count and total, and Undated postings are li
           sted for a Reviewer.
      174  - **A plausible but wrong date, default currency or category p
           asses every rule** → Documented limits, each needing its own e
           valuation.
      175 +- **After the image retention period, a Reviewer cannot check 
          +a posted Receipt against its photo** → Corrections remain poss
          +ible from the stored Fields and Extractions; the period is cho
          +sen in ADR 14.                                                
      176 +- **Personal data printed on a receipt reaches the model provi
          +der** → Only metadata is removed. The provider's terms must ex
          +clude training on inputs (EXT-09); redaction is deferred with 
          +a switching condition (ADR 14).                               
      177 +- **The same paper receipt photographed twice is posted twice*
          +* → Documented limit (ADR 15); the Reviewer rejects one of the
          +m.                                                            
      178 
      179  ## Migration Plan
      180 

● Everything is written. Now I'll validate, and check the line endings and how
  many requirements carry a Priority line.

  Ran 1 shell command (ctrl+o to expand)

● Strict validation passed before these edits but now fails on the requirement
  text length limit of 500 characters, since OpenSpec counts the Type, Priority
  and Open decision lines too. I'm measuring each of those lines next. · summary

  Ran 1 shell command (ctrl+o to expand)

● Strict validation fails on 18 requirements, mostly from the long owner suffix
  and Priority lines. I'm shortening the suffix and trimming the marker wording,
  then moving detail from my new requirements into scenarios. · summary

  Ran 1 shell command (ctrl+o to expand)

● Those "changed on disk" notes come from my own script. Next I'll trim the
  marker wording that repeats design.md, and re-measure.
  Ran 1 shell command (ctrl+o to expand)

● Eight are still over: two original requirements (LED-16 and REP-02) and six of
  mine. Here is REP-02.

  Ran 1 shell command (ctrl+o to expand)

● REP-02 is still about 6 characters over, so I'm switching every marker to one
  compact form instead of rewording others' requirements. · summary

  Ran 1 shell command (ctrl+o to expand)

● All 15 markers now use the compact form. Next I'll trim my own new
  requirements by moving detail into scenarios. I'll re-read the files first,
  since the script changed them.

  Read 2 files (ctrl+o to expand)

● Update(openspec\changes\receiptlens-core-flow\specs\receipt-extraction\spec.md
        )
  ⎿  Added 9 lines, removed 4 lines
      113  - **THEN** the Extraction that produced its value can be ident
           ified
      114 
      115  ### Requirement: EXT-08 Data sent to a model provider
      116 -For every call to an external model provider (the first Extrac
          -tion and its tries, Blind Extractions, Repair Attempts and cat
          -egorization), the system SHALL send only: the receipt image, r
          -e-encoded without its metadata (EXIF and similar, including lo
          -cation and device data); the versioned prompt; for a Repair At
          -tempt, the rule and Field names that REP-06 allows; and for ca
          -tegorization, the input that CAT-04 allows. It SHALL NOT send 
          -the `receipt_id`, the content hash, the identity of a Reviewer
          - or Agent, Corrections, Ledger data, or data from any other Re
          -ceipt. The printed content of the image SHALL NOT be redacted:
          - anything printed on the receipt, such as a card number or a n
          -ame, reaches the provider (ADR 14). The stored image SHALL sta
          -y unchanged (ING-01).                                         
      116 +Every call to an external model provider SHALL send only the r
          +eceipt image without its metadata, the versioned prompt, and t
          +he rule and Field names (REP-06) or categorizer input (CAT-04)
          + that the call allows. It SHALL NOT send the `receipt_id`, the
          + content hash, a Reviewer or Agent identity, Corrections, Ledg
          +er data, or data from another Receipt (ADR 14).               
      117 
      118  **Type:** quality attribute (privacy).
      119 
      120  **Priority:** Must.
      121 
      122  #### Scenario: Photo with location data
      123 -- **GIVEN** an uploaded JPEG whose metadata holds a GPS locati
          -on                                                            
      123 +- **GIVEN** an uploaded JPEG whose EXIF metadata holds a GPS l
          +ocation and the camera model                                  
      124  - **WHEN** it is sent for Extraction
      125  - **THEN** the request holds the image without any metadata
      126 -- **AND** the stored image still has its uploaded bytes       
      126 +- **AND** the stored image still has its uploaded bytes (ING-0
          +1)                                                            
      127 
      128  #### Scenario: Request contents
      129 -- **WHEN** any model request made for a Receipt is inspected  
      129 +- **WHEN** any model request made for a Receipt is inspected: 
          +the first Extraction and its tries, a Blind Extraction, a Repa
          +ir Attempt or categorization                                  
      130  - **THEN** it contains no `receipt_id`, content hash, Reviewer
            or Agent identity, Correction, Ledger Entry, or value from an
           other Receipt
      131 
      132 +#### Scenario: Printed content is not redacted                
      133 +- **GIVEN** a receipt prints a customer name and the last digi
          +ts of a card number                                           
      134 +- **WHEN** it is sent for Extraction                          
      135 +- **THEN** the image is sent with that printed content visible
          +, as ADR 14 accepts                                           
      136 +                                                              
      137  #### Scenario: Baseline sends nothing
      138  - **WHEN** the configured extractor is the Baseline
      139  - **THEN** Extraction sends no image and no receipt text to an
            external model provider

● Update(openspec\changes\receiptlens-core-flow\specs\receipt-extraction\spec.md
        )
  ⎿  Added 1 line, removed 1 line
      153  - **THEN** it refuses to start, and no image or receipt text i
           s sent
      154 
      155  ### Requirement: EXT-10 Model cost per Receipt
      156 -The mean cost in USD of all model calls made for a Receipt (th
          -e first Extraction and its tries, Blind Extractions, Repair At
          -tempts and categorization) SHALL be no greater than `budget.me
          -an_cost_per_receipt_usd` in [eval/contract.yaml](../../../../.
          -./eval/contract.yaml) (draft: $0.02) over a full `dev` or `tes
          -t` run. The cost of a call whose provider reports no usage SHA
          -LL be recorded as `unknown`, never 0, and such calls SHALL be 
          -counted and reported separately.                              
      156 +The mean USD cost of all model calls made for a Receipt, inclu
          +ding repair and categorization, SHALL be no greater than `budg
          +et.mean_cost_per_receipt_usd` in [eval/contract.yaml](../../..
          +/../../eval/contract.yaml) over a full `dev` or `test` run. A 
          +call whose provider reports no usage SHALL have cost `unknown`
          +, never 0, and SHALL be counted separately.                   
      157 
      158  **Type:** quality attribute (cost).
      159 

● Update(openspec\changes\receiptlens-core-flow\specs\receipt-extraction\spec.md
        )
  ⎿  Added 2 lines, removed 1 line
      160  **Priority:** Must.
      161 
      162  #### Scenario: Cost in an evaluation run
      163 +- **GIVEN** `budget.mean_cost_per_receipt_usd` is 0.02 (the dr
          +aft contract)                                                 
      164  - **WHEN** a full `dev` run is reported
      164 -- **THEN** the report gives the mean cost per Receipt, the num
          -ber of calls with `unknown` cost, and whether the mean is with
          -in `budget.mean_cost_per_receipt_usd`                         
      165 +- **THEN** the report gives the mean cost per Receipt over the
          + first Extraction and its tries, Blind Extractions, Repair Att
          +empts and categorization, the number of calls with `unknown` c
          +ost, and whether the mean is within 0.02 USD                  
      166 
      167  #### Scenario: Usage not reported
      168  - **GIVEN** a Repair Attempt times out and the provider report
           s no usage

● Update(openspec\changes\receiptlens-core-flow\specs\receipt-ingestion\spec.md)
  ⎿  Added 1 line, removed 1 line
      82  ### Requirement: ING-08 Accepted Receipts are processed
      83  For a Receipt that requires background processing and was ackno
          wledged with `202 Accepted`, the upload SHALL NOT wait for a wo
          rker to claim its ProcessingJob or for Extraction, and a worker
           MAY claim it before the client gets the acknowledgement. Every
           such Receipt in `received` SHALL be processed without another
          upload. Exact-byte Duplicates are never processed (ING-05). The
           status SHALL be available at any time.
      84 
      85 -**Type:** quality attribute (reliability). How long processing 
         -may take is bounded in ING-11.                                 
      85 +**Type:** quality attribute (reliability).                     
      86 
      87  **Priority:** Must.
      88 

● Update(openspec\changes\receiptlens-core-flow\specs\receipt-ingestion\spec.md)
  ⎿  Added 1 line, removed 1 line
      124  - **THEN** the Receipt has at most one active posting
      125 
      126  ### Requirement: ING-05 Duplicate detection
      127 -The system SHALL compute a SHA-256 hash of the uploaded image 
          -bytes. When an earlier Receipt has the same hash, the system S
          -HALL commit a new Receipt that refers to the original, with st
          -atus `needs_review` and review reason `duplicate`, and SHALL t
          -hen return that status in the upload response. It SHALL NOT cr
          -eate a ProcessingJob, run Extraction or any other model call, 
          -or run the Posting Policy for it. Detection SHALL NOT use AI. 
          -Only an exact match of the hash SHALL make a Receipt a Duplica
          -te: the system SHALL NOT compare images by appearance or Recei
          -pts by their Fields, and SHALL NOT warn when two Receipts have
          - the same values ([ADR 15](../../../../../docs/adr/m1-decision
          -s.md#adrs-9-16-pending)).                                     
      127 +The system SHALL compute a SHA-256 hash of the uploaded image 
          +bytes. When an earlier Receipt has the same hash, the system S
          +HALL commit a new Receipt that refers to the original, with st
          +atus `needs_review` and review reason `duplicate`, and SHALL t
          +hen return that status in the upload response. It SHALL NOT cr
          +eate a ProcessingJob, run Extraction or any other model call, 
          +or run the Posting Policy for it. Detection SHALL NOT use AI. 
      128 
      129  **Type:** functional.
      130 

● Now the ADR 15 scenario for ING-05, and shorter text for ING-10 and ING-11.

  Read 1 file (ctrl+o to expand)

● Update(openspec\changes\receiptlens-core-flow\specs\receipt-ingestion\spec.md)
  ⎿  Added 1 line, removed 1 line
      183  - **THEN** the Receipt has status `needs_review` with reason `
           processing_failed`, and the recorded error says that processin
           g was interrupted
      184 
      185  ### Requirement: ING-10 Image retention
      186 -The system SHALL delete the stored image of a Receipt when the
          - configured image retention period has passed since the Receip
          -t first reached status `auto_posted`, `posted` or `rejected`. 
          -A Receipt that Needs Review SHALL keep its image. Deleting the
          - image SHALL keep the Receipt, its content hash, Fields, Extra
          -ctions, Corrections and Ledger Entries, and SHALL record the d
          -eletion and its time with the Receipt. The period is the same 
          -for every Receipt and is set in ADR 14.                       
      186 +The system SHALL delete the stored image of a Receipt once the
          + configured image retention period has passed since the Receip
          +t first reached `auto_posted`, `posted` or `rejected`. A Recei
          +pt that Needs Review SHALL keep its image. Deleting it SHALL k
          +eep every other record of the Receipt, including its content h
          +ash, and SHALL be recorded with its time.                     
      187 
      188  **Type:** quality attribute (privacy).
      189 

● Update(openspec\changes\receiptlens-core-flow\specs\receipt-ingestion\spec.md)
  ⎿  Added 1 line, removed 1 line
      189 
      190  **Priority:** Must.
      191 
      192 -**Open decision:** length of the image retention period, ADR 1
          -4 (Roni, #20, due 2026-12-30).                                
      192 +**Open decision:** retention period, ADR 14 (Roni, #20, due 20
          +26-12-30).                                                    
      193 
      194  #### Scenario: Image deleted after the period
      195  - **GIVEN** the image retention period is 90 days, and a Recei
           pt became `posted` 91 days ago

● Update(openspec\changes\receiptlens-core-flow\specs\receipt-ingestion\spec.md)
  ⎿  Added 1 line, removed 1 line
      208  - **THEN** the new Receipt is a Duplicate that refers to the o
           riginal (ING-05)
      209 
      210  ### Requirement: ING-11 Processing latency
      211 -The p95 of the processing time of a Receipt, from the start of
          - its first Extraction to its Posting Policy decision, includin
          -g every repair call and categorization, SHALL be no greater th
          -an `budget.latency_p95_seconds` in [eval/contract.yaml](../../
          -../../../eval/contract.yaml) (draft: 30 s). It SHALL be measur
          -ed from OpenTelemetry spans over a full `dev` or `test` run. T
          -he time a ProcessingJob waits in the queue depends on load and
          - is not included; the upload acknowledgement never includes mo
          -del time (ING-08).                                            
      211 +The p95 processing time of a Receipt, from the start of its fi
          +rst Extraction to its Posting Policy decision, SHALL be no gre
          +ater than `budget.latency_p95_seconds` in [eval/contract.yaml]
          +(../../../../../eval/contract.yaml), measured from OpenTelemet
          +ry spans over a full `dev` or `test` run. Time spent waiting i
          +n the queue SHALL NOT be included.                            
      212 
      213  **Type:** quality attribute (performance).
      214 

● Update(openspec\changes\receiptlens-core-flow\specs\receipt-ingestion\spec.md)
  ⎿  Added 5 lines, removed 1 line
      216 
      217  #### Scenario: Latency in an evaluation run
      218  - **WHEN** a full `dev` run is reported
      219 -- **THEN** the report gives the p50 and p95 processing time an
          -d states whether the p95 is within `budget.latency_p95_seconds
          -`                                                             
      219 +- **THEN** the report gives the p50 and p95 processing time, i
          +ncluding every repair call and categorization, and states whet
          +her the p95 is within `budget.latency_p95_seconds`            
      220 
      221 +#### Scenario: The upload does not wait for the model         
      222 +- **WHEN** an upload that is not a Duplicate is acknowledged w
          +ith `202 Accepted` (ING-08)                                   
      223 +- **THEN** the acknowledgement time includes no model call, an
          +d the processing time of that Receipt starts later, with its f
          +irst Extraction                                               
      224 +                                                              
      225  #### Scenario: Budget exceeded
      226  - **GIVEN** `budget.latency_p95_seconds` is 30
      227  - **WHEN** the p95 processing time of a run is 34 seconds

● Update(openspec\changes\receiptlens-core-flow\specs\receipt-ingestion\spec.md)
  ⎿  Added 5 lines
      141  - **WHEN** two different photos of the same paper receipt are
           uploaded
      142  - **THEN** neither is marked as a Duplicate
      143 
      144 +#### Scenario: Same values in a different image               
      145 +- **GIVEN** a Receipt with Merchant `Kopi Kenangan`, total `Rp
          + 45.500` and a date                                           
      146 +- **WHEN** a different image whose Fields have the same Mercha
          +nt, total and date is processed                               
      147 +- **THEN** it is not a Duplicate, no review reason or warning 
          +is added for the match, and only an exact hash match makes a D
          +uplicate ([ADR 15](../../../../../docs/adr/m1-decisions.md#adr
          +s-9-16-pending))                                              
      148 +                                                              
      149  ### Requirement: ING-09 One original per image
      150  Of several uploads with the same image bytes, exactly one SHAL
           L become the original and get a ProcessingJob, also when they
           arrive at the same time. Every other upload of those bytes SHA
           LL be a Duplicate that refers to the original.
      151 

  Ran 1 shell command (ctrl+o to expand)

● The openspec validation passes and the CRLF line endings are intact. I'm
  checking my new text against AGENTS.md's banned words next. · summary

  Ran 1 shell command (ctrl+o to expand)

● Most of these are ordinary words that one entry lists for a different concept.
  I'll look up the ones that could apply to what I wrote.

  Ran 1 shell command (ctrl+o to expand)

● Two hits in my new design.md text, "shop" and "dates are often missing", need
  fixing, since the glossary terms are Merchant and Not Printed or Unreadable.
  I'm leaving "A user uploads" alone because it matches the existing ingestion
  scenarios. · summary

● Update(openspec\changes\receiptlens-core-flow\design.md)
  ⎿  Added 1 line, removed 1 line
      158 
      159  Only an exact match of the SHA-256 hash of the image bytes mak
           es a Receipt a Duplicate (ING-05). Two photos of one paper rec
           eipt are two Receipts, and the system gives no warning when th
           eir Fields match. A Reviewer who notices it rejects one of the
           m.
      160 
      161 -**Alternative:** a perceptual hash that matches similar-lookin
          -g images. Rejected because two receipts from the same shop loo
          -k alike, so a false match would hide a real expense, and the t
          -hreshold would need its own labelled evaluation. **Alternative
          -:** a warning when Merchant, total and date match an earlier R
          -eceipt. Rejected because repeated purchases from the same shop
          - produce the same values, it would add a review reason without
          - a measured need, and dates are often missing (ADR 4). **Condi
          -tion for switching:** re-photographed receipts appear in the t
          -eam's labelled receipts or in Reviewer rejections.            
      161 +**Alternative:** a perceptual hash that matches similar-lookin
          +g images. Rejected because two receipts from the same Merchant
          + look alike, so a false match would hide a real expense, and t
          +he threshold would need its own labelled evaluation. **Alterna
          +tive:** a warning when Merchant, total and date match an earli
          +er Receipt. Rejected because repeated purchases from the same 
          +Merchant produce the same Fields, it would add a review reason
          + without a measured need, and the date is often Not Printed or
          + Unreadable (ADR 4). **Condition for switching:** re-photograp
          +hed receipts appear in the team's labelled receipts or in Revi
          +ewer rejections.                                              
      162 
      163  ## Risks / Trade-offs
      164 

  Ran 1 shell command (ctrl+o to expand)

● I've written items 1, 2 and 4 to the specs and design.md, and left the
  proposal and tasks.md alone. openspec validate receiptlens-core-flow --strict
  passes, the files keep their CRLF line endings, and nothing is committed yet.

  Specs (items 1 and 2)
  - New requirements:
    - EXT-08: what may be sent to a model provider. The image goes without
      metadata, there is no redaction, and no ids, people or Ledger data are
      sent.
    - EXT-09: only providers whose terms are recorded in ADR 14.
    - EXT-10: model cost per Receipt, measured against
      budget.mean_cost_per_receipt_usd.
    - ING-10: image retention. The image is deleted a set period after
      auto_posted, posted or rejected. Receipts that Need Review keep it, and
      the content hash is kept.
    - ING-11: p95 processing latency, measured against
      budget.latency_p95_seconds.
  - Types: ING-03 and ING-08 are now quality attribute (reliability). VAL-09 is
    now quality attribute (correctness).
  - Priorities: all 87 requirements have a Priority line: 73 Must and 14 Should,
    as in the table I showed.
  - Owners: all 15 Open decision markers now name an owner and the due date
    2026-12-30. None was removed, because none is resolved.
  - Retention and ADR 15: ING-01, REV-02 and the ingestion Purpose now account
    for retention. ING-05 has a new scenario: the same values in a different
    image give no Duplicate and no warning (ADR 15).

  design.md (item 4)
  - New section for ADR 14: what reaches a model provider, and image retention.
  - New section for ADR 15: the same receipt photographed twice.
  - Each section has the alternatives considered and the condition for
    switching. The 90-day period is stated as a proposal there.
  - Three new risks, and a Context line that mentions the owners.

  Where this differs from the draft
  - Shorter markers: strict validation rejects requirement text over 500
    characters, and OpenSpec counts the Type, Priority and Open decision lines
    in that text. So markers now read like **Open decision:** ADR 3, conflict 6
    (Tevel, #18, due 2026-12-30)., with no links.
  - Reworded markers: I shortened four existing markers that repeated design.md.
  - Detail moved into scenarios: for my new requirements, and for ADR 15 in
    ING-05.
  - Near the limit: the longest requirement is now 498 characters, so later
    edits to LED-16 or REP-02 will need care.
  - Glossary wording: I replaced two words the glossary says to avoid in my
    design text: "shop" became Merchant, and "missing" became Not Printed or
    Unreadable.

  Now out of step, for your part (item 3, the proposal)
  - "Numeric targets … kept out of the behavioral specs" no longer holds: ING-11
    and EXT-10 point to the contract budget.
  - The "Decisions still open" table has no owners and no rows for ADR 9 or 14
    (EXT-09, ING-10).
  - ADR 15 isn't recorded as decided.
  - There is no Priority definition next to the type table.
  - The user stories are still to write.

  Other follow-ups
  - tasks.md has no implementation tasks for ING-10, ING-11 or EXT-08 to EXT-10.
    You said it can stay as it is.
  - Glossary: add entries for Model Provider and Image Retention Period.
  - docs/verifiability.md: the type column for ING-03, ING-08 and VAL-09, and
    the 5 new IDs.
  - ADR files: write the ADR 14 and 15 files once Tevel's split of
    m1-decisions.md lands. The ADR 15 links in the ingestion spec point to the
    current anchor in m1-decisions.md and will need updating then.
  - Journal: AGENTS.md asks for a journal entry and a session export in history/
    at the end of the session.

  Once you've finished the proposal, run /openspec-update-change again for a
  coherence check.

> now i want to write the user strories section, ask me questions to lead the
  writing of the section, base it on correct workflow habits and softwer
  development patterns.
  afterwards write the section as discussed
● I'll lead with the decisions that shape every story, then pick which stories
  to include. First round:

● Answered Claude's questions:
  ⎿  · How should each story's acceptance criteria be written? The specs already
     have GIVEN/WHEN/THEN scenarios for every requirement. → Short checklist
     citing IDs (Recommended)
     · Which roles get stories? F11 names the Reviewer and the Agent. Whoever
     uploads receipts has no glossary term, and 'user (alone)' is an Avoid word.
     → Reviewer and Agent only (Recommended)
     · The Agent must never confirm, reject, correct or reverse. How should the
     stories express that? → Misuse case + criteria (Recommended)
     · How should each story get its priority? → Highest linked requirement
     (Recommended)

● The second round covers which stories to include and a gap I found: no
  requirement lets an Agent read the Review Queue, since REV-01 and REV-02 only
  name "a Reviewer", and Agent tools are left to the later agent-tools change.
  I'll handle that gap next. · summary

● Answered Claude's questions:
  ⎿  · The core Reviewer stories are fixed: R1 work the Review Queue, R2 check a
     Receipt against its image and evidence, R3 correct and re-validate, R4
     confirm or reject. Which further Reviewer stories should be added? →
     Correct a posted Receipt, Monthly totals and export, Apply an Agent's
     proposal, Find repeated errors
     · Agent story A1 (read the Review Queue and a Receipt's review information)
     has no requirement that grants an Agent read access. How should it be
     handled? → why cant we add a requierment that grants it access to the list?
     what problems it causes and what are our options? i dont like leaving the
     gap as is, explain it and ill decide.
     · Should the section end with a traceability table? → Story → IDs +
     uncovered list (Recommended)
     · Where should the section go in proposal.md, and how should stories be
     numbered? → After Capabilities, US-R1/US-A1/US-M1 (Recommended)

● Adding a read requirement (REV-11) is feasible, but it needs care: it overlaps
  with Tevel's agent-tools change, depends on ADR 5, and an Agent's reads go to
  its model provider, so the receipt image, Reviewer identities and other
  Receipts' data could leak; I'll draft it next. · summary

● Answered Claude's questions:
  ⎿  · No requirement lets an Agent read the Review Queue or a Receipt's review
     information, so story US-A1 has no ID to cite. How should we close that
     gap? → Leave it to agent-tools
     · If an Agent may read a Receipt, what should it see? Whatever it reads
     goes to the Agent's own model provider, which EXT-08/EXT-09 (what we send,
     and to which recorded provider) do not cover. → Everything except people
     (Recommended)

● Decided: A1 points to the agent-tools change, and the Agent sees everything
  except people. I'll check whether Tevel has already started that change on a
  branch, so the story can name it correctly.

  Ran 1 shell command (ctrl+o to expand)

● No agent-tools change exists on any branch yet. Issue #20 calls it Tevel's, so
  A1 will name him. Before writing, I'll read the exact wording of the ledger
  and policy requirements the stories cite.

  Ran 1 shell command (ctrl+o to expand)

● I've got what I need: each criterion cites only the requirement that states
  it, so US-R7 cites only REV-09. I'm adding the section after Capabilities and
  before "Notes for verification". · summary

● Update(openspec\changes\receiptlens-core-flow\proposal.md)
  ⎿  Added 130 lines
       81 
       82  `model-gateway`, `application-api`, `cli`, `web-gui`, `agent-t
           ools` and `extraction-evaluation`.
       83 
       84 +## User stories                                               
       85 +                                                              
       86 +Stories say who needs a behaviour and why; the requirements sa
          +y what the system does. Each acceptance criterion cites the re
          +quirement that states it, so the scenarios in the specs stay t
          +he only place where behaviour is defined. A story's priority i
          +s the highest priority (MoSCoW) among the requirements its cri
          +teria cite. Story IDs, like requirement IDs, are never reused:
          + `US-R` for the Reviewer, `US-A` for the Agent and `US-M` for 
          +misuse cases.                                                 
       87 +                                                              
       88 +The Agent stories and US-M1 depend on ADR 5, which decides how
          + an Agent is told apart from a Reviewer (Shay, #17, due 2026-1
          +2-30), as REV-07 and REV-09 do.                               
       89 +                                                              
       90 +### Reviewer                                                  
       91 +                                                              
       92 +#### US-R1 Work the Review Queue (Must)                       
       93 +                                                              
       94 +As a Reviewer, I want to see every Receipt that Needs Review, 
          +oldest first, with all its review reasons, so that the Receipt
          +s that waited longest are handled first and I know why each on
          +e needs me.                                                   
       95 +                                                              
       96 +- The queue lists every Receipt that Needs Review, oldest firs
          +t (REV-01).                                                   
       97 +- Each Receipt shows all its review reasons (REV-01, POL-07). 
       98 +- A Receipt queued for another reason also shows `missing_date
          +`, so that I can add the date (POL-07).                       
       99 +- A Receipt leaves the queue when I confirm or reject it (REV-
          +01).                                                          
      100 +                                                              
      101 +#### US-R2 Check a Receipt against its evidence (Must)        
      102 +                                                              
      103 +As a Reviewer, I want to see a Receipt's image next to its Fie
          +lds, Rule Results and repair changes, so that I can decide on 
          +it without another tool.                                      
      104 +                                                              
      105 +- I see the image, Fields, Rule Results, review reasons, repai
          +r changes with their repair source, and Proposed Corrections (
          +REV-02).                                                      
      106 +- For a repaired value, I see the first extracted value, the r
          +epaired value, and whether it came from a Blind Extraction or 
          +a Repair Attempt (REV-02).                                    
      107 +- I can find the Extraction behind any Field, with its extract
          +or, model and prompt version (EXT-07).                        
      108 +- I can see each Auto-posted condition and its result for the 
          +decision (POL-08).                                            
      109 +- After the image retention period, I see that the image was d
          +eleted and when, and the Fields are still shown (REV-02, ING-1
          +0).                                                           
      110 +                                                              
      111 +#### US-R3 Correct a Field and see the new Rule Results (Must)
      112 +                                                              
      113 +As a Reviewer, I want to correct a misread value and see the a
          +rithmetic again at once, so that I know whether my Correction 
          +makes the Receipt consistent.                                 
      114 +                                                              
      115 +- Each change is stored as a Correction with the Field, old va
          +lue, new value, me, the time and an optional reason (REV-03). 
      116 +- Undoing a Correction stores a new Correction, and the first 
          +one remains (REV-03).                                         
      117 +- After a Correction, normalisation and Arithmetic Validation 
          +run again, with no model call and no repair (REV-04).         
      118 +- A Correction that makes every rule pass does not post the Re
          +ceipt; it still waits for my decision (REV-04).               
      119 +                                                              
      120 +#### US-R4 Confirm or reject a Receipt (Must)                 
      121 +                                                              
      122 +As a Reviewer, I want to confirm or reject a Receipt that Need
          +s Review, so that the Ledger holds only totals that the arithm
          +etic or a person stands behind.                               
      123 +                                                              
      124 +- Confirming posts the Receipt with me recorded, sets `posted`
          + in the same atomic write, and removes it from the queue (REV-
          +05, LED-03).                                                  
      125 +- A Receipt without a total or an Expense Category cannot be c
          +onfirmed (REV-05, LED-07).                                    
      126 +- Confirming a Receipt whose rules still fail stores the faile
          +d rules with the confirmation (REV-05).                       
      127 +- Rejecting sets `rejected`, appends no Ledger Entry, and remo
          +ves the Receipt from the queue (REV-06).                      
      128 +- I confirm one Receipt at a time (REV-08).                   
      129 +- A confirmation or rejection that is sent twice is applied on
          +ce (LED-16).                                                  
      130 +                                                              
      131 +#### US-R5 Correct a posted Receipt without losing its history
          + (Must)                                                       
      132 +                                                              
      133 +As a Reviewer, I want to correct a Receipt after it was posted
          +, so that a mistake found later is fixed while the Ledger stil
          +l shows what was posted before.                               
      134 +                                                              
      135 +- A Correction to the total, currency, receipt date or Expense
          + Category appends a reversal and a new posting, written togeth
          +er with the Correction (LED-09).                              
      136 +- A Correction that changes none of these appends no Ledger En
          +try (LED-09).                                                 
      137 +- No Ledger Entry is ever updated or deleted, and every change
          + can be undone (LED-08).                                      
      138 +- The reversal cancels exactly one posting, with the same tota
          +l, currency and Expense Category (LED-10).                    
      139 +- An action made from an outdated view of the Receipt is refus
          +ed and writes nothing, and the Receipt never has two active po
          +stings (LED-16).                                              
      140 +                                                              
      141 +#### US-R6 Report a month and export it (Must, from LED-15)   
      142 +                                                              
      143 +As a Reviewer, I want monthly totals and an export I can repro
          +duce, so that the Ledger can be checked and shared.           
      144 +                                                              
      145 +- Monthly totals include active postings by receipt date, leav
          +e out Undated postings, and state their number and total (LED-
          +11).                                                          
      146 +- I get a list of Undated postings so that I can add their dat
          +es (LED-11).                                                  
      147 +- Totals are shown separately for each currency (LED-12).     
      148 +- Each export records the Ledger position it was made from and
          + can be made again from it (LED-14).                          
      149 +- A CSV export never contains receipt text that a spreadsheet 
          +program would run as a formula (LED-15).                      
      150 +                                                              
      151 +#### US-R7 Apply an Agent's Proposed Correction (Should)      
      152 +                                                              
      153 +As a Reviewer, I want to apply a Proposed Correction that an A
          +gent made, so that I can accept its work without typing the va
          +lues again.                                                   
      154 +                                                              
      155 +- A Proposed Correction changes nothing on the Receipt until I
          + apply it (REV-09).                                           
      156 +- Applying it stores a Correction that names me and the propos
          +al it came from (REV-09).                                     
      157 +                                                              
      158 +#### US-R8 Find repeated extraction errors (Should)           
      159 +                                                              
      160 +As a Reviewer, I want my Corrections, confirmations and reject
          +ions kept with what caused them, so that the team can find rep
          +eated extraction errors and fix the prompt or the extractor.  
      161 +                                                              
      162 +- Each Correction, confirmation and rejection is available wit
          +h its Extraction, review reasons, repair classification and re
          +pair source (REV-10).                                         
      163 +- Each exported Correction links to the model, prompt version 
          +and review reasons of its Receipt (REV-10).                   
      164 +                                                              
      165 +### Agent                                                     
      166 +                                                              
      167 +#### US-A1 Read the Review Queue and a Receipt (priority set b
          +y `agent-tools`)                                              
      168 +                                                              
      169 +As an Agent, I want to read the Review Queue and the review in
          +formation of a Receipt, so that I can find values worth a Prop
          +osed Correction.                                              
      170 +                                                              
      171 +- I can list the Review Queue with each Receipt's review reaso
          +ns (requirement in `agent-tools`).                            
      172 +- I can read a Receipt's image, Fields, Rule Results, review r
          +easons, repair changes and Proposed Corrections (requirement i
          +n `agent-tools`).                                             
      173 +- I never receive the identity of a Reviewer, including the Re
          +viewer of a Correction (requirement in `agent-tools`).        
      174 +                                                              
      175 +**Gap:** no requirement in this change gives an Agent read acc
          +ess, because REV-01 and REV-02 name only a Reviewer. The requi
          +rement belongs to the `agent-tools` change (Tevel, not yet wri
          +tten), which also defines the MCP and CLI tools. The agreed sc
          +ope for it is everything a Reviewer sees except people. What a
          +n Agent reads goes to the Agent's own model provider, which EX
          +T-08 and EXT-09 do not cover; ADR 14 is to record this as a ri
          +sk.                                                           
      176 +                                                              
      177 +#### US-A2 Propose a Correction and preview it (Should)       
      178 +                                                              
      179 +As an Agent, I want to propose a Correction and preview its Ru
          +le Results, so that a Reviewer gets a checked suggestion and n
          +othing changes until a person accepts it.                     
      180 +                                                              
      181 +- I can make a Proposed Correction for a Receipt (REV-09).    
      182 +- A preview returns the resulting Rule Results and stores noth
          +ing (REV-09).                                                 
      183 +- My proposal does not change the Receipt or its outcome: even
          + a proposal that makes every rule pass leaves the Receipt in t
          +he Review Queue, not posted (REV-09).                         
      184 +                                                              
      185 +### Misuse cases                                              
      186 +                                                              
      187 +#### US-M1 An Agent tries to decide a Receipt (Must)          
      188 +                                                              
      189 +An Agent, or a request that only claims to come from a person,
          + tries to confirm, reject, correct or reverse. It may do so by
          + mistake, or because text printed on a receipt told the Agent 
          +to.                                                           
      190 +                                                              
      191 +- An Agent's confirmation, rejection or Correction is refused 
          +with a permission error, and the Receipt is unchanged (REV-07)
          +.                                                             
      192 +- A request that states it comes from a person but has no Revi
          +ewer authentication is refused (REV-07).                      
      193 +- An Agent cannot reverse a posting (LED-10).                 
      194 +- A request to confirm several Receipts at once is refused, an
          +d none of them changes (REV-08).                              
      195 +                                                              
      196 +### Traceability                                              
      197 +                                                              
      198 +| Story | Priority | Requirements |                           
      199 +| --- | --- | --- |                                           
      200 +| US-R1 | Must | REV-01, POL-07 |                             
      201 +| US-R2 | Must | REV-02, EXT-07, POL-08, ING-10 |             
      202 +| US-R3 | Must | REV-03, REV-04 |                             
      203 +| US-R4 | Must | REV-05, REV-06, REV-08, LED-03, LED-07, LED-1
          +6 |                                                           
      204 +| US-R5 | Must | LED-08, LED-09, LED-10, LED-16 |             
      205 +| US-R6 | Must (from LED-15) | LED-11, LED-12, LED-14, LED-15 
          +|                                                             
      206 +| US-R7 | Should | REV-09 |                                   
      207 +| US-R8 | Should | REV-10 |                                   
      208 +| US-A1 | Set by `agent-tools` | None yet (gap, see US-A1) |  
      209 +| US-A2 | Should | REV-09 |                                   
      210 +| US-M1 | Must | REV-07, REV-08, LED-10 |                     
      211 +                                                              
      212 +**Not covered by any story:** every `human-review` requirement
          + is covered. In `expense-ledger`, LED-01, LED-02, LED-04, LED-
          +05 and LED-06 have no Reviewer or Agent acting: they constrain
          + automatic posting and are checked through their claims in `do
          +cs/verifiability.md`. The other capabilities (ING, EXT, VAL, R
          +EP, CAT, POL) run without a person or Agent acting, apart from
          + the requirements cited above.                                
      213 +                                                              
      214  ## Notes for verification (#4)
      215 
      216  - **Dates do not affect the outcome.** CORD v2 has no date lab
           els, so the Extraction of dates cannot be scored on it. A miss
           ing date therefore does not change the posting decision (POL-0
           3): the posting is Undated and is listed for a Reviewer (LED-1
           1). Auto-post Coverage and Auto-post Precision do not depend o
           n dates and are computed with the production configuration (PO
           L-09). Date accuracy needs another dataset, such as SROIE, or
           stays unmeasured.

  Ran 1 shell command (ctrl+o to expand)

● Validation passes with CRLF endings preserved. The remaining matches are other
  senses of "recorded", "state their number" and "image", and I'm checking
  "user" next. · summary

  Ran 1 shell command (ctrl+o to expand)

● I've written the user stories section into proposal.md. It sits after
  Capabilities, just before "Notes for verification". openspec validate
  receiptlens-core-flow --strict passes, and nothing is committed yet.

  How the section is built, as we decided
  - Roles: Reviewer and Agent only. The person who uploads appears only as a
    precondition, so no new glossary term is needed.
  - Acceptance criteria: short lines, each citing the requirement that states
    it. The spec scenarios stay the only definition of behaviour.
  - Agent limit: a separate misuse case, US-M1, covers the Agent trying to
    confirm, reject, correct or reverse, or a request claiming to be human. It
    is explicitly linked to instructions printed on a receipt, and cites REV-07,
    REV-08 and LED-10.
  - Priority: each story takes the highest priority among the requirements it
    cites. Criteria cite only their own requirement, so a story never inherits
    Must from a requirement it borrows. That is why US-R7 stays Should with only
    REV-09. US-R6 is "Must (from LED-15)", which shows it is Must only because
    of the CSV-safety requirement.
  - Numbering: US-R1 to US-R8, US-A1 and US-A2, and US-M1.
  - Traceability table: each story with its priority and IDs. Every human-review
    requirement is covered. LED-01, 02, 04, 05 and 06 are listed as uncovered,
    because no person or Agent acts on them: they constrain automatic posting.
  - US-A1 (the Agent reads the queue and a Receipt): it cites "requirement in
    agent-tools" and carries a gap note. That note gives Tevel the agreed scope:
    everything a Reviewer sees except people. The stories also note that they
    depend on ADR 5 (Shay, #17).

  Follow-ups this creates
  - Tevel: his agent-tools change needs the read requirement with that scope,
    and US-A1's priority comes from it.
  - ADR 14: the gap note says ADR 14 should record that what an Agent reads goes
    to the Agent's own model provider. That risk isn't yet in the design.md
    risks; it's a one-line addition if you want it.
  - Rest of the proposal: these parts are still yours to do:
    - the Priority definition table next to the type table (the stories rely on
      MoSCoW);
    - owners in the "Decisions still open" table;
    - ADR 15 recorded as decided;
    - the out-of-date sentence about numeric targets.
  - Journal: at the end of the session, AGENTS.md asks for an entry in
    docs/journal.md and a session export in history/.

> write the jurnal entry and push the changes so far to the current branch
  ("m1_feedback_fixes")

● I'll read the journal template, a recent entry and the history/ conventions
  first.

  Ran 1 shell command · 1 failed (ctrl+o to expand)

● The branch has no upstream yet, so I'll push with -u. Next I'll get the
  current time, an approximate start time, and the journal's line endings.

  Ran 2 shell commands (ctrl+o to expand)

● The session started at 11:55 local time. I'll look at a history file to see
  how session exports are named and formatted.

  Ran 1 shell command (ctrl+o to expand)

● Earlier exports can only be produced by you via /export, so I'm linking the
  expected file name, history/2026-12-26-roni-m1-feedback-f4-f6-f11-f14.md, in
  the new entry. Next I'll add that entry above the newest one. · summary

● Update(docs\journal.md)
  ⎿  Added 51 lines
       52 
       53  ## Official Journal
       54 
       55 +### 2026-12-26 — M1 feedback F4, F6, F11 and F14 in the OpenSp
          +ec change (#20)                                               
       56 +                                                              
       57 +| Field | Value |                                             
       58 +| --- | --- |                                                 
       59 +| Date | 2026-12-26 |                                         
       60 +| Start | 11:55 |                                             
       61 +| End | 14:00 |                                               
       62 +| Members | Roni Ostrovsky (absent: Tevel Schlezinger, Shay Ha
          +hiashvili, Aviel Pertsovsky — individual session with Claude C
          +ode) |                                                        
       63 +| Type | individual work session with Claude Code |           
       64 +                                                              
       65 +#### Planned                                                  
       66 +                                                              
       67 +- Fix the M1 feedback notes F4, F6, F11 and F14 of [#20](https
          +://github.com/tevel-schlez/ReceiptLens/issues/20) in the OpenS
          +pec change [receiptlens-core-flow](../openspec/changes/receipt
          +lens-core-flow/proposal.md), on branch `m1_feedback_fixes`.   
       68 +                                                              
       69 +#### Achieved                                                 
       70 +                                                              
       71 +- [x] F4: added EXT-08 (what is sent to a model provider: the 
          +image without its metadata, the versioned prompt, and the rule
          + and Field names or categorizer input; never ids, people, Ledg
          +er data or other Receipts), EXT-09 (only providers whose terms
          + ADR 14 records) and ING-10 (image retention). [design.md](../
          +openspec/changes/receiptlens-core-flow/design.md) records the 
          +ADR 14 position with its alternatives and the condition for sw
          +itching.                                                      
       72 +- [x] F14: ING-03 and ING-08 are now quality attribute (reliab
          +ility); their unmeasured "responsiveness" moved to the new ING
          +-11 (p95 processing latency, linked to `budget.latency_p95_sec
          +onds` in [eval/contract.yaml](../eval/contract.yaml)). VAL-09 
          +is now quality attribute (correctness). New EXT-10: mean model
          + cost per Receipt, linked to `budget.mean_cost_per_receipt_usd
          +`; a call without usage data counts as `unknown`, never 0.    
       73 +- [x] F11: every requirement has a MoSCoW priority (87 require
          +ments: 73 Must, 14 Should). New "User stories" section in the 
          +[proposal](../openspec/changes/receiptlens-core-flow/proposal.
          +md): 8 Reviewer stories, 2 Agent stories and 1 misuse case. Ea
          +ch acceptance criterion cites the requirement that states it, 
          +and a traceability table lists each story with its IDs and the
          + uncovered requirements.                                      
       74 +- [x] F6: all 15 **Open decision** markers in the specs now na
          +me an owner and a due date (2026-12-30). None was resolved, so
          + none was removed. ADR 15 is decided in design.md, with its al
          +ternatives and the condition for switching.                   
       75 +- [x] Markers use a compact form, because strict validation co
          +unts the Type, Priority and Open decision lines in the 500-cha
          +racter requirement text. `openspec validate receiptlens-core-f
          +low --strict` passes.                                         
       76 +- [ ] Rest of the proposal for F6 and F11: the Priority defini
          +tion table, owners in "Decisions still open", ADR 15 recorded 
          +as decided, and the sentence that says numeric targets stay ou
          +t of the specs — not done: Roni writes them in the next sessio
          +n.                                                            
       77 +- [ ] Close task 1.2 in [tasks.md](../openspec/changes/receipt
          +lens-core-flow/tasks.md) and add implementation tasks for ING-
          +10, ING-11 and EXT-08 to EXT-10 — not done: the open decisions
          + are already split by owner in #17, #18 and #20, so tasks.md s
          +tays as it is for now.                                        
       78 +- [ ] ADR 14 and ADR 15 files with *Alternatives considered* —
          + not done: waits for Tevel's split of `m1-decisions.md` into o
          +ne file per ADR (#18, F5).                                    
       79 +- [ ] Glossary entries for Model Provider and Image Retention 
          +Period, and the types and new IDs in [verifiability.md](verifi
          +ability.md) — not done: next session.                         
       80 +                                                              
       81 +#### Blockers / Decisions                                     
       82 +                                                              
       83 +- Decision (Roni, ADR 14 owner): images are deleted a fixed, c
          +onfigured period after the Receipt is `auto_posted`, `posted` 
          +or `rejected` (proposed: 90 days); a Receipt that Needs Review
          + keeps its image; metadata is removed before any model call; p
          +rinted content is not redacted. Alternatives considered: keep 
          +images as long as the Receipt; redact before sending.         
       84 +- Decision (Roni, ADR 15 owner): only an exact SHA-256 match m
          +akes a Duplicate. There is no matching of different photos and
          + no warning when Fields match, as in the current ADRs.        
       85 +- Decision (Roni): MoSCoW priorities; a story's priority is th
          +e highest priority of the requirements its criteria cite.     
       86 +- Decision (Roni): Agent read access to the Review Queue and a
          + Receipt belongs to Tevel's `agent-tools` change. The agreed s
          +cope is everything a Reviewer sees except people, and US-A1 ma
          +rks the gap until then.                                       
       87 +- The agent proposed adding the Agent read requirement (REV-11
          +) to this change; Roni chose to leave it to the `agent-tools` 
          +change.                                                       
       88 +- The agent proposed keeping every image as long as its Receip
          +t; Roni chose a fixed retention window.                       
       89 +- Blocker: the team has decided nothing since 2026-12-07, so n
          +o Open decision marker could be removed.                      
       90 +                                                              
       91 +#### Next                                                     
       92 +                                                              
       93 +| Task | Owner | Target date |                                
       94 +| --- | --- | --- |                                           
       95 +| Finish the proposal: Priority table, owners in "Decisions st
          +ill open", ADR 15 decided, numeric-targets sentence | Roni Ost
          +rovsky | 2026-12-27 |                                         
       96 +| Add glossary entries for Model Provider and Image Retention 
          +Period | Roni Ostrovsky | 2026-12-28 |                        
       97 +| Update the types of ING-03, ING-08 and VAL-09 in `verifiabil
          +ity.md`, and add ING-10, ING-11 and EXT-08 to EXT-10 | Roni Os
          +trovsky | 2026-12-28 |                                        
       98 +| Send Roni the provider's data-retention terms (F4) | Tevel S
          +chlezinger | 2026-12-28 |                                     
       99 +| Set the image retention period and record the provider terms
          + in ADR 14; write the ADR 14 and ADR 15 files | Roni Ostrovsky
          + | 2026-12-30 |                                               
      100 +| Write the Agent read requirement in the `agent-tools` change
          + (scope: everything except people) | Tevel Schlezinger | 2026-
          +12-30 |                                                       
      101 +| Decide ADR 3, ADR 4, ADR 12 and the Shared Extractor Interfa
          +ce ADR | Tevel Schlezinger | 2026-12-30 |                     
      102 +| Decide ADR 5 and ADR 6 | Shay Hahiashvili | 2026-12-30 |    
      103 +                                                              
      104 +Session export: [history/2026-12-26-roni-m1-feedback-f4-f6-f11
          +-f14.md](../history/2026-12-26-roni-m1-feedback-f4-f6-f11-f14.
          +md)                                                           
      105 +                                                              
      106  ### 2026-12-07 — README overview, decision summary and instruc
           tions (B3)
      107 
      108  | Field | Value |

  Ran 1 shell command (ctrl+o to expand)

● I wrote the journal entry and pushed everything to m1_feedback_fixes as commit
  cfaac25. Strict validation passed before the commit. The branch is new on
  GitHub and now tracks origin/m1_feedback_fixes; I didn't open a pull request.

  The commit has the journal, the proposal, design.md and all 8 spec files. The
  entry for 2026-12-26, 11:55–14:00, is at the top of the journal. It covers:
  - what was done for each of F4, F6, F11 and F14;
  - four items left open, each with its reason;
  - the decisions on ADR 14 and 15, the priority scheme and Agent read access;
  - a Next table with owners and dates.

  Three things need you:

  1. Session export: the entry links to
     history/2026-12-26-roni-m1-feedback-f4-f6-f11-f14.md, which doesn't exist
     yet, and only you can create it. Run /export into that path, then commit
     and push it, or the link stays broken.
  2. Overrule lines: #20 asks you to write each time you overrode the agent as
     "The agent proposed X; we chose Y because Z." The entry has the two cases
     (REV-11 left to agent-tools, and the fixed retention window) but no
     "because". You never gave a reason, so I didn't invent one; add your own.
  3. Dates I picked: 2026-12-27 for finishing the proposal, 2026-12-28 for the
     glossary, verifiability.md, and Tevel's provider terms. The issues give no
     date for those, so change them if they don't suit you or Tevel.

  When the rest of the proposal is done, open a PR from m1_feedback_fixes into
  main or type /ship.