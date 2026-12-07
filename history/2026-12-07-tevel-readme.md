
❯ update the readme file to include an explanation about our project, a summary
  of our decisions, and instructions for our system

● I'll start by reading the current README and the project docs.

  Read 1 file, ran 2 shell commands (ctrl+o to expand)

● The repo is still at the design stage (no application code yet), so I'll base
  the README on the docs. Reading the core ones now.

  Read 1 file, ran 3 shell commands (ctrl+o to expand)

● Now let me verify the commands I'll document actually work, and set up a
  branch (AGENTS.md forbids working on main).

  Ran 1 shell command (ctrl+o to expand)

● The manifest's SHA-256 here doesn't match the value pinned in
  eval/contract.yaml. I'll check whether line endings explain it.

  Ran 1 shell command (ctrl+o to expand)

● The manifest hash on this Linux checkout (11fb8a…) doesn't match the pinned
  ec7805… in eval/contract.yaml, which appears to come from a CRLF Windows
  checkout. I'm writing the README next. · summary

● Write(README.md)
  ⎿  Added 204 lines, removed 1 line
        1  # ReceiptLens
        2 
        3 -ReceiptLens turns receipt photos into an auditable expense led
          -ger. It uses AI to extract receipt details, checks the totals,
          - and sends every Receipt it cannot post automatically to human
          - review.                                                      
          \ No newline at end of file
        3 +ReceiptLens turns receipt photos into an auditable expense led
          +ger. It uses AI to extract receipt details, checks the totals,
          + and sends every Receipt it cannot post automatically to human
          + review.                                                      
        4 +                                                              
        5 +> **Project status: Milestone 1 (requirements and design).** T
          +he requirements, domain model, ADRs, dataset split and draft e
          +valuation contract are written. There is no application code y
          +et: `build/compose.yaml` has no services and the stack is not 
          +chosen (ADR 16). The instructions below cover what you can run
          + today and how the team works.                                
        6 +                                                              
        7 +Terms in **bold** or in `Code` style follow the team glossary,
          + [docs/glossary.md](docs/glossary.md).                        
        8 +                                                              
        9 +---                                                           
       10 +                                                              
       11 +## Contents                                                   
       12 +                                                              
       13 +1. [What ReceiptLens does](#1-what-receiptlens-does)          
       14 +2. [How a Receipt moves through the system](#2-how-a-receipt-m
          +oves-through-the-system)                                      
       15 +3. [Where AI is and is not used](#3-where-ai-is-and-is-not-use
          +d)                                                            
       16 +4. [Summary of our decisions](#4-summary-of-our-decisions)    
       17 +5. [Repository layout](#5-repository-layout)                  
       18 +6. [Instructions](#6-instructions)                            
       19 +7. [Team](#7-team)                                            
       20 +                                                              
       21 +---                                                           
       22 +                                                              
       23 +## 1. What ReceiptLens does                                   
       24 +                                                              
       25 +A user uploads a photo of a **Receipt**. A vision-language mod
          +el (VLM) performs the **Extraction**: it reads the receipt's *
          +*Fields** (**Line Items**, subtotal, discount, tax, service ch
          +arge, total, and the date and **Merchant** when printed). An L
          +LM assigns one **Expense Category** to the whole Receipt.     
       26 +                                                              
       27 +Model output is never trusted. Deterministic code validates it
          + against a schema, normalises every **Amount** to an integer i
          +n the smallest currency unit, and runs **Arithmetic Validation
          +** against the receipt's own **Arithmetic Contract**:         
       28 +                                                              
       29 +| Rule | What must hold |                                     
       30 +| --- | --- |                                                 
       31 +| **Line Rule** | quantity × unit price − line discount = line
          + amount (when all three are printed) |                        
       32 +| **Subtotal Rule** | Σ line amounts = subtotal (or subtotal +
          + tax, or subtotal + tax + service charge) |                   
       33 +| **Total Rule** | subtotal − discount + service charge + othe
          +r charge + printed rounding + tax (unless already included) = 
          +total |                                                       
       34 +                                                              
       35 +If a rule fails, a bounded **Repair Loop** asks the VLM again,
          + up to the **Repair Limit**. The **Posting Policy** then decid
          +es one of two outcomes:                                       
       36 +                                                              
       37 +- **Auto-posted**: every Auto-posted condition (AP-1 to AP-8 i
          +n the glossary) holds, so a **Ledger Entry** is appended to th
          +e **Ledger** with no human involved.                          
       38 +- **Needs Review**: at least one condition fails. The Receipt 
          +waits in the **Review Queue** with every **Review Reason** tha
          +t applies, until a **Reviewer** confirms it (with or without *
          +*Corrections**) or rejects it.                                
       39 +                                                              
       40 +The Ledger is append-only. A change to a posted Receipt is a C
          +orrection that appends a reversal and a new posting. The Ledge
          +r is never edited in place.                                   
       41 +                                                              
       42 +**The question the project answers** (the brief's hook): what 
          +**Auto-post Precision** do automatically posted Receipts reach
          +, and how much does the Repair Loop add? We measure it on the 
          +CORD v2 dataset against a Tesseract + regex **Baseline** that 
          +implements the same Extractor interface as the VLM.           
       43 +                                                              
       44 +The project brief is the [P1 ReceiptLens topic](https://github
          +.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.m
          +d#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm)
          + in the course repository.                                    
       45 +                                                              
       46 +## 2. How a Receipt moves through the system                  
       47 +                                                              
       48 +```                                                           
       49 +API          upload → validate → SHA-256 → store image        
       50 +             one database transaction: Duplicate? ── yes → nee
          +ds_review (duplicate), never processed                        
       51 +                                                  └─ no  → Rec
          +eipt received + ProcessingJob → 202 Accepted                  
       52 +Worker       claims the ProcessingJob:                        
       53 +             Extraction [AI] → schema validation → normalisati
          +on → Arithmetic Validation                                    
       54 +                 ↺ Repair Loop [AI calls, bounded by the Repai
          +r Limit]                                                      
       55 +             → categorization [AI]                            
       56 +Application  Posting Policy (pure function) decides:          
       57 +             Auto-posted  → one atomic write: posting Ledger E
          +ntry + status auto_posted                                     
       58 +             Needs Review → status needs_review, Review Queue 
       59 +Reviewer     confirms (→ posted) or rejects (→ rejected); late
          +r changes are Corrections                                     
       60 +```                                                           
       61 +                                                              
       62 +Receipt Status lifecycle: `received` → `auto_posted` | `needs_
          +review` → `posted` | `rejected`. A Receipt is `auto_posted` or
          + `posted` if and only if it has exactly one active posting, an
          +d both are written in one database transaction (INV-9). The fu
          +ll pipeline and its alternatives are in [design.md](openspec/c
          +hanges/receiptlens-core-flow/design.md). The entities and inva
          +riants are in [docs/domain-model.md](docs/domain-model.md).   
       63 +                                                              
       64 +## 3. Where AI is and is not used                             
       65 +                                                              
       66 +| Step | AI? | Why |                                          
       67 +| --- | --- | --- |                                           
       68 +| Extraction (Fields from the image) | **Yes** (VLM) | Receipt
          + layouts vary too much for fixed rules |                      
       69 +| Expense Category | **Yes** (LLM), with deterministic validat
          +ion and fallback | Needs world knowledge of what a Merchant se
          +lls |                                                         
       70 +| Repair Loop | **Only the model calls.** Triggers, limits and
          + outcome are deterministic | |                                
       71 +| Arithmetic Validation | **No** | LLMs are unreliable at arit
          +hmetic, and a check must not come from the system it checks | 
       72 +| Currency normalisation (`"45,500"` → `45500`) | **No** | A d
          +eterministic function that can be fully tested |              
       73 +| Duplicate detection | **No** | SHA-256 of the image bytes is
          + exact and free |                                             
       74 +| Posting Policy | **No** | A rule over measurable conditions,
          + so it can be audited |                                       
       75 +| Ledger postings and Corrections | **No** | The Ledger must b
          +e reproducible |                                              
       76 +                                                              
       77 +There are two bounded contexts. **Extraction** produces untrus
          +ted proposals. **Ledger** is deterministic. Between them sits 
          +an anti-corruption layer: schema validation, then Arithmetic V
          +alidation. The domain core imports no LLM SDK. Instructions pr
          +inted on a receipt are treated as data, never as commands.    
       78 +                                                              
       79 +## 4. Summary of our decisions                                
       80 +                                                              
       81 +The full records are in [docs/adr/](docs/adr/README.md). Preli
          +minary decisions are tracked together in [m1-decisions.md](doc
          +s/adr/m1-decisions.md) and move into standalone files once the
          +y are worked out.                                             
       82 +                                                              
       83 +### Decided                                                   
       84 +                                                              
       85 +| ADR | Decision | Why |                                      
       86 +| --- | --- | --- |                                           
       87 +| **ADR 2**: Arithmetic rules and posting outcomes (2026-12-05
          +) | Three rules (Line, Subtotal, Total), four **Tax Treatments
          +**, four **Rule Results**, exact comparison (**Tolerance** = 0
          +). Only two outcomes, Auto-posted and Needs Review, with no "p
          +rovisionally posted" third outcome. | The brief's original rul
          +es pass only 53 of 100 correctly labelled CORD receipts, and t
          +he adopted rules pass 90. A tolerance of 1 would pass only 2 m
          +ore but would also let more wrong Extractions through. Two out
          +comes keep Auto-post Precision a measure of Receipts no human 
          +looked at. |                                                  
       88 +| **ADR 8**: Expense Categories (2026-12-05 / 06) | One Expens
          +e Category per Receipt from a closed list of 9: `meals`, `groc
          +eries`, `household`, `health_personal`, `office`, `electronics
          +`, `clothing`, `transport`, `other`. A mixed Receipt gets the 
          +category with the highest sum of line amounts. | Splitting a t
          +otal between categories means sharing out tax, service charge 
          +and discounts, which adds code and rounding errors. The team l
          +abels one category per Receipt. |                             
       89 +| **ADR 1**: Category Allocations per Line Item | **Not adopte
          +d** (2026-12-05) | Replaced by ADR 8. |                       
       90 +| **ADR 11**: Asynchronous receipt processing ([file](docs/adr
          +/asynchronous-receipt-processing.md), accepted 2026-12-04) | A
          + PostgreSQL-backed `ProcessingJob` queue. Upload returns `202 
          +Accepted` once the Receipt and its job commit together. The wo
          +rker is a separate deployable unit that never writes a Receipt
          + Status or a Ledger Entry itself. One shared Repair Limit per 
          +Receipt survives job redelivery. | Keeps model latency out of 
          +the upload request and untrusted output behind the application
          + layer. |                                                     
       91 +| **Duplicate detection** | SHA-256 of the image bytes. A Dupl
          +icate goes straight to `needs_review` and is never processed. 
          +| Exact and free. Matching two different photos of one receipt
          + is deferred. |                                               
       92 +| **Amounts** | Integers in the smallest currency unit. Curren
          +cies are never converted. | Exact comparison needs no floating
          +-point rounding. |                                            
       93 +| **Repair posting rule** (AP-8, part of ADR 3) | Only a repai
          +r classified `non_posted_field` or `two_rules` can be Auto-pos
          +ted. | A repaired value is trusted only if independent evidenc
          +e confirms it. |                                              
       94 +                                                              
       95 +### Proposed (awaiting a team decision)                       
       96 +                                                              
       97 +| ADR | Proposal |                                            
       98 +| --- | --- |                                                 
       99 +| **ADR 3**: Repairing a failed Receipt | A **Repair Attempt**
          + names the violated rule but withholds the target value. Optio
          +nal **Blind Extractions** share the same Repair Limit. Repairs
          + are classified by their evidence, not by the step that produc
          +ed them. Four evaluation arms: repair off, Repair Attempts onl
          +y, Blind Extractions only, both. |                            
      100 +| **ADR 4**: Missing or invalid dates | A missing date never c
          +hanges the outcome. The posting is **Undated** and is listed f
          +or a Reviewer instead of falling back to the posting time. |  
      101 +| **ADR 5**: Who can confirm a Receipt | Separate **Agent** an
          +d Reviewer credentials. An Agent can never confirm, reject, co
          +rrect or reverse. |                                           
      102 +| **ADR 6**: Currency and amount normalisation | One currency 
          +and consistent separators per Receipt (AP-6), and a total insi
          +de the **Plausible Range** (AP-7) are decided. The decimal pla
          +ces for IDR are still open. |                                 
      103 +| **ADR 7**: Dataset split and thresholds ([file](docs/adr/dat
          +aset-split-and-thresholds.md)) | A fixed CORD v2 split with se
          +aled test sets and draft quality, cost and latency targets in 
          +[eval/contract.yaml](eval/contract.yaml) (see below). |       
      104 +| **ADR 12**: Event-sourced Ledger ([file](docs/adr/event-sour
          +ced-ledger.md)) | Reversal plus replacement posting for a Corr
          +ection that changes what a posting records, written in one tra
          +nsaction, with row locking so a Receipt never has two active p
          +ostings. Amendment events are kept as the alternative. |      
      105 +| **Shared Extractor interface** ([file](docs/adr/shared-extra
          +ctor-interface.md)) | One `Extractor` protocol for the VLM and
          + the Baseline. Each declares the Fields it extracts, and every
          + other Field is **Not Extracted**. Repair Attempts are an opti
          +onal `RepairCapableExtractor` operation. |                    
      106 +| **ADRs 9, 10, 13–16** | Pending: provider and model, the Rep
          +air Limit value (proposed default 4), re-processing, image ret
          +ention, stack. |                                              
      107 +                                                              
      108 +### Evaluation targets (draft, ADR 7)                         
      109 +                                                              
      110 +| Metric | Must | Plan |                                      
      111 +| --- | --- | --- |                                           
      112 +| Auto-post Precision (sealed test) | one-sided Wilson 95% low
          +er bound ≥ 0.95 | 0.98 |                                      
      113 +| Auto-post Coverage | 0.40 | 0.60 |                          
      114 +| Total exact match | 0.90, and beats the Baseline | 0.93 |   
      115 +| Field-level F1 | bootstrap 95% lower bound ≥ 0.80 | 0.85 |  
      116 +| Mean cost per Receipt / p95 latency | ≤ $0.02 / ≤ 30 s | |  
      117 +| Red-team Ledger violations | 0 | |                          
      118 +                                                              
      119 +With perfect Extraction, 90% is the upper bound on Auto-post C
          +overage on CORD dev labels ([domain-model.md §10](docs/domain-
          +model.md#10-evidence-from-cord-v2-dev-labels)). The contract i
          +s frozen at version `1.0.0` before the sealed test sets are op
          +ened in Milestone 2.                                          
      120 +                                                              
      121 +## 5. Repository layout                                       
      122 +                                                              
      123 +| Path | Contents |                                           
      124 +| --- | --- |                                                 
      125 +| [AGENTS.md](AGENTS.md) / [CLAUDE.md](CLAUDE.md) | Rules for 
          +coding agents (and for humans) |                              
      126 +| [docs/glossary.md](docs/glossary.md) | The ubiquitous langua
          +ge: one preferred term per concept, plus words to avoid |     
      127 +| [docs/domain-model.md](docs/domain-model.md) | Entities, lif
          +ecycle, invariants INV-1 to INV-9, bounded contexts, CORD evid
          +ence |                                                        
      128 +| [docs/adr/](docs/adr/README.md) | Architecture Decision Reco
          +rds and the M1 decision register |                            
      129 +| [docs/verifiability.md](docs/verifiability.md) | Verificatio
          +n plan: every requirement ID mapped to a claim and how it will
          + be tested |                                                  
      130 +| [docs/journal.md](docs/journal.md) | Team activity journal, 
          +newest entry on top |                                         
      131 +| [docs/improvement-log.md](docs/improvement-log.md) | Every A
          +I-agent failure during the project, classified |              
      132 +| [docs/analysis/](docs/analysis/) | Scripts behind the eviden
          +ce in the docs |                                              
      133 +| [openspec/changes/receiptlens-core-flow/](openspec/changes/r
          +eceiptlens-core-flow/proposal.md) | The requirements: proposal
          +, design, 8 capability specs (ING, EXT, VAL, REP, CAT, POL, RE
          +V, LED), tasks |                                              
      134 +| [data/](data/README.md) | Dataset datasheet, split manifest 
          +and the checksummed fetch script |                            
      135 +| [eval/contract.yaml](eval/contract.yaml) | Draft evaluation 
          +contract (metrics, thresholds, budgets) |                     
      136 +| [build/](build/) | `compose.yaml` and `justfile`, empty unti
          +l the stack is chosen |                                       
      137 +| [history/](history/) | Exported agent session transcripts | 
      138 +                                                              
      139 +## 6. Instructions                                            
      140 +                                                              
      141 +### Prerequisites                                             
      142 +                                                              
      143 +- **Python 3.10+.** The scripts use only the standard library.
      144 +- **Node.js** and the [OpenSpec](https://github.com/Fission-AI
          +/OpenSpec) CLI (`npm install -g @fission-ai/openspec`) for wor
          +king on requirements.                                         
      145 +- Internet access to `datasets-server.huggingface.co` for fetc
          +hing dataset rows.                                            
      146 +                                                              
      147 +### Verify and fetch the dataset                              
      148 +                                                              
      149 +Raw data is downloaded to `data/raw/` (gitignored) and is neve
          +r committed. See [data/README.md](data/README.md) for the full
          + datasheet.                                                   
      150 +                                                              
      151 +```bash                                                       
      152 +# Check the manifest offline: schema, counts, disjoint splits,
          + sealing, splits_sha256                                       
      153 +python data/fetch_cord.py --verify-manifest                   
      154 +                                                              
      155 +# Print the manifest's SHA-256 (pinned in eval/contract.yaml) 
      156 +python data/fetch_cord.py --print-manifest-sha256             
      157 +                                                              
      158 +# Fetch the open splits into data/raw/cord-v2/                
      159 +python data/fetch_cord.py --split dev --record-checksums      
          + # 600 receipts                                               
      160 +python data/fetch_cord.py --split ci_slice --record-checksums 
          + # 30 receipts                                                
      161 +```                                                           
      162 +                                                              
      163 +**Sealed splits.** `test_official` and `test_extended` are ref
          +used with exit code 2. Unseal them only once, in Milestone 2, 
          +after `eval/contract.yaml` is frozen:                         
      164 +                                                              
      165 +```bash                                                       
      166 +python data/fetch_cord.py --split test_official --i-confirm-un
          +seal-test-for-m2                                              
      167 +```                                                           
      168 +                                                              
      169 +### Reproduce the Arithmetic Contract evidence                
      170 +                                                              
      171 +This downloads the 100 CORD v2 validation labels (text only) i
          +nto `.cache/cord-dev/` and prints pass, fail and not-checkable
          + counts for each version of the rules:                        
      172 +                                                              
      173 +```bash                                                       
      174 +python docs/analysis/cord_contract_check.py                   
      175 +```                                                           
      176 +                                                              
      177 +The expected result for the adopted ADR 2 rules with exact com
          +parison is 90 pass, 8 fail and 2 not checkable.               
      178 +                                                              
      179 +### Validate the requirements                                 
      180 +                                                              
      181 +```bash                                                       
      182 +openspec validate receiptlens-core-flow --strict              
      183 +```                                                           
      184 +                                                              
      185 +A behaviour change starts as an OpenSpec change proposal. Impl
          +ementation comes after the proposal.                          
      186 +                                                              
      187 +### Run the system                                            
      188 +                                                              
      189 +Not available yet. Implementation follows [tasks.md](openspec/
          +changes/receiptlens-core-flow/tasks.md): once the stack is dec
          +ided (ADRs 11 and 16), the API, worker, PostgreSQL and object 
          +store will be added to `build/compose.yaml` and started with `
          +docker compose up`.                                           
      190 +                                                              
      191 +### Contributing                                              
      192 +                                                              
      193 +1. Read [docs/glossary.md](docs/glossary.md), [docs/domain-mod
          +el.md](docs/domain-model.md) and the OpenSpec change before yo
          +u write a spec, ADR, code or test. Use the preferred term for 
          +every concept. If a concept is missing, propose a glossary ent
          +ry in the same PR.                                            
      194 +2. Use one branch per GitHub issue. Never commit to `main` dir
          +ectly. Never commit secrets (`.env`, API keys).               
      195 +3. Respect the hard rules in [AGENTS.md](AGENTS.md): no LLM or
          + VLM calls in arithmetic, normalisation, Duplicate detection o
          +r posting; model output reaches the Ledger only after schema v
          +alidation and Arithmetic Validation; the Ledger is append-only
          +.                                                             
      196 +4. Open a pull request. [CODEOWNERS](.github/CODEOWNERS) assig
          +ns the reviewer for each area.                                
      197 +5. At the end of every work session, add an entry to [docs/jou
          +rnal.md](docs/journal.md) (newest on top) and save the agent s
          +ession export into `history/`. Record agent mistakes in [docs/
          +improvement-log.md](docs/improvement-log.md).                 
      198 +                                                              
      199 +## 7. Team                                                    
      200 +                                                              
      201 +| Member | Area (M1 issue) |                                  
      202 +| --- | --- |                                                 
      203 +| Roni Ostrovsky | OpenSpec requirements and scope ([#1](https
          +://github.com/tevel-schlez/ReceiptLens/issues/1)) |           
      204 +| Tevel Schlezinger | Architecture Decision Records ([#2](http
          +s://github.com/tevel-schlez/ReceiptLens/issues/2)) |          
      205 +| Shay Hahiashvili | Domain model and glossary ([#3](https://g
          +ithub.com/tevel-schlez/ReceiptLens/issues/3)) |               
      206 +| Aviel Pertsovsky | Verifiability, dataset split and evaluati
          +on contract ([#4](https://github.com/tevel-schlez/ReceiptLens/
          +issues/4)) |                                                  

● Next I'll check one glossary term I used, and run the evidence script to
  confirm the numbers the README promises.

  Ran 1 shell command (ctrl+o to expand)

● The script output matches the README. One small wording cleanup is left:
  "check (alone)" is on the glossary's Avoid list for Arithmetic Validation.

● Update(README.md)
  ⎿  Added 1 line, removed 1 line
      68  | Extraction (Fields from the image) | **Yes** (VLM) | Receipt
          layouts vary too much for fixed rules |
      69  | Expense Category | **Yes** (LLM), with deterministic validati
          on and fallback | Needs world knowledge of what a Merchant sell
          s |
      70  | Repair Loop | **Only the model calls.** Triggers, limits and
          outcome are deterministic | |
      71 -| Arithmetic Validation | **No** | LLMs are unreliable at arith
         -metic, and a check must not come from the system it checks |   
      71 +| Arithmetic Validation | **No** | LLMs are unreliable at arith
         +metic, and the model must not validate its own output |        
      72  | Currency normalisation (`"45,500"` → `45500`) | **No** | A de
          terministic function that can be fully tested |
      73  | Duplicate detection | **No** | SHA-256 of the image bytes is
          exact and free |
      74  | Posting Policy | **No** | A rule over measurable conditions,
          so it can be audited |

● Written for: course staff, teammates and new contributors who open the repo on
  GitHub.

  I rewrote README.md on a new branch, docs/readme-overview. AGENTS.md doesn't
  allow working on main. Nothing is committed yet. It has three parts:

  - Explanation of the project: what ReceiptLens does, the three arithmetic
    rules, the two posting outcomes, the brief's hook (Auto-post Precision), a
    pipeline diagram, the Receipt lifecycle, and a table of where AI is and
    isn't used.
  - Summary of decisions: what is decided (ADRs 1, 2, 8 and 11, plus Duplicate
    detection, Amounts and AP-8), what is still proposed (ADRs 3–7, 12 and the
    Extractor interface), what is pending (ADRs 9, 10, 13–16), and the draft
    targets from eval/contract.yaml. Each ADR links to its full record.
  - Instructions: prerequisites, how to check and download the dataset
    (including the sealed splits), how to rerun the arithmetic evidence, how to
    validate the OpenSpec change, and how to contribute. There is no application
    code yet, so "Run the system" says so plainly and points to the plan in
    tasks.md.

  I ran every command the README lists: the manifest check passes, the sealed
  split is refused with exit code 2, openspec validate --strict passes, and the
  evidence script gives the 90 / 8 / 2 result the README states. I also checked
  the wording against the glossary's Avoid lists.

  Decision for you: the manifest hash doesn't match on Linux. On this checkout,
  data/manifests/cord_v2_splits.json hashes to 11fb8a…. But eval/contract.yaml
  and data/README.md pin ec7805…, which is the hash of the same file with
  Windows line endings. Anyone on Linux or macOS will get a hash that doesn't
  match the pinned one. To fix it, either add a .gitattributes rule for that
  file or have the script normalise line endings before hashing. I didn't change
  it because the data files belong to Aviel (@Tzohar in CODEOWNERS).

  Two things are left for you:
  - Commit and PR: say the word and I'll commit and open a PR.
  - Session log: AGENTS.md asks for a journal entry and a session export in
    history/ at the end of each session. I can add the journal entry if you'd
    like.

❯ commit it, open a PR, and add the journal entry

  Ran 2 shell commands (ctrl+o to expand)

● The session started at 22:42 local time. Adding the journal entry at the top
  of the journal now.

● Update(docs/journal.md)
  ⎿  Added 36 lines
      52 
      53  ## Official Journal
      54 
      55 +### 2026-12-07 — README overview, decision summary and instruct
         +ions (B3)                                                      
      56 +                                                               
      57 +| Field | Value |                                              
      58 +| --- | --- |                                                  
      59 +| Date | 2026-12-07 |                                          
      60 +| Start | 22:42 |                                              
      61 +| End | 22:55 |                                                
      62 +| Members | Tevel Schlezinger (absent: Roni Ostrovsky, Shay Hah
         +iashvili, Aviel Pertsovsky — individual session with Claude Cod
         +e) |                                                           
      63 +| Type | individual work session with Claude Code |            
      64 +                                                               
      65 +#### Planned                                                   
      66 +                                                               
      67 +- Rewrite `README.md` (audit finding `B3` from the 2026-12-07 p
         +olish session): explain the project, summarise the team's decis
         +ions, and give instructions for the repository.                
      68 +                                                               
      69 +#### Achieved                                                  
      70 +                                                               
      71 +- [x] Rewrote [README.md](../README.md) on branch `docs/readme-
         +overview`: what ReceiptLens does, the pipeline and Receipt life
         +cycle, where AI is and is not used, decided / proposed / pendin
         +g ADRs with links, the draft evaluation targets from [eval/cont
         +ract.yaml](../eval/contract.yaml), the repository layout, instr
         +uctions (dataset verification and fetch, sealed splits, the Ari
         +thmetic Contract evidence script, OpenSpec validation, contribu
         +ting) and the team table.                                      
      72 +- [x] Ran every documented command: `fetch_cord.py --verify-man
         +ifest` passes, a sealed split is refused with exit code 2, `ope
         +nspec validate receiptlens-core-flow --strict` passes, and `cor
         +d_contract_check.py` reproduces 90 pass / 8 fail / 2 not checka
         +ble for the ADR 2 rules.                                       
      73 +- [x] Checked the README wording against the glossary's Avoid l
         +ists.                                                          
      74 +- [ ] Cut the `milestone-1` submission branch and prepare the M
         +oodle `.txt` link (`B1`) — not done: waits for this PR to merge
         +.                                                              
      75 +                                                               
      76 +#### Blockers / Decisions                                      
      77 +                                                               
      78 +- Decision (Tevel): the README states plainly that no applicati
         +on code exists yet and points to [tasks.md](../openspec/changes
         +/receiptlens-core-flow/tasks.md) for the implementation plan.  
      79 +- Blocker (found, not fixed): on a Linux checkout `data/manifes
         +ts/cord_v2_splits.json` hashes to `11fb8a…`, but [eval/contract
         +.yaml](../eval/contract.yaml) and [data/README.md](../data/READ
         +ME.md) pin `ec7805…`, the hash of the same file with CRLF line 
         +endings. Left for Aviel (data owner): add a `.gitattributes` ru
         +le or normalise line endings before hashing.                   
      80 +                                                               
      81 +#### Next                                                      
      82 +                                                               
      83 +| Task | Owner | Target date |                                 
      84 +| --- | --- | --- |                                            
      85 +| Review and merge the README PR into `main` | Whole team | 202
         +6-12-08 |                                                      
      86 +| Fix the manifest SHA-256 line-ending mismatch | Aviel Pertsov
         +sky | 2026-12-08 |                                             
      87 +| Cut the `milestone-1` submission branch from `main` and prepa
         +re the Moodle `.txt` link (`B1`) | Tevel Schlezinger | 2026-12-
         +08 |                                                           
      88 +                                                               
      89 +Session export: [history/2026-12-07-tevel-readme.md](../history
         +/2026-12-07-tevel-readme.md)                                   
      90 +                                                               
      91  ### 2026-12-07 — PR #14 review, M1 compliance audit & pre-submi
          ssion polish
      92 
      93  | Field | Value |

  Ran 1 shell command (ctrl+o to expand)

● I committed the README rewrite and a new journal entry on
  docs/readme-overview, pushed the branch, and opened PR #16 into main:
  https://github.com/tevel-schlez/ReceiptLens/pull/16

  Journal entry: it's at the top of docs/journal.md and runs 22:42–22:55. It
  records what this session did and that every README command was run. It also
  logs the manifest SHA-256 line-ending mismatch as a blocker for Aviel. Its
  Next table lists three tasks: the team reviews the PR, Aviel fixes the hash
  mismatch, and you cut the milestone-1 branch.

  Session export still needed: AGENTS.md also asks for the session export in
  history/. Only you can create it, by running /export in Claude Code and saving
  it as history/2026-12-07-tevel-readme.md. The journal entry already links to
  that path, so the link stays broken until the file exists. The PR description
  says the export will follow in a second commit. Once you've saved it, I can
  commit and push it to the same branch.