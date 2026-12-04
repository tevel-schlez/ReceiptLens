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