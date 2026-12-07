
● First I'll check how CORD stores sub-items, quantities and line discounts, so
  the Line and Subtotal rules read the right keys:

  Searched for 1 pattern, ran 1 shell command (ctrl+o to expand)
  ⎿  Read docs\improvement-log.md (64 lines)
  ⎿  Read docs\analysis\cord_contract_check.py (51 lines)
  ⎿  Read AGENTS.md (23 lines)
  ⎿  Read ..\..\..\.claude\projects\c--Users-shayh-Documents-Visual-Studio-Code-
     ReceiptLens\memory\pending-journal-2026-12-03-meeting.md (22 lines)
  ⎿  Referenced file
     ..\..\..\AppData\Local\Temp\claude\debf5fea8fdc2ef4\9afb0e7e-a897-4439-b73c
     -9de1977c9ef4\scratchpad\tevel\shared-extractor-interface.md

● Now adding the ADR 2 variant (VAL-08..VAL-13) next to the existing two, so all
  three are measured on the same 100 labels:

● Update(docs\analysis\cord_contract_check.py)
  ⎿  Added 45 lines
      46      r1 = eq(L, sub) or eq(L, sub + tax) or eq(L, sub + tax + sv
          c)       # lines may already include tax/service
      47      r2 = eq(sub + tax + svc - disc, total) or eq(sub - disc, to
          tal) or eq(L - disc, total)
      48      return 'pass' if r1 and r2 else 'fail'
      49 +def qty(s):                                                    
      50 +    """Quantity text -> number. '1X'/'2 x'/'x1'/'*2'/'1.00'/'.5
         +' -> float."""                                                 
      51 +    m = re.search(r'\d*[.,]?\d+', str(s[0] if isinstance(s, lis
         +t) else s))                                                    
      52 +    return float(m[0].replace(',', '.')) if m else None        
      53 +assert [qty(x) for x in ['1X', '2 x', 'x1', '*2', '1.00', '.5',
         + '1Prs']] == [1, 2, 1, 2, 1, 0.5, 1]                           
      54 +                                                               
      55 +TREATMENTS = ('added', 'included', 'lines_include_tax', 'lines_
         +include_tax_and_service')  # VAL-13 order                      
      56 +def check_adr2(g, tol):                                        
      57 +    """ADR 2 rules as written in openspec receipt-validation VA
         +L-08..VAL-13. Returns (result, reason)."""                     
      58 +    st = g.get('sub_total') if isinstance(g.get('sub_total'), d
         +ict) else {}                                                   
      59 +    tt = g.get('total') if isinstance(g.get('total'), dict) els
         +e {}                                                           
      60 +    items = [i for i in (g['menu'] if isinstance(g['menu'], lis
         +t) else [g['menu']]) if isinstance(i, dict)]                   
      61 +    if 'total_price' not in tt: return 'not_checkable', 'no tot
         +al'        # VAL-08: total never counts as 0                   
      62 +    eq = lambda a, b: abs(a - b) <= tol                        
      63 +    amt = lambda d, k: norm(d[k]) if k in d else 0             
         +             # VAL-08: Not Printed counts as 0                 
      64 +    # VAL-10 Line Rule, only where quantity, unit price and lin
         +e amount are all printed                                       
      65 +    lines = [eq(round(qty(i['cnt']) * norm(i['unitprice'])) - a
         +bs(amt(i, 'discountprice')), norm(i['price']))                 
      66 +             for i in items if all(k in i for k in ('cnt', 'uni
         +tprice', 'price'))]                                            
      67 +    if False in lines: return 'fail', 'line rule'              
      68 +    # VAL-11 line amounts include priced sub-items (CORD dev ha
         +s no voided items)                                             
      69 +    subs = [s for i in items for s in (i['sub'] if isinstance(i
         +.get('sub'), list) else [i.get('sub')]) if isinstance(s, dict)]
      70 +    L = [amt(x, 'price') for x in items + subs]                
      71 +    total, tax, svc, oth = norm(tt['total_price']), amt(st, 'ta
         +x_price'), amt(st, 'service_price'), amt(st, 'othersvc_price') 
      72 +    disc = abs(amt(st, 'discount_price') or 0)                 
      73 +    if None in L + [total, tax, svc, oth, disc]: return 'not_ch
         +eckable', 'unparseable amount'                                 
      74 +    L = sum(L)                                                 
      75 +    for t in TREATMENTS:                                       
         +             # VAL-13: one treatment for both rules            
      76 +        in_lines = {'added': 0, 'included': 0, 'lines_include_t
         +ax': tax, 'lines_include_tax_and_service': tax + svc}[t]       
      77 +        if 'subtotal_price' in st:                             
      78 +            sub = norm(st['subtotal_price'])                   
      79 +            ok = eq(L, sub + in_lines) and eq(sub - disc + svc 
         ++ oth + (0 if t == 'included' else tax), total)                
      80 +        else:                                                  
         +             # no subtotal: add only what lines lack           
      81 +            ok = eq(L - disc + oth + (tax if t == 'added' else 
         +0) + (0 if t == 'lines_include_tax_and_service' else svc), tota
         +l)                                                             
      82 +        if ok: return 'pass', t                                
      83 +    return 'fail', 'subtotal/total rule'                       
      84 +# VAL-09 / VAL-13 self-checks from the spec scenarios (amounts 
         +in thousands are fine for the logic)                           
      85 +assert check_adr2({'menu': [{'price': '10.000'}, {'price': '14.
         +000'}], 'sub_total': {'subtotal_price': '24.000'}, 'total': {'t
         +otal_price': '24.000'}}, 0) == ('pass', 'added')               
      86 +assert check_adr2({'menu': [{'price': '26.400'}], 'sub_total': 
         +{'subtotal_price': '24.000', 'tax_price': '2.400'}, 'total': {'
         +total_price': '24.000'}}, 0)[0] == 'fail'                      
      87 +assert check_adr2({'menu': [{'price': '24.001'}], 'sub_total': 
         +{'subtotal_price': '24.000'}, 'total': {'total_price': '24.000'
         +}}, 0)[0] == 'fail'                                            
      88 +                                                               
      89  for variant, tol in [('brief', 0), ('proposed', 0), ('proposed'
          , 1), ('proposed', 100)]:
      90      res = [check(json.loads(r['ground_truth'])['gt_parse'], tol
          , variant) for r in rows]
      91      print(f"{variant:9} tol={tol:<4} pass={res.count('pass')} f
          ail={res.count('fail')} not_checkable={res.count('not_checkable
          ')}")
      92 +from collections import Counter                                
      93 +for tol in (0, 1):                                             
      94 +    res = [check_adr2(json.loads(r['ground_truth'])['gt_parse']
         +, tol) for r in rows]                                          
      95 +    c = Counter(x for x, _ in res)                             
      96 +    print(f"adr2      tol={tol:<4} pass={c['pass']} fail={c['fa
         +il']} not_checkable={c['not_checkable']}  details={dict(Counter
         +(res))}")                                                      

  Ran 1 shell command (ctrl+o to expand)

● ADR 2 rules pass 90/100 at tolerance 0 and 92/100 at tolerance 1. Here's what
  the 8 failures at 0 actually are, so the tolerance choice rests on evidence:

  Ran 1 shell command (ctrl+o to expand)

● Most failures are informative. Checking #86, the one that isn't obvious:

  Ran 1 shell command (ctrl+o to expand)

> note that all PRs are in main so we can start our followup PR, with all
  changes / updates we planned
  ⎿  7 skills available

● Got it. I'm already on 3-m1-glossary-domain-model-follow-up, which I branched
  from main. Checking whether main has moved since then:

  Ran 1 shell command (ctrl+o to expand)

● The branch is current with main (c6e4cbe). I'll commit the measurement and the
  untracked history file first, then do the glossary and domain-model edits.

  Ran 1 shell command (ctrl+o to expand)

● Next, the current glossary and domain model as they are on main:

  Read 2 files (ctrl+o to expand)

● Before I rewrite the Auto-posted list, I'll read Roni's posting-policy
  requirements so AP-1..AP-8 and the reason codes match his exactly:

  Ran 1 shell command (ctrl+o to expand)

● The two-outcome version means Roni's Provisionally Posted conditions (POL-06)
  become Needs Review reasons. Checking how his specs define repair
  classification and inconsistent_separators:

  Ran 1 shell command (ctrl+o to expand)

● Repairs confirmed by two rules will stay Auto-posted, while single-rule or
  several-field repairs go to review under Roni's repaired_amount reason. I'm
  now pulling his wording for the new terms so the glossary matches the specs.
  · summary

  Ran 1 shell command (ctrl+o to expand)

● I have everything I need. Now editing the glossary, top to bottom: decisions
  first, then the new terms in alphabetical order.

● Update(docs\glossary.md)
  ⎿  Added 20 lines
      60 
      61  Code names marked *(proposed)* are not final. Whoever first wri
          tes the code confirms them in that PR and updates this file.
      62 
      63 +**Status** lines: *Decided* means the group agreed on it (date 
         +and place given). *Proposed* means it still needs a team decisi
         +on. *Not adopted* means the group rejected it; the entry stays 
         +so that nobody brings the word back with another meaning. The g
         +roup decisions of 2026-12-05 are in [journal.md](journal.md): o
         +ne list of Auto-posted conditions (AP-1 to AP-8), every one mus
         +t hold, so there is no Provisionally Posted outcome; one Expens
         +e Category per Receipt; exact comparison in the arithmetic rule
         +s (ADR 2).                                                     
      64 +                                                               
      65 +### Active Posting                                             
      66 +                                                               
      67 +**Status:** Decided (domain-model.md INV-7, INV-9).            
      68 +                                                               
      69 +**Definition:** A `posting` Ledger Entry that no `reversal` can
         +cels. A Receipt has at most one. It is what queries, reports an
         +d exports count.                                               
      70 +                                                               
      71 +**Not to be confused with:** *Posting* — Posting is the act of 
         +appending the entry. An Active Posting is an entry that is stil
         +l in force.                                                    
      72 +                                                               
      73 +**Avoid:** current entry, live entry, valid posting            
      74 +                                                               
      75 +**Code name:** derived from `ledger_entries` (proposed)        
      76 +                                                               
      77 +**Example:** After a Correction of the total, the Rp 54,500 pos
         +ting is reversed and the new Rp 45,500 posting is the Active Po
         +sting.                                                         
      78 +                                                               
      79 +**Related:** [[Ledger Entry]], [[Posting]], [[Correction]]     
      80 +                                                               
      81 +**Source / decision:** domain-model.md INV-7, INV-9, OpenSpec L
         +ED-03                                                          
      82 +                                                               
      83  ### Agent
      84 
      85  **Status:** Proposed, pending team decision.

● Update(docs\glossary.md)
  ⎿  Added 1 line, removed 1 line
      116 
      117  ### Arithmetic Contract
      118 
      119 -**Definition:** The set of rules a Receipt's own numbers must 
          -satisfy, checked at runtime: (INV-1) the Line Item amounts add
          - up to the subtotal; (INV-2) subtotal + tax + service charge =
          - total. It is the project's architectural hook. Refinements fo
          -r a missing subtotal, discounts, tax-inclusive prices and roun
          -ding are proposed with CORD evidence in domain-model.md §10 (Q
          -1, Q2, Q7).                                                   
      119 +**Definition:** The set of rules a Receipt's own numbers must 
          +satisfy, checked at runtime: the Line Rule, the Subtotal Rule 
          +(INV-1) and the Total Rule (INV-2). One Tax Treatment must sat
          +isfy the Subtotal and Total Rules together. Amounts are compar
          +ed exactly, with no Tolerance. It is the project's architectur
          +al hook.                                                      
      120 
      121  **Not to be confused with:** *Arithmetic Validation* — the con
           tract is the rules. Arithmetic Validation is the step that che
           cks them.
      122 

● Update(docs\glossary.md)
  ⎿  Added 3 lines, removed 3 lines
      124 
      125  **Code name:** `ArithmeticContract` (proposed)
      126 
      127 -**Example:** Lines of Rp 20,000 and Rp 25,500 with subtotal Rp
          - 45,500 satisfy INV-1.                                        
      127 +**Example:** Lines of Rp 20,000 and Rp 25,500 with subtotal Rp
          + 45,500 satisfy the Subtotal Rule.                            
      128 
      129 -**Related:** [[Arithmetic Validation]], [[Repair Loop]], [[Amo
          -unt]]                                                         
      129 +**Related:** [[Arithmetic Validation]], [[Line Rule]], [[Subto
          +tal Rule]], [[Total Rule]], [[Tax Treatment]], [[Repair Loop]]
      130 
      131 -**Source / decision:** [P1 project brief](https://github.com/m
          -elhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--
          -receiptlens-receipts-to-an-auditable-expense-ledger-vlm) (hook
          -), domain-model.md §5, §10. The final rules are decided in the
          - OpenSpec requirements ([#1](https://github.com/tevel-schlez/R
          -eceiptLens/issues/1)). The brief's rules as written pass only 
          -53 of 100 correctly labelled dev receipts.                    
      131 +**Source / decision:** [P1 project brief](https://github.com/m
          +elhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--
          +receiptlens-receipts-to-an-auditable-expense-ledger-vlm) (hook
          +). Rules: [ADR 2](adr/m1-decisions.md), OpenSpec VAL-08 to VAL
          +-13, group decision 2026-12-05. On the 100 CORD dev labels, th
          +e brief's rules as written pass 53; ADR 2's rules pass 90 (dom
          +ain-model.md §10).                                            
      132 
      133  ### Arithmetic Validation
      134 

● Update(docs\glossary.md)  ⎿  Added 1 line, removed 1 line
      132 
      133  ### Arithmetic Validation
      134 
      135 -**Definition:** The deterministic step that checks an extracte
          -d Receipt against every rule of the Arithmetic Contract and re
          -ports which rules failed. It never uses AI.                   
      135 +**Definition:** The deterministic step that checks an extracte
          +d Receipt against every rule of the Arithmetic Contract. It re
          +ports one Rule Result per rule and the Tax Treatment used. It 
          +never uses AI.                                                
      136 
      137  **Not to be confused with:** *Schema validation* — schema vali
           dation checks that the model output has the right shape and ty
           pes. Arithmetic Validation checks whether the numbers agree.
      138 

● Update(docs\glossary.md)
  ⎿  Added 3 lines, removed 3 lines
      138 
      139  **Avoid:** verification (alone), check (alone), arithmetic che
           ck
      140 
      141 -**Code name:** `validate_arithmetic()` returning a list of vio
          -lated rules (proposed)                                        
      141 +**Code name:** `validate_arithmetic()` returning the Rule Resu
          +lts (proposed)                                                
      142 
      143 -**Example:** On a receipt with subtotal Rp 45,500 and line amo
          -unts adding up to Rp 54,500, Arithmetic Validation reports `IN
          -V-1 violated: lines 54,500 ≠ subtotal 45,500`.                
      143 +**Example:** On a receipt with subtotal Rp 45,500 and line amo
          +unts adding up to Rp 54,500, Arithmetic Validation reports the
          + Subtotal Rule as `fail`.                                     
      144 
      145 -**Related:** [[Arithmetic Contract]], [[Repair Attempt]], [[Ne
          -eds Review]]                                                  
      145 +**Related:** [[Arithmetic Contract]], [[Rule Result]], [[Repai
          +r Attempt]], [[Needs Review]]                                 
      146 
      147  **Source / decision:** [#1](https://github.com/tevel-schlez/Re
           ceiptLens/issues/1), [#2](https://github.com/tevel-schlez/Rece
           iptLens/issues/2), domain-model.md §7
      148 

● Update(docs\glossary.md)
  ⎿  Added 1 line, removed 1 line
      150 
      151  **Status:** Proposed, pending team decision.
      152 
      153 -**Definition:** The share of evaluated Receipts that are Auto-
          -posted. Provisionally Posted Receipts are not counted.        
      153 +**Definition:** The share of evaluated Receipts that are Auto-
          +posted.                                                       
      154 
      155  **Not to be confused with:** *Auto-post Precision* — coverage
           is how many Receipts are Auto-posted. Precision is how many of
            those are right.
      156 

● Update(docs\glossary.md)
  ⎿  Added 1 line, removed 1 line
      168 
      169  **Status:** Proposed, pending team decision.
      170 
      171 -**Definition:** The share of Auto-posted Receipts whose total,
          - and every line amount used in the Category Allocations, match
          - their labels. Provisionally Posted Receipts are reported sepa
          -rately.                                                       
      171 +**Definition:** The share of Auto-posted Receipts whose total 
          +matches its label and whose Expense Category matches the team'
          +s label.                                                      
      172 
      173  **Not to be confused with:** *Total exact match* — total exact
            match is measured over all evaluated Receipts and looks only
           at the total.
      174 

● Update(docs\glossary.md)
  ⎿  Added 12 lines, removed 9 lines
      184 
      185  ### Auto-posted
      186 
      187 -**Definition:** The status of a Receipt that the system posted
          - to the Ledger with no human involved. The status is set only 
          -in the same transaction that appends the posting Ledger Entry.
          - If that write fails, the Receipt stays `received` and posting
          - is retried (INV-9). A Receipt is eligible to be Auto-posted *
          -*if and only if** all of these conditions hold after the last 
          -Repair Attempt:                                               
      187 +**Definition:** The status of a Receipt that the system posted
          + to the Ledger with no human involved. The status is set only 
          +in the same transaction that appends the posting Ledger Entry.
          + If that write fails, the Receipt stays `received` and posting
          + is retried (INV-9). A Receipt is eligible to be Auto-posted *
          +*if and only if** every one of these conditions holds after th
          +e last repair call. If any one fails, the Receipt Needs Review
          + with the reason shown. There is no third outcome.            
      188 
      189 -| ID | Condition (each one is true or false and computed by de
          -terministic code) |                                           
      190 -| --- | --- |                                                 
      191 -| AP-1 | Extraction returned output, and that output passes sc
          -hema validation. |                                            
      192 -| AP-2 | `total` is present. |                                
      193 -| AP-3 | Arithmetic Validation reports no violated rule, withi
          -n the Repair Limit. A missing tax, service charge or discount 
          -counts as 0. A missing subtotal is replaced by the sum of Line
          - Item amounts (Q7). A rule that still cannot be evaluated coun
          -ts as violated. |                                             
      194 -| AP-4 | The Receipt is not a Duplicate. |                    
      195 -| AP-5 | `expense_category` is one value from the closed Expen
          -se Category list. |                                           
      189 +| ID | Condition (each one is true or false and computed by de
          +terministic code) | Review reason when false |                
      190 +| --- | --- | --- |                                           
      191 +| AP-1 | Extraction returned output, and that output passes sc
          +hema validation. | `extraction_failed`, `schema_invalid` |    
      192 +| AP-2 | `total` is printed and read. | `missing_total` |     
      193 +| AP-3 | Within the Repair Limit: the Total Rule gives `pass`;
          + the Subtotal Rule gives `pass` or `not_applicable`; the Line 
          +Rule does not give `fail`; no line amount is Unreadable or Not
          + Extracted. | `arithmetic_failed` (a rule gives `fail`), `arit
          +hmetic_uncheckable` (the Total or Subtotal Rule gives `uncheck
          +able`), `unreadable_line_amount`, `line_rule_failed` |        
      194 +| AP-4 | The Receipt is not a Duplicate. | `duplicate` (set at
          + upload) |                                                    
      195 +| AP-5 | `expense_category` is one value from the closed Expen
          +se Category list. | `no_category` |                           
      196 +| AP-6 | All Amounts have one currency, and the amount separat
          +ors are used consistently. | `currency_conflict`, `inconsisten
          +t_separators` |                                               
      197 +| AP-7 | The total is inside the Plausible Range for its curre
          +ncy. | `total_out_of_range` |                                 
      198 +| AP-8 | No repair was needed, or the repair is classified `no
          +n_posted_field` or `two_rules`. | `risky_repair` (`risky`), `r
          +epaired_amount` (`one_rule` or `several_fields`) |            
      199 
      197 -Merchant and date are **not** conditions. CORD v2 does not lab
          -el them, so a requirement on them could not be measured.      
      200 +Merchant and date are **not** conditions. CORD v2 does not lab
          +el them, so a requirement on them could not be measured. A Rec
          +eipt with no valid date can be Auto-posted and its posting is 
          +Undated; `missing_date` is added as a review reason only when 
          +the Receipt Needs Review for another reason (OpenSpec POL-07).
      201 
      202  **Not to be confused with:** *Posted* — a receipt that a Revie
           wer confirmed during Human Review. Both create a Ledger Entry.
            Only Auto-posted entries are counted when measuring auto-post
            precision.
      203 

● Update(docs\glossary.md)
  ⎿  Added 3 lines, removed 3 lines
      205 
      206  **Code name:** `ReceiptStatus.AUTO_POSTED` (proposed)
      207 
      208 -**Example:** A receipt passes INV-1 and INV-2 after one Repair
          - Attempt (Repair Limit not reached), has a total, is new, and 
          -is categorised `food_and_drink`. It is Auto-posted.           
      208 +**Example:** The first Extraction misreads one line amount. A 
          +Repair Attempt changes it, and the Subtotal and Total Rules no
          +w both pass (repair classified `two_rules`). The receipt has a
          + total in the Plausible Range, one currency, is new, and is ca
          +tegorised `food_and_drink`. It is Auto-posted.                
      209 
      210 -**Related:** [[Needs Review]], [[Posting]], [[Receipt Status]]
          -, [[Repair Limit]]                                            
      210 +**Related:** [[Needs Review]], [[Posting]], [[Posting Policy]]
          +, [[Receipt Status]], [[Repair Classification]], [[Review Reas
          +on]]                                                          
      211 
      212 -**Source / decision:** [#3](https://github.com/tevel-schlez/Re
          -ceiptLens/issues/3), domain-model.md INV-3. Each AP-n conditio
          -n is meant to become one verifiable claim in `docs/verifiabili
          -ty.md` ([#4](https://github.com/tevel-schlez/ReceiptLens/issue
          -s/4)).                                                        
      212 +**Source / decision:** [#3](https://github.com/tevel-schlez/Re
          +ceiptLens/issues/3), domain-model.md INV-3. AP-1 to AP-5 are t
          +he original list; AP-6 to AP-8 and the arithmetic details of A
          +P-3 come from [ADR 2](adr/m1-decisions.md) and OpenSpec POL-03
          + to POL-05. One list, all conditions required: group decision 
          +2026-12-05 ([journal.md](journal.md)). Each AP-n condition is 
          +meant to become one verifiable claim in `docs/verifiability.md
          +` ([#4](https://github.com/tevel-schlez/ReceiptLens/issues/4))
          +.                                                             
      213 
      214  ### Baseline
      215 

● Update(docs\glossary.md)
  ⎿  Added 3 lines, removed 1 line
      269 
      270  **Status:** Proposed, pending team decision.
      271 
      272 -**Definition:** The part of a posting that belongs to one Expe
          -nse Category. The Category Allocations of a posting add up exa
          -ctly to its total and are computed by deterministic code. *Con
          -flicts with the current domain model, where a Ledger Entry has
          - one category.*                                               
      272 +**Status:** Not adopted. Group decision 2026-12-05: one Expens
          +e Category per Receipt, so a posting is never split.          
      273 
      274 +**Definition:** *(Not adopted.)* The part of a posting that wo
          +uld belong to one Expense Category, if a posting were split by
          + category.                                                    
      275 +                                                              
      276  **Not to be confused with:** *Line Item* — a Line Item is prin
           ted on the receipt. A Category Allocation is calculated and in
           cludes a share of tax, service charge and discounts.
      277 
      278  **Avoid:** split, share, category amount

● Update(docs\glossary.md)
  ⎿  Removed 2 lines
      267 
      268  ### Category Allocation
      269 
      270 -**Status:** Proposed, pending team decision.                  
      271 -                                                              
      270  **Status:** Not adopted. Group decision 2026-12-05: one Expens
           e Category per Receipt, so a posting is never split.
      271 
      272  **Definition:** *(Not adopted.)* The part of a posting that wo
           uld belong to one Expense Category, if a posting were split by
            category.

● Update(docs\glossary.md)
  ⎿  Added 2 lines, removed 2 lines
      281 
      282  **Related:** [[Ledger Entry]], [[Expense Category]], [[Line It
           em]]
      283 
      284 -**Source / decision:** [ADR 1](adr/m1-decisions.md)           
      284 +**Source / decision:** proposed in [ADR 1](adr/m1-decisions.md
          +); not adopted by the group on 2026-12-05 ([journal.md](journa
          +l.md)).                                                       
      285 
      286  ### Correction
      287 
      288 -**Definition:** A recorded change by a Reviewer to one extract
          -ed Field of a Receipt, storing the old value, the new value, w
          -ho changed it and when. It is never edited or deleted. If the 
          -Receipt is already posted and the Correction changes what its 
          -active posting records (the total, currency, receipt date, a c
          -ategory, or a Category Allocation if Category Allocations are 
          -adopted; still open, ADR 1), it causes a reversal Ledger Entry
          - and a new posting Ledger Entry, written together with the Cor
          -rection. A Correction that changes only evidence, such as a qu
          -antity, causes no Ledger Entry.                               
      288 +**Definition:** A recorded change by a Reviewer to one extract
          +ed Field of a Receipt, storing the old value, the new value, w
          +ho changed it and when. It is never edited or deleted. If the 
          +Receipt is already posted and the Correction changes what its 
          +Active Posting records (the total, currency, receipt date or E
          +xpense Category), it causes a reversal Ledger Entry and a new 
          +posting Ledger Entry, written together with the Correction. A 
          +Correction that changes only evidence, such as a quantity, cau
          +ses no Ledger Entry.                                          
      289 
      290  **Not to be confused with:** *Repair Attempt* — a Repair Attem
           pt is the system asking the VLM again. A Correction is a human
           's decision.
      291 

● Now the Currency Marker, Decision Record and Declared Fields entries (between
  Correction and Delivery Attempt), and the Expense Category decision:

● Update(docs\glossary.md)
  ⎿  Added 54 lines
      299 
      300  **Source / decision:** [P1 project brief](https://github.com/m
           elhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--
           receiptlens-receipts-to-an-auditable-expense-ledger-vlm) ("cor
           rections are events"), domain-model.md INV-6, OpenSpec LED-09.
            Storage is proposed in the [Event-Sourced Ledger ADR](adr/eve
           nt-sourced-ledger.md) (Proposed, [#2](https://github.com/tevel
           -schlez/ReceiptLens/issues/2)).
      301 
      302 +### Currency Marker                                           
      303 +                                                              
      304 +**Status:** Proposed, pending team decision.                  
      305 +                                                              
      306 +**Definition:** The currency text or symbol printed on a recei
          +pt, such as `Rp` or `₪`, as Extraction read it. Deterministic 
          +currency normalisation turns it into the ISO 4217 code of each
          + Amount. Two different markers on one Receipt are a `currency_
          +conflict` (AP-6).                                             
      307 +                                                              
      308 +**Not to be confused with:** *Currency code* — the code (`IDR`
          +) is part of an Amount. The marker is the printed text it came
          + from.                                                        
      309 +                                                              
      310 +**Avoid:** currency symbol (alone), currency sign             
      311 +                                                              
      312 +**Code name:** `Receipt.currency_marker` (proposed)           
      313 +                                                              
      314 +**Example:** `Rp 45.500` gives currency marker `Rp` and the Am
          +ount `45500 IDR`.                                             
      315 +                                                              
      316 +**Related:** [[Amount]], [[Auto-posted]]                      
      317 +                                                              
      318 +**Source / decision:** OpenSpec EXT-01, VAL-06                
      319 +                                                              
      320 +### Decision Record                                           
      321 +                                                              
      322 +**Status:** Proposed, pending team decision.                  
      323 +                                                              
      324 +**Definition:** The stored result of one Posting Policy decisi
          +on: the outcome, every Review Reason, the Rule Results, the Ta
          +x Treatment, the Repair Classification and Repair Source, whet
          +her a valid date was found, and the policy version. It lets an
          +yone see why a Receipt was Auto-posted or Needs Review.       
      325 +                                                              
      326 +**Not to be confused with:** *Ledger Entry* — the Decision Rec
          +ord explains a decision. A Ledger Entry records money.        
      327 +                                                              
      328 +**Avoid:** decision log, audit row                            
      329 +                                                              
      330 +**Code name:** TBD                                            
      331 +                                                              
      332 +**Example:** Receipt R-0042: Auto-posted; Subtotal Rule `pass`
          +, Total Rule `pass`, Line Rule `not_applicable`; Tax Treatment
          + `added`; no repair; policy v1.                               
      333 +                                                              
      334 +**Related:** [[Posting Policy]], [[Review Reason]], [[Rule Res
          +ult]]                                                         
      335 +                                                              
      336 +**Source / decision:** OpenSpec POL-08                        
      337 +                                                              
      338 +### Declared Fields                                           
      339 +                                                              
      340 +**Status:** Proposed, pending team decision.                  
      341 +                                                              
      342 +**Definition:** The list of Fields an extractor says it extrac
          +ts. Its output must contain exactly those Fields, each read, N
          +ot Printed or Unreadable. Deterministic code marks every other
          + Field Not Extracted.                                         
      343 +                                                              
      344 +**Not to be confused with:** *Fields* — all Fields exist for e
          +very Receipt. The Declared Fields are the ones one extractor i
          +s responsible for.                                            
      345 +                                                              
      346 +**Avoid:** supported fields, capabilities                     
      347 +                                                              
      348 +**Code name:** TBD (part of the Extractor interface)          
      349 +                                                              
      350 +**Example:** The Baseline's Declared Fields are `total` and `r
          +eceipt_date`.                                                 
      351 +                                                              
      352 +**Related:** [[Extraction]], [[Baseline]], [[Not Extracted]]  
      353 +                                                              
      354 +**Source / decision:** OpenSpec EXT-03, [Shared Extractor Inte
          +rface ADR](adr/shared-extractor-interface.md) (Proposed)      
      355 +                                                              
      356  ### Delivery Attempt
      357 
      358  **Definition:** *Technical term.* One claim of a ProcessingJob
            by a worker. A claim that ends in a crash or a technical erro
           r still counts. When the configured number of Delivery Attempt
           s is used up, the Receipt Needs Review with reason `processing
           _failed`.

● Update(docs\glossary.md)
  ⎿  Added 3 lines, removed 1 line
      387 
      388  ### Expense Category
      389 
      390 -**Definition:** The kind of spending a Receipt represents, cho
          -sen by an LLM from a closed list. It is one of the dimensions 
          -the team labels itself, because CORD v2 does not label it.    
      390 +**Status:** One per Receipt: group decision 2026-12-05. The li
          +st itself is still open (Q6).                                 
      391 
      392 +**Definition:** The kind of spending a Receipt represents, cho
          +sen by an LLM from a closed list. A Receipt has exactly one, a
          +lso when it mixes kinds of spending; a posting is never split 
          +by category. It is one of the dimensions the team labels itsel
          +f, because CORD v2 does not label it.                         
      393 +                                                              
      394  **Not to be confused with:** *Merchant* — the Merchant is who
           was paid. The Expense Category is what the money was spent on.
      395 
      396  **Avoid:** type, tag, label, class

● Update(docs\glossary.md)
  ⎿  Added 3 lines, removed 3 lines
      397 
      398  **Code name:** `ExpenseCategory` (enum, proposed), `Receipt.ex
           pense_category`
      399 
      400 -**Example:** A café receipt gets `food_and_drink`.            
      400 +**Example:** A café receipt gets `food_and_drink` (an example 
          +value; the list is not final).                                
      401 
      402 -**Related:** [[Receipt]], [[Auto-posted]]                     
      402 +**Related:** [[Receipt]], [[Auto-posted]], [[Category Allocati
          +on]]                                                          
      403 
      404 -**Source / decision:** [P1 project brief](https://github.com/m
          -elhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--
          -receiptlens-receipts-to-an-auditable-expense-ledger-vlm). The 
          -list itself is open (Q6, [#1](https://github.com/tevel-schlez/
          -ReceiptLens/issues/1)).                                       
      404 +**Source / decision:** [P1 project brief](https://github.com/m
          +elhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--
          +receiptlens-receipts-to-an-auditable-expense-ledger-vlm). One 
          +per Receipt: group decision 2026-12-05 ([journal.md](journal.m
          +d)). The list itself is open (Q6, [#1](https://github.com/teve
          +l-schlez/ReceiptLens/issues/1)).                              
      405 
      406  ### Extraction
      407 

● Update(docs\glossary.md)
  ⎿  Added 1 line, removed 1 line
      405 
      406  ### Extraction
      407 
      408 -**Definition:** The step in which an extractor reads a Receipt
          - image and returns its Fields as structured, typed output. In 
          -production the extractor is a VLM; the Baseline is a second im
          -plementation of the same Extractor interface. The output is un
          -trusted until it passes schema validation and Arithmetic Valid
          -ation. Further tries of the first Extraction after an error, a
          - timeout or a schema failure belong to it and do not count aga
          -inst the Repair Limit.                                        
      408 +**Definition:** The step in which an extractor reads a Receipt
          + image and returns its Fields as structured, typed output. In 
          +production the extractor is a VLM; the Baseline is a second im
          +plementation of the same Extractor interface. The output is un
          +trusted until it passes schema validation and Arithmetic Valid
          +ation. Further tries of the First Extraction after an error, a
          + timeout or a schema failure, and any Fallback, belong to it a
          +nd do not count against the Repair Limit.                     
      409 
      410  **Not to be confused with:** *OCR* — OCR returns text only. Ex
           traction returns typed Fields. *Expense Category assignment* —
            a separate LLM step outside the extractor.
      411 

● Update(docs\glossary.md)
  ⎿  Added 19 lines, removed 1 line
      419 
      420  **Source / decision:** [#1](https://github.com/tevel-schlez/Re
           ceiptLens/issues/1) ("field extraction"), domain-model.md §6,
           [Shared Extractor Interface ADR](adr/shared-extractor-interfac
           e.md) (Proposed)
      421 
      422 +### Fallback                                                  
      423 +                                                              
      424 +**Status:** Proposed, pending team decision.                  
      425 +                                                              
      426 +**Definition:** A second configured model or provider that the
          + First Extraction uses when the main one keeps failing (error,
          + timeout, schema failure). It is part of the First Extraction,
          + not a repair call, so it does not count against the Repair Li
          +mit.                                                          
      427 +                                                              
      428 +**Not to be confused with:** *Repair Attempt* — a Repair Attem
          +pt follows a failed rule. A Fallback follows a failed model ca
          +ll.                                                           
      429 +                                                              
      430 +**Avoid:** backup model, failover (alone)                     
      431 +                                                              
      432 +**Code name:** TBD (configuration)                            
      433 +                                                              
      434 +**Example:** The main VLM times out three times, so the Fallba
          +ck model reads the image. If that also fails, the Receipt Need
          +s Review with `extraction_failed`.                            
      435 +                                                              
      436 +**Related:** [[First Extraction]], [[Extraction]], [[Repair Li
          +mit]]                                                         
      437 +                                                              
      438 +**Source / decision:** OpenSpec EXT-04, CAT-05                
      439 +                                                              
      440  ### Field
      441 
      424 -**Definition:** One named value on a Receipt that Extraction p
          -roduces and evaluation scores: Merchant name, receipt date, ea
          -ch Line Item's description, quantity, unit price and line amou
          -nt, and the receipt Amounts (subtotal, tax, service charge, to
          -tal).                                                         
      442 +**Definition:** One named value on a Receipt that Extraction p
          +roduces and evaluation scores: Merchant name, receipt date, Cu
          +rrency Marker, each Line Item's description, quantity, unit pr
          +ice, line discount, line amount and its sub-item and voided fl
          +ags, and the receipt Amounts (subtotal, discount, tax, service
          + charge, Other Charge, Printed Rounding, total). A Field with 
          +no value is in exactly one of three states: Not Printed, Unrea
          +dable or Not Extracted.                                       
      443 
      444  **Not to be confused with:** *Line Item* — a Line Item is a gr
           oup of Fields for one purchase line.
      445 

● Update(docs\glossary.md)
  ⎿  Added 20 lines, removed 2 lines
      449 
      450  **Example:** `total = Rp 45,500` is one Field.
      451 
      452 -**Related:** [[Extraction]], [[Correction]]                   
      452 +**Related:** [[Extraction]], [[Correction]], [[Not Printed]], 
          +[[Unreadable]], [[Not Extracted]]                             
      453 
      454 -**Source / decision:** [#1](https://github.com/tevel-schlez/Re
          -ceiptLens/issues/1), [#4](https://github.com/tevel-schlez/Rece
          -iptLens/issues/4) ("field-level F1")                          
      454 +**Source / decision:** [#1](https://github.com/tevel-schlez/Re
          +ceiptLens/issues/1), [#4](https://github.com/tevel-schlez/Rece
          +iptLens/issues/4) ("field-level F1"), OpenSpec EXT-01, EXT-03 
      455 
      456 +### First Extraction                                          
      457 +                                                              
      458 +**Status:** Proposed, pending team decision.                  
      459 +                                                              
      460 +**Definition:** The first Extraction of a Receipt's image, inc
          +luding its further tries after an error, timeout or schema fai
          +lure and any Fallback. Everything after it that is caused by a
          + failed rule is a repair call and counts against the Repair Li
          +mit.                                                          
      461 +                                                              
      462 +**Not to be confused with:** *Blind Extraction* — a Blind Extr
          +action is another Extraction made after a rule fails, and coun
          +ts against the Repair Limit.                                  
      463 +                                                              
      464 +**Avoid:** initial read, first pass                           
      465 +                                                              
      466 +**Code name:** TBD                                            
      467 +                                                              
      468 +**Example:** The First Extraction times out once and succeeds 
          +on its second try. Neither try counts against the Repair Limit
          +.                                                             
      469 +                                                              
      470 +**Related:** [[Extraction]], [[Fallback]], [[Repair Limit]], [
          +[Blind Extraction]]                                           
      471 +                                                              
      472 +**Source / decision:** OpenSpec EXT-04, REP-01                
      473 +                                                              
      474  ### Human Review
      475 
      476  **Definition:** The activity in which a Reviewer looks at a Re
           ceipt that Needs Review, makes any Corrections, and then eithe
           r confirms it (status `posted`) or rejects it (status `rejecte
           d`).

● I cited several requirement IDs and the meaning of Fallback from memory.
  Checking them against Roni's specs before going further:

  Ran 1 shell command (ctrl+o to expand)

● Three IDs need correcting: VAL-06 is date normalisation and CAT-05 is the
  category fallback. I'm now looking up the ID for the Repair Limit requirement.
  · summary

  Ran 1 shell command (ctrl+o to expand)

● Bash(cd "c:/Users/shayh/Documents/Visual Studio Code/ReceiptLens"; python -I -
      docs/glossary.md <<'EOF'
      import sys…)
  ⎿  1 file changed (binary, mode only, too large, or hidden by a Read
     rule)
     docs\glossary.md
  ⎿  (files that changed while this command ran, by the command or by
     another process; a convenience view, not a review or audit of the
     command)

  Ran 1 shell command (ctrl+o to expand)

● The diff is limited to the changed lines, so line endings are fine. Next
  block: the Ledger terms, Line Item, Line Rule, and the Needs Review table.

● Update(docs\glossary.md)
  ⎿  Added 1 line, removed 1 line
      505 
      506  ### Ledger Entry
      507 
      508 -**Definition:** One immutable record in the Ledger. It is eith
          -er a `posting` (records a Receipt's total as an expense) or a 
          -`reversal` (cancels an earlier posting, which it references). 
          -A posting is active until a reversal cancels it; a Receipt has
          - at most one active posting. *Proposed ([Event-Sourced Ledger 
          -ADR](adr/event-sourced-ledger.md)): a posting appended with a 
          -reversal after a Correction is a replacement posting and refer
          -ences the posting it replaces.*                               
      508 +**Definition:** One immutable record in the Ledger. It is eith
          +er a `posting` (records a Receipt's total, currency, receipt d
          +ate and its one Expense Category as an expense) or a `reversal
          +` (cancels an earlier posting, which it references). A posting
          + is an Active Posting until a reversal cancels it; a Receipt h
          +as at most one. *Proposed ([Event-Sourced Ledger ADR](adr/even
          +t-sourced-ledger.md)): a posting appended with a reversal afte
          +r a Correction is a replacement posting and references the pos
          +ting it replaces.*                                            
      509 
      510  **Not to be confused with:** *Line Item* — a Line Item is one
           line printed on a receipt. A Ledger Entry is one record in our
            books for a whole Receipt.
      511 
● Update(docs\glossary.md)
  ⎿  Added 35 lines, removed 1 line
      519 
      520  **Source / decision:** [#2](https://github.com/tevel-schlez/Re
           ceiptLens/issues/2) ("ledger entries"), domain-model.md INV-4,
            INV-5, INV-7
      521 
      522 +### Ledger Export                                             
      523 +                                                              
      524 +**Status:** Proposed, pending team decision.                  
      525 +                                                              
      526 +**Definition:** A file or report made from the Active Postings
          + at one Ledger Position, such as the monthly report. A monthly
          + export includes Active Postings by receipt date, leaves out U
          +ndated postings, and states how many Undated postings there ar
          +e and their total. Made again from the same Ledger Position, i
          +t gives the same result.                                      
      527 +                                                              
      528 +**Not to be confused with:** *Ledger* — the Ledger is the full
          + history. An export is one view of it at one moment.          
      529 +                                                              
      530 +**Avoid:** dump, backup, statement                            
      531 +                                                              
      532 +**Code name:** TBD                                            
      533 +                                                              
      534 +**Example:** The March export lists every Active Posting dated
          + in March and ends with "2 Undated postings, Rp 61,000".      
      535 +                                                              
      536 +**Related:** [[Ledger]], [[Active Posting]], [[Ledger Position
          +]], [[Undated]]                                               
      537 +                                                              
      538 +**Source / decision:** OpenSpec LED-11, LED-14, LED-15        
      539 +                                                              
      540 +### Ledger Position                                           
      541 +                                                              
      542 +**Status:** Proposed, pending team decision.                  
      543 +                                                              
      544 +**Definition:** A point in the Ledger's history: the last Ledg
          +er Entry included. Because the Ledger is append-only, the stat
          +e at a Ledger Position never changes.                         
      545 +                                                              
      546 +**Avoid:** snapshot, version, checkpoint                      
      547 +                                                              
      548 +**Code name:** TBD (for example the last `entry_id`)          
      549 +                                                              
      550 +**Example:** An export made at position 1,204 still gives the 
          +same totals after later Corrections, which are entries 1,205 a
          +nd onward.                                                    
      551 +                                                              
      552 +**Related:** [[Ledger]], [[Ledger Export]]                    
      553 +                                                              
      554 +**Source / decision:** OpenSpec LED-14                        
      555 +                                                              
      556  ### Line Item
      557 
      524 -**Definition:** A product or service listed on a receipt. A Li
          -ne Item can include a description, quantity, unit price, and l
          -ine amount. Only `line_amount` is required. It is the value us
          -ed in INV-1.                                                  
      558 +**Definition:** A product or service listed on a receipt. A Li
          +ne Item can include a description, quantity, unit price, line 
          +discount and line amount, and records whether it is a Sub-item
          + or a Voided Line Item. Only `line_amount` is required. Line a
          +mounts are the values the Subtotal Rule adds up.              
      559 
      560  **Not to be confused with:** *Ledger Entry* — a Line Item repr
           esents one purchase line on a receipt. A Ledger Entry records
           the expense in the Ledger.
      561 

● Update(docs\glossary.md)
  ⎿  Added 2 lines, removed 2 lines
      565 
      566  **Example:** A receipt lists two coffees at Rp 18,000 each as
           one Line Item with quantity 2 and line amount Rp 36,000.
      567 
      568 -**Related:** [[Receipt]], [[Ledger Entry]], [[Arithmetic Contr
          -act]]                                                         
      568 +**Related:** [[Receipt]], [[Ledger Entry]], [[Sub-item]], [[Vo
          +ided Line Item]], [[Line Rule]]                               
      569 
      570 -**Source / decision:** Team template example entry, extended. 
          -[P1 project brief](https://github.com/melhadad/llm-se-2027/blo
          -b/main/project/Project%20Topics.md#p1--receiptlens-receipts-to
          --an-auditable-expense-ledger-vlm)                             
      570 +**Source / decision:** Team template example entry, extended w
          +ith OpenSpec EXT-01. [P1 project brief](https://github.com/mel
          +hadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--re
          +ceiptlens-receipts-to-an-auditable-expense-ledger-vlm)        
      571 
      572  ### Line Rule
      573 

● Update(docs\glossary.md)
  ⎿  Added 2 lines, removed 2 lines
      571 
      572  ### Line Rule
      573 
      574 -**Status:** Proposed, pending team decision.                  
      574 +**Status:** Decided by the group on 2026-12-05 (ADR 2, AP-3). 
      575 
      576 -**Definition:** The arithmetic rule that quantity x unit price
          - - line discount equals the line amount. It is applied per Lin
          -e Item. *Not in the current Arithmetic Contract.*             
      576 +**Definition:** The arithmetic rule that quantity x unit price
          + - line discount equals the line amount. It is applied to each
          + Line Item that prints all three; a line missing any of them g
          +ives `not_applicable`. For the Receipt it gives `fail` if any 
          +line fails, otherwise `uncheckable` if any line is uncheckable
          +, otherwise `pass` if any line passes, otherwise `not_applicab
          +le`.                                                          
      577 
      578  **Not to be confused with:** *Subtotal Rule* — the Line Rule l
           ooks inside one Line Item. The Subtotal Rule adds Line Items u
           p.
      579 

● Update(docs\glossary.md)
  ⎿  Added 1 line, removed 1 line
      585 
      586  **Related:** [[Line Item]], [[Arithmetic Contract]], [[Rule Re
           sult]]
      587 
      588 -**Source / decision:** [ADR 2](adr/m1-decisions.md)           
      588 +**Source / decision:** [ADR 2](adr/m1-decisions.md), OpenSpec 
          +VAL-10. On CORD dev labels, one correct receipt fails it becau
          +se its line discount is printed after the line amount (domain-
          +model.md §10).                                                
      589 
      590  ### Merchant
      591 

● Update(docs\glossary.md)
  ⎿  Added 13 lines, removed 4 lines
      605 
      606  ### Needs Review
      607 
      608 -**Definition:** The status of a Receipt where at least one Aut
          -o-posted condition (AP-1 to AP-5) is false, or could not be ev
          -aluated because processing failed. The Receipt waits in the Re
          -view Queue, and every reason is stored as a review reason.    
      608 +**Definition:** The status of a Receipt where at least one Aut
          +o-posted condition (AP-1 to AP-8) is false, or could not be ev
          +aluated because processing failed. The Receipt waits in the Re
          +view Queue, and every reason that applies is stored as a Revie
          +w Reason.                                                     
      609 
      610  | Review reason | Failed condition | Set by |
      611  | --- | --- | --- |
      612 -| `extraction_failed` | AP-1: the model returned no output (er
          -ror or timeout) after the configured tries and fallback | Post
          -ing Policy |                                                  
      612 +| `extraction_failed` | AP-1: the model returned no output (er
          +ror or timeout) after the configured tries and Fallback | Post
          +ing Policy |                                                  
      613  | `schema_invalid` | AP-1: output does not pass schema validat
           ion | Posting Policy |
      614 -| `missing_total` | AP-2 | Posting Policy |                   
      615 -| `arithmetic_failed` | AP-3: a rule is still violated when th
          -e Repair Limit is reached | Posting Policy |                  
      614 +| `missing_total` | AP-2: the total is Not Printed, Unreadable
          + or Not Extracted | Posting Policy |                          
      615 +| `arithmetic_failed` | AP-3: the Subtotal or Total Rule still
          + gives `fail` when the Repair Limit is reached | Posting Polic
          +y |                                                           
      616 +| `arithmetic_uncheckable` | AP-3: the Subtotal or Total Rule 
          +gives `uncheckable` | Posting Policy |                        
      617 +| `unreadable_line_amount` | AP-3: a line amount is Unreadable
          + or Not Extracted | Posting Policy |                          
      618 +| `line_rule_failed` | AP-3: the Line Rule gives `fail` | Post
          +ing Policy |                                                  
      619  | `duplicate` | AP-4: set at upload. The Receipt is never proc
           essed. | Ingestion |
      620  | `no_category` | AP-5 | Posting Policy |
      621 +| `currency_conflict` | AP-6: Amounts with different currencie
          +s | Posting Policy |                                          
      622 +| `inconsistent_separators` | AP-6: separators used with diffe
          +rent meanings on one Receipt | Posting Policy |               
      623 +| `total_out_of_range` | AP-7 | Posting Policy |              
      624 +| `risky_repair` | AP-8: repair classified `risky` | Posting P
          +olicy |                                                       
      625 +| `repaired_amount` | AP-8: repair classified `one_rule` or `s
          +everal_fields` | Posting Policy |                             
      626  | `processing_failed` | None could be evaluated: every Deliver
           y Attempt failed for a technical reason (stopped worker, stora
           ge error, Ledger writes that keep failing). The underlying err
           or is stored with the Receipt. | Processing, after the last De
           livery Attempt |
      627 +| `missing_date` | No condition. Added only when the Receipt N
          +eeds Review for another reason, so the Reviewer adds the date.
          + | Posting Policy |                                           
      628 
      629  `extraction_failed` is only for a failure of the model. A tech
           nical failure of the processing itself is always `processing_f
           ailed`.
      630 

● Update(docs\glossary.md)
  ⎿  Added 3 lines, removed 3 lines
      634 
      635  **Code name:** `ReceiptStatus.NEEDS_REVIEW`, `Receipt.review_r
           easons` (proposed)
      636 
      637 -**Example:** INV-2 still fails after the Repair Limit is reach
          -ed. The receipt Needs Review with reason `arithmetic_failed`. 
      637 +**Example:** The Total Rule still fails after the Repair Limit
          + is reached. The receipt Needs Review with reason `arithmetic_
          +failed`.                                                      
      638 
      639 -**Related:** [[Auto-posted]], [[Review Queue]], [[Human Review
          -]]                                                            
      639 +**Related:** [[Auto-posted]], [[Review Reason]], [[Review Queu
          +e]], [[Human Review]]                                         
      640 
      641 -**Source / decision:** [#3](https://github.com/tevel-schlez/Re
          -ceiptLens/issues/3). Storing the reasons makes the routing dec
          -ision auditable and lets evaluation count failures by cause.  
      641 +**Source / decision:** [#3](https://github.com/tevel-schlez/Re
          +ceiptLens/issues/3). The reasons added for AP-3 and AP-6 to AP
          +-8 come from OpenSpec POL-04, POL-05 and the change's design.m
          +d; the Provisionally Posted reasons (POL-06) became Needs Revi
          +ew reasons by the group decision of 2026-12-05. Storing the re
          +asons makes the routing decision auditable and lets evaluation
          + count failures by cause.                                     
      642 
      643  ### Not Extracted
      644 

● Status lines come next: the 10 entries from ADR 2 move to Decided, and
  Provisionally Posted and Uncategorized move to Not adopted, via a script that
  fails on any entry not found exactly once. · summary

● Bash(cd "c:/Users/shayh/Documents/Visual Studio Code/ReceiptLens"; python -I -
      docs/glossary.md <<'EOF'
      import sys, re…)
  ⎿  Updated docs\glossary.md +16 -16
      642 
      643  ### Not Extracted
      644 
      645 -**Status:** Proposed, pending team decision.                  
      645 +**Status:** Decided by the group on 2026-12-05 (ADR 2).       
      646 
      647  **Definition:** The state of a Field that the extractor does n
           ot extract at all, so nothing is known about it. Each extracto
           r declares the Fields it extracts, and deterministic code mark
           s every other Field Not Extracted. The extractor never sets th
           is state: output that sets it fails schema validation. Line It
           ems that are Not Extracted are never an empty list. In arithme
           tic rules a Not Extracted Field is treated like an Unreadable
           one, and field-level F1 counts it as a miss.
      648 
     ...
      660 
      661  ### Not Printed
      662 
      663 -**Status:** Proposed, pending team decision.                  
      663 +**Status:** Decided by the group on 2026-12-05 (ADR 2).       
      664 
      665  **Definition:** The state of a Field that does not appear on t
           he receipt. In arithmetic rules it counts as 0 only for a disc
           ount, tax, service charge, other charge, printed rounding or l
           ine amount (VAL-08). A Not Printed subtotal, date or total fol
           lows its own rule; the total never counts as 0.
      666 
     ...
      678 
      679  ### Other Charge
      680 
      681 -**Status:** Proposed, pending team decision.                  
      681 +**Status:** Decided by the group on 2026-12-05 (ADR 2).       
      682 
      683  **Definition:** An Amount added to a receipt that is neither t
           ax nor service charge. Counts as 0 when Not Printed.
      684 
     ...
      696 
      697  ### Plausible Range
      698 
      699 -**Status:** Proposed, pending team decision.                  
      699 +**Status:** Decided by the group on 2026-12-05 (ADR 6, AP-7). 
      700 
      701  **Definition:** The configured lowest and highest believable t
           otal for a currency. A Receipt whose total is outside it Needs
            Review, because arithmetic rules cannot see a scale error.
      702 
     ...
      730 
      731  ### Posting Policy
      732 
      733 -**Status:** Proposed, pending team decision.                  
      733 +**Status:** Decided by the group on 2026-12-05 (one list AP-1 
          +to AP-8; two outcomes).                                       
      734 
      735  **Definition:** The deterministic set of conditions that decid
           es whether a Receipt is Auto-posted, Provisionally Posted or N
           eeds Review, and records the review reasons.
      736 
     … +73 lines (ctrl+o to expand)

● Now the content of the changed entries, plus the remaining new terms:

● Bash(cd "c:/Users/shayh/Documents/Visual Studio Code/ReceiptLens"; python -I -
      docs/glossary.md <<'EOF'
      import sys…)
  ⎿  Updated docs\glossary.md +23 -23
      732 
      733  **Status:** Decided by the group on 2026-12-05 (one list AP-1
           to AP-8; two outcomes).
      734 
      735 -**Definition:** The deterministic set of conditions that decid
          -es whether a Receipt is Auto-posted, Provisionally Posted or N
          -eeds Review, and records the review reasons.                  
      735 +**Definition:** The deterministic set of conditions AP-1 to AP
          +-8 that decides whether a Receipt is Auto-posted or Needs Revi
          +ew, and stores the outcome in a Decision Record.              
      736 
      737  **Not to be confused with:** *Arithmetic Validation* — Arithme
           tic Validation reports Rule Results. The Posting Policy decide
           s what happens.
      738 
     ...
      740 
      741  **Code name:** `decide_posting()` (proposed)
      742 
      743 -**Example:** A Receipt with a Line Rule failure and passing su
          -btotal and total rules is Provisionally Posted.               
      743 +**Example:** A Receipt whose Subtotal and Total Rules pass but
          + whose Line Rule fails Needs Review with `line_rule_failed`.  
      744 
      745 -**Related:** [[Auto-posted]], [[Provisionally Posted]], [[Need
          -s Review]]                                                    
      745 +**Related:** [[Auto-posted]], [[Needs Review]], [[Decision Rec
          +ord]], [[Review Reason]]                                      
      746 
      747 -**Source / decision:** [ADR 2](adr/m1-decisions.md)           
      747 +**Source / decision:** [ADR 2](adr/m1-decisions.md), OpenSpec 
          +POL-01 to POL-08; group decision 2026-12-05 ([journal.md](jour
          +nal.md))                                                      
      748 
      749  ### Printed Rounding
      750 
     ...
      802 
      803  **Status:** Not adopted. Group decision 2026-12-05: one list o
           f Auto-posted conditions, all required, so a Receipt is either
            Auto-posted or Needs Review. Its conditions became Needs Revi
           ew reasons.
      804 
      805 -**Definition:** The status of a Receipt that the system posted
          - to the Ledger and that also waits in the Review Queue, becaus
          -e its posted Amounts are supported but something else needs a 
          -human.                                                        
      805 +**Definition:** *(Not adopted.)* A proposed status for a Recei
          +pt that the system would post to the Ledger while it also wait
          +s in the Review Queue.                                        
      806 
      807  **Not to be confused with:** *Needs Review* — a Receipt that N
           eeds Review is not in the Ledger. A Provisionally Posted Recei
           pt is.
      808 
     ...
      814 
      815  **Related:** [[Auto-posted]], [[Needs Review]], [[Review Queue
           ]]
      816 
      817 -**Source / decision:** [ADR 2](adr/m1-decisions.md)           
      817 +**Source / decision:** proposed in [ADR 2](adr/m1-decisions.md
          +) (conflict 1); not adopted by the group on 2026-12-05 ([journ
          +al.md](journal.md)).                                          
      818 
      819  ### Receipt
      820 
     ...
      834 
      835  ### Receipt Amounts
     … +103 lines (ctrl+o to expand)

● New entries for the repair classes. First I'll read REP-08, so I quote the
  class meanings exactly rather than paraphrasing them:

  Read 1 file (ctrl+o to expand)

● The REP-08 example I wrote doesn't fit, since amount changes go through the
  Line and Subtotal Rules, not the Total Rule. I'll switch to REP-08's subtotal
  scenario and add the remaining entries. · summary

● Bash(cd "c:/Users/shayh/Documents/Visual Studio Code/ReceiptLens"; python -I -
      docs/glossary.md <<'EOF'
      import sys…)
  ⎿  Updated docs\glossary.md +103 -1
      205 
      206  **Code name:** `ReceiptStatus.AUTO_POSTED` (proposed)
      207 
      208 -**Example:** The first Extraction misreads one line amount. A 
          -Repair Attempt changes it, and the Subtotal and Total Rules no
          -w both pass (repair classified `two_rules`). The receipt has a
          - total in the Plausible Range, one currency, is new, and is ca
          -tegorised `food_and_drink`. It is Auto-posted.                
      208 +**Example:** The first Extraction misreads the subtotal. A Rep
          +air Attempt changes only the subtotal, and the Subtotal and To
          +tal Rules now both pass (repair classified `two_rules`). The r
          +eceipt has a total in the Plausible Range, one currency, is ne
          +w, and is categorised `food_and_drink`. It is Auto-posted.    
      209 
      210  **Related:** [[Needs Review]], [[Posting]], [[Posting Policy]]
           , [[Receipt Status]], [[Repair Classification]], [[Review Reas
           on]]
      211 
     ...
      876 
      877  **Source / decision:** [#2](https://github.com/tevel-schlez/Re
           ceiptLens/issues/2) ("repair attempt"), [#4](https://github.co
           m/tevel-schlez/ReceiptLens/issues/4) ("re-prompting")
      878 
      879 +### Repair Classification                                     
      880 +                                                              
      881 +**Status:** Proposed (ADR 3). How it affects posting (AP-8) wa
          +s decided by the group on 2026-12-05.                         
      882 +                                                              
      883 +**Definition:** The label deterministic code gives a repair th
          +at makes the needed rules pass, by the evidence for what it ch
          +anged: `non_posted_field` (only a value that is not posted, su
          +ch as a quantity), `two_rules` (two independent rules confirm 
          +the change), `one_rule` (only one rule confirms it), `several_
          +fields` (more than one Amount changed) or `risky` (the total c
          +hanged, a line was removed, or a Field became Not Printed). If
          + several apply, the strictest wins. Only `non_posted_field` an
          +d `two_rules` can be Auto-posted (AP-8).                      
      884 +                                                              
      885 +**Not to be confused with:** *Repair Source* — the source says
          + which step produced the value. The classification says how we
          +ll the value is confirmed.                                    
      886 +                                                              
      887 +**Avoid:** repair confidence, repair quality                  
      888 +                                                              
      889 +**Code name:** TBD                                            
      890 +                                                              
      891 +**Example:** A Repair Attempt changes only the subtotal, and t
          +hen the Subtotal and Total Rules both pass: `two_rules`.      
      892 +                                                              
      893 +**Related:** [[Repair Source]], [[Auto-posted]], [[Candidate V
          +alue]]                                                        
      894 +                                                              
      895 +**Source / decision:** OpenSpec REP-08, [ADR 3](adr/m1-decisio
          +ns.md)                                                        
      896 +                                                              
      897  ### Repair Limit
      898 
      899  **Definition:** The maximum number of Blind Extractions and Re
           pair Attempts together for one Receipt: one shared limit. The
           first Extraction does not count. Every Repair Attempt counts a
           gainst it, and so does every Blind Extraction if Blind Extract
           ion is adopted (still open, ADR 3); there is no separate limit
            for Blind Extractions. The count holds for the Receipt as a w
           hole: a repair call that was started counts even if the worker
            stopped before saving it, and a new Delivery Attempt does not
            reset it. When the limit is reached and a rule is still viola
           ted, the Receipt Needs Review with reason `arithmetic_failed`.
     ...
      924 
      925  **Source / decision:** [#2](https://github.com/tevel-schlez/Re
           ceiptLens/issues/2), [#4](https://github.com/tevel-schlez/Rece
           iptLens/issues/4) ("bounded repair loop"). Four arms: OpenSpec
            change tasks.md 7.3.
      926 
      927 +### Repair Source                                             
      928 +                                                              
      929 +**Status:** Proposed, pending team decision.                  
      930 +                                                              
      931 +**Definition:** Which kind of repair call produced a repaired 
          +value: `repair_attempt` or `blind_extraction`. It is recorded 
          +so that Auto-post Precision can be reported per source. It nev
          +er changes the Repair Classification or the posting decision. 
     … +103 lines (ctrl+o to expand)

  Ran 1 shell command (ctrl+o to expand)

● All 63 headings are in order. Next, the link check: every [[Term]] must name a
  heading.

  Ran 1 shell command (ctrl+o to expand)

● Only the template placeholders are unresolved, which is expected. I'm checking
  next that no word listed under Avoid appears elsewhere in the glossary.
  · summary

  Ran 1 shell command · 1 failed (ctrl+o to expand)

● Too noisy to be useful: most hits are ordinary English words, such as "value"
  and "image", which are avoided only as names for a concept. A targeted check
  for the synonyms that matter:

  Ran 1 shell command (ctrl+o to expand)

● Update(docs\glossary.md)
  ⎿  Added 1 line, removed 1 line
      481 
      482  **Code name:** review service and GUI review screen (proposed)
      483 
      484 -**Example:** A Reviewer opens a receipt flagged `arithmetic_fa
          -iled`, corrects one line amount, and confirms it.             
      484 +**Example:** A Reviewer opens a receipt with review reason `ar
          +ithmetic_failed`, corrects one line amount, and confirms it.  
      485 
      486  **Related:** [[Needs Review]], [[Review Queue]], [[Reviewer]],
            [[Correction]]
      487 

● The glossary is done. Committing it before moving to the domain model:

  Ran 1 shell command (ctrl+o to expand)

● Now the domain model. I'll check how Tevel's ledger ADR names the LedgerEntry
  fields, so the class diagram uses the same names:

  Ran 1 shell command (ctrl+o to expand)

● Now the domain-model edits: §1, the class diagram, the lifecycle text, the
  invariants, §8, §9 and §10.

● Bash(cd "c:/Users/shayh/Documents/Visual Studio Code/ReceiptLens"; python -I -
      docs/domain-model.md <<'EOF'
      import sys…)
  ⎿  1 file changed (binary, mode only, too large, or hidden by a Read
     rule)
     docs\domain-model.md

● The "Voided Line Items are in the model" paragraph ended up in the middle of
  the §8 list. Moving it below the list:
● Bash(cd "c:/Users/shayh/Documents/Visual Studio Code/ReceiptLens"; python -I -
      docs/domain-model.md <<'EOF'
      import sys…)
  ⎿  Updated docs\domain-model.md +2 -2
      189  - **Taxes per line** and tax rates. Only the receipt-level tax
            Amount is kept.
      190  - **Splitting a Receipt across Expense Categories.** One categ
           ory per Receipt (group decision 2026-12-05).
      191  - **A third posting outcome** (Provisionally Posted). A Receip
           t is either Auto-posted or Needs Review (group decision 2026-1
           2-05).
      192 -                                                              
      193 -Voided Line Items and Sub-items are **in** the model: they are
          - extracted as Line Items with flags, kept as evidence, and the
          - Subtotal Rule leaves out the voided ones (OpenSpec EXT-01, VA
          -L-11).                                                        
      192  - **Multi-currency conversion.** Every Amount keeps its own cu
           rrency. Nothing is converted between currencies.
      193  - **Budgets, approvals and reimbursement.**
      194 
      195 +Voided Line Items and Sub-items are **in** the model: they are
          + extracted as Line Items with flags, kept as evidence, and the
          + Subtotal Rule leaves out the voided ones (OpenSpec EXT-01, VA
          +L-11).                                                        
      196 +                                                              
      197  ## 9. Open questions
      198 
      199  | ID | Question | Proposed answer | Decided in |

● Now §9 (marking what was decided) and §10 (the new measurement and what the
  failures mean):

● Bash(cd "c:/Users/shayh/Documents/Visual Studio Code/ReceiptLens"; python -I -
      docs/domain-model.md <<'EOF'
      import sys, re…)
  ⎿  Updated docs\domain-model.md +20 -7
      198 
      199  | ID | Question | Proposed answer | Decided in |
      200  | --- | --- | --- | --- |
      201 -| Q1 | How should discounts and tax-inclusive prices be handle
          -d? | Add an optional `discount` Amount and subtract it. Also a
          -ccept receipts whose line prices already include tax and servi
          -ce (Σ lines = subtotal + tax). Evidence in §10: 8 of 66 correc
          -tly labelled receipts with a subtotal fail INV-1 only because 
          -of tax-inclusive prices, and 6 of 100 have a discount. Void li
          -nes: none in the dev split. | OpenSpec [#1](https://github.com
          -/tevel-schlez/ReceiptLens/issues/1) |                         
      202 -| Q2 | Is equality exact, or is a tolerance allowed for roundi
          -ng? | Allow a tolerance of 1 (rupiah) in the arithmetic rules.
          - Amounts like `Rp 5272.73` exist, and a tolerance of 1 adds 2 
          -passing receipts over exact equality (§10). Amounts themselves
          - stay integers. | OpenSpec [#1](https://github.com/tevel-schle
          -z/ReceiptLens/issues/1) |                                     
      201 +| Q1 | How should discounts and tax-inclusive prices be handle
          +d? | **Decided:** the ADR 2 rules. A receipt-level discount is
          + subtracted in the Total Rule and a line discount in the Line 
          +Rule. Other Charge and Printed Rounding are added. One of four
          + Tax Treatments must satisfy the Subtotal and Total Rules toge
          +ther. Priced Sub-items count in the line sum and Voided Line I
          +tems do not. | Group decision 2026-12-05; [ADR 2](adr/m1-decis
          +ions.md), OpenSpec VAL-08 to VAL-13 |                         
      202 +| Q2 | Is equality exact, or is a tolerance allowed for roundi
          +ng? | **Decided:** exact (Tolerance 0). Measured in §10: a Tol
          +erance of 1 passes 92 instead of 90 of 100 correct receipts. T
          +he 2 extra are receipts that split a tax-inclusive price and r
          +ound without printing a rounding line. The group judged that 2
          + receipts in review cost less than letting every 1-rupiah misr
          +ead through. Amounts stay integers. | Group decision 2026-12-0
          +5; OpenSpec VAL-09 |                                          
      203  | Q3 | What is the Repair Limit? | **Decided:** each Receipt h
           as exactly one shared Repair Limit. Every Repair Attempt, and
           every Blind Extraction if Blind Extraction is adopted, consume
           s one call from it. The first Extraction is outside it, and jo
           b redelivery does not reset it. There is no separate limit for
            Blind Extractions. **Open:** the value (proposed default 4, t
           o be measured on `dev`), whether to adopt Blind Extraction (AD
           R 3), and if so the rule for switching from Blind Extractions
           to Repair Attempts. | [Async ADR](adr/asynchronous-receipt-pro
           cessing.md) §6 and [proposed defaults](adr/asynchronous-receip
           t-processing.md#proposed-defaults) |
      204  | Q4 | Should duplicates be detected by a hash of the image by
           tes or a hash of the extracted Fields? | **Decided:** image by
           tes (SHA-256), as in the project brief. It only catches re-upl
           oads of the same file. A Duplicate goes straight to `needs_rev
           iew` and is not processed. Matching different photos of one re
           ceipt is deferred. | [Async ADR](adr/asynchronous-receipt-proc
           essing.md) §2 |
      205 -| Q5 | Which date does the monthly export use when a receipt h
          -as no date? | `receipt_date` if present, else `posted_at` | Op
          -enSpec [#1](https://github.com/tevel-schlez/ReceiptLens/issues
          -/1) |                                                         
      206 -| Q6 | What is the closed list of Expense Categories? | A shor
          -t closed list, including `other`. It is labelled by the team (
          -team-labelled dimension). | OpenSpec [#1](https://github.com/t
          -evel-schlez/ReceiptLens/issues/1) |                           
      207 -| Q7 | What if the receipt prints no subtotal? | Use Σ line am
          -ounts as the subtotal. 33 of 100 dev receipts have no subtotal
          -, and 32 of those satisfy Σ lines + tax + service = total. Und
          -er the brief's rules, all 33 would always Need Review. | OpenS
          -pec [#1](https://github.com/tevel-schlez/ReceiptLens/issues/1)
          - |                                                            
      205 +| Q5 | Which date does the monthly export use when a receipt h
          +as no date? | Proposed in ADR 4: none. The posting is **Undate
          +d**; monthly exports leave it out and report the number and to
          +tal of Undated postings, so a Reviewer can add the date. `post
          +ed_at` is not used, because it would put an expense in the wro
          +ng month. | [ADR 4](adr/m1-decisions.md), OpenSpec LED-11 |   
      206 +| Q6 | What is the closed list of Expense Categories? | **Deci
          +ded:** one Expense Category per Receipt, never split. **Open:*
          +* the list itself: a short closed list, including `other`, lab
          +elled by the team. | Group decision 2026-12-05 (one per Receip
          +t); list: OpenSpec [#1](https://github.com/tevel-schlez/Receip
          +tLens/issues/1) |                                             
      207 +| Q7 | What if the receipt prints no subtotal? | **Decided:** 
          +the Subtotal Rule gives `not_applicable` and the Total Rule us
          +es Σ line amounts, adding only what the line prices do not inc
          +lude. 33 of 100 dev receipts have no subtotal. Under the brief
          +'s rules all 33 would always Need Review. | Group decision 202
          +6-12-05; OpenSpec VAL-11, VAL-12 |                            
      208 
      209  ## 10. Evidence from CORD v2 dev labels
      210 
     ...
      216  | Proposed (Q1 + Q7), exact | 88 | 9 | 3 |
      217  | Proposed (Q1 + Q7), tolerance 1 (Q2) | 90 | 7 | 3 |
      218  | Proposed (Q1 + Q7), tolerance 100 | 91 | 6 | 3 |
      219 +| **Adopted: ADR 2 rules (VAL-08 to VAL-13), exact** | **90** 
          +| **8** | **2** |                                             
      220 +| ADR 2 rules, tolerance 1 | 92 | 6 | 2 |                     
      221 
      220 -"Not checkable" means no `total_price` or a line without a pri
          -ce (3 receipts). These would Need Review with `missing_total`.
      222 +"Not checkable" means no `total_price` (2 receipts), or for th
          +e older variants also a line without a price (1 more). Receipt
          +s with no total would Need Review with `missing_total`.       
      223 +                                                              
      224 +The ADR 2 rows were measured on 2026-12-05 (OpenSpec task 1.1 
          +input). The 8 receipts that fail the adopted rules, all correc
          +tly labelled:                                                 
      225 +                                                              
      226 +| Receipts | Why they fail | What it means |                  
      227 +| --- | --- | --- |                                           
      228 +| 2 | The shop split a tax-inclusive price and rounded: 18,181
          + + 1,818 = 19,999, total 20,000; or lines 41,363 vs subtotal 4
          +1,364. No rounding line is printed. | The only ones a Toleranc
          +e of 1 would pass (Q2). |                                     
      229 +| 2 | A line discount is printed *after* the line amount (`3 x
          + 6,500 = 19,500`, then `-7,800`), so the subtotal is lower tha
          +n the line sum. | The Line Rule and Subtotal Rule (VAL-10, VAL
          +-11) assume the line amount is after its discount. Reported to
          + the OpenSpec owner ([#1](https://github.com/tevel-schlez/Rece
          +iptLens/issues/1)). |                                         
      230 +| 1 | A Sub-item repeats its parent's price (`LEMONADE 26,000`
          + with sub-item `26,000`), so the line sum counts it twice. | "
          +Priced Sub-items count" (VAL-11) needs a rule for a repeated p
          +rice. Reported to [#1](https://github.com/tevel-schlez/Receipt
          +Lens/issues/1). |                                             
      231 +| 1 | Tax and a rounding of +25 are labelled only as CORD `etc
          +`, which the script does not read. | A CORD labelling gap, not
          + a rule problem. |                                            
      232 +| 1 | The only line prints a unit price but no line amount. | 
          +Not Printed line amount counts as 0 (VAL-08), so the Subtotal 
          +Rule fails. A CORD labelling gap. |                           
      233 +| 1 | Subtotal 27,272 + tax 2,700 = 29,972, total 30,000. | Th
          +e receipt itself does not add up. Needs Review is correct. |  
      234 
      235  Other facts found in the same labels:
      236 
     … +5 lines (ctrl+o to expand)

● The Q2 row gives a reason for the group's choice that I made up. I'll replace
  it with the reason ADR 2 actually records:

  Ran 1 shell command (ctrl+o to expand)

● Bash(cd "c:/Users/shayh/Documents/Visual Studio Code/ReceiptLens"; python -I -
      docs/domain-model.md <<'EOF'
      import sys…)
  ⎿  Updated docs\domain-model.md +1 -1
      199  | ID | Question | Proposed answer | Decided in |
      200  | --- | --- | --- | --- |
      201  | Q1 | How should discounts and tax-inclusive prices be handle
           d? | **Decided:** the ADR 2 rules. A receipt-level discount is
            subtracted in the Total Rule and a line discount in the Line
           Rule. Other Charge and Printed Rounding are added. One of four
            Tax Treatments must satisfy the Subtotal and Total Rules toge
           ther. Priced Sub-items count in the line sum and Voided Line I
           tems do not. | Group decision 2026-12-05; [ADR 2](adr/m1-decis
           ions.md), OpenSpec VAL-08 to VAL-13 |
      202 -| Q2 | Is equality exact, or is a tolerance allowed for roundi
          -ng? | **Decided:** exact (Tolerance 0). Measured in §10: a Tol
          -erance of 1 passes 92 instead of 90 of 100 correct receipts. T
          -he 2 extra are receipts that split a tax-inclusive price and r
          -ound without printing a rounding line. The group judged that 2
          - receipts in review cost less than letting every 1-rupiah misr
          -ead through. Amounts stay integers. | Group decision 2026-12-0
          -5; OpenSpec VAL-09 |                                          
      202 +| Q2 | Is equality exact, or is a tolerance allowed for roundi
          +ng? | **Decided:** exact (Tolerance 0). Measured in §10: a Tol
          +erance of 1 passes 92 instead of 90 of 100 correct receipts. T
          +he 2 extra are receipts that split a tax-inclusive price and r
          +ound without printing a rounding line. ADR 2's reason for exac
          +t: every relaxation also lets more wrong Extractions pass. A T
          +olerance of 1 would also accept a misread digit in the last pl
          +ace. Amounts stay integers. | Group decision 2026-12-05; OpenS
          +pec VAL-09 |                                                  
      203  | Q3 | What is the Repair Limit? | **Decided:** each Receipt h
           as exactly one shared Repair Limit. Every Repair Attempt, and
           every Blind Extraction if Blind Extraction is adopted, consume
           s one call from it. The first Extraction is outside it, and jo
           b redelivery does not reset it. There is no separate limit for
            Blind Extractions. **Open:** the value (proposed default 4, t
           o be measured on `dev`), whether to adopt Blind Extraction (AD
           R 3), and if so the rule for switching from Blind Extractions
           to Repair Attempts. | [Async ADR](adr/asynchronous-receipt-pro
           cessing.md) §6 and [proposed defaults](adr/asynchronous-receip
           t-processing.md#proposed-defaults) |
      204  | Q4 | Should duplicates be detected by a hash of the image by
           tes or a hash of the extracted Fields? | **Decided:** image by
           tes (SHA-256), as in the project brief. It only catches re-upl
           oads of the same file. A Duplicate goes straight to `needs_rev
           iew` and is not processed. Matching different photos of one re
           ceipt is deferred. | [Async ADR](adr/asynchronous-receipt-proc
           essing.md) §2 |
      205  | Q5 | Which date does the monthly export use when a receipt h
           as no date? | Proposed in ADR 4: none. The posting is **Undate
           d**; monthly exports leave it out and report the number and to
           tal of Undated postings, so a Reviewer can add the date. `post
           ed_at` is not used, because it would put an expense in the wro
           ng month. | [ADR 4](adr/m1-decisions.md), OpenSpec LED-11 |

● Committing the domain model, then recording this session's agent mistakes in
  the improvement log:

  Ran 1 shell command (ctrl+o to expand)

● Update(docs\improvement-log.md)
  ⎿  Added 10 lines
      33 
      34  ## Entries
      35 
      36 +### E4 — Requirement IDs and a group rationale written from mem
         +ory                                                            
      37 +                                                               
      38 +- **Date**: 2026-12-05                                         
      39 +- **Author**: Shay Hahiashvili (Claude Code session, #3)       
      40 +- **What happened**: While adding glossary entries, the agent c
         +ited OpenSpec IDs it had not looked up. `Currency Marker` cited
         + VAL-06 (date normalisation; the right one is VAL-03), `Fallbac
         +k` cited CAT-05 (the categorizer's fallback to `uncategorized`,
         + a different concept) and `First Extraction` cited REP-01 (the 
         +right one is REP-02). It also wrote a reason for the group's "e
         +xact comparison" decision that nobody had given.               
      41 +- **Class**: `context` — the IDs and the reasoning were in file
         +s the agent had not opened yet. It filled the gap with plausibl
         +e text.                                                        
      42 +- **Evidence**: [history/](../history/) session export of 2026-
         +12-05; corrected before commit 8c5f686 (glossary) and in the do
         +main-model commit                                              
      43 +- **What we did about it**: listed every `### Requirement:` hea
         +ding of the cited specs and checked each citation; replaced the
         + invented reason with the one ADR 2 states.                    
      44 +- **Did it work?**: yes. No wrong ID was committed. Lesson: loo
         +k up every requirement ID and every "the group decided because…
         +" before writing it.                                           
      45 +                                                               
      46  ### E3 — Untracked file silently not moved
      47 
      48  - **Date**: 2026-12-02

● Now the journal. I'll read its template and the latest entry first:

  Ran 1 shell command (ctrl+o to expand)

● I'll take today's session times from the transcript timestamps rather than
  guess them:

  Ran 1 shell command (ctrl+o to expand)

● Transcript times are UTC, which makes the Israel times 12:10–13:40 on 12-03
  and one continuous session from 15:17 on 12-05. I'm writing the three entries
  now. · summary

  Ran 2 shell commands (ctrl+o to expand)

● The log appends entries oldest-first despite the template's "newest on top"
  note, so I'm placing the two 12-03 entries after the existing one and today's
  at the end. · summary

● Bash(cd "c:/Users/shayh/Documents/Visual Studio Code/ReceiptLens"; python -I -
      docs/journal.md <<'EOF'
      import sys…)
  ⎿  1 file changed (binary, mode only, too large, or hidden by a Read
     rule)
     docs\journal.md

● Every requirement ID in the blocker line was already checked against the spec
  headings above. Committing:

  Ran 1 shell command (ctrl+o to expand)

● The pending-journal memory is now done, so I'll replace it with what's still
  open:

  Ran 1 shell command, wrote 1 memory (ctrl+o to expand)

● The follow-up branch 3-m1-glossary-domain-model-follow-up is ready, with 5
  commits on top of the current main. It isn't pushed yet and has no PR.

  What's in it
  1. Session export: history/2026-12-03-shay-roni-conflicts.md is committed.
  2. Rounding measurement: I tested Roni's arithmetic rules on the 100 CORD dev
     receipts. 90 pass with exact matching and 92 with a tolerance of 1. The 2
     extra are shops that rounded without printing a rounding line. This backs
     the group's choice of exact matching, and it answers Roni's task 1.1.
  3. Glossary (glossary.md (docs/glossary.md)):
     - Auto-posted is now one list, AP-1 to AP-8, and every condition must hold.
       Each condition shows the review reason used when it fails.
     - Needs Review has the full list of review reasons.
     - Roni's rule terms are marked Decided.
     - Provisionally Posted, Category Allocation and Uncategorized are marked
       Not adopted. I kept those entries so nobody reuses the words with another
       meaning.
     - I added 14 new terms. The list is alphabetical and every term link
       resolves.
  4. Domain model (domain-model.md (docs/domain-model.md)):
     - Roni's rules replace the brief's two arithmetic rules.
     - The class diagram has the missing fields.
     - Every receipt now ends Auto-posted or Needs Review.
     - The contradiction about voided lines is fixed.
     - Q1, Q2, Q6 and Q7 are marked decided.
     - §10 explains why each of the 8 failing receipts fails.
  5. Journal: the 12-03 meeting (12:11–12:45), the 12-03 review session
     (12:45–13:40) and today's session (15:17–17:30). I took the solo-session
     times from the chat timestamps. Improvement log E4 records that I cited
     requirement IDs from memory; I caught them before committing.

  Please confirm one thing with the group. With only two outcomes, I sent
  receipts whose repair is confirmed by only one rule (one_rule) or that changed
  several amounts (several_fields) to Needs Review, with reason
  repaired_amount. A repair that two rules confirm can still be Auto-posted.
  That keeps the repair loop measurable. This is my reading of "every rule must
  pass"; nobody decided it explicitly.

  Teammates' files that now disagree with the decisions (I didn't edit them):
  - Roni: his specs still describe Provisionally Posted and Category Allocations
    (POL-02, POL-06, POL-09, LED-03, LED-07, LED-13, CAT-05).
  - Roni, two problems the measurement found in his rules:
    - A line discount printed after the line amount fails 2 correct receipts.
    - A sub-item that repeats its parent's price is counted twice (1 receipt).
  - Tevel: her ledger ADR still mentions category allocations.
  - Tzohar: verifiability.md needs claims for AP-6 to AP-8.

  Should I push and open the PR? Before that, please run /export and save the
  chat as history/2026-12-05-shay-followup.md, since the journal already links
  that file.

  I didn't re-render the Mermaid diagrams or run openspec validate. The
  "Decided" statuses rely on the decisions you passed on from the team chat; I
  haven't seen that chat myself.

> keep in mind your notes we need to address them with the group, but also i
  wnated to ask how many categories we have currently and is there one
  needs-review list?

● I'll check what Roni proposed for the category list before answering:

  Ran 1 shell command (ctrl+o to expand)

● Noted. The group items are saved in memory for the next session: the
  repaired_amount interpretation, Roni's specs, Tevel's ADR and Tzohar's AP-6 to
  AP-8.

  Categories: none are final yet. In the glossary and domain model, the decision
  is only "one category per Receipt". The list itself is still open (Q6). The
  only concrete proposal is Roni's ADR 8 (and spec CAT-01), which has 10
  categories:

  meals, drinks, groceries, household, health_personal, office, electronics,
  clothing, transport, other

  Roni marked drinks as unsure.

  Two things to raise with the group about this list:
  1. It was designed for categorising each Line Item. ADR 8 says "the list
     describes products". Now that a Receipt gets one category, a mixed
     supermarket receipt has to pick one. Roni's CAT-06 rule (change drinks to
     meals when the same receipt has a meal) only makes sense per line, so it
     can probably be dropped.
  2. My glossary example uses food_and_drink, which Roni's list doesn't have.
     One of his CAT-01 scenarios actually rejects it as invalid model output.
     Once the list is agreed, I'll change the example to meals. I can also
     change it now if you'd like.

  Needs Review: yes, there is one list.
  - One Review Queue: every Receipt with status needs_review, oldest first.
    There's no separate queue per problem, and nothing is posted while it waits.
  - One list of reasons, in the Needs Review entry of the glossary. A Receipt
    carries every reason that applies to it, not just the first. There are 16
    reason codes:

  | Where it comes from    | Reasons

      |
  |------------------------|----------------------------------------------------
  ------------------------------------------------------------------------------
  -----|
  | Extraction (AP-1)      | extraction_failed, schema_invalid

      |
  | Total (AP-2)           | missing_total

      |
  | Arithmetic (AP-3)      | arithmetic_failed, arithmetic_uncheckable,
  unreadable_line_amount, line_rule_failed
              |
  | Duplicate (AP-4)       | duplicate

      |
  | Category (AP-5)        | no_category

      |
  | Currency (AP-6)        | currency_conflict, inconsistent_separators

      |
  | Range (AP-7)           | total_out_of_range

      |
  | Repair (AP-8)          | risky_repair, repaired_amount

      |
  | Outside the conditions | processing_failed (processing crashed every time),
  missing_date (added only when the Receipt is already in review for another
  reason) |

  repaired_amount is the reason that rests on my interpretation, so the group's
  answer could change or remove it.

> im talking about the recipt categories like those who need review with issues
  and such, did we define them?

● Yes, we defined them. In our glossary that idea is called the Review Reason. A
  Receipt with problems gets status needs_review, plus one stored reason for
  each problem it has. If several problems apply, it carries all of them.

  Receipts are sorted at two levels.

  1. Receipt Status. Every Receipt has exactly one of these 5:

  ┌──────────────┬──────────────────────────────────────────────────┐
  │    Status    │                     Meaning                      │
  ├──────────────┼──────────────────────────────────────────────────┤
  │ received     │ Still being processed                            │
  ├──────────────┼──────────────────────────────────────────────────┤
  │ auto_posted  │ Every condition passed, and the system posted it │
  ├──────────────┼──────────────────────────────────────────────────┤
  │ needs_review │ Something failed, so it waits for a Reviewer     │
  ├──────────────┼──────────────────────────────────────────────────┤
  │ posted       │ A Reviewer confirmed it                          │
  ├──────────────┼──────────────────────────────────────────────────┤
  │ rejected     │ A Reviewer rejected it                           │
  └──────────────┴──────────────────────────────────────────────────┘

  2. Review Reasons, only for needs_review receipts. They fall into 8 groups,
  one for each Auto-posted condition, plus 2 reasons outside the conditions:

  ┌───────────────┬─────────────────────────────────────────────────────────┐
  │     Group     │              What's wrong with the receipt              │
  ├───────────────┼─────────────────────────────────────────────────────────┤
  │ Extraction    │ The model failed or returned malformed output           │
  │ (AP-1)        │                                                         │
  ├───────────────┼─────────────────────────────────────────────────────────┤
  │ Total (AP-2)  │ No readable total                                       │
  ├───────────────┼─────────────────────────────────────────────────────────┤
  │ Arithmetic    │ The numbers don't add up, can't be checked, or a line   │
  │ (AP-3)        │ amount is unreadable                                    │
  ├───────────────┼─────────────────────────────────────────────────────────┤
  │ Duplicate     │ The same image was uploaded before                      │
  │ (AP-4)        │                                                         │
  ├───────────────┼─────────────────────────────────────────────────────────┤
  │ Category      │ No valid Expense Category                               │
  │ (AP-5)        │                                                         │
  ├───────────────┼─────────────────────────────────────────────────────────┤
  │ Currency      │ Mixed currencies, or separators used inconsistently     │
  │ (AP-6)        │                                                         │
  ├───────────────┼─────────────────────────────────────────────────────────┤
  │ Range (AP-7)  │ The total is too low or too high to be believable       │
  ├───────────────┼─────────────────────────────────────────────────────────┤
  │ Repair (AP-8) │ The repair changed something risky or weakly confirmed  │
  ├───────────────┼─────────────────────────────────────────────────────────┤
  │ Outside the   │ Processing crashed every time (processing_failed), or   │
  │ conditions    │ the date is missing (missing_date, added only when the  │
  │               │ receipt is already in review)                           │
  └───────────────┴─────────────────────────────────────────────────────────┘

  The 16 individual codes are in the Needs Review entry of the glossary.

  Not defined yet:
  - The group names. I made up the labels in the left column just now; they
    aren't in the glossary. If we want "Arithmetic", "Currency" and so on as
    official names, for example to filter the Review Queue by group, that needs
    a glossary entry. The project rules say not to invent a synonym such as
    "issue type".
  - Priority. Nothing says which receipts a Reviewer should handle first. The
    queue is simply oldest first.

  Both could go on the list for the group if you think they're needed. For M1,
  the reasons alone are enough: each one maps to one failed condition, so they
  can be checked and counted.

> what i asked the groupe:
   הזמ ץוח ,תונטק תורעה המכ םע review םג םכל יתמשר ,םכלש PRsה לע יתרבעש ןכדעמ
  .םכלש םיקלחה תא גזמל רשפא

   ןכדעאו ילש קלחה תא ךישמאש ינפל םירבד המכ יבגל הטלחה לבקנש ךירצ ינא ףסונב
  :ותוא

   םוכסהש הלבקל ישילש סוטטס ףיסוהל רשפא - םימוכסב לוגיעו ״תינמז םשרנ״ סוטטס )1
   ישרפה יבגל המ םג ?ישונא םרוג תקידבל תרבוע ןיידע לבא ,תמשרנ איהשו רדתסמ הלש
  ?תקיודמ המאתה שורדל וא לוגיע רשפאל ,םוכסב לוגיע
   דעב ינא( ?טירפ / הרוש לכל תדרפנ הירוגטק וא הלבק לכל תחא הירוגטק -תוירוגטק )2
  )הלבק לכל תחא
  ?הקידבל ךרוצ ןיא יכ שדחמ רידגהל םירשאמ - ״תיטמוטוא םשרנ״ תרדגה )3
   תא ךורעל וא ,)לבת לש ADRב ומכ( השדח ףיסוהל וא לטבל - המשרנש הלבק ןוקית )4
  ?תמייקה
  ?)unreadable( ״אירק אל״ ךרע אצומ אל לדומהש בצמל אורקל - baseline-ב רסח ךרע )5
  .glossaryב דחא טפשמ קר תונשל הז
     answers:

  roni:

   וראשיו ירמגל הז תא וליפי אל לכה ךסה לע תועיפשמ אלש תונטק תויעבש ןויערה .1
   .תויוטש היהי אלש ידכ האלעה םוסחל תויניצר תויעב תאז תמועו יטירק אל רות ןיעמב
  .םכתיא ינא םיבשוחש המ
  םיכסמ .2
  ?אל וישכע םושרש המ לודגב הז .3

  aviel:

   אל זא תולבק קיפסמ שיו לאכימ לש notesב בותכש המ הז ,םייתניב םיסוטטס 2 100% .1
   רובעל ץאלק יצח הלבקל תתל ךירצ
   הירוגטק לשמל( תוגזוממ שארמ ןהש תוירוגטק םע דובעל וליפא הלחתהב יתבשח ינא .2
   )הניגו תיב - ןהיתש ןיב תגזממש תחא הירוגטקו ,הניג לש תחא הירוגטק ,תיב לש תחא
   יביטקייבוא ןחבמ יפ לע הלבק לכל תחא הירוגטק ,וישכע יטירק יל הארנ אל תמאב לבא
  קיפסמ )merchantה לש םשה ,הובג יכה האצוה םוכס( והשלכ

● The answers match what's on the branch, with three small gaps.

  1. Status and rounding: decided, and the branch already follows it. Aviel says
  two statuses, following the lecturer's notes. Roni says he'll go with the
  group. That's what we have: a receipt is either Auto-posted or Needs Review.

  Roni's worry about small problems blocking a receipt still deserves a reply.
  The "small" problems in our list are:
  - a line where quantity × price doesn't match (line_rule_failed)
  - inconsistent separators
  - a repair confirmed by only one rule (repaired_amount)

  Under two statuses these go to the same Review Queue. They don't get a
  separate status. We could later show them as low priority in the queue, sorted
  by reason. That gives Roni his "non-critical queue" without a third status.
  It ties to your earlier question: grouping or priority isn't defined yet, and
  this is where it would come from.

  Gap: neither of them answered the rounding half of question 1. The docs on the
  branch say "exact, decided by the group". If the group never explicitly
  agreed, I should change that to "proposed: exact, measured 90 vs 92". Which is
  it?

  2. Category: decided, one per Receipt. Both agree. Aviel's point is useful: a
  mixed receipt needs an objective rule. His two examples:
  - Highest-spending item: works if "largest share of the spending" is the rule
    the team uses when labelling, and the rule the model is told to follow. It
    needs no per-line categories in the system.
  - Merchant name: won't work for evaluation. CORD has no merchant labels.

  I suggest adding one sentence to the Expense Category entry: "A mixed receipt
  gets the category of the largest share of its spending." Without that rule,
  team labels on mixed receipts will disagree, and category precision can't be
  measured fairly. Should I add it?

  3. Auto-posted: decided. Roni is right that it's essentially what's written
  now. The original 5 conditions became 8 with his additions.

  4 and 5: no answers in this paste. From earlier, 4 was already aligned with
  Tevel's ADR, and 5 was accepted. Both are on the branch.

  Name check: today's journal entry and the Next tasks list the #4 owner as
  "Tzohar". Tevel's 12-02 journal entry calls the verifiability owner "Aviel".
  If that's the same person, which name should the journal use?

  Still open for the group:
  - the repaired_amount interpretation, which nobody addressed in these answers
  - the rounding confirmation
  - Roni's specs and Tevel's ADR (still describing Provisionally Posted and
    category allocations)
  - the AP-6 to AP-8 claims for #4

> we use the exact rule, one category per receipt, we already agreed on it.
  what i didnt understand is the number of queues we have?

● Exactly one, the Review Queue. Exact matching and one category per Receipt are
  already recorded as decided on the branch, so nothing there changes.

  The queue holds every Receipt with status needs_review, oldest first, whatever
  the problem. That includes:
  - arithmetic failures
  - Duplicates
  - receipts whose processing crashed (processing_failed)
  - receipts with no category
  - every other review reason

  Nothing else waits in a queue. An Auto-posted receipt is in the Ledger and in
  no queue.

  The confusion comes from Roni's original proposal, which had two kinds of
  waiting receipts:

  ┌───────────────────────────────────────────┬─────────────────────────────┐
  │       Roni's proposal (not adopted)       │      What we have now       │
  ├───────────────────────────────────────────┼─────────────────────────────┤
  │ Needs Review: not posted, in the queue    │ Needs Review: not posted,   │
  │                                           │ in the queue                │
  ├───────────────────────────────────────────┼─────────────────────────────┤
  │ Provisionally Posted: already posted, and │ (dropped)                   │
  │  also in the queue                        │                             │
  └───────────────────────────────────────────┴─────────────────────────────┘

  That's what Roni meant by a "non-critical queue". Since the group chose two
  statuses, that second kind no longer exists. What remains is one queue of
  unposted receipts.

  Receipts in the queue differ only by their review reasons. A Reviewer can see
  or filter by reason, such as duplicate or arithmetic_failed, but they are all
  in the same queue.

> so one queue it is i understand right?

  also right now what we need from the group to handle all their changes and
  make our part correct and work with the rest of the spec? glossay and domian
  model included

● Yes, one queue.

  Here's what we need from each person so their parts match our glossary and
  domain model.

  Roni (#1, specs): most of the work is here.
  1. Remove Provisionally Posted from POL-02, POL-06, POL-09, LED-03 and LED-13,
     and mark ADR 2 as decided (two statuses, exact matching).
  2. Remove per-line categories: Category Allocations (LED-07), uncategorized
     (CAT-01, CAT-05) and the drinks→meals rule (CAT-06). Mark ADR 1 and ADR 8
     as not adopted, or rewrite ADR 8 for one category per Receipt.
  3. Agree to one point: POL-06 had sent one_rule/several_fields repairs to
     Provisionally Posted. I sent them to Needs Review with reason
     repaired_amount. A repair confirmed by two rules can still be Auto-posted.
  4. Decide the two problems the CORD measurement found in his rules:
     - A line discount printed after the line amount: VAL-10/VAL-11 fail 2
       correct receipts.
     - A sub-item that repeats its parent's price gets counted twice (1
       receipt).
  5. Settle the category list (ADR 8: 10 categories, drinks unsure). Then I'll
     replace the food_and_drink example with a real value from the list.
  6. Tell us if he renumbers any requirement. The glossary cites about 20 of his
     IDs.

  Tevel (#2, ADRs):
  1. Event-Sourced Ledger ADR: remove the Category Allocation references. That's
     rows 1 and 8 of its conflict table, the "same total and allocations" line,
     the Auto-post Precision sentence, and the groceries 100.00 split in the
     example.
  2. ADR statuses: if the ledger ADR or the extractor ADR becomes Accepted, tell
     us, because the glossary currently cites them as "Proposed".
  3. Submission branch: include our follow-up PR in M1.

  Aviel/Tzohar (#4, verifiability.md):
  1. One verifiable claim per condition, AP-1 to AP-8. Their #4 file is still
     empty, and the deadline is 12-08.
  2. Auto-post Precision means total + category, with no allocations.
  3. Use our §10 measurement as the upper bound: 90/100 receipts can be
     Auto-posted even with perfect reading.
  4. Their correct name for the journal.

  Everyone:
  - Review and approve our follow-up PR before 12-08.
  - Not urgent: these glossary entries are still marked "Proposed": Agent,
    Proposed Correction (ADR 5), Blind Extraction, Candidate Value (ADR 3),
    Undated (ADR 4), Baseline. That's fine for M1 unless the group decides them.

  Our part, after Roni updates his specs: one more pass comparing his specs with
  the glossary and domain model for leftover terms, then a small PR if needed.
  Until then, our side matches the decisions.

  I can write this as a short Hebrew message for the group chat if that helps.

> they need to update their braches or we just need their answers to continue
  to fix our part?
● Mostly just answers. Our part is done except for a few small answers. The file
  changes are their own work, and they don't block us.

  From them, only answers:

  ┌────────────────────────────────────────────┬────────────────────────────┐
  │                  Question                  │ What changes in our files  │
  ├────────────────────────────────────────────┼────────────────────────────┤
  │                                            │ If not, one row in AP-8    │
  │ Is the repaired_amount rule OK?            │ and one row in the reason  │
  │                                            │ table                      │
  ├────────────────────────────────────────────┼────────────────────────────┤
  │ Line discount after the line amount, and   │ One sentence each in Line  │
  │ the repeated sub-item price: how should    │ Rule and Subtotal Rule     │
  │ the rules handle them?                     │                            │
  ├────────────────────────────────────────────┼────────────────────────────┤
  │ The final category list                    │ Only the food_and_drink    │
  │                                            │ example                    │
  └────────────────────────────────────────────┴────────────────────────────┘

  None of these stops us from opening the PR now. If an answer changes
  something, it's a small edit on the same PR or a later one.

  What they must change themselves: Roni's specs still say Provisionally Posted
  and per-line categories. Tevel's ledger ADR still mentions category
  allocations. Aviel/Tzohar's verifiability file is empty. Each of them fixes
  that on their own branch and opens their own PR into main. It isn't our job,
  and we don't wait for it.

  Why they still need to do it: until they do, M1 contradicts itself. Our
  glossary says two statuses and one category per Receipt, while Roni's specs
  say otherwise. The lecturer will see both, so it has to be fixed before 12-08.

  So the order is:
  1. Push our branch and open the PR now, if you OK it.
  2. Send the group the 3 questions plus "please update your files to match the
     decisions".
  3. When their PRs are merged, I do one final pass comparing their files with
     ours.

> i see, can you then write me a short explaination for each thing we need to
  settle? make sure to be precise and understanable of what is the issue, note
  only things that now contredict our spec and things we need to finish our
  followup

● Written for: the team (Roni, Tevel, Aviel/Tzohar), to paste into the group
  chat.

  ---

  Follow-up to our decisions (two statuses, exact matching, one category per
  Receipt)

  The glossary and domain model on branch 3-m1-glossary-domain-model-follow-up
  now follow these decisions. Below are the places where other files still
  contradict them, and the questions I need answered to finish.

  A. Questions I need answered

  1. Repairs confirmed by only one rule (Roni).
     - Before: POL-06 sent a repair classified one_rule or several_fields to
       Provisionally Posted, which no longer exists.
     - What I wrote: such a Receipt Needs Review, with reason repaired_amount. A
       repair that two rules confirm (two_rules) can still be Auto-posted, so
       we can still measure whether the repair loop helps.
     - Question: OK?
  2. A line discount printed after the line amount (Roni).
     - Example: a CORD receipt prints 3 x 6,500 = 19,500, then -7,800 as a
       discount, and the subtotal is 11,700.
     - Problem: VAL-10 assumes the printed line amount already has the discount
       taken off, and VAL-11 adds line amounts without subtracting line
       discounts. So this correct receipt fails, and so does one more like it (2
       of 100).
     - Question: should the rules also accept "line amount before discount", so
       the Subtotal Rule adds line amount − line discount? Or do we accept that
       these go to review?
  3. A sub-item that repeats its parent's price (Roni).
     - Example: LEMONADE 26,000 with a sub-item that also says 26,000. VAL-11
       counts priced sub-items, so the line sum becomes 52,000 against a
       subtotal of 26,000. 1 of 100 receipts.
     - Question: add a rule for this, or accept that such receipts go to review?
       I suggest accepting review. It's rare, and a rule for it could hide real
       errors.
  4. The category list (Roni, ADR 8).
     - Problem: ADR 8 was written for one category per line ("the list describes
       products"). The 10 categories (meals, drinks, groceries …, with drinks
       still unsure) need confirming for one category per Receipt.
     - Mixed receipts: a mixed receipt needs a fixed rule, such as "the category
       with the largest share of the spending". Otherwise our own labels will
       disagree with each other.
     - Why I need it: the glossary example uses food_and_drink, which isn't in
       the list.

  B. Places that now contradict the decisions (each owner fixes these in their
  own files)

  5. Roni, OpenSpec specs: Provisionally Posted still appears. POL-02, POL-06,
     POL-09, LED-03 and LED-13 still describe a third status. The POL-06
     conditions should become Needs Review reasons; the full list is in the
     glossary's Needs Review entry. Also, ADR 2 and VAL-09 are still marked
     "Open decision".
  6. Roni, OpenSpec specs: categories per line still appear.
     - LED-07: Category Allocations.
     - CAT-01 and CAT-05: uncategorized per Line Item. With one category per
       Receipt, a failure is simply no_category, so the Receipt Needs Review.
     - CAT-06: drinks→meals per line.
     - ADR 1 and ADR 8 should be marked not adopted or rewritten.
  7. Tevel, Event-Sourced Ledger ADR: category allocations still appear. These
     places should change to one expense_category per posting:
     - conflict-table rows 1 and 8
     - "same total and allocations" for a reversal
     - the Auto-post Precision sentence ("line amounts used in the Category
       Allocations"). Precision is now total + category.
     - the example split groceries 100.00

  Answers to 1–4 let me finish the glossary and domain model. Points 5–7 have to
  be fixed before the 12-08 submission, or the lecturer will see M1 contradict
  itself.

  ---

  Should I translate it to Hebrew, like the previous messages?

> translate to hebrew, make it shorter so it wont be too much to read

● Written for: the team group chat, in Hebrew. I cut it to the essentials.

  ---

  )הלבקל תחא הירוגטק ,תקיודמ המאתה ,םיסוטטס 2( תוטלחהל ךשמה

   ךירצ ינאש תולאש המכ וראשנ .תוטלחהה יפל domain model-הו glossary-ה תא יתנכדע
  .תוטלחהה תא םירתוס ןיידעש םכלצא תומוקמ המכו ,םייסל ידכ

  :)ינורל רקיעב( תולאש

  1.  הקידבל רובעת וזכ הלבק ,"תינמז םשרנ" םוקמב :רשאמ דחא ללכ קרש ןוקית
     (repaired_amount). תיטמוטוא םשריהל לוכי ןיידע םירשאמ םיללכ ינשש ןוקית.
     ?לבוקמ
  2.  ,7,800- וירחאו x 6,500 = 19,500 3 לשמל :הרושה םוכס ירחא תספדומש החנה
     ףיסוהל .)100 ךותמ תולבק 2( הז לע םילשכנ ונלש םיללכה .11,700 אוה subtotal-הו
     ?הקידבל ורבעי טושפ הלאכ תולבקש וא ,ללכ הזל
  3.  םוכסה זא ,26,000 בוש ויתחתו LEMONADE 26,000 :טירפה ריחמ לע רזוחש טירפ-תת
      אלו הקידבל ורבעי הלאכ תולבקש עיצמ ינא .)100 ךותמ תחא הלבק( םיימעפ רפסנ
     .ללכ ףיסוהל
  4.  התוא רשאל ךירצ .הרוש לכל הירוגטקל הבתכנ המישרה :)ADR 8( תוירוגטקה תמישר
      אצוה הילעש הירוגטקה יפל לשמל ,תברועמ הלבקל ללכ עובקלו ,הלבקל תחא הירוגטקל
     .ףסכ הברה יכה

  :םכלצא ןכדעל ךירצש המ

  5. :ינור
     - .POL-02, POL-06, POL-09, LED-03, LED-13-מ "תינמז םשרנ" תא דירוהל
     - .LED-07, CAT-01, CAT-05, CAT-06 :הרוש לכל תוירוגטקה תא דירוהל
     - .טלחומכ ADR 2 תא ןמסל
  6. ריאשהלו Category Allocations-ל תויוסחייתהה תא דירוהל Ledger-ה לש ADR-ב :לבת
     .םושיר לכל תחא הירוגטק

  .12/08-ב השגהה ינפל ןקתל ךירצ 6–5 תא .ילש קלחה תא םייסל ידכ ךירצ ינא 4–1 תא

  ---

  I dropped the requirement-by-requirement details from point 6 and the long
  explanations. If Tevel needs the exact list of places, it's in the English
  version above.

> adding Roni's addressed answers:

   םיבשוחש המ .דוקה לש הצירל רוזעת עצמאב הבכש ןייעמש בשוח טושפ הבבס יתניחבמ.1
  םכתיא ינא
   עורג יכה הרקמ לבא ,sub totalל עצמאב תוחנה םע דדומתהל תלוכי ףיסוהל רשפא .2
  הקידבל רובעי
   ריבעהל הווש הזכ הרקמ ?הרזומ תוליפכ הלא תרזוח הריפס אל הז הנווכה ,הבבס .3
  .שרופמב וילא ןנוכתהל הביס ןיא והזו הקידבל
  ןכדעא הבבס .4

  so he agrees with our decisions, Tevel said she wont be avaiable so we should
  update her part where it needs to be changed (as we said before). Roni will
  open a separte PR after ours and will address his required changes to align
  with us. Sounds good?

● Yes, that plan works. Roni's answers settle all four questions:
  1. repaired_amount stays as written.
  2. Line discounts: worst case the receipt goes to review. Whether to handle
     them is a change in his own rules (VAL-10/VAL-11), so it goes in his PR.
  3. A repeated sub-item price goes to review, with no special rule.
  4. He'll update the category list himself.

  The only change on our side is in domain-model §10: rows 2 and 3 currently say
  "reported to #1", and they should now record his answers.

  I'll make that change and update Tevel's ADR now, as local commits only.
  First, finding every allocation reference in her ADR:

  Ran 1 shell command (ctrl+o to expand)

● About 14 places. Before rewriting them, I'll read the table and §2 around
  them:

  Read 1 file (ctrl+o to expand)

● Her ADR still says Provisionally Posted in several places, which contradicts
  the decision, so I'm fixing those mentions and changing only the sentences the
  decisions affect. · summary

● Bash(cd "c:/Users/shayh/Documents/Visual Studio Code/ReceiptLens"; python -I -
      docs/adr/event-sourced-ledger.md <<'EOF'
      import sys…)
  ⎿  Updated docs\adr\event-sourced-ledger.md +16 -21
      34  - **OpenSpec:**
      35    - LED-05 lists what a posting records.
      36    - LED-08 keeps the full history.
      37 -  - LED-09 appends a reversal and a new posting only when a Cor
         -rection changes the total, currency, receipt date, a category o
         -r a Category Allocation.                                       
      37 +  - LED-09 appends a reversal and a new posting only when a Cor
         +rection changes the total, currency, receipt date or Expense Ca
         +tegory (Category Allocations were dropped by the group decision
         + 2026-12-05).                                                  
      38    - LED-10 allows a reversal only as part of a Correction or a
          Reviewer's rejection.
      39    - LED-11 builds monthly reports from active postings by recei
          pt date; LED-14 reproduces an export from its recorded Ledger p
          osition.
      40 -  - REV-03 records Corrections; REV-05 posts a confirmed Receip
         -t; REV-06 rejects a Provisionally Posted Receipt with a reversa
         -l and no new posting.                                          
      40 +  - REV-03 records Corrections; REV-05 posts a confirmed Receip
         +t. (REV-06, rejecting a Provisionally Posted Receipt, no longer
         + applies: Provisionally Posted was not adopted, group decision 
         +2026-12-05.)                                                   
      41  - **Async ADR (Accepted), §4:** the final write of automatic pr
          ocessing is one database transaction that updates the job with
          the claim guard, updates the Receipt Status with `WHERE status
          = 'received'`, and appends the posting.
      42  - **ADR 12 (Pending):** the preliminary specs follow the team d
          ocuments (reversal and new posting). Roni's leaning, an `EntryA
          mended` event, is kept as the alternative.
      43 
     ...
      45 
      46  | # | Where | What it says | What OpenSpec says | Resolution in
           this change |
      47  | --- | --- | --- | --- | --- |
      48 -| 1 | glossary.md, **Correction** | "If the Receipt is already 
         -posted, the Correction causes a reversal Ledger Entry and a new
         - posting Ledger Entry." Read literally: every Correction. | LED
         --09: only a Correction that changes the total, currency, receip
         -t date, a category or a Category Allocation. A quantity Correct
         -ion appends no Ledger Entry. | **Aligned** to LED-09. Under bot
         -h ADR 12 options a Correction that changes nothing the posting 
         -records has nothing to reverse or amend, so the answer does not
         - depend on ADR 12. |                                           
      48 +| 1 | glossary.md, **Correction** | "If the Receipt is already 
         +posted, the Correction causes a reversal Ledger Entry and a new
         + posting Ledger Entry." Read literally: every Correction. | LED
         +-09: only a Correction that changes the total, currency, receip
         +t date or Expense Category. A quantity Correction appends no Le
         +dger Entry. | **Aligned** to LED-09. Under both ADR 12 options 
         +a Correction that changes nothing the posting records has nothi
         +ng to reverse or amend, so the answer does not depend on ADR 12
         +. |                                                            
      49  | 2 | domain-model.md §3, lifecycle | `auto_posted --> auto_pos
          ted : Correction (reversal + new posting)`, and the same for `p
          osted`. | LED-09, as above. | **Aligned:** the arrows say "Corr
          ection that changes the posting". |
      50  | 3 | domain-model.md §2, note under the class diagram | "A Cor
          rection made on an already-posted receipt produces up to two Le
          dger Entries." The diagram allows one Correction per Ledger Ent
          ry. | LED-09; and one Reviewer command may hold several Correct
          ions (§4). | **Aligned:** the note states when it is two and wh
          en none; the multiplicity allows several Corrections to cause o
          ne pair. |
      51  | 4 | domain-model.md §3, last paragraph | "The Correction itse
          lf is the evidence that the automatic posting was wrong, which
          is how auto-post precision can be counted from the Ledger." | A
           quantity Correction does not change the posting. The glossary
          defines Auto-post Precision against labels, not against the Led
          ger. | **Aligned:** a replacement posting is audit evidence tha
          t posted content changed; Auto-post Precision follows its gloss
          ary definition. |
      52  | 5 | m1-decisions.md, ADR 12 | "The glossary can be read as re
          quiring a reversal and posting for every Correction on a posted
           Receipt, so this needs confirming." | LED-09. | **Aligned:** A
          DR 12 links this ADR and records that the glossary now matches
          LED-09. The mechanism stays open. |
      53  | 6 | LED-09 and design.md | The reversal and new posting form
          "one atomic write", but the Correction itself and the Receipt's
           Fields are not named in it. | — | **Aligned:** LED-09 names ev
          ery write that commits together (§4). |
      54 -| 7 | domain-model.md INV-9 and glossary **Receipt Status** | O
         -nly `auto_posted` and `posted` have a posting. | LED-03, REV-06
         -: `provisionally_posted` also has one. | **Not changed:** depen
         -ds on ADR 2 (Provisionally Posted), a group decision. Already t
         -racked as task 1.3. |                                          
      55 -| 8 | domain-model.md §2, `LedgerEntry.expense_category` and IN
         -V-5 ("same amount") | One category per posting. | LED-07, LED-1
         -0: Category Allocations, and a reversal copies them. | **Not ch
         -anged:** depends on ADR 1 (Category Allocations). This ADR work
         -s with either. |                                               
      54 +| 7 | domain-model.md INV-9 and glossary **Receipt Status** | O
         +nly `auto_posted` and `posted` have a posting. | LED-03, REV-06
         +: `provisionally_posted` also has one. | **Resolved:** Provisio
         +nally Posted was not adopted (group decision 2026-12-05). Only 
         +`auto_posted` and `posted` have a posting. |                   
      55 +| 8 | domain-model.md §2, `LedgerEntry.expense_category` and IN
         +V-5 ("same amount") | One category per posting. | LED-07, LED-1
         +0: Category Allocations, and a reversal copies them. | **Resolv
         +ed:** one Expense Category per Receipt (group decision 2026-12-
         +05). A posting has one `expense_category`. |                   
      56  | 9 | glossary.md, **Correction** "Avoid" list | Lists "amendme
          nt". | — | **Not a conflict:** in ADR 12, "amendment" names a L
          edger mechanism, not a synonym for Correction. Noted so the ter
          m does not leak into specs. |
      57 
      58  ## Decision
     ...
      70  | `receipt_id` | yes | yes, same as the posting it reverses |
      71  | `total`, `currency` | The Receipt's printed or corrected tota
          l (LED-05) | Same as the posting it reverses (INV-5) |
      72  | `receipt_date` | If any; otherwise Undated (ADR 4) | Same as
          the posting it reverses |
      73 -| Category Allocations | One or more, adding up to the total (L
         -ED-07). With one category per Receipt, exactly one. | A copy of
         - the reversed posting's allocations (LED-10) |                 
      73 +| `expense_category` | The Receipt's one Expense Category | Sam
         +e as the posting it reverses |                                 
      74  | `posted_at`, actor, interface | `system` or the Reviewer (LED
          -05) | The Reviewer |
      75  | `cause` | `automatic_posting`, `confirmation` or `correction`
           | `correction` or `rejection` |
      76  | `reverses_entry_id` | — | **Required:** the posting it cancel
          s |
      77  | `replaces_entry_id` | Only for a replacement posting: the pos
          ting it replaces | — |
      78  | `command_id` | The Reviewer command that caused it, if any (§
          4) | The Reviewer command that caused it |
      79 
     … +56 lines (ctrl+o to expand)

● Two more Provisionally Posted mentions are left, at lines 196 and 205. Reading
  the context around them:

  Read 1 file (ctrl+o to expand)

● With Provisionally Posted gone, nothing is left to reject after posting. Row
  196 can go, and the §7 standalone-reversal column needs a note that it doesn't
  apply in M1:

● Bash(cd "c:/Users/shayh/Documents/Visual Studio Code/ReceiptLens"; python -I -
      docs/adr/event-sourced-ledger.md <<'EOF'
      import sys…)
  ⎿  Updated docs\adr\event-sourced-ledger.md +1 -2
      193  | The Reviewer's client sends the same command again after a l
           ost reply | Step 1 finds `command_id` and returns the stored o
           utcome. Nothing is written. | One Correction and one pair of e
           ntries, however often it is sent. |
      194  | The database transaction failed, and the Reviewer sends the
           command again | Nothing from the first try was committed, so t
           he command runs normally. | No half-written Correction exists
           to repeat. |
      195  | Two Reviewers correct the same Receipt from the same version
            | The second waits for the Receipt row lock. After the first
           commits, the second finds a different version, is rolled back
           and gets a conflict error. It reloads, sees the new value, and
            can make its Correction against it. | Each Correction's `old_
           value` is the value the Reviewer saw; the second reversal of t
           he same posting never happens. |
      196 -| A Correction and a rejection race on a Provisionally Posted 
          -Receipt | Same as above: whichever commits second fails its gu
          -ard. | The Receipt never ends `rejected` with an active postin
          -g, or with a replacement posting after its rejection. |       
      196  | A Reviewer confirms a Receipt that Needs Review twice, from
           two windows | The second finds `version` changed and `active_p
           osting_id` set, and is rolled back. | One posting. |
      197  | Automatic posting runs again (LED-04) or a job is redelivere
           d | The Async ADR's final write matches no row once the Receip
           t has left `received`, so the database transaction is rolled b
           ack. A Reviewer cannot act on a `received` Receipt (INV-6), so
            the two never race. | Unchanged from the Async ADR. |
      198  | A bug skips a guard | The unique `reverses_entry_id`, or the
            check at commit, rolls the database transaction back. | Secon
           d line of defence. |
     ...
      201 
      202  | | Reversal with replacement | Standalone reversal |
      203  | --- | --- | --- |
      205 -| When | A Correction changes what the active posting records 
          -(LED-09) | A Reviewer rejects a Provisionally Posted Receipt (
          -REV-06). *Depends on ADR 2.* |                                
      204 +| When | A Correction changes what the active posting records 
          +(LED-09) | None in M1. It was for rejecting a Provisionally Po
          +sted Receipt (REV-06), which was not adopted (group decision 2
          +026-12-05). Whether a Reviewer may reject a posted Receipt is 
          +Open Question 2. |                                            
      205  | Entries | Reversal and replacement posting | Reversal only |
      206  | Status | Unchanged | `rejected` |
      207  | Active posting after | The replacement | None |

● The remaining mentions are deliberate: they record the decision and link to
  the ADRs. Now §10 of the domain model, recording Roni's answers:

● Bash(cd "c:/Users/shayh/Documents/Visual Studio Code/ReceiptLens"; python -I -
      docs/domain-model.md <<'EOF'
      import sys…)
  ⎿  Updated docs\domain-model.md +2 -2
      226  | Receipts | Why they fail | What it means |
      227  | --- | --- | --- |
      228  | 2 | The shop split a tax-inclusive price and rounded: 18,181
            + 1,818 = 19,999, total 20,000; or lines 41,363 vs subtotal 4
           1,364. No rounding line is printed. | The only ones a Toleranc
           e of 1 would pass (Q2). |
      229 -| 2 | A line discount is printed *after* the line amount (`3 x
          - 6,500 = 19,500`, then `-7,800`), so the subtotal is lower tha
          -n the line sum. | The Line Rule and Subtotal Rule (VAL-10, VAL
          --11) assume the line amount is after its discount. Reported to
          - the OpenSpec owner ([#1](https://github.com/tevel-schlez/Rece
          -iptLens/issues/1)). |                                         
      230 -| 1 | A Sub-item repeats its parent's price (`LEMONADE 26,000`
          - with sub-item `26,000`), so the line sum counts it twice. | "
          -Priced Sub-items count" (VAL-11) needs a rule for a repeated p
          -rice. Reported to [#1](https://github.com/tevel-schlez/Receipt
          -Lens/issues/1). |                                             
      229 +| 2 | A line discount is printed *after* the line amount (`3 x
          + 6,500 = 19,500`, then `-7,800`), so the subtotal is lower tha
          +n the line sum. | The Line Rule and Subtotal Rule (VAL-10, VAL
          +-11) assume the line amount is after its discount. Agreed with
          + the OpenSpec owner ([#1](https://github.com/tevel-schlez/Rece
          +iptLens/issues/1)) on 2026-12-05: the rules may be extended to
          + handle it; until then such a receipt Needs Review. |         
      230 +| 1 | A Sub-item repeats its parent's price (`LEMONADE 26,000`
          + with sub-item `26,000`), so the line sum counts it twice. | A
          +n odd duplicate, not a real extra charge. Agreed with [#1](htt
          +ps://github.com/tevel-schlez/ReceiptLens/issues/1) on 2026-12-
          +05: no special rule; such a receipt Needs Review. |           
      231  | 1 | Tax and a rounding of +25 are labelled only as CORD `etc
           `, which the script does not read. | A CORD labelling gap, not
            a rule problem. |
      232  | 1 | The only line prints a unit price but no line amount. |
           Not Printed line amount counts as 0 (VAL-08), so the Subtotal
           Rule fails. A CORD labelling gap. |
      233  | 1 | Subtotal 27,272 + tax 2,700 = 29,972, total 30,000. | Th
           e receipt itself does not add up. Needs Review is correct. |

● The journal entry for today still lists the ADR fix as Tevel's task. Updating
  it to match:

● Bash(cd "c:/Users/shayh/Documents/Visual Studio Code/ReceiptLens"; python -I -
      docs/journal.md <<'EOF'
      import sys…)
  ⎿  Updated docs\journal.md +6 -4
      652  - [x] Glossary: AP-1 to AP-8, full review-reason table, decide
           d / not adopted statuses, 14 new terms (commit 8c5f686).
      653  - [x] Domain model: ADR 2 rules as INV-1/INV-2, class diagram
           fields, two outcomes, voided items and sub-items, Q1/Q2/Q6/Q7
           decided (commit d4c6b5a).
      654  - [x] Improvement log E4: requirement IDs cited from memory, c
           aught before commit.
      655 +- [x] Roni answered the follow-up questions: `repaired_amount`
          + accepted; line discounts after the line amount and repeated s
          +ub-item prices go to review; he updates the category list. Rec
          +orded in domain-model.md §10.                                 
      656 +- [x] [Event-Sourced Ledger ADR](adr/event-sourced-ledger.md) 
          +aligned with the decisions (no Category Allocations, no Provis
          +ionally Posted), because Tevel is unavailable (commit 8047d02)
          +.                                                             
      657  - [ ] Open the follow-up PR — not done: waiting for Shay's OK
           to push.
      658 
      659  #### Blockers / Decisions
     ...
      662  - Decision (group): one Expense Category per Receipt; Category
            Allocations and Uncategorized are not adopted.
      663  - Decision (group): exact comparison (Tolerance 0, VAL-09). Th
           e measurement shows a tolerance of 1 would add 2 of 100 receip
           ts.
      664  - Decision (group): a Baseline miss on a declared Field is Unr
           eadable.
      663 -- Interpretation to confirm with the group: under two outcomes
          -, a repair classified `one_rule` or `several_fields` (Provisio
          -nally Posted in POL-06) Needs Review with `repaired_amount`; `
          -two_rules` and `non_posted_field` repairs can still be Auto-po
          -sted, so the hook stays measurable.                           
      664 -- Blocker: the OpenSpec specs still describe Provisionally Pos
          -ted and Category Allocations (POL-02, POL-06, POL-09, LED-03, 
          -LED-07, LED-13, CAT-05) and VAL-09 is still "Open decision". T
          -he [Event-Sourced Ledger ADR](adr/event-sourced-ledger.md) als
          -o mentions allocations.                                       
      665 +- Decision (Roni agreed): under two outcomes, a repair classif
          +ied `one_rule` or `several_fields` (Provisionally Posted in PO
          +L-06) Needs Review with `repaired_amount`; `two_rules` and `no
          +n_posted_field` repairs can still be Auto-posted, so the hook 
          +stays measurable.                                             
      666 +- Blocker: the OpenSpec specs still describe Provisionally Pos
          +ted and per-line categories (POL-02, POL-06, POL-09, LED-03, L
          +ED-07, LED-13, CAT-01, CAT-05, CAT-06) and VAL-09 is still "Op
          +en decision". Roni fixes them in a separate PR after ours.    
      667  - Finding for #1: VAL-10/VAL-11 miss line discounts printed af
           ter the line amount (2 CORD receipts), and a sub-item that rep
           eats its parent's price is counted twice (1 receipt).
      668 
      669  #### Next
     ...
      671  | Task | Owner | Target date |
      672  | --- | --- | --- |
      673  | Push the follow-up branch and open the PR | Shay Hahiashvili
            | 2026-12-06 |
      672 -| Align the specs with the decisions; close task 1.1 with the 
          -§10 numbers; decide the line-discount and sub-item findings | 
          -Roni Ostrovsky | 2026-12-07 |                                 
      673 -| Remove Category Allocations from the Event-Sourced Ledger AD
          -R | Tevel Schlezinger | 2026-12-07 |                          
      674 +| Separate PR: align the specs with the decisions and the cate
          +gory list; close task 1.1 with the §10 numbers | Roni Ostrovsk
          +y | 2026-12-07 |                                              
      675 +| Check the specs against the glossary after Roni's PR | Shay 
          +Hahiashvili | 2026-12-07 |                                    
      676  | Map AP-1 to AP-8 to verifiable claims in `docs/verifiability
           .md` | Tzohar | 2026-12-07 |
      677 
      678  Session export: `history/2026-12-05-shay-followup.md`

  Ran 1 shell command (ctrl+o to expand)

● Yes, that plan works. Roni's answers settled all the open questions, and I've
  finished our side, including Tevel's ADR, as 2 more local commits (not
  pushed).

  Tevel's ADR (event-sourced-ledger.md (docs/adr/event-sourced-ledger.md)): I
  changed only what the decisions affect.
  - Categories: each posting now has one expense_category, with no Category
    Allocations.
  - Provisionally Posted removed:
    - the two writer rows for it
    - the race row
    - the standalone-reversal case, which is now "none in M1"
    - the two open questions about allocations and Provisionally Posted
  - Her actual proposal, reversal plus replacement, is untouched and stays
    "Proposed". The commit message says she was unavailable and the team asked
    us to make the change. You may want to tell her when she's back.

  Domain model §10 now records Roni's answers: line discounts printed after the
  line amount, and repeated sub-item prices, both go to review.

  Journal: today's entry now records Roni's answers and the ADR change. Its Next
  table drops Tevel's task, and adds Roni's separate PR plus my check of his
  specs against the glossary afterwards.

  The branch now has 7 commits on top of main. Next:
  1. Run /export and save it as history/2026-12-05-shay-followup.md. I'll commit
     it.
  2. Tell me to push, and I'll open the PR.
  3. Ask Roni to start his PR from main after ours is merged. If he branches
     earlier, his glossary edits will conflict with ours.

  I didn't re-check line references elsewhere in Tevel's ADR after removing
  rows. Only her own open questions were renumbered, and the reference I added
  ("Open Question 2") points to the right one. The journal still calls the #4
  owner "Tzohar" while Tevel's entry says "Aviel"; tell me which name is right
  and I'll fix it.

> <ide_opened_file>The user opened the file c:\Users\shayh\Documents\Visual
  Studio Code\ReceiptLens\2026-12-05-182633-this-session-is-being-continued-fro
  m-a-previous-c.txt in the IDE. This may or may not be related to the current
  task.</ide_opened_file>

> Did we do everything we wanted including glossary and domain model
  adjustments? for now anthing else needs changes (other then Roni's part which
  he will address)?

  also give me the export command to run

● I'll check the whole repo, outside Roni's files, for anything that still
  contradicts the decisions:

  Ran 1 shell command (ctrl+o to expand)

● One leftover is in Tevel's other ADR. Also, git status doesn't show the export
  file you opened, so I'll check whether git is ignoring it:

  Ran 1 shell command (ctrl+o to expand)

● Bash(cd "c:/Users/shayh/Documents/Visual Studio Code/ReceiptLens"; python -I -
      docs/adr/shared-extractor-interface.md <<'EOF'
      import sys…)
  ⎿  Updated docs\adr\shared-extractor-interface.md +1 -1
      346  5. **Blind Extraction with a deterministic extractor.** If Bli
           nd Extraction is adopted, should it run when the configured ex
           tractor is the Baseline? It would return the same output every
            time and still consume the Repair Limit.
      347  6. **The Baseline as fallback, and fallback during repair.** E
           XT-04 allows a configured fallback after errors and timeouts.
           Should the Baseline be allowed as the fallback of the first Ex
           traction, and is any fallback used for repair calls? A Receipt
            would then mix extractors with different declared Fields (ADR
            9).
      348  7. **Unchanged open decisions.** Whether to adopt Blind Extrac
           tion (ADR 3), the rule for switching from Blind Extractions to
            Repair Attempts, and the Repair Limit value (ADR 10). Provide
           r, model and fallback choice (ADR 9).
      349 -8. **A receipt that prints no Line Items** (ADR 1, ADR 2). Thi
          -s ADR represents it as `line_items` Not Printed with no items.
          - How the rules and Category Allocations treat it is decided th
          -ere.                                                          
      349 +8. **A receipt that prints no Line Items** (ADR 2). This ADR r
          +epresents it as `line_items` Not Printed with no items. How th
          +e rules treat it is decided there. (Category Allocations, ADR 
          +1, were not adopted: group decision 2026-12-05.)              
      350 
      351  ## References
      352 

● Yes, everything we planned for our part is done. I found and fixed one more
  leftover just now: Tevel's other ADR, the Shared Extractor Interface, still
  mentioned Category Allocations in one open question. I removed it (commit
  6891d6e). Nothing else in the repo outside Roni's files contradicts the
  decisions.

  Done:
  - Glossary:
    - AP-1 to AP-8, with the full list of review reasons
    - one category per Receipt
    - Provisionally Posted, Category Allocation and Uncategorized marked Not
      adopted
    - Roni's rule terms marked Decided
    - Baseline misses count as Unreadable
    - 14 new terms
    - alphabetical order, and every term link resolves
  - Domain model:
    - Roni's rules replace the brief's two arithmetic rules
    - class diagram fields
    - two outcomes
    - voided items and sub-items
    - §9 decisions marked
    - §10 measurement with Roni's answers
  - Both of Tevel's ADRs now match the decisions.
  - Journal entries for 12-03 and 12-05, and improvement log E4.

  Only two small things are left, both waiting on Roni's PR:
  1. The glossary's category example food_and_drink, to be replaced once he
     finalises the list.
  2. One pass comparing his updated specs with the glossary.

  The export command:
  /export history/2026-12-05-shay-followup.md

  The file you have open, 2026-12-05-182633-…txt, isn't in the repo folder now.
  If you exported earlier, please run the command above at the very end so it
  captures the whole session. Then tell me, and I'll commit it, push the branch
  and open the PR.

  I haven't rendered the Mermaid diagrams after the field changes. GitHub will
  show it if one fails, so check the domain model once the PR is up.

> good, then please go a run over the whole spec and our parts (glossary and
  domain model) onces more so we close this PR cleanly. Also tell me how many
  terms we have in glossary

● I'll start with mechanical checks across all three: links, term links,
  requirement IDs, and INV/AP/Q references. Then I'll read the documents
  themselves.

  Ran 1 shell command (ctrl+o to expand)

● All links resolve and every cited requirement ID and INV/AP/Q reference is
  valid; the bold hits are just list labels. Next I'm checking which terms the
  specs use but the glossary doesn't define. · summary

  Ran 1 shell command (ctrl+o to expand)
● The specs only combine existing glossary terms; the one exception is
  Provisionally Posted, which Roni removes in his PR. Now reading the domain
  model through in full:

  Read 1 file (ctrl+o to expand)

● Three small precision problems turned up in the domain model: INV-1 lacks its
  subtotal condition, Q2 has an added sentence wrongly attributed to ADR 2, and
  Q3 doesn't use the glossary's "First Extraction" term. I'm fixing those, then
  reading the glossary. · summary

● Bash(cd "c:/Users/shayh/Documents/Visual Studio Code/ReceiptLens"; python -I -
      docs/domain-model.md <<'EOF'
      import sys…)
  ⎿  Updated docs\domain-model.md +3 -3
      143 
      144  | ID | Invariant | Where it is enforced |
      145  | --- | --- | --- |
      146 -| INV-1 | **Subtotal Rule:** Σ `line_amount` of the Line Items
          - (priced Sub-items included, Voided Line Items left out) = `su
          -btotal`, or `subtotal` + `tax`, or `subtotal` + `tax` + `servi
          -ce_charge` | Arithmetic Validation (deterministic) |          
      146 +| INV-1 | **Subtotal Rule** (when a subtotal is printed): Σ `l
          +ine_amount` of the Line Items (priced Sub-items included, Void
          +ed Line Items left out) = `subtotal`, or `subtotal` + `tax`, o
          +r `subtotal` + `tax` + `service_charge` | Arithmetic Validatio
          +n (deterministic) |                                           
      147  | INV-2 | **Total Rule:** `subtotal` − `discount` + `service_c
           harge` + `other_charge` + `printed_rounding` + `tax` (unless a
           lready included) = `total`. With no subtotal, the line sum is
           used. A Not Printed discount, tax, charge or rounding counts a
           s 0. One **Tax Treatment** must satisfy INV-1 and INV-2 togeth
           er. | Arithmetic Validation (deterministic) |
      148  | INV-3 | A Receipt is `auto_posted` only if every condition A
           P-1 to AP-8 in the **Auto-posted** glossary entry holds | Post
           ing service (deterministic) |
      149  | INV-4 | A Ledger Entry is never updated or deleted. Changes
           are new entries. | Ledger persistence (append-only) |
     ...
      199  | ID | Question | Proposed answer | Decided in |
      200  | --- | --- | --- | --- |
      201  | Q1 | How should discounts and tax-inclusive prices be handle
           d? | **Decided:** the ADR 2 rules. A receipt-level discount is
            subtracted in the Total Rule and a line discount in the Line
           Rule. Other Charge and Printed Rounding are added. One of four
            Tax Treatments must satisfy the Subtotal and Total Rules toge
           ther. Priced Sub-items count in the line sum and Voided Line I
           tems do not. | Group decision 2026-12-05; [ADR 2](adr/m1-decis
           ions.md), OpenSpec VAL-08 to VAL-13 |
      202 -| Q2 | Is equality exact, or is a tolerance allowed for roundi
          -ng? | **Decided:** exact (Tolerance 0). Measured in §10: a Tol
          -erance of 1 passes 92 instead of 90 of 100 correct receipts. T
          -he 2 extra are receipts that split a tax-inclusive price and r
          -ound without printing a rounding line. ADR 2's reason for exac
          -t: every relaxation also lets more wrong Extractions pass. A T
          -olerance of 1 would also accept a misread digit in the last pl
          -ace. Amounts stay integers. | Group decision 2026-12-05; OpenS
          -pec VAL-09 |                                                  
      203 -| Q3 | What is the Repair Limit? | **Decided:** each Receipt h
          -as exactly one shared Repair Limit. Every Repair Attempt, and 
          -every Blind Extraction if Blind Extraction is adopted, consume
          -s one call from it. The first Extraction is outside it, and jo
          -b redelivery does not reset it. There is no separate limit for
          - Blind Extractions. **Open:** the value (proposed default 4, t
          -o be measured on `dev`), whether to adopt Blind Extraction (AD
          -R 3), and if so the rule for switching from Blind Extractions 
          -to Repair Attempts. | [Async ADR](adr/asynchronous-receipt-pro
          -cessing.md) §6 and [proposed defaults](adr/asynchronous-receip
          -t-processing.md#proposed-defaults) |                          
      202 +| Q2 | Is equality exact, or is a tolerance allowed for roundi
          +ng? | **Decided:** exact (Tolerance 0). Measured in §10: a Tol
          +erance of 1 passes 92 instead of 90 of 100 correct receipts. T
          +he 2 extra are receipts that split a tax-inclusive price and r
          +ound without printing a rounding line. ADR 2's reason for exac
          +t: every relaxation also lets more wrong Extractions pass. Amo
          +unts stay integers. | Group decision 2026-12-05; OpenSpec VAL-
          +09 |                                                          
      203 +| Q3 | What is the Repair Limit? | **Decided:** each Receipt h
          +as exactly one shared Repair Limit. Every Repair Attempt, and 
          +every Blind Extraction if Blind Extraction is adopted, consume
          +s one call from it. The First Extraction is outside it, and jo
          +b redelivery does not reset it. There is no separate limit for
          + Blind Extractions. **Open:** the value (proposed default 4, t
          +o be measured on `dev`), whether to adopt Blind Extraction (AD
          +R 3), and if so the rule for switching from Blind Extractions 
          +to Repair Attempts. | [Async ADR](adr/asynchronous-receipt-pro
          +cessing.md) §6 and [proposed defaults](adr/asynchronous-receip
          +t-processing.md#proposed-defaults) |                          
      204  | Q4 | Should duplicates be detected by a hash of the image by
           tes or a hash of the extracted Fields? | **Decided:** image by
           tes (SHA-256), as in the project brief. It only catches re-upl
           oads of the same file. A Duplicate goes straight to `needs_rev
           iew` and is not processed. Matching different photos of one re
           ceipt is deferred. | [Async ADR](adr/asynchronous-receipt-proc
           essing.md) §2 |
      205  | Q5 | Which date does the monthly export use when a receipt h
           as no date? | Proposed in ADR 4: none. The posting is **Undate
           d**; monthly exports leave it out and report the number and to
           tal of Undated postings, so a Reviewer can add the date. `post
           ed_at` is not used, because it would put an expense in the wro
           ng month. | [ADR 4](adr/m1-decisions.md), OpenSpec LED-11 |
      206  | Q6 | What is the closed list of Expense Categories? | **Deci
           ded:** one Expense Category per Receipt, never split. **Open:*
           * the list itself: a short closed list, including `other`, lab
           elled by the team. | Group decision 2026-12-05 (one per Receip
           t); list: OpenSpec [#1](https://github.com/tevel-schlez/Receip
           tLens/issues/1) |

  Read 1 file (ctrl+o to expand)

● Four problems remain: Auto-post Precision still cites the dropped ADR 1,
  Category Allocation keeps a "(proposed)" code name, and two lowercase "first
  Extraction" and "auto-post precision" slips need fixing. I'll correct all four
  in one pass at the end. · summary

  Read 1 file (ctrl+o to expand)

● AP-3 conflicts with the reasons table on arithmetic_failed, since that table
  only covers the Subtotal and Total Rules. The Ledger example also uses the
  wrong term, "non-reversed posting entries", and ignores Undated postings; I'll
  fix both next. · summary

  Read 1 file (ctrl+o to expand)

● I'm applying the batch of fixes to the doc: lowercase "first Extraction" in
  five places, the Repair Limit failure type, the not_applicable meaning, the
  three "(proposed)" code names, and the Sub-item review note. · summary

● Bash(cd "c:/Users/shayh/Documents/Visual Studio Code/ReceiptLens"; python -I -
      docs/glossary.md <<'EOF'
      import sys…)
  ⎿  Updated docs\glossary.md +17 -17
      180 
      181  **Related:** [[Auto-posted]], [[Auto-post Coverage]]
      182 
      183 -**Source / decision:** [ADR 1](adr/m1-decisions.md)           
      183 +**Source / decision:** proposed in [ADR 1](adr/m1-decisions.md
          +) with Category Allocations; changed to total + Expense Catego
          +ry after the group decision of 2026-12-05 (one category per Re
          +ceipt).                                                       
      184 
      185  ### Auto-posted
      186 
     ...
      190  | --- | --- | --- |
      191  | AP-1 | Extraction returned output, and that output passes sc
           hema validation. | `extraction_failed`, `schema_invalid` |
      192  | AP-2 | `total` is printed and read. | `missing_total` |
      193 -| AP-3 | Within the Repair Limit: the Total Rule gives `pass`;
          - the Subtotal Rule gives `pass` or `not_applicable`; the Line 
          -Rule does not give `fail`; no line amount is Unreadable or Not
          - Extracted. | `arithmetic_failed` (a rule gives `fail`), `arit
          -hmetic_uncheckable` (the Total or Subtotal Rule gives `uncheck
          -able`), `unreadable_line_amount`, `line_rule_failed` |        
      193 +| AP-3 | Within the Repair Limit: the Total Rule gives `pass`;
          + the Subtotal Rule gives `pass` or `not_applicable`; the Line 
          +Rule does not give `fail`; no line amount is Unreadable or Not
          + Extracted. | `arithmetic_failed` (the Subtotal or Total Rule 
          +gives `fail`), `arithmetic_uncheckable` (the Total or Subtotal
          + Rule gives `uncheckable`), `unreadable_line_amount`, `line_ru
          +le_failed` |                                                  
      194  | AP-4 | The Receipt is not a Duplicate. | `duplicate` (set at
            upload) |
      195  | AP-5 | `expense_category` is one value from the closed Expen
           se Category list. | `no_category` |
      196  | AP-6 | All Amounts have one currency, and the amount separat
           ors are used consistently. | `currency_conflict`, `inconsisten
           t_separators` |
     ...
      199 
      200  Merchant and date are **not** conditions. CORD v2 does not lab
           el them, so a requirement on them could not be measured. A Rec
           eipt with no valid date can be Auto-posted and its posting is
           Undated; `missing_date` is added as a review reason only when
           the Receipt Needs Review for another reason (OpenSpec POL-07).
      201 
      202 -**Not to be confused with:** *Posted* — a receipt that a Revie
          -wer confirmed during Human Review. Both create a Ledger Entry.
          - Only Auto-posted entries are counted when measuring auto-post
          - precision.                                                   
      202 +**Not to be confused with:** *Posted* — a receipt that a Revie
          +wer confirmed during Human Review. Both create a Ledger Entry.
          + Only Auto-posted Receipts are counted in Auto-post Precision.
      203 
      204  **Avoid:** auto-approved, accepted, validated, confirmed, veri
           fied
      205 
      206  **Code name:** `ReceiptStatus.AUTO_POSTED` (proposed)
      207 
      208 -**Example:** The first Extraction misreads the subtotal. A Rep
          -air Attempt changes only the subtotal, and the Subtotal and To
          -tal Rules now both pass (repair classified `two_rules`). The r
          -eceipt has a total in the Plausible Range, one currency, is ne
          -w, and is categorised `food_and_drink`. It is Auto-posted.    
      208 +**Example:** The First Extraction misreads the subtotal. A Rep
          +air Attempt changes only the subtotal, and the Subtotal and To
          +tal Rules now both pass (repair classified `two_rules`). The r
          +eceipt has a total in the Plausible Range, one currency, is ne
          +w, and is categorised `food_and_drink`. It is Auto-posted.    
      209 
      210  **Related:** [[Needs Review]], [[Posting]], [[Posting Policy]]
           , [[Receipt Status]], [[Repair Classification]], [[Review Reas
           on]]
      211 
     ...
      233 
      234  **Status:** Proposed, pending team decision.
      235 
      236 -**Definition:** An additional Extraction of the same image, ma
          -de after a rule fails, where the model is not told which rule 
          -failed or what it returned before. It uses the same extraction
          - request as the first Extraction: the image only. If enabled, 
          -each Blind Extraction consumes one attempt from the approved s
          -hared Repair Limit, also when it times out or fails schema val
          -idation. Whether to adopt Blind Extraction at all is still ope
          -n (ADR 3).                                                    
      236 +**Definition:** An additional Extraction of the same image, ma
          +de after a rule fails, where the model is not told which rule 
          +failed or what it returned before. It uses the same extraction
          + request as the First Extraction: the image only. If enabled, 
          +each Blind Extraction consumes one attempt from the approved s
          +hared Repair Limit, also when it times out or fails schema val
          +idation. Whether to adopt Blind Extraction at all is still ope
          +n (ADR 3).                                                    
      237 
      238  **Not to be confused with:** *Repair Attempt* — a Repair Attem
           pt tells the model which rule was violated. A Blind Extraction
            does not.
      239 
     ...
      251 
     … +95 lines (ctrl+o to expand)

● Re-running the link and order checks after the edits, then committing:

  Ran 2 shell commands (ctrl+o to expand)

● The review pass is done. The glossary and domain model are now consistent with
  each other and with the decisions. They match Roni's specs everywhere except
  the parts he'll change in his own PR. I fixed what I found in one more commit
  (5001598), so the branch now has 9 commits.

  Glossary terms: 68 in total. There are 63 entries plus 5 terms in the Receipt
  Amounts table (Subtotal, Tax, Service Charge, Total, Discount). One of the 63
  entries is the Receipt Amounts table itself, which leaves 62 term entries:

  ┌────────────────────────────────────────────────────────────────┬─────────┐
  │                             Status                             │ Entries │
  ├────────────────────────────────────────────────────────────────┼─────────┤
  │ Original entries with no status line (settled from the start)  │ 24      │
  ├────────────────────────────────────────────────────────────────┼─────────┤
  │ Decided by the group on 12-05                                  │ 18      │
  ├────────────────────────────────────────────────────────────────┼─────────┤
  │ Proposed: still Roni's open ADRs, such as Agent, Blind         │ 17      │
  │ Extraction and Undated                                         │         │
  ├────────────────────────────────────────────────────────────────┼─────────┤
  │ Not adopted: Provisionally Posted, Category Allocation,        │ 3       │
  │ Uncategorized                                                  │         │
  └────────────────────────────────────────────────────────────────┴─────────┘

  What the review found and fixed:
  - Two statements of one rule disagreed. AP-3, Repair Limit and the
    review-reason table described arithmetic_failed differently. Now all three
    say: arithmetic_failed for the Subtotal or Total Rule, and line_rule_failed
    for the Line Rule.
  - Rule Result's not_applicable contradicted Roni's VAL-08. It said "a value is
    Not Printed", but a Not Printed tax or discount counts as 0 rather than
    making the rule not apply.
  - INV-1 left out its condition: it applies only when a subtotal is printed.
  - Terms not used as terms: "first Extraction" (7 places), "active posting" and
    "auto-post precision" were in lowercase where the glossary defines the
    term.
  - The three Not-adopted entries still had "(proposed)" code names.
  - Auto-post Precision cited ADR 1 without saying it was changed.
  - Roni's answers on line discounts and sub-items are now in the Line Rule and
    Sub-item entries too, not only in §10.
  - Q2 in the domain model had a sentence I added myself that wasn't ADR 2's
    reasoning. I removed it.

  What the mechanical checks confirmed:
  - every link and anchor resolves
  - every term link points to a real entry (the only exceptions are the 2
    placeholders in the lecturer's template)
  - every cited requirement ID exists in the specs
  - every INV, AP and Q reference points to a real row
  - the entries are in alphabetical order
  - the specs use only glossary terms; the one exception is Provisionally
    Posted, which Roni removes in his PR

  Still open, as before: the food_and_drink example waits for Roni's category
  list.

  Next: run /export history/2026-12-05-shay-followup.md, then tell me and I'll
  commit it, push the branch and open the PR.

  I haven't rendered the two Mermaid diagrams. I also didn't re-read Roni's
  specs line by line for behaviour. My check was about terms and IDs, because
  the rest is his to change.

> Good, lets do one last check before we close the PR, then ill run the export
  command ok?

● Running the final checks:
  - the working tree is clean
  - the diff against main contains no secrets and no stray files
  - the measurement script still runs and gives the numbers in §10
  - the Mermaid diagrams render
  - the journal times are right

  Ran 1 shell command (ctrl+o to expand)

● The secret-scan hits are just the word "secret" in our chat text, not real
  keys. Next I'll check the committed chat export for personal details like your
  email address or local paths. · summary

  Ran 1 shell command (ctrl+o to expand)

● Nothing private is exposed beyond your Windows username in local paths, and
  the 12-02 export on main already has the same paths. I'm correcting today's
  journal end time to 18:35, since the session ended at 17:30 per the entry.
  · summary

● Bash(cd "c:/Users/shayh/Documents/Visual Studio Code/ReceiptLens"; date
      "+%H:%M"; python -I - docs/journal.md <<'EOF'
      import sys…)
  ⎿  Updated docs\journal.md +3 -1
      635  | --- | --- |
      636  | Date | 2026-12-05 |
      637  | Start | 15:17 |
      638 -| End | 17:30 |                                               
      638 +| End | 18:40 |                                               
      639  | Members | Shay Hahiashvili (Shayhha) (absent: Roni Ostrovsky
           , Tevel Schlezinger, Tzohar — individual session; group decisi
           ons taken in the team chat) |
      640  | Type | review / individual work session with Claude Code |
      641 
     ...
      654  - [x] Improvement log E4: requirement IDs cited from memory, c
           aught before commit.
      655  - [x] Roni answered the follow-up questions: `repaired_amount`
            accepted; line discounts after the line amount and repeated s
           ub-item prices go to review; he updates the category list. Rec
           orded in domain-model.md §10.
      656  - [x] [Event-Sourced Ledger ADR](adr/event-sourced-ledger.md)
           aligned with the decisions (no Category Allocations, no Provis
           ionally Posted), because Tevel is unavailable (commit 8047d02)
           .
      657 +- [x] Shared Extractor Interface ADR: dropped its one Category
          + Allocations reference (commit 6891d6e).                      
      658 +- [x] Final consistency pass on glossary and domain model: lin
          +ks, term links, requirement IDs, INV/AP/Q references, alphabet
          +ical order, avoided words (commit 5001598). Glossary: 63 entri
          +es plus 5 Receipt Amounts.                                    
      659  - [ ] Open the follow-up PR — not done: waiting for Shay's OK
           to push.
      660 
      661  #### Blockers / Decisions

● Everything checks out, so the branch is ready for the export.

  ┌───────────────┬─────────────────────────────────────────────────────────┐
  │     Check     │                         Result                          │
  ├───────────────┼─────────────────────────────────────────────────────────┤
  │ Working tree  │ Clean. 10 commits on top of main, 8 files changed       │
  ├───────────────┼─────────────────────────────────────────────────────────┤
  │               │ Only what we planned: glossary, domain model, the       │
  │ Files changed │ measurement script, journal, improvement log, Tevel's 2 │
  │               │  ADRs, and the 12-03 chat export                        │
  ├───────────────┼─────────────────────────────────────────────────────────┤
  │ Secrets       │ None. The scan hits are only the word "secret" in our   │
  │               │ chat text                                               │
  ├───────────────┼─────────────────────────────────────────────────────────┤
  │ Personal      │ No email address. The export shows your Windows         │
  │ details       │ username in local paths, the same as your 12-02 export  │
  │               │ already on main                                         │
  ├───────────────┼─────────────────────────────────────────────────────────┤
  │ Measurement   │ Re-run: the same numbers as domain-model §10 (90 exact, │
  │ script        │  92 with a tolerance of 1)                              │
  ├───────────────┼─────────────────────────────────────────────────────────┤
  │ Mermaid       │ Not checked: there's no Mermaid renderer on this        │
  │ diagrams      │ machine. Look at them on the PR page                    │
  └───────────────┴─────────────────────────────────────────────────────────┘

  I also updated today's journal entry. The end time is now 18:40, and it lists
  the last fixes and the term count.

  Go ahead and run:
  /export history/2026-12-05-shay-followup.md

  Then tell me. I'll commit the export, push the branch and open the PR into
  main. In the PR description I'll mention that Tevel's ADRs were changed with
  the team's agreement.

> <ide_opened_file>The user opened the file c:\Users\shayh\Documents\Visual
  Studio Code\ReceiptLens\history\2026-12-05-shay-followup.md in the IDE. This
  may or may not be related to the current task.</ide_opened_file>

> done, created new history md for our PR, we can commit i think

● I'll check the new export for personal details first, then commit it:

  Ran 2 shell commands (ctrl+o to expand)

● I committed the export (ef6dca7). It contains no email address and no keys.
  The working tree is clean, with 11 commits on
  3-m1-glossary-domain-model-follow-up, ready to push.

  You've said "commit", but not yet "push", so I'll wait. Once you say "push and
  open the PR", I'll push the branch and open a PR into main titled "M1 #3
  follow-up: glossary and domain model aligned with the 2026-12-05 decisions".
  The description will cover:
  - The decisions applied: two statuses with AP-1 to AP-8, one category per
    Receipt, exact matching.
  - The ADR 2 measurement: 90/100 pass exact, 92/100 with a tolerance of 1, with
    the reason for each failure.
  - The glossary changes: 14 new terms, plus the Decided and Not adopted
    statuses.
  - Tevel's two ADRs: changed with the team's agreement while she's unavailable.
    Only the parts the decisions affect, and her proposed design is unchanged.
  - Follow-up for Roni: his separate PR aligning the specs and the category
    list. After it, the food_and_drink example still needs replacing.

  This commit came after the journal entry was written, so the entry doesn't
  mention it. The entry already links the file, so I didn't add anything.

> yes open and push the PR I'll let the group review it and then they'll merge
  it

  Ran 3 shell commands (ctrl+o to expand)

● I pushed the branch and opened the PR:
  https://github.com/tevel-schlez/ReceiptLens/pull/8

  The description covers:
  - the decisions applied
  - the measurement results
  - the 14 new terms
  - a note that Tevel's ADRs were changed with the team's agreement, touching
    only what the decisions affect
  - what's left for Roni's separate PR and for #4

  I didn't request reviewers or merge anything; the group reviews and merges it.

  What to tell the group:
  1. Everyone: please review #8. The diagrams weren't rendered locally, so check
     that both show correctly in the domain model on GitHub.
  2. Roni: start his PR from main after #8 is merged, so his spec changes don't
     conflict with the glossary.
  3. Tevel, when she's back: her two ADRs were changed only where the decisions
     required it.
  4. Aviel/Tzohar: verifiability.md needs one claim per condition, AP-1 to AP-8,
     by 12-08.

  Still open: the journal calls the #4 owner "Tzohar", while Tevel's entry says
  "Aviel". Tell me which name is right and I'll fix it in a small follow-up
  commit.

> Aviel is the correct one, also what we've sent Roni perviosuly when he
  accepted our changes is the rthings he needs to change only right?

● Fixing the name first. I'll replace "Tzohar" only in the entries I wrote;
  Tevel's entries already say Aviel:

  Ran 1 shell command (ctrl+o to expand)

● Lines 130 and 354 are in Roni's entries, so I'll leave those for him. I'm
  fixing the five lines in our entries:

● Bash(cd "c:/Users/shayh/Documents/Visual Studio Code/ReceiptLens"; sed -i
      '187s/Tzohar/Aviel/;285s/Tzohar/Aviel/;322s/Tzohar/Aviel/;639s/Tzohar/Avie
      l/;678s/| Tzohar…)
  ⎿  Updated docs\journal.md +5 -5
      184  | Date | 2026-12-02 |
      185  | Start | 19:49 |
      186  | End | 21:27 |
      187 -| Members | Shay Hahiashvili (Shayhha) (absent: Roni Ostrovsky
          -, Tevel Schlezinger, Tzohar — individual session) |           
      187 +| Members | Shay Hahiashvili (Shayhha) (absent: Roni Ostrovsky
          +, Tevel Schlezinger, Aviel — individual session) |            
      188  | Type | individual work session with Claude Code |
      189 
      190  #### Planned
     ...
      282  | Date | 2026-12-03 |
      283  | Start | 12:11 |
      284  | End | 12:45 |
      285 -| Members | Shay Hahiashvili (Shayhha), Roni Ostrovsky (absent
          -: Tevel Schlezinger, Tzohar) |                                
      285 +| Members | Shay Hahiashvili (Shayhha), Roni Ostrovsky (absent
          +: Tevel Schlezinger, Aviel) |                                 
      286  | Type | meeting |
      287 
      288  #### Planned
     ...
      319  | Date | 2026-12-03 |
      320  | Start | 12:45 |
      321  | End | 13:40 |
      322 -| Members | Shay Hahiashvili (Shayhha) (absent: Roni Ostrovsky
          -, Tevel Schlezinger, Tzohar — individual session) |           
      322 +| Members | Shay Hahiashvili (Shayhha) (absent: Roni Ostrovsky
          +, Tevel Schlezinger, Aviel — individual session) |            
      323  | Type | review |
      324 
      325  #### Planned
     ...
      636  | Date | 2026-12-05 |
      637  | Start | 15:17 |
      638  | End | 18:40 |
      639 -| Members | Shay Hahiashvili (Shayhha) (absent: Roni Ostrovsky
          -, Tevel Schlezinger, Tzohar — individual session; group decisi
          -ons taken in the team chat) |                                 
      639 +| Members | Shay Hahiashvili (Shayhha) (absent: Roni Ostrovsky
          +, Tevel Schlezinger, Aviel — individual session; group decisio
          +ns taken in the team chat) |                                  
      640  | Type | review / individual work session with Claude Code |
      641 
      642  #### Planned
     ...
      675  | Push the follow-up branch and open the PR | Shay Hahiashvili
            | 2026-12-06 |
      676  | Separate PR: align the specs with the decisions and the cate
           gory list; close task 1.1 with the §10 numbers | Roni Ostrovsk
           y | 2026-12-07 |
      677  | Check the specs against the glossary after Roni's PR | Shay
           Hahiashvili | 2026-12-07 |
      678 -| Map AP-1 to AP-8 to verifiable claims in `docs/verifiability
          -.md` | Tzohar | 2026-12-07 |                                  
      678 +| Map AP-1 to AP-8 to verifiable claims in `docs/verifiability
          +.md` | Aviel | 2026-12-07 |                                   
      679 
      680  Session export: `history/2026-12-05-shay-followup.md`

  Ran 1 shell command (ctrl+o to expand)
● The short message we sent Roni named only some of the requirements. To give
  him a complete list, I'll find every requirement in his specs that still
  mentions the dropped concepts:

  Ran 1 shell command (ctrl+o to expand)

● Done: our journal entries now say Aviel, and the fix is pushed to PR #8
  (8bed6c3). Two of Roni's own journal entries also say "Tzohar"; he can fix
  those in his PR.

  To your question: no, the message we sent Roni was a shortened version, and it
  named only some of the places. His files have more. Here's the complete list
  for his PR.

  Specs: requirements that still describe Provisionally Posted (10)
  LED-02, LED-03, LED-13, REV-01, REV-05, REV-06, POL-02, POL-03, POL-06,
  POL-09.
  The message named only 5 of them. The review ones (REV-01, REV-05, REV-06)
  were missing.

  Specs: requirements that still describe categories per line (12)
  CAT-01, CAT-02, CAT-05, CAT-06, LED-05, LED-07, LED-09, LED-10, POL-02,
  POL-06, POL-07, POL-09.
  The message named 4 of them.

  "Open decision" markers that are now decided (27 requirements)
  Every requirement marked "Open decision" for ADR 1, 2 or 8 should be marked
  decided, or have the marker removed:
  - all of VAL-07 to VAL-13
  - POL-02 to POL-06
  - the CAT, LED and REV requirements listed above

  Other files in his OpenSpec change
  - proposal.md: it still says "three posting outcomes" and "categories per Line
    Item".
  - design.md: the Provisionally Posted lifecycle diagram, and the Category
    Allocations section.
  - tasks.md:
    - task 1.3 asks for the glossary and domain-model follow-up, so PR #8
      completes it
    - task 1.1 can be closed with the domain-model §10 numbers
    - task 4.3 (implement Category Allocations) should be removed
    - task 9.2 (reject a Provisionally Posted Receipt) should be removed
  - m1-decisions.md:
    - ADR 2 changes from "Needs group decision" to decided (two outcomes, exact
      matching)
    - ADR 1 becomes not adopted
    - ADR 8 needs rewriting for one category per Receipt, with the final list

  His own items, already agreed: the category list (after which I'll replace the
  food_and_drink example), and the optional extension of his rules for line
  discounts.

  I can turn this into a short message for Roni, in English or Hebrew, if you'd
  like.

> we can write a short list of things he should change in his PR, ill ask them
  to review mine and then after ours is merged he will work on his changes

● Written for: Roni, together with a review request to the group. It's in Hebrew
  like the previous group messages; the requirement IDs and file names stay in
  English.

  ---

   .ונלש תוטלחהה יפל domain model-לו glossary-ל םינוכדעה םע PR #8 תא יתחתפ ,ייה
  .וגזמתו וילע ורבעתש חמשא

  :הלאה םירבדה תא ןכדעתו main-מ ךלש branch-ה תא חתפת ,גזומי אוהש ירחא ,ינור

  1. :)Provisionally Posted( "תינמז םשרנ" תא דירוהל
     LED-02, LED-03, LED-13, REV-01, REV-05, REV-06, POL-02, POL-03, POL-06,
     POL-09.
      תאצמנ האלמה המישרה .Needs Review לש תוביסל םיכפוה POL-06 לש םיאנתה
     .glossary-ב
  2. :הלבקל תחא הירוגטק ריאשהלו ,הרוש לכל הירוגטק דירוהל
     CAT-01, CAT-02, CAT-05, CAT-06, LED-05, LED-07, LED-09, LED-10, POL-07.
  3. ןה יכ ,ADR 8-ו ADR 1, ADR 2 לש תושירדה לכמ "Open decision" ןומיסה תא דירוהל
     .וטלחוה רבכ
  4. proposal.md ו-design.md: ה תאו םיסוטטסה תשולש תא דירוהל-Category
     Allocations.
  5. tasks.md:
     - .PR #8-ו domain-model §10-ב הדידמה :ומלשוה 1.3-ו 1.1
     - .9.2 תאו 4.3 תא דירוהל
  6. m1-decisions.md:
     - ADR 2: )תקיודמ המאתה ,םיסוטטס 2( טלחומ.
     - ADR 1: ץמוא אל.
     - ADR 8: תיפוסה המישרה םע ,הלבקל תחא הירוגטקל ןכדעל.
  7. journal: בותכ ךלש תומושרה יתשב "Tzohar", ךירצ "Aviel".

  .glossary-ב המגודה תא ןכדעא ,תוירוגטקה תמישר תא רוגסתש ירחא

  ---

  POL-02, POL-06 and POL-09 appear in both the Provisionally Posted list and the
  categories list. I left them only in the first point so the message doesn't
  repeat itself; whatever he changes there should cover both topics. The
  optional line-discount rule isn't in the message, since it's his call and
  nothing depends on it.

> we should make sure our brach wont need any changes after that, so if we have
  a example in our glossary that needs updates we should do that now before
  they close our PR

● Agreed. Our branch depends on Roni's PR in two places.

  1. The food_and_drink example appears twice (Auto-posted and Expense
     Category). I'll switch to meals. It's in Roni's proposed list, and it's not
     the disputed drinks, so it should survive his final list.
  2. Citations of requirements he's about to delete or rewrite. Checking which
     of ours point at them:

  Ran 1 shell command (ctrl+o to expand)

● His PR keeps the other cited IDs (POL-03 to POL-05, POL-07, LED-09) but
  changes their content, and two of my citations, CAT-05 and POL-06, point at
  text he's removing. I'm rewording those two and fixing the examples next.
  · summary

● Bash(cd "c:/Users/shayh/Documents/Visual Studio Code/ReceiptLens"; python -I -
      docs/glossary.md <<'EOF'
      import sys…)
  ⎿  Updated docs\glossary.md +4 -4
      205 
      206  **Code name:** `ReceiptStatus.AUTO_POSTED` (proposed)
      207 
      208 -**Example:** The First Extraction misreads the subtotal. A Rep
          -air Attempt changes only the subtotal, and the Subtotal and To
          -tal Rules now both pass (repair classified `two_rules`). The r
          -eceipt has a total in the Plausible Range, one currency, is ne
          -w, and is categorised `food_and_drink`. It is Auto-posted.    
      208 +**Example:** The First Extraction misreads the subtotal. A Rep
          +air Attempt changes only the subtotal, and the Subtotal and To
          +tal Rules now both pass (repair classified `two_rules`). The r
          +eceipt has a total in the Plausible Range, one currency, is ne
          +w, and is categorised `meals`. It is Auto-posted.             
      209 
      210  **Related:** [[Needs Review]], [[Posting]], [[Posting Policy]]
           , [[Receipt Status]], [[Repair Classification]], [[Review Reas
           on]]
      211 
     ...
      397 
      398  **Code name:** `ExpenseCategory` (enum, proposed), `Receipt.ex
           pense_category`
      399 
      400 -**Example:** A café receipt gets `food_and_drink` (an example 
          -value; the list is not final).                                
      400 +**Example:** A restaurant receipt with two dishes and two drin
          +ks gets `meals`: one category for the whole Receipt.          
      401 
      402  **Related:** [[Receipt]], [[Auto-posted]], [[Category Allocati
           on]]
      403 
     ...
      435 
      436  **Related:** [[First Extraction]], [[Extraction]], [[Repair Li
           mit]]
      437 
      438 -**Source / decision:** OpenSpec EXT-04. Not the same as the ca
          -tegorizer's fallback to `uncategorized` in CAT-05, which is no
          -t adopted (one Expense Category per Receipt).                 
      438 +**Source / decision:** OpenSpec EXT-04. Not the same as a cate
          +gorizer falling back to `uncategorized`, which is not adopted 
          +(one Expense Category per Receipt).                           
      439 
      440  ### Field
      441 
     ...
      638 
      639  **Related:** [[Auto-posted]], [[Review Reason]], [[Review Queu
           e]], [[Human Review]]
      640 
      641 -**Source / decision:** [#3](https://github.com/tevel-schlez/Re
          -ceiptLens/issues/3). The reasons added for AP-3 and AP-6 to AP
          --8 come from OpenSpec POL-04, POL-05 and the change's design.m
          -d; the Provisionally Posted reasons (POL-06) became Needs Revi
          -ew reasons by the group decision of 2026-12-05. Storing the re
          -asons makes the routing decision auditable and lets evaluation
          - count failures by cause.                                     
      641 +**Source / decision:** [#3](https://github.com/tevel-schlez/Re
          +ceiptLens/issues/3). The reasons added for AP-3 and AP-6 to AP
          +-8 come from OpenSpec POL-04, POL-05 and the change's design.m
          +d; the conditions that ADR 2 proposed for Provisionally Posted
          + became Needs Review reasons by the group decision of 2026-12-
          +05. Storing the reasons makes the routing decision auditable a
          +nd lets evaluation count failures by cause.                   
      642 
      643  ### Not Extracted
      644 

● Done and pushed to PR #8 (ccba320). After Roni's PR, our branch shouldn't need
  any more changes.

  - Category example: both examples now use meals. The Expense Category one
    reads "A restaurant receipt with two dishes and two drinks gets meals: one
    category for the whole Receipt." That matches how ADR 8 defines meals
    (dishes and the drinks bought with them), and it shows one category for a
    mixed receipt. Nothing called food_and_drink is left.
  - Citations: the glossary no longer points at CAT-05 or POL-06, which Roni
    will remove. The other requirement IDs we cite stay in his specs; he only
    changes their content.

  The parts that stay open don't depend on Roni's PR. The category list is
  described as "open (Q6)" without naming its values, so it stays correct
  whatever list he picks.

  Update the message to Roni: delete the last line ("תמישר תא רוגסתש ירחא
   glossary"). It's no longer needed. The rest of-ב המגודה תא ןכדעא ,תוירוגטקה
  the message is unchanged.

  Tevel's ledger ADR still mentions REV-06 and LED-07 in two places. Both are in
  its "What OpenSpec says" sections and record what the specs said when she
  wrote it, so they're history and won't need editing after Roni's PR.

> understood, for now we only need Roni to update his part right? tevel's
  modifications are applies?

● Yes to both.

  Tevel's changes are applied. Both of her ADRs are in PR #8:
  - event-sourced-ledger.md: no Category Allocations and no Provisionally
    Posted. Her proposed design, reversal plus replacement, is unchanged.
  - shared-extractor-interface.md: its one Category Allocations reference is
    removed.

  Once the group merges #8, her part matches the decisions and she has nothing
  to do. She should still be told when she's back, because her files were
  edited.

  What's still open:

  ┌─────────┬───────────────────────────────────────┬───────────────────────┐
  │   Who   │                 What                  │    Blocks our PR?     │
  ├─────────┼───────────────────────────────────────┼───────────────────────┤
  │ The     │ Review and merge #8                   │ It is our PR          │
  │ group   │                                       │                       │
  ├─────────┼───────────────────────────────────────┼───────────────────────┤
  │ Roni    │ His PR after #8: the list we wrote    │ No                    │
  ├─────────┼───────────────────────────────────────┼───────────────────────┤
  │ Aviel   │ verifiability.md: one claim per AP-1  │ No, but it's an M1    │
  │         │ to AP-8, due 12-08                    │ deliverable           │
  └─────────┴───────────────────────────────────────┴───────────────────────┘

  Aviel's file is the one to watch: it's still empty, and M1 is due 12-08.

> should we run export again>

● Yes, if you want the record complete. The export you ran stops before the last
  few steps: the Aviel name fix, the meals example, the citation fixes, and the
  message to Roni. Those are on PR #8 but aren't in the chat log, and the
  journal entry still ends at 18:40.

  Do it once, as the last thing in this session:
  1. Run the export again to the same file, so it overwrites the earlier one:
  /export history/2026-12-05-shay-followup.md
  2. Tell me. I'll update today's journal entry with the real end time and the
     last two commits, then commit both files and push them to PR #8.

  If you keep working with me after that, the export will be out of date again,
  so leave it until you're done for today.

> updated the history

  Ran 1 shell command (ctrl+o to expand)

● Bash(cd "c:/Users/shayh/Documents/Visual Studio Code/ReceiptLens"; python -I -
      docs/journal.md <<'EOF'
      import sys…)
  ⎿  Updated docs\journal.md +3 -1
      635  | --- | --- |
      636  | Date | 2026-12-05 |
      637  | Start | 15:17 |
      638 -| End | 18:40 |                                               
      638 +| End | 18:50 |                                               
      639  | Members | Shay Hahiashvili (Shayhha) (absent: Roni Ostrovsky
           , Tevel Schlezinger, Aviel — individual session; group decisio
           ns taken in the team chat) |
      640  | Type | review / individual work session with Claude Code |
      641 
     ...
      656  - [x] [Event-Sourced Ledger ADR](adr/event-sourced-ledger.md)
           aligned with the decisions (no Category Allocations, no Provis
           ionally Posted), because Tevel is unavailable (commit 8047d02)
           .
      657  - [x] Shared Extractor Interface ADR: dropped its one Category
            Allocations reference (commit 6891d6e).
      658  - [x] Final consistency pass on glossary and domain model: lin
           ks, term links, requirement IDs, INV/AP/Q references, alphabet
           ical order, avoided words (commit 5001598). Glossary: 63 entri
           es plus 5 Receipt Amounts.
      659 +- [x] Opened [PR #8](https://github.com/tevel-schlez/ReceiptLe
          +ns/pull/8) for group review. Then: the #4 owner's name correct
          +ed to Aviel (commit 8bed6c3); the category example changed to 
          +`meals` and citations of requirements that #1 will remove drop
          +ped, so #8 needs no change after Roni's PR (commit ccba320).  
      660 +- [x] Wrote Roni the full list of spec changes for his PR afte
          +r #8 (Provisionally Posted in 10 requirements, per-line catego
          +ries, "Open decision" markers, proposal/design/tasks, ADR stat
          +uses).                                                        
      661  - [ ] Open the follow-up PR — not done: waiting for Shay's OK
           to push.
      662 
      663  #### Blockers / Decisions

● I committed the updated export and pushed it to PR #8 (4be28cd). The export
  contains no email address and no keys. The working tree is clean.

  Today's journal entry now:
  - ends at 18:50
  - records opening PR #8 and the three fixes made after it (the Aviel name, the
    meals example, the citations)
  - records the list of spec changes for Roni's PR

  Your part of M1 is done for now. PR #8 waits for the group's review and merge.
  Next you're waiting on:
  - Roni: his PR after #8 merges.
  - Aviel: verifiability.md, due 12-08.

  The export ends at your last message, so this reply and the final commit
  aren't in it. That's normal for every export, and the journal records the
  commit.

> <ide_opened_file>The user opened the file c:\Users\shayh\Documents\Visual
  Studio Code\ReceiptLens\history\2026-12-05-shay-followup.md in the IDE. This
  may or may not be related to the current task.</ide_opened_file>

> Roni also asked if we write down why we chose to keep only one admission
  category, or did we leave out 'temporarily registered'?

● I'll check what we actually recorded for both decisions, and whether the
  lecturer's project notes support the two-statuses choice (Aviel cited them):

  Ran 1 shell command (ctrl+o to expand)

● No, we recorded only the decisions, not the reasons. The domain model (§8, §9)
  and the glossary say "group decision 2026-12-05" for both, and give no why.
  Roni is right to ask: a decision without its reason is weak evidence for the
  lecturer.

  The reasons we have:

  Two statuses, no "Provisionally Posted":
  - The brief names exactly two routes. The P1 brief's architecture line reads
    "auto-post or human review queue". Aviel pointed to the lecturer's notes for
    the same thing.
  - Auto-post Precision stays clean. Every receipt the system posts is one no
    human looked at. A third status would mix posted receipts with reviewed
    ones.
  - The Ledger stays simpler. A posted receipt that can still be rejected needs
    extra cases. Tevel's ADR had to handle a standalone reversal, a separate
    rejection path and a race between a correction and a rejection, and all of
    these went away.
  - The cost, which ADR 2 already names, is a bigger review queue. The group
    accepted that, since the dataset has enough receipts.

  One category per Receipt:
  - No split arithmetic. Splitting a total across categories means sharing out
    tax, service charge and discounts. That is extra deterministic code and a
    source of rounding errors.
  - Measurable. The team labels one category per receipt, so Auto-post Precision
    (total + category) can be checked against those labels.
  - The cost: a mixed receipt gets one category for all of it. Aviel suggested
    choosing the category with the largest share of the spending.

  Where to write them down:
  1. Domain model §8, in our PR #8: one sentence of reason next to each
     decision. This is a small change to our own file. It would go in after the
     export, so either export again or let the journal note it.
  2. Roni's ADR 1, 2 and 8, in his PR: the full decision record, with the
     reasons above and the alternatives rejected. ADRs are where reasons belong,
     and he owns those files.

  Should I add the short reasons to §8 on PR #8 now, and add "reasons for ADR 1,
  2 and 8" to Roni's list?

  I didn't open the lecturer's notes Aviel referred to. The "two routes" reason
  rests on the brief's architecture line, which I did read.

> so we should state the reason of this descision and updtae our domain model?
  also roni needs more changes or no?

● Yes to the first: it's a small edit to our own file. Roni needs only a slight
  extension of the list he already has. Adding the reasons to §8 now:

● Bash(cd "c:/Users/shayh/Documents/Visual Studio Code/ReceiptLens"; python -I -
      docs/domain-model.md <<'EOF'
      import sys…)
  ⎿  Updated docs\domain-model.md +2 -2
      187  - **Users and accounts.** One ledger and one role (Reviewer).
           No multi-tenant model.
      188  - **Payment method** (cash, card, change given). CORD labels i
           t, but the ledger records expenses, not payments.
      189  - **Taxes per line** and tax rates. Only the receipt-level tax
            Amount is kept.
      190 -- **Splitting a Receipt across Expense Categories.** One categ
          -ory per Receipt (group decision 2026-12-05).                  
      191 -- **A third posting outcome** (Provisionally Posted). A Receip
          -t is either Auto-posted or Needs Review (group decision 2026-1
          -2-05).                                                        
      190 +- **Splitting a Receipt across Expense Categories.** One categ
          +ory per Receipt (group decision 2026-12-05). Why: splitting a 
          +total means sharing out tax, service charge and discounts betw
          +een categories, which is extra deterministic code and a source
          + of rounding errors; and the team labels one category per rece
          +ipt, so Auto-post Precision (total + category) can be measured
          + against those labels. Cost: a mixed receipt gets one category
          + for all of it.                                               
      191 +- **A third posting outcome** (Provisionally Posted). A Receip
          +t is either Auto-posted or Needs Review (group decision 2026-1
          +2-05). Why: the P1 brief's architecture has two routes ("auto-
          +post or human review queue"); Auto-post Precision stays a meas
          +ure of receipts no human looked at; and the Ledger avoids extr
          +a cases (rejecting a posted receipt with a standalone reversal
          +, and its races). Cost: a larger Review Queue, accepted becaus
          +e the dataset has enough receipts (ADR 2 lists this alternativ
          +e).                                                           
      192  - **Multi-currency conversion.** Every Amount keeps its own cu
           rrency. Nothing is converted between currencies.
      193  - **Budgets, approvals and reimbursement.**
      194 

● I've written the reasons into the domain model and pushed the change to PR #8
  (85d9e89). Section 8 now gives a "Why" and a "Cost" for both decisions:
  - One category per Receipt. Why: splitting a total means sharing out tax,
    service and discounts between categories, which is extra code and causes
    rounding errors. Also, the team labels one category per receipt, so
    precision can be measured. Cost: a mixed receipt gets one category for all
    of it.
  - No "Provisionally Posted". Why: the brief's architecture has exactly two
    routes. Auto-post Precision stays a measure of receipts no human checked.
    And the Ledger avoids the extra cases of rejecting a receipt that's already
    posted. Cost: a bigger Review Queue, which the group accepted.

  Roni: no new tasks, only one addition to item 6 on his list. When he updates
  ADR 1, 2 and 8 in m1-decisions.md, he should also record the reasons there,
  not only the new status. Updated wording for item 6:

  ▎ 6. m1-decisions.md: ADR 2 – )תקיודמ המאתה ,םיסוטטס 2( טלחומ, ADR 1 – אל
  ▎ המל םג בותכל דחא לכב .תיפוסה המישרה + הלבקל תחא הירוגטקל ןכדעל – ADR 8 ,ץמוא
  ▎ .)domain-model §8-מ קיתעהל רשפא( טלחוה

  This commit isn't in today's export or journal entry. If you want them
  complete, export again and tell me, and I'll update the journal. Otherwise the
  commit message records it.

> youve commited our changes right? no need to update history at the moment?

● Yes, everything is committed and pushed. PR #8 has the change (85d9e89), and
  the working tree is clean.

  No need to update the history now. The export already covers the whole session
  up to the PR. The only thing missing is this small §8 change, and its commit
  message records it. If you continue in this chat later, the next export will
  include it anyway.

  Just stick to the usual routine: export once when you finish a session, not
  after every small change.

> <ide_opened_file>The user opened the file c:\Users\shayh\Documents\Visual
  Studio Code\ReceiptLens\history\2026-12-05-shay-followup.md in the IDE. This
  may or may not be related to the current task.</ide_opened_file>

> check our the new PR Roni made and if everythng is ok, also if we need yo
  change something

  Ran 1 shell command (ctrl+o to expand)

● Our PR #8 was closed without merging, and Roni's #9 says it "supersedes #8".
  Before anything else I need to check whether #9 contains all our commits, and
  why #8 was closed:

  Ran 1 shell command (ctrl+o to expand)

● Roni says his branch contains all of our commits unchanged. I'll verify that
  rather than take it on trust, and check what his commit changed in our files:

  Ran 1 shell command (ctrl+o to expand)
● All our commits are on his branch, and his three commits only touch his own
  files plus journal.md. I'm checking that he didn't alter our journal entries
  before running consistency checks against his updated specs. · summary

  Ran 1 shell command (ctrl+o to expand)

● All 16 of our review reasons are still cited in his specs, while Provisionally
  Posted, Category Allocations and uncategorized are gone, and he only changed
  his two "Tzohar" lines in the journal. Next I'll go through the new category
  rules he flagged for the glossary. · summary

  Ran 1 shell command (ctrl+o to expand)

● Roni's PR works for us as is, and its decided categories mean our Expense
  Category entry and Q6 need a small fix: 9 categories with drinks dropped, and
  mixed receipts going to the category with the highest line sum. I'm preparing
  that fix on a new branch from Roni's branch, since #8 is closed. · summary

● Bash(cd "c:/Users/shayh/Documents/Visual Studio Code/ReceiptLens"; git switch
      -q -c 3-m1-category-list-followup origin/roni/specs && git branch
      --show-current; grep…)
  ⎿  Updated docs\adr\m1-decisions.md +62 -66
  ⎿  Updated openspec\changes\receiptlens-core-flow\design.md +22 -40
  ⎿  Updated openspec\changes\receiptlens-core-flow\proposal.md +15 -17
  ⎿  Updated openspec\changes\receiptlens-core-flow\specs\expense-categoriz
     ation\spec.md +28 -36
  ⎿  Updated
     openspec\changes\receiptlens-core-flow\specs\expense-ledger\spec.md
     +21 -46
  ⎿  … +8 files changed
     docs\journal.md
     history\2026-12-06-Roni-fixes from pr8.md
     openspec\changes\receiptlens-core-flow\specs\extraction-repair\spec.md
     +5 more
  ⎿  (a git step in this command can move the working tree, so these may be
     its changes, not edits) (ctrl+o to expand)

● Bash(cd "c:/Users/shayh/Documents/Visual Studio Code/ReceiptLens"; python -I -
      <<'EOF'
      import re…)
  ⎿  Updated docs\domain-model.md +2 -2
      187  - **Users and accounts.** One ledger and one role (Reviewer).
           No multi-tenant model.
      188  - **Payment method** (cash, card, change given). CORD labels i
           t, but the ledger records expenses, not payments.
      189  - **Taxes per line** and tax rates. Only the receipt-level tax
            Amount is kept.
      190 -- **Splitting a Receipt across Expense Categories.** One categ
          -ory per Receipt (group decision 2026-12-05). Why: splitting a 
          -total means sharing out tax, service charge and discounts betw
          -een categories, which is extra deterministic code and a source
          - of rounding errors; and the team labels one category per rece
          -ipt, so Auto-post Precision (total + category) can be measured
          - against those labels. Cost: a mixed receipt gets one category
          - for all of it.                                               
      190 +- **Splitting a Receipt across Expense Categories.** One categ
          +ory per Receipt (group decision 2026-12-05). Why: splitting a 
          +total means sharing out tax, service charge and discounts betw
          +een categories, which is extra deterministic code and a source
          + of rounding errors; and the team labels one category per rece
          +ipt, so Auto-post Precision (total + category) can be measured
          + against those labels. Cost: a mixed receipt gets one category
          + for all of it, the one with the highest sum of line amounts (
          +CAT-06).                                                      
      191  - **A third posting outcome** (Provisionally Posted). A Receip
           t is either Auto-posted or Needs Review (group decision 2026-1
           2-05). Why: the P1 brief's architecture has two routes ("auto-
           post or human review queue"); Auto-post Precision stays a meas
           ure of receipts no human looked at; and the Ledger avoids extr
           a cases (rejecting a posted receipt with a standalone reversal
           , and its races). Cost: a larger Review Queue, accepted becaus
           e the dataset has enough receipts (ADR 2 lists this alternativ
           e).
      192  - **Multi-currency conversion.** Every Amount keeps its own cu
           rrency. Nothing is converted between currencies.
      193  - **Budgets, approvals and reimbursement.**
     ...
      203  | Q3 | What is the Repair Limit? | **Decided:** each Receipt h
           as exactly one shared Repair Limit. Every Repair Attempt, and
           every Blind Extraction if Blind Extraction is adopted, consume
           s one call from it. The First Extraction is outside it, and jo
           b redelivery does not reset it. There is no separate limit for
            Blind Extractions. **Open:** the value (proposed default 4, t
           o be measured on `dev`), whether to adopt Blind Extraction (AD
           R 3), and if so the rule for switching from Blind Extractions
           to Repair Attempts. | [Async ADR](adr/asynchronous-receipt-pro
           cessing.md) §6 and [proposed defaults](adr/asynchronous-receip
           t-processing.md#proposed-defaults) |
      204  | Q4 | Should duplicates be detected by a hash of the image by
           tes or a hash of the extracted Fields? | **Decided:** image by
           tes (SHA-256), as in the project brief. It only catches re-upl
           oads of the same file. A Duplicate goes straight to `needs_rev
           iew` and is not processed. Matching different photos of one re
           ceipt is deferred. | [Async ADR](adr/asynchronous-receipt-proc
           essing.md) §2 |
      205  | Q5 | Which date does the monthly export use when a receipt h
           as no date? | Proposed in ADR 4: none. The posting is **Undate
           d**; monthly exports leave it out and report the number and to
           tal of Undated postings, so a Reviewer can add the date. `post
           ed_at` is not used, because it would put an expense in the wro
           ng month. | [ADR 4](adr/m1-decisions.md), OpenSpec LED-11 |
      206 -| Q6 | What is the closed list of Expense Categories? | **Deci
          -ded:** one Expense Category per Receipt, never split. **Open:*
          -* the list itself: a short closed list, including `other`, lab
          -elled by the team. | Group decision 2026-12-05 (one per Receip
          -t); list: OpenSpec [#1](https://github.com/tevel-schlez/Receip
          -tLens/issues/1) |                                             
      206 +| Q6 | What is the closed list of Expense Categories? | **Deci
          +ded:** one Expense Category per Receipt, never split. **Decide
          +d:** the list is `meals`, `groceries`, `household`, `health_pe
          +rsonal`, `office`, `electronics`, `clothing`, `transport` and 
          +`other`. A mixed Receipt gets the category whose items have th
          +e highest sum of line amounts; a tie goes to the one first in 
          +the list. Team labellers use the same rule. | Group decision 2
          +026-12-05 (one per Receipt); [ADR 8](adr/m1-decisions.md), Ope
          +nSpec CAT-01, CAT-06 |                                        
      207  | Q7 | What if the receipt prints no subtotal? | **Decided:**
           the Subtotal Rule gives `not_applicable` and the Total Rule us
           es Σ line amounts, adding only what the line prices do not inc
           lude. 33 of 100 dev receipts have no subtotal. Under the brief
           's rules all 33 would always Need Review. | Group decision 202
           6-12-05; OpenSpec VAL-11, VAL-12 |
      208 
      209  ## 10. Evidence from CORD v2 dev labels
  ⎿  Updated docs\glossary.md +4 -4
      387 
      388  ### Expense Category
      389 
      390 -**Status:** One per Receipt: group decision 2026-12-05. The li
          -st itself is still open (Q6).                                 
      390 +**Status:** Decided. One per Receipt: group decision 2026-12-0
          +5. The list and the mixed-Receipt rule: [ADR 8](adr/m1-decisio
          +ns.md), OpenSpec CAT-01, CAT-06.                              
      391 
      392 -**Definition:** The kind of spending a Receipt represents, cho
          -sen by an LLM from a closed list. A Receipt has exactly one, a
          -lso when it mixes kinds of spending; a posting is never split 
          -by category. It is one of the dimensions the team labels itsel
          -f, because CORD v2 does not label it.                         
      392 +**Definition:** The kind of spending a Receipt represents, cho
          +sen by an LLM from a closed list: `meals`, `groceries`, `house
          +hold`, `health_personal`, `office`, `electronics`, `clothing`,
          + `transport` and `other`. A Receipt has exactly one, also when
          + it mixes kinds of spending; a posting is never split by categ
          +ory. On a mixed Receipt it is the category whose items have th
          +e highest sum of line amounts; on a tie, the one that comes fi
          +rst in the list. Team labellers use the same rule. It is one o
          +f the dimensions the team labels itself, because CORD v2 does 
          +not label it.                                                 
      393 
      394  **Not to be confused with:** *Merchant* — the Merchant is who
           was paid. The Expense Category is what the money was spent on.
      395 
      396 -**Avoid:** type, tag, label, class                            
      396 +**Avoid:** type, tag, label, class, `drinks` and `food_and_dri
          +nk` (not on the list)                                         
      397 
      398  **Code name:** `ExpenseCategory` (enum, proposed), `Receipt.ex
           pense_category`
      399 
     ...
      401 
      402  **Related:** [[Receipt]], [[Auto-posted]], [[Category Allocati
           on]]
      403 
      404 -**Source / decision:** [P1 project brief](https://github.com/m
          -elhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--
          -receiptlens-receipts-to-an-auditable-expense-ledger-vlm). One 
          -per Receipt: group decision 2026-12-05 ([journal.md](journal.m
          -d)). The list itself is open (Q6, [#1](https://github.com/teve
          -l-schlez/ReceiptLens/issues/1)).                              
      404 +**Source / decision:** [P1 project brief](https://github.com/m
          +elhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--
          +receiptlens-receipts-to-an-auditable-expense-ledger-vlm). One 
          +per Receipt: group decision 2026-12-05 ([journal.md](journal.m
          +d)). List and mixed-Receipt rule: [ADR 8](adr/m1-decisions.md)
          +, OpenSpec CAT-01, CAT-06 ([#1](https://github.com/tevel-schle
          +z/ReceiptLens/issues/1)).                                     
      405 
      406  ### Extraction
      407 

● The Q6 row now says "Decided:" twice. Merging the two into one sentence, then
  committing:

● Bash(cd "c:/Users/shayh/Documents/Visual Studio Code/ReceiptLens"; python -I -
      <<'EOF'
      p='docs/domain-model.md'; s=open(p,encoding='utf-8').read()…)
  ⎿  Updated docs\domain-model.md +1 -1
      203  | Q3 | What is the Repair Limit? | **Decided:** each Receipt h
           as exactly one shared Repair Limit. Every Repair Attempt, and
           every Blind Extraction if Blind Extraction is adopted, consume
           s one call from it. The First Extraction is outside it, and jo
           b redelivery does not reset it. There is no separate limit for
            Blind Extractions. **Open:** the value (proposed default 4, t
           o be measured on `dev`), whether to adopt Blind Extraction (AD
           R 3), and if so the rule for switching from Blind Extractions
           to Repair Attempts. | [Async ADR](adr/asynchronous-receipt-pro
           cessing.md) §6 and [proposed defaults](adr/asynchronous-receip
           t-processing.md#proposed-defaults) |
      204  | Q4 | Should duplicates be detected by a hash of the image by
           tes or a hash of the extracted Fields? | **Decided:** image by
           tes (SHA-256), as in the project brief. It only catches re-upl
           oads of the same file. A Duplicate goes straight to `needs_rev
           iew` and is not processed. Matching different photos of one re
           ceipt is deferred. | [Async ADR](adr/asynchronous-receipt-proc
           essing.md) §2 |
      205  | Q5 | Which date does the monthly export use when a receipt h
           as no date? | Proposed in ADR 4: none. The posting is **Undate
           d**; monthly exports leave it out and report the number and to
           tal of Undated postings, so a Reviewer can add the date. `post
           ed_at` is not used, because it would put an expense in the wro
           ng month. | [ADR 4](adr/m1-decisions.md), OpenSpec LED-11 |
      206 -| Q6 | What is the closed list of Expense Categories? | **Deci
          -ded:** one Expense Category per Receipt, never split. **Decide
          -d:** the list is `meals`, `groceries`, `household`, `health_pe
          -rsonal`, `office`, `electronics`, `clothing`, `transport` and 
          -`other`. A mixed Receipt gets the category whose items have th
          -e highest sum of line amounts; a tie goes to the one first in 
          -the list. Team labellers use the same rule. | Group decision 2
          -026-12-05 (one per Receipt); [ADR 8](adr/m1-decisions.md), Ope
          -nSpec CAT-01, CAT-06 |                                        
      206 +| Q6 | What is the closed list of Expense Categories? | **Deci
          +ded:** one Expense Category per Receipt, never split. The list
          + is `meals`, `groceries`, `household`, `health_personal`, `off
          +ice`, `electronics`, `clothing`, `transport` and `other`. A mi
          +xed Receipt gets the category whose items have the highest sum
          + of line amounts; a tie goes to the one first in the list. Tea
          +m labellers use the same rule. | Group decision 2026-12-05 (on
          +e per Receipt); [ADR 8](adr/m1-decisions.md), OpenSpec CAT-01,
          + CAT-06 |                                                     
      207  | Q7 | What if the receipt prints no subtotal? | **Decided:**
           the Subtotal Rule gives `not_applicable` and the Total Rule us
           es Σ line amounts, adding only what the line prices do not inc
           lude. 33 of 100 dev receipts have no subtotal. Under the brief
           's rules all 33 would always Need Review. | Group decision 202
           6-12-05; OpenSpec VAL-11, VAL-12 |
      208 
      209  ## 10. Evidence from CORD v2 dev labels

● Roni also listed a wrong Open Question number in Tevel's ledger ADR. I
  renumbered those questions in our earlier commit, so that one may be my
  mistake. Checking:

  Ran 2 shell commands (ctrl+o to expand)

● Two cross-references in Tevel's ADR were left pointing at old open-question
  numbers after I removed two questions, and Roni flagged the REV-06 note and
  LED-10 line I wrote; I'm reading both now so I can fix them correctly.
  · summary

  Ran 1 shell command (ctrl+o to expand)

● I'm making Tevel's ADR rejection rows conditional on her Open Question 2, so I
  don't settle that question myself. · summary

  Ran 1 shell command (ctrl+o to expand)

● The script failed before writing anything because "Open Question 4" appears
  once, not twice, and that also exposed a bug: the Open Questions list jumps
  from 5 to 8. I'm checking references to 8 and 9 before fixing them all.
  · summary

  Ran 1 shell command (ctrl+o to expand)

● Bash(cd "c:/Users/shayh/Documents/Visual Studio Code/ReceiptLens"; python -I -
      docs/adr/event-sourced-ledger.md <<'EOF'
      import sys…)
  ⎿  Updated docs\adr\event-sourced-ledger.md +9 -9
      35    - LED-05 lists what a posting records.
      36    - LED-08 keeps the full history.
      37    - LED-09 appends a reversal and a new posting only when a Cor
          rection changes the total, currency, receipt date or Expense Ca
          tegory (Category Allocations were dropped by the group decision
           2026-12-05).
      38 -  - LED-10 allows a reversal only as part of a Correction or a 
         -Reviewer's rejection.                                          
      38 +  - LED-10 allows a reversal only as part of a Correction.     
      39    - LED-11 builds monthly reports from active postings by recei
          pt date; LED-14 reproduces an export from its recorded Ledger p
          osition.
      40 -  - REV-03 records Corrections; REV-05 posts a confirmed Receip
         -t. (REV-06, rejecting a Provisionally Posted Receipt, no longer
         - applies: Provisionally Posted was not adopted, group decision 
         -2026-12-05.)                                                   
      40 +  - REV-03 records Corrections; REV-05 posts a confirmed Receip
         +t; REV-06 rejects a Receipt that Needs Review and appends no Le
         +dger Entry (Provisionally Posted was not adopted, group decisio
         +n 2026-12-05).                                                 
      41  - **Async ADR (Accepted), §4:** the final write of automatic pr
          ocessing is one database transaction that updates the job with
          the claim guard, updates the Receipt Status with `WHERE status
          = 'received'`, and appends the posting.
      42  - **ADR 12 (Pending):** the preliminary specs follow the team d
          ocuments (reversal and new posting). Roni's leaning, an `EntryA
          mended` event, is kept as the alternative.
      43 
     ...
      72  | `receipt_date` | If any; otherwise Undated (ADR 4) | Same as
          the posting it reverses |
      73  | `expense_category` | The Receipt's one Expense Category | Sam
          e as the posting it reverses |
      74  | `posted_at`, actor, interface | `system` or the Reviewer (LED
          -05) | The Reviewer |
      75 -| `cause` | `automatic_posting`, `confirmation` or `correction`
         - | `correction` or `rejection` |                               
      75 +| `cause` | `automatic_posting`, `confirmation` or `correction`
         + | `correction` (`rejection` only if Open Question 2 allows rej
         +ecting a posted Receipt) |                                     
      76  | `reverses_entry_id` | — | **Required:** the posting it cancel
          s |
      77  | `replaces_entry_id` | Only for a replacement posting: the pos
          ting it replaces | — |
      78  | `command_id` | The Reviewer command that caused it, if any (§
          4) | The Reviewer command that caused it |
     ...
      153 
      154  On failure the Reviewer gets a structured error, and the Recei
           pt, its Corrections and the Ledger are exactly as before (LED-
           04, "Confirmation write fails").
      155 
      156 -Several Corrections in one command (for example the total and 
          -the tax) give one reversal and one replacement posting, not on
          -e pair per Field. *Proposed; see Open Question 5.*            
      156 +Several Corrections in one command (for example the total and 
          +the tax) give one reversal and one replacement posting, not on
          +e pair per Field. *Proposed; see Open Question 3.*            
      157 
      158  ### 5. Example: 100 ILS corrected to 110 ILS
      159 
     ...
      207  | Active posting after | The replacement | None |
      208  | Who | A Reviewer | A Reviewer |
      209 
      210 -No other standalone reversal is allowed. An Agent can never re
          -verse a posting (LED-10, ADR 5). The current policy has no way
          - to remove an `auto_posted` or `posted` Receipt that should no
          -t be in the Ledger at all; see Open Question 4.               
      210 +No other standalone reversal is allowed. An Agent can never re
          +verse a posting (LED-10, ADR 5). The current policy has no way
          + to remove an `auto_posted` or `posted` Receipt that should no
          +t be in the Ledger at all; see Open Question 2.               
      211 
      212  ## Alternatives
      213 
     ...
      225  | Saved export reproduced at position P | Active postings as o
           f P | Postings and amendments up to P, folded |
      226  | A corrected receipt date (March → April) | Current reports:
           the expense moves to April. Saved March export: unchanged at i
           ts position. | Current reports: the expense moves to April. Sa
           ved March export: unchanged, if amendments after P are left ou
           t when folding. |
      227  | Matches INV-4, INV-5, AGENTS.md, glossary, LED-09, LED-10 |
           Already | Needs new wording in each |
      228 -| Mechanisms for removing a posting | One (reversal), also use
          -d by rejection | Two (amendment and reversal) |               
      228 +| Mechanisms for removing a posting | One (reversal), also use
          +d by rejection if Open Question 2 allows it | Two (amendment a
          +nd reversal) |                                                
     … +20 lines (ctrl+o to expand)

● Roni's PR #9 is fine, and two small fixes are needed on our side. I've made
  both, as 2 local commits that aren't pushed yet.

  PR #9 check:
  - Our work is intact. All of PR #8's commits are in his branch, and none of
    our files changed after them. Closing #8 lost nothing.
  - His specs match our glossary. Every requirement we cite still exists, and
    all 16 review reasons are used in his specs. Provisionally Posted, Category
    Allocations and uncategorized are gone everywhere.
  - The journal: he changed only his own two "Tzohar" lines.

  Fix 1: the category list is decided (c564db1). Roni settled it in his PR: 9
  categories, drinks dropped, and a mixed receipt gets the category with the
  highest sum of line amounts. The glossary's Expense Category entry,
  domain-model Q6 and the §8 "cost" line now say so.

  Fix 2: my mistakes in Tevel's ledger ADR (3a4a693). Roni flagged these, and
  they came from my earlier edit:
  - Broken numbering. When I removed two of her open questions, two references
    weren't updated, and the list jumped from 5 to 8. It's now 1–7, and the
    references point to the right questions.
  - Rejection notes. The LED-10 and REV-06 notes now match his specs: rejecting
    a receipt writes nothing to the Ledger. Her design question of whether a
    posted receipt can be rejected stays open, so I didn't decide it for her.

  Two decisions for you:
  1. How to deliver the fixes. I suggest a small PR into Roni's branch
     (roni/specs). It would show only these 2 commits and merge together with
     #9, so everything lands before 12-08. The alternative is waiting for #9 to
     merge and then opening a PR into main. Should I push and open it?
  2. Roni's other notes for Tevel aren't ours, and I haven't touched them:
     - the Shared Extractor ADR still calls "a Baseline miss is Unreadable" a
       proposal
     - README.md uses "flags discrepancies", which is an Avoid word
     - her journal entries link to history files that were merged into one

     She's unavailable. Should I take these too, as we did before?

  Roni also raised a team question: the journal guidelines say "newest on top",
  but everyone adds entries oldest first. That's for the group to settle.

  I didn't run openspec validate; Roni reports it passes, and my local CLI is
  older than his. I also haven't read his spec changes line by line for
  behaviour; I checked terms, IDs and the decisions.

> I agree we do a commit with the small fix into his branch before he merges,
  also our commits will show after in main right?

  what other things need to settle before?

● I'll push our branch and open a PR into Roni's branch, so he sees the two
  commits and merges them himself rather than having his branch changed under
  him:

  Ran 1 shell command (ctrl+o to expand)

● I opened the PR into Roni's branch:
  https://github.com/tevel-schlez/ReceiptLens/pull/10. It shows only our two
  commits.

  Will our commits show in main? Yes. Once Roni merges #10 into his branch and
  #9 is merged into main, our commits appear in main under your name. The team
  has used "Create a merge commit" so far, and that keeps every commit. Ask
  whoever merges #9 not to choose "Squash and merge". That would fold all the
  commits, ours included, into one commit under Roni's name, and the lecturer
  would lose the evidence of who did what.

  What else needs settling before 12-08:

  ┌─────┬─────────────────────────────┬───────────────┬─────────────────────┐
  │  #  │            What             │      Who      │   Why it matters    │
  ├─────┼─────────────────────────────┼───────────────┼─────────────────────┤
  │     │ Merge #10 into roni/specs,  │ Roni, then    │ Our fixes and       │
  │ 1   │ then review #9 and merge it │ the group     │ Roni's alignment    │
  │     │  into main                  │               │ land together       │
  ├─────┼─────────────────────────────┼───────────────┼─────────────────────┤
  │     │ docs/verifiability.md is    │               │ An M1 deliverable,  │
  │ 2   │ still empty                 │ Aviel         │ and the biggest     │
  │     │                             │               │ risk                │
  ├─────┼─────────────────────────────┼───────────────┼─────────────────────┤
  │     │ The M1 submission branch    │ Was Tevel     │ Required for        │
  │ 3   │ and the .txt link           │ (#2), who is  │ submission; someone │
  │     │                             │ unavailable   │  must take it over  │
  ├─────┼─────────────────────────────┼───────────────┼─────────────────────┤
  │     │ Tevel's 3 remaining notes:  │               │ Small, but they're  │
  │ 4   │ Shared Extractor ADR §5,    │ Unassigned    │ inconsistencies the │
  │     │ README.md ("flags"), her    │               │  lecturer could     │
  │     │ journal links               │               │ spot                │
  ├─────┼─────────────────────────────┼───────────────┼─────────────────────┤
  │     │ Journal order: "newest on   │               │ One quick decision, │
  │ 5   │ top" (the guidelines) or    │ Group         │  so the docs match  │
  │     │ oldest first (what everyone │               │ practice            │
  │     │  does)                      │               │                     │
  ├─────┼─────────────────────────────┼───────────────┼─────────────────────┤
  │ 6   │ Check that the two Mermaid  │ Anyone, after │ Never checked       │
  │     │ diagrams render on GitHub   │  the merge    │ visually            │
  └─────┴─────────────────────────────┴───────────────┴─────────────────────┘

  Items 3 and 4 are the ones nobody owns at the moment. Raise them with the
  group today.

  For your own routine: today's work (#10, and checking #9) needs a 2026-12-06
  journal entry and an export at the end of the session. When you're done for
  today, tell me. I'll write the entry, and after you /export
  history/2026-12-06-shay-pr9-check.md I'll commit both.

> undestood, so we are cleared, just need to push our PR into Roni's brach and
  merge his right?

● Almost. The push is already done:

  1. Our part is done. PR #10 is pushed and open into Roni's branch, so there's
     nothing left for us to push.
  2. Roni merges #10 into his branch. Then #9 contains our fixes too.
  3. The group reviews #9 and merges it into main, with "Create a merge commit",
     not squash.

  On our side, only the end-of-session routine is left: when you're done for
  today, I'll write the 2026-12-06 journal entry, and you run /export
  history/2026-12-06-shay-pr9-check.md. I'll commit both on our branch. If #10
  is merged by then, they'll need a small PR of their own.

  The team is not fully done yet: the M1 submission branch and the .txt link,
  Tevel's 3 small notes, and Aviel's verifiability.md still need owners before
  12-08. None of these block our work.

> the new PR we opened Roni needs to accept and and merge the two commits into
  his branch?

● Yes. PR #10 has roni/specs as its target, so Roni opens it, checks the two
  commits and clicks merge. They then become part of his branch, and #9 includes
  them automatically. He doesn't need to do anything else to #9.

  Send him the link: https://github.com/tevel-schlez/ReceiptLens/pull/10

  He can use any merge option for #10, since it's only two commits. The one that
  matters is merging #9 into main with "Create a merge commit", so your commits
  keep your name in main.

> I'll tell him, anything else before we submit? baseline results on our
  dataset and aviel part needed right?

● I'll check the lecturer's M1 requirements, so the list is exact and not from
  memory:

  Ran 4 shell commands (ctrl+o to expand)

● Not quite. Baseline results are an M2 deliverable, not M1. M1 only needs the
  baseline defined, and it is: Tesseract plus regular expressions, in the
  glossary and the Shared Extractor ADR. Our CORD measurement in §10 is extra
  evidence, but not required.

  This is the lecturer's M1 list (Project Topics §1.3, and the syllabus) against
  what we have:

  ┌──────────────────────────────┬──────────────────────────────────────────┐
  │        M1 deliverable        │                  Status                  │
  ├──────────────────────────────┼──────────────────────────────────────────┤
  │ Requirements, each           │ Done: Roni's specs, each requirement     │
  │ classified                   │ with a Type                              │
  ├──────────────────────────────┼──────────────────────────────────────────┤
  │ Each requirement assessed    │ Missing: Aviel's verifiability.md is     │
  │ for verifiability            │ empty                                    │
  ├──────────────────────────────┼──────────────────────────────────────────┤
  │ Verification placement per   │ Missing: the same file                   │
  │ major requirement            │                                          │
  ├──────────────────────────────┼──────────────────────────────────────────┤
  │ Domain model and glossary    │ Done: ours                               │
  ├──────────────────────────────┼──────────────────────────────────────────┤
  │ System spec                  │ Done: Roni's OpenSpec change             │
  ├──────────────────────────────┼──────────────────────────────────────────┤
  │ AI scope decision (where AI  │ Done: Roni's proposal and domain-model   │
  │ is and isn't used)           │ §7                                       │
  ├──────────────────────────────┼──────────────────────────────────────────┤
  │ Dataset snapshot and split   │ Missing: ADR 7 is "Pending", no owner,   │
  │ (dev/test, with test sealed) │ no split file or fetch script in the     │
  │                              │ repo                                     │
  ├──────────────────────────────┼──────────────────────────────────────────┤
  │ Draft thresholds (quality,   │ Missing: also ADR 7                      │
  │ cost per receipt, latency)   │                                          │
  └──────────────────────────────┴──────────────────────────────────────────┘

  So there are two gaps, not one:
  1. Aviel's verifiability.md: a verifiability assessment for each requirement,
     and where each major requirement is verified. AP-1 to AP-8 should be among
     its claims.
  2. ADR 7, which has no owner:
     - Dataset split: CORD already ships with a fixed 800/100/100 train/dev/test
       split, so this can be small: use CORD's split, plus a script that
       fetches the data and checks a checksum, with test sealed.
     - Draft thresholds: first-draft numbers for total exact match, Auto-post
       Precision, cost per receipt and latency. §10 gives a useful anchor:
       Auto-post Coverage can't exceed 90% even with perfect reading.

  The second one is the biggest risk, because nobody owns it. It's also close to
  what you already did: the CORD fetch is already in cord_contract_check.py. If
  the group agrees, you could take it as a small extra task.

  Add the submission branch and the .txt link (Tevel's task, and she's
  unavailable) and Tevel's 3 small notes, and that's everything left before
  submitting.

  I read the M1 list from the lecturer's files, but not the lab notes Aviel
  mentioned. If those add requirements, they're not in this list.

> I see, so what should I tell group of whats left? after Roni merges ours and
  his?

● Written for: the team group chat, in Hebrew and kept short.

  ---

  )12/08( השגהה דע ראשנ המ

  :םיגוזימ
  1. .ולש branch-ה ךותל )ילש םינוקיתה( PR #10 תא גזממ ינור
  2.  ,squash אלו Create a merge commit םע main-ל םיגזממו PR #9 לע םירבוע םלוכ
     .ותוא בתכש ימ לש םשה םע ראשיי commit לכש ידכ

  :הצרמה לש M1 תושירד יפל רסח דועש המ
   התוא תמאל רשפא םא בותכל ךירצ השירד לכל .קיר ןיידע verifiability.md :לאיבא .3
  .הזמ קלח תויהל םיכירצ AP-8 דע AP-1 .תיזכרמ השירד לכ םיתמאמ הפיאו ,ךיאו
  4. ADR 7, עגרכ יארחא ילב:
  -  תמייק רבכש הקולחב שמתשהל רשפא :)רוגס ראשנ test-שכ ,dev/test( הטאדה תקולח
    .checksum קדובו הטאדה תא דירומש טפירקס ףיסוהלו ,CORD-ב
  - .הבוגת ןמז ,הלבקל תולע ,קויד :םיינושאר םיפס
  - .הז תא תחקל לוכי ינא
  5. .חקייש והשימ ךירצ .הנימז אל איהו ,לבת לש היה הז :txt.-ה רושיקו השגהה ףנע
  6.  לש ADR-ה :)PR #9-ב םתוא ןייצ ינור( לבת לש םיצבקב םינטק םינוקית 3
      והשימ ךירצ .הלש לנרו'גב םירושיקהו ,README-ב "flags" הלימה ,Extractor-ה
     .חקייש

  :הנטק הטלחה
  םישוע ונלוכש ומכ ,םיכיראת רדס יפל וא ,תויחנהב בותכש ומכ ,הלעמל שדח :לנרו'גה .7
  ?לעופב

   ךירצש ומכ תוגצומ domain model-ב תומרגאידהש קודבי והשימש ,גוזימה ירחאו
  .GitHub-ב

  ---

  The message offers you for item 4, which you can remove if you don't want it.
  Items 5 and 6 are left open so the group can decide who takes them.

> Ill ask them before doing anything, also we need to fill ADR7 rwqureiemnts
  for the split of the dataset, the script that downalods it and what else?

● I'll read what Roni's ADR 7 placeholder already says, so the list builds on
  it:

  Ran 1 shell command (ctrl+o to expand)
● Roni already wrote a solid draft of ADR 7: a split table, a threshold table
  and some agreed leanings. It's marked "Pending" with no owner, and nothing is
  built yet. So the work is to decide the draft and make it real.

  What ADR 7 needs:

  1. Decide the split.
     - Roni's draft: dev = 500 CORD train + 100 validation receipts,
       test-official = CORD's 100 test receipts (sealed), test-extended = 300
       more train receipts (sealed), and a CI slice of about 30 receipts from
       dev.
     - The group confirms it, and someone asks course staff whether
       test-extended is acceptable (his draft already notes that).
     - The split must be fixed by receipt IDs, not chosen at random on each run.
  2. The files that make it real. This is the main missing work.
     - Split manifest: a committed file listing which receipt IDs belong to each
       set.
     - Fetch script: downloads CORD from Hugging Face, checks a SHA-256 checksum
       for each file, and writes dev and test separately. Our
       cord_contract_check.py already downloads CORD, so it's a starting point.
     - Sealing test: for example, the script fetches test only with an explicit
       flag, and nothing reads it before W6.
  3. Agree the draft thresholds.
     - Roni's table already covers all three kinds the brief asks for: quality,
       cost per receipt and latency.
     - The group agrees to them, and they stay "draft" until M2 fixes them.
     - One cross-check: target Auto-post Coverage of at least 40% is well below
       our measured ceiling of 90%, so it's realistic.
  4. The red-team set: the brief requires one for every project. For M1, a short
     plan is enough: about how many receipts, and where they come from (for
     example our own photos with instructions printed on them), scored
     separately. His threshold table already has a row for it.
  5. The team-labelled dimension: Expense Category. The labelling itself, with
     two people labelling at least 100 receipts and Cohen's κ, is M2 work. ADR 7
     should only state the plan: who labels, using the CAT-06 rule for mixed
     receipts.

  Two knock-on changes:
  - The thresholds should become requirements in Roni's OpenSpec (his ADR says
    they're "left out of the spec for now"), so that Aviel's verifiability.md
    can point to them.
  - Our part: the domain model and glossary use "dev" to mean the 100 CORD
    validation receipts. ADR 7 would make dev 600 receipts. Once it's decided,
    I'll update §10 to say "CORD validation split" and add dev/test to the
    glossary, so the term has one meaning.

  Not part of ADR 7: baseline results, which are M2.

  The biggest piece is item 2, the manifest and the fetch script. Items 1 and 3
  are mostly agreeing to what Roni already wrote.

> can u summerize of whats needed regarding to the baseline and dataset in 2-3
  sentances, hebrew

● Baseline: for M1 it only needs to be defined, and it already is: Tesseract םע
  regex. ב קר תושרדנ ולש תואצותה-M2.

  :יארחא ילבו הטויטב ןיידעש ,ADR 7 תא רוגסל ךירצ :הטאד
  - .רוגס ראשנ test-שכ ,dev/test-ל הקולחה לע טילחהל
  - .קלח לכל תוכייש תולבק וליא טרפמש ץבוק בותכל
  - .checksum קדובו CORD תא דירומש טפירקס בותכל
  -  הטויט שי רבכ ינורל .)הבוגת ןמז ,הלבקל תולע ,קויד( םיינושארה םיפסה תא רשאל
    .םהלש

> Good, ill notify the group for these, for now our part is done yes?

● Yes, our part is done. PR #10 just waits for Roni to merge it. The one
  possible follow-up is small: once ADR 7 decides the split, the meaning of
  "dev" in our domain model and glossary needs updating.

  What's left for today is the session routine. If you're finishing now:
  1. I'll write today's journal entry (2026-12-06): the check of PR #9, the two
     fixes in #10, the M1 gap list and the messages to the group.
  2. You run /export history/2026-12-06-shay-pr9-check.md.
  3. I'll commit both onto the #10 branch, so they arrive with it.

  Do it before Roni merges #10. If he merges first, it needs a separate small
  PR. Should I write the entry now?