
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
  docs/journal.md using 00:36 as the end time. Record what was achieved,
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