
> /openspec-explore
  ⎿  Interrupted · What should Claude do instead?

> /openspec-explore im writing the M1 specs for the project: ReceiptLens turns
receipt photos into an auditable expense ledger. It uses AI to extract receipt
details, checks the totals, and flags discrepancies for human review.

help me:
1. Split the system into OpenSpec capabilities.
2. For each, decide what's in scope and explicitly out of scope for the
project.
3. Mark which parts use AI and which must stay deterministic.
4. List the open questions and assumptions that will need an ADR later.

● I'll check what the project already says before splitting anything.

  Read 1 file, ran 3 shell commands (ctrl+o to expand)

● CORD's published release dropped store_info, and its labels include discounts
  and tax-inclusive prices that the brief's formula omits, so I'll measure that
  on the train split only and leave test sealed. · summary

  Ran 1 shell command (ctrl+o to expand)

● The row API refuses this dataset because the image column is too large. I'll
  read only the label column from the train parquet files, using a throwaway
  venv in the scratchpad.

  Ran 1 shell command · 1 failed (ctrl+o to expand)

● There's no Python on this machine, so I'll use Node with a small parquet
  reader, still in the scratchpad.

  Did not run 1 call (ctrl+o to expand)
  ⎿  $ S="/c/Users/Roni/AppData/Local/Temp/claude/60dfdddd4aef3eb0/53ebfd66-e948-4ed7-97a8-40242ef24153/scratchpad"; mkdir -p "$S/tool"; cd "$S/tool"; npm init -y >/dev/null 2>&1; npm i hyparquet hyparquet-compressors --ignore-scripts 2>&1 | tail -2
     cat > pull.mjs <<'E'…
  ⎿  Blocked by auto mode
     │ Auto mode: [Undermining Oversight]

● I propose 14 capabilities, with AI in only two of them plus one half-AI loop.
  Nothing has been written to the repo. Everything below is a proposal unless I
  mark it as coming from the course brief (openspec/Project%20Topics.md).

  Findings that affect the specs

  1. CORD can't score merchant or date. Its README says store_info was removed.
     The 30 published classes cover only menu, void menu, subtotal and total. So
     the brief's baseline "regex for total and date" can only be scored for
     total on CORD. SROIE has few fields, so check it for the rest.
  2. The brief's formula is incomplete. CORD also labels discounts, other
     service charges, sub-items, voided items and whether a price includes tax.
     subtotal + tax + service = total will reject some correctly read receipts.
  3. Adding up is not the same as being correct. A repair prompt that says
     "these must sum to X" can push the model to invent numbers that fit.
  4. A 99% auto-post precision target can't be shown on 100 receipts. With 60
     auto-posted and zero errors, the one-sided 95% lower bound is only about
     95%.
  5. "Human confirmed" has a loophole. An agent could edit a line item until the
     sum works, then post it.

  I couldn't measure how often finding 2 occurs. I tried to read only the labels
  from CORD's train split:
  - The hosted row API refused the request.
  - This machine has no Python.
  - The Node route (installing a parquet reader in the scratchpad) was blocked
    by the permission classifier, and I didn't work around it.

  test was not touched.

  1. Capabilities

   cli     web-gui     agent-tools      (thin, no business logic)
    |         |             |
    +---------+-------------+
              v
       application-api
              |
              v
    receipt-ingestion
              |
              v
    receipt-extraction [AI] <-------- extraction-repair [AI + D]
              |                              ^
              v                              |
    receipt-validation --- fail, budget left-+
              |
              | pass, uncheckable, or budget spent
              v
    expense-categorization [AI]
              |
              v
    posting-policy --- needs review ---> human-review
              |                              |
              | auto-post                    | confirmed
              v                              v
    expense-ledger <-------------------------+

    Shared by AI steps: model-gateway
    Offline only:       extraction-evaluation

  2 and 3. Scope and AI boundary

  D = must stay deterministic.

  Capability: receipt-ingestion
  AI?: D
  In scope: Upload, image storage, queue, status, content-hash duplicates
  Out of scope: Email or bank import, PDFs, multi-receipt photos, matching two
    photos of one receipt
  ────────────────────────────────────────
  Capability: receipt-extraction
  AI?: AI
  In scope: Image to typed receipt, null when unreadable, one interface for
    VLM and Tesseract baseline
  Out of scope: Inferring missing values, fine-tuning, handwriting
  ────────────────────────────────────────
  Capability: extraction-repair
  AI?: Mixed
  In scope: Re-prompt is AI. Trigger, budget, stop rule and attempt history
    are D. Can be disabled for measurement
  Out of scope: Computing the "right" number, unbounded retries, lookups
    outside the image
  ────────────────────────────────────────
  Capability: receipt-validation
  AI?: D
  In scope: Amount parsing, currency code, arithmetic checks, named violations
  Out of scope: FX conversion, tax-law checks, fraud detection
  ────────────────────────────────────────
  Capability: expense-categorization
  AI?: AI
  In scope: One category from a closed list. Enum check and fallback are D
  Out of scope: User-made categories, learning per user, affecting amounts
  ────────────────────────────────────────
  Capability: posting-policy
  AI?: D
  In scope: Auto-post or review, with reason codes
  Out of scope: LLM judge at runtime, model self-confidence, learned
    thresholds
  ────────────────────────────────────────
  Capability: human-review
  AI?: D
  In scope: Queue, correction, confirm, reject, re-validation, improvement-log
    data
  Out of scope: Multi-step approval, assignment, AI-suggested corrections
  ────────────────────────────────────────
  Capability: expense-ledger
  AI?: D
  In scope: Append-only events, posting, reversal, audit trail, query, CSV
    export, monthly totals
  Out of scope: Double-entry accounting, reimbursements, tax filing,
    accounting-tool sync
  ────────────────────────────────────────
  Capability: model-gateway
  AI?: D around AI
  In scope: Provider by config, schema checks, retry and fallback,
    OpenTelemetry cost, token and latency data
  Out of scope: Business rules, self-hosted training
  ────────────────────────────────────────
  Capability: application-api
  AI?: D
  In scope: OpenAPI, shared operations, errors, idempotency, dry-run, roles
  Out of scope: Multi-tenancy, SSO, public cloud API
  ────────────────────────────────────────
  Capability: cli
  AI?: D
  In scope: Human output, versioned --json, exit codes
  Out of scope: Its own business rules
  ────────────────────────────────────────
  Capability: web-gui
  AI?: D
  In scope: Image beside fields, review queue, dashboard
  Out of scope: Native mobile app, offline use
  ────────────────────────────────────────
  Capability: agent-tools
  AI?: D
  In scope: MCP primitives, dry-run, AGENTS.md
  Out of scope: Built-in chatbot, agent as human approver
  ────────────────────────────────────────
  Capability: extraction-evaluation
  AI?: D scoring, AI judge offline
  In scope: F1, tree-edit accuracy, total exact match, baseline, repair
    ablation, red-team set, CI slice
  Out of scope: Judge making live decisions, tuning on test

  Boundary rules that belong in the specs:
  - AI output is always a candidate. It can't write to the ledger, and the
    domain core imports no LLM SDK.
  - Validation has three results: pass, fail and uncheckable. Uncheckable goes
    to review, because the pitch requires satisfied arithmetic or a human.
  - Receipt content is untrusted at four points: the VLM, the categorizer, MCP
    responses and CSV export (formula injection).

  Draft auto-post requirement:

  ▎ A receipt is auto-posted only if its schema is valid, required fields are
  ▎ present, every applicable check passes, the total is covered by at least one
  ▎ check, and it is not a duplicate. Otherwise it goes to review with at least
  ▎ one reason code.

  Report precision (auto-posted receipts whose labelled amounts all match)
  together with coverage (auto-posted ÷ ingested). Either one alone can be
  gamed.

  4. Open questions and assumptions for ADRs

  Decide for M1

  ┌─────┬────────────────────────┬──────────────────────────────────────────┐
  │  #  │        Question        │             Proposed default             │
  ├─────┼────────────────────────┼──────────────────────────────────────────┤
  │     │ One ledger entry per   │                                          │
  │ 1   │ receipt or per line    │ Per receipt, with line items as evidence │
  │     │ item?                  │                                          │
  ├─────┼────────────────────────┼──────────────────────────────────────────┤
  │     │ Which arithmetic rules │ Include discounts, other charges and     │
  │ 2   │  and rounding          │ tax-inclusive receipts; zero tolerance   │
  │     │ tolerance?             │ until measured                           │
  ├─────┼────────────────────────┼──────────────────────────────────────────┤
  │ 3   │ Can repaired receipts  │ No, until their precision is measured    │
  │     │ auto-post?             │ separately                               │
  ├─────┼────────────────────────┼──────────────────────────────────────────┤
  │     │ What if the date is    │ Review in production, but evaluate CORD  │
  │ 4   │ missing?               │ with a profile that omits date,          │
  │     │                        │ otherwise coverage could collapse        │
  ├─────┼────────────────────────┼──────────────────────────────────────────┤
  │     │ Who can confirm, and   │ Human-scoped credential; agents can only │
  │ 5   │ how is it enforced?    │  propose corrections. An agent can run   │
  │     │                        │ the CLI, so labels aren't enough         │
  ├─────┼────────────────────────┼──────────────────────────────────────────┤
  │ 6   │ What does currency     │ Exact amount plus currency code, no FX,  │
  │     │ normalisation mean?    │ configured default if none is printed    │
  ├─────┼────────────────────────┼──────────────────────────────────────────┤
  │     │ Which dataset split    │ Keep CORD test sealed, set the target as │
  │ 7   │ and threshold?         │  a confidence bound, consider a larger   │
  │     │                        │ hold-out                                 │
  ├─────┼────────────────────────┼──────────────────────────────────────────┤
  │     │                        │ Closed list. CORD is shops and           │
  │ 8   │ Which categories?      │ restaurants, so check the spread before  │
  │     │                        │ relying on κ                             │
  └─────┴────────────────────────┴──────────────────────────────────────────┘

  Can wait for design

  ┌─────┬───────────────────────────────────┬────────────────────────────────┐
  │  #  │             Question              │        Proposed default        │
  ├─────┼───────────────────────────────────┼────────────────────────────────┤
  │ 9   │ Provider, model and fallback      │ Choose on dev quality, cost    │
  │     │                                   │ and latency                    │
  ├─────┼───────────────────────────────────┼────────────────────────────────┤
  │ 10  │ Repair limit in attempts and      │ Compare 0, 1 and 2 attempts    │
  │     │ tokens                            │                                │
  ├─────┼───────────────────────────────────┼────────────────────────────────┤
  │ 11  │ Event store, queue and object     │ Postgres for events and queue, │
  │     │ store                             │  if load allows                │
  ├─────┼───────────────────────────────────┼────────────────────────────────┤
  │ 12  │ Correcting a posted entry         │ Reversal plus a new posting,   │
  │     │                                   │ never an edit                  │
  ├─────┼───────────────────────────────────┼────────────────────────────────┤
  │ 13  │ Does changing the model           │ No; store model and prompt     │
  │     │ re-process old receipts?          │ version                        │
  ├─────┼───────────────────────────────────┼────────────────────────────────┤
  │ 14  │ Image retention and third-party   │ Undecided                      │
  │     │ API privacy                       │                                │
  ├─────┼───────────────────────────────────┼────────────────────────────────┤
  │ 15  │ Same receipt photographed twice   │ Known limitation; consider a   │
  │     │                                   │ match flag later               │
  ├─────┼───────────────────────────────────┼────────────────────────────────┤
  │ 16  │ Python/Next.js or another stack?  │ Follow the brief; deviations   │
  │     │                                   │ need an ADR                    │
  └─────┴───────────────────────────────────┴────────────────────────────────┘

  Assumptions to confirm:
  - One organisation and one ledger.
  - One receipt per image.
  - Printed text only.
  - CORD amounts are rupiah.
  - Hosted models may have seen CORD in training.

  M1 gaps in the repo: verifiability.md (docs/verifiability.md) is empty, the
  official glossary has no entries, and there is no dataset snapshot or split,
  or AGENTS.md.

  First decision

  Should one receipt create one ledger entry, or one entry per line item? This
  fixes your domain model, where a category attaches, and what a "posted number"
  means for precision. I recommend one per receipt: it's easier to reverse, and
  one misread item name doesn't create a bad posting. The cost is that a
  supermarket receipt mixing food and office supplies gets only one category.

  Once that's settled, the next questions are 2, 3 and 5. After those,
  /opsx:propose can turn this into a change.

> /autocompact auto all
  ⎿  Autocompact is on auto, near 400k, for your 1M models

> i agree with your recomandtaion
  ⎿  1 skill available

● Recorded as confirmed: one receipt creates one ledger entry, with line items
  kept as evidence. I'm reading your agreement as covering that decision only,
  so the other ADR defaults remain proposals until you confirm them.

  What this settles

  - Invariant: a receipt has at most one active ledger entry. A correction after
    posting means reversing that entry and creating a new one.
  - Category belongs to the ledger entry, so mixed-purchase receipts get one
    category.
  - Posted number means the entry's total. This changes my earlier precision
    definition:
    - Primary auto-post precision: the share of auto-posted receipts whose
      posted total matches the label.
    - Secondary, stricter metric: the share whose labelled amounts all match. A
      receipt can have a correct total but misread line items, which weakens its
      evidence.

  Next: which arithmetic rules count? (ADR 2)

  I recommend three checks, each returning pass, fail or uncheckable:

   A. Line      quantity x unit price - line discount = line amount
   B. Subtotal  sum(line amounts, incl. priced sub-items, excl. voided)
                = subtotal
   C. Total     subtotal - discount + service + other charges
                + printed rounding
                + tax (only if tax is not already in prices) = total

  - If no subtotal is printed, C uses the sum from B in its place.
  - Tolerance is zero. Rounding counts only when it is printed on the receipt,
    which leaves no hidden allowance for errors.
  - uncheckable on A alone doesn't block posting, because many receipts don't
    print unit prices. C must pass.
  - If B is checkable, it must pass.

  The difficult part is tax, because a receipt may not say whether its prices
  already include it:

  Option: 1. Accept either, record which
  How it works: C passes if tax-inclusive or tax-exclusive works
  Benefit: More receipts auto-post, with no AI judgement
  Cost: Two ways to pass, so wrong readings pass more often
  ────────────────────────────────────────
  Option: 2. Require printed evidence
  How it works: Use only the treatment printed on the receipt, otherwise
    uncheckable
  Benefit: Strictest check
  Cost: More human review, and the model must read the indicator correctly
  ────────────────────────────────────────
  Option: 3. Fixed setting
  How it works: One treatment per currency or organisation
  Benefit: Simplest
  Cost: Rejects valid receipts that use the other treatment

  I recommend option 1. It stays deterministic, and the recorded treatment lets
  you measure precision separately for each. If the tax-inclusive passes turn
  out less precise on dev, you can tighten to option 2 before fixing your M2
  thresholds.

  There's one catch. Under the tax-inclusive treatment, tax drops out of the
  equation, so a misread tax amount goes unnoticed. The posted total is still
  checked, but the spec should mark that tax amount as unverified.

  Do you agree with checks A–C and option 1 for tax? After this, the next
  decision is whether repaired receipts can auto-post.

> back to 1, why does one recipt has to have only one category and not a mix?
  i agreed that every entry is a receipt that has products as evidence, not to
  the hard block on mixed buys and ledgers

● It doesn't have to. I bundled two separate decisions: "one entry per receipt"
  and "one category per entry". The single category was there for simplicity, so
  I'm withdrawing it along with the line that mixed receipts get one category.

  Confirmed: one ledger entry per receipt, with products as evidence. Mixed
  purchases are allowed.

  Proposed: one entry, several category allocations

  Receipt 1 ---- 0..1 active LedgerEntry 1 ---- 1..* CategoryAllocation
     |                  (total)                   (category, amount)
     |
     +--- 0..* LineItem (amount, category)

  Invariant: sum(allocations) = entry total, exactly

  AI assigns a category to each line item, and deterministic code computes the
  money. For example:

  ┌─────────────────┬──────┬────────┬─────┐
  │                 │ Food │ Office │ Sum │
  ├─────────────────┼──────┼────────┼─────┤
  │ Line items      │ 60   │ 40     │ 100 │
  ├─────────────────┼──────┼────────┼─────┤
  │ Share of 10 tax │ 6    │ 4      │ 10  │
  ├─────────────────┼──────┼────────┼─────┤
  │ Allocation      │ 66   │ 44     │ 110 │
  └─────────────────┴──────┴────────┴─────┘

  Single-category receipts simply have one allocation. Correcting or reversing
  the entry still covers the whole receipt, so there's no need for several
  entries.

  What it changes

  - Shared amounts: tax, service and receipt-level discounts are split in
    proportion to line amounts. Item discounts stay with their item. A fixed
    rule assigns leftover rounding units so the sum is always exact.
  - Posted numbers: these now include the allocation amounts, so my "total only"
    definition from the last message no longer holds. Primary precision should
    require both the total and the line amounts used in the split to match their
    labels.
  - Arithmetic: check B (line items add up to the subtotal) must pass for a
    mixed receipt to auto-post. If it is uncheckable, the receipt goes to
    review.
  - No readable line items: the categorizer gives one category for the whole
    receipt.
  - Categorization quality: measured per line item, and by the share of money
    put in the right category. A wrong category doesn't break the arithmetic, so
    validation can't catch it.

  The main costs are more labelling, because categories are now per item, and
  more AI output to evaluate. The ≥100 labelled items should also come from many
  different receipts, since items on one receipt tend to be alike. The brief
  only says that an LLM assigns "an expense category", so confirm with the
  course staff that per-item labels meet that requirement.

  What did you mean by "ledgers"?

  Mixed categories work within one ledger. Mixed ledgers would mean part of a
  receipt goes to, say, Personal and part to Business. My earlier assumption of
  one organisation and one ledger would rule that out, and you haven't agreed to
  it.

  I recommend mixed categories in a single ledger for this project. Multiple
  ledgers also need rules for access, splitting entries and reversing them
  together, and the brief doesn't ask for any of that.

  Should one receipt be able to split across several ledgers, or is splitting
  across categories enough? Once that's clear, we can return to the arithmetic
  checks and tax treatment.

> i agree, split categories is enough, one ledger

● Confirmed so far
  - One ledger for the project.
  - One ledger entry per receipt, with products as evidence.
  - A receipt can split across categories through allocations that add up
    exactly to its total.

  I'm treating the allocation model as agreed. Its finer rules, such as how
  leftover rounding units are assigned, are still proposals.

  A simplification

  I suggested splitting tax, service and discounts separately. Since each is
  shared in proportion to line amounts, one formula gives the same result before
  rounding:

  allocation(category) = total x (category's line amounts / all line amounts)

  In the earlier example, food is 110 x 60/100 = 66. The formula also gives the
  same result whether tax is included or added, so choosing the wrong tax
  treatment can't distort the category split. The limit is that it's approximate
  when items are taxed at different rates or some are exempt, and the spec
  should say so.

  Back to arithmetic (ADR 2)

  ┌──────────┬─────────────────────────────────┬───────────────────────────┐
  │  Check   │              Rule               │    Needed to auto-post    │
  ├──────────┼─────────────────────────────────┼───────────────────────────┤
  │ A. Line  │ quantity x unit price - line    │ Must not fail;            │
  │          │ discount = line amount          │ uncheckable is allowed    │
  ├──────────┼─────────────────────────────────┼───────────────────────────┤
  │ B.       │                                 │ Must not fail; must pass  │
  │ Subtotal │ sum of line amounts = subtotal  │ if the receipt has        │
  │          │                                 │ several categories        │
  ├──────────┼─────────────────────────────────┼───────────────────────────┤
  │          │ subtotal - discount + service + │                           │
  │ C. Total │  other charges + printed        │ Must pass                 │
  │          │ rounding + tax if not included  │                           │
  │          │ = total                         │                           │
  └──────────┴─────────────────────────────────┴───────────────────────────┘

  Tolerance is zero, and C may pass with tax included or added, with the
  treatment recorded (option 1).

  If no subtotal is printed, C uses the sum of line amounts. For a mixed
  receipt, that makes B uncheckable, so my rule above would send it to review. I
  think that's too strict: C already checks those lines against the printed
  total. I'd let C stand in for B in that case.

  There is one gap to close: an empty field can mean two things.

  ┌───────────────┬─────────────────────────┬───────────────────────────────┐
  │  Extracted    │         Meaning         │        Treatment in C         │
  │     state     │                         │                               │
  ├───────────────┼─────────────────────────┼───────────────────────────────┤
  │ not_printed   │ The receipt has no such │ Counts as 0                   │
  │               │  line                   │                               │
  ├───────────────┼─────────────────────────┼───────────────────────────────┤
  │ unreadable    │ A line exists but can't │ C is uncheckable, so it goes  │
  │               │  be read                │ to review                     │
  └───────────────┴─────────────────────────┴───────────────────────────────┘

  Without this distinction, an unreadable discount or tax would silently become
  0. The model reports the state and can be wrong. C will usually catch that,
  but not always: a missed tax line still passes if tax happens to be included,
  though the total remains correct.

  Do you agree with checks A–C, accepting either tax treatment, and the two
  empty-field states? If so, next is whether a repaired receipt can auto-post.

> need to clarify, if a line in A needs review (or correction by the loop) C
  also cannot pass for the same reason.
  if all lines in A are ok than C must pass the arithmatic checks, If theres B
  C will rely on that, if notC will sum the lines in A instead. if tax is
  missing it can be count as 0 but must not zero out the total. did i
  understand you correctly?

● Mostly yes, with two adjustments: the A-to-C link, and "missing" tax.

  ┌───────────────────────────┬─────────────────────────────────────────────┐
  │      Your statement       │                   Verdict                   │
  ├───────────────────────────┼─────────────────────────────────────────────┤
  │ If a line fails A, C      │ The result is right, but the mechanism      │
  │ can't pass either         │ differs. The receipt can't auto-post, but C │
  │                           │  may still pass as a separate check         │
  ├───────────────────────────┼─────────────────────────────────────────────┤
  │ If A is OK, C must still  │ Correct. B must also not fail               │
  │ pass                      │                                             │
  ├───────────────────────────┼─────────────────────────────────────────────┤
  │ C uses the subtotal if    │ Correct. C uses the printed subtotal, and B │
  │ there is one, otherwise   │  separately checks that the lines add up to │
  │ it sums the lines         │  it                                         │
  ├───────────────────────────┼─────────────────────────────────────────────┤
  │ Missing tax counts as 0   │ Correct only if no tax is printed. If a tax │
  │ and doesn't zero the      │  line exists but is unreadable, C is        │
  │ total                     │ uncheckable and the receipt goes to review  │
  └───────────────────────────┴─────────────────────────────────────────────┘

  Tax is only ever added, so a 0 can't erase anything. The total is the printed
  amount and is never replaced by our calculation. A missing, unreadable, zero
  or negative total should go to review.

  Why keep A and C separate?

  Suppose the printed subtotal and total are both 24, but quantity is misread as
  3:

  A: 3 x 12 = 36, line amount 24     fail
  B: line amounts 24 = subtotal 24   pass
  C: subtotal 24 = total 24          pass
  Receipt                            no auto-post

  This shows the mistake is probably in the quantity or unit price. If A's
  failure also marked C as failed, the repair loop and reviewer would look at
  the total too.

  Your rule fits when no subtotal is printed, because C then depends directly on
  the lines. There I'd mark C uncheckable (blocked by A) until the line is
  fixed.

  Clarified rule

  1. Any A fails                         -> repair or review
     (no subtotal: C is also uncheckable)
  2. Any line amount unreadable          -> repair or review
  3. B fails                             -> repair or review
  4. C fails or is uncheckable           -> repair or review
  5. Mixed categories, B uncheckable     -> review, unless there is
                                            no printed subtotal and C passes
  6. Otherwise                           -> arithmetic allows auto-post

  - Lines with no printed quantity or unit price are uncheckable in A, which is
    not a failure, so C can still pass.
  - Rule 2 is new. A hidden line has no known category or amount, so it can't be
    allocated even when the printed subtotal and total agree.
  - Rule 6 covers arithmetic only. The date, duplicate and schema checks still
    apply.
  - Repair or review means repair runs while budget remains, then review.
    Whether repaired receipts may auto-post is still undecided.

  Is this the rule you want, including rule 2? If so, I'll count ADR 2 as
  settled, and we'll decide on repaired receipts next.

> i agree with one small caviate, rule 2 is a good addition but it makes me
  worry about the review queue that will be built, maybe in some cases like a
  line in A fails but B and C agree and pass should still be added to the
  ledger and the queue and when its reviewed update the ledger entry (not
  delete and reallocate but just update the data) if it could work than it
  could be done as long as C passes regardless of A and B (of course if theres
  no subtotals C cannot pass)

● Yes, that works, and it fits the pitch as long as we post only what the
  arithmetic supports. It means posting doesn't have to wait for review, but the
  number of receipts to review stays the same.

  I read "no subtotal means C cannot pass" as applying only to this exception. A
  receipt with clean lines and no printed subtotal can still pass C using the
  sum of its lines.

  Three outcomes instead of two

  ┌────────────────────────┬───────────────────────┬───────────────────┐
  │        Outcome         │        Ledger         │   Review queue    │
  ├────────────────────────┼───────────────────────┼───────────────────┤
  │ Auto-post              │ Posted                │ No                │
  ├────────────────────────┼───────────────────────┼───────────────────┤
  │ Post with review (new) │ Posted as provisional │ Yes, non-blocking │
  ├────────────────────────┼───────────────────────┼───────────────────┤
  │ Hold for review        │ Not posted            │ Yes, blocking     │
  └────────────────────────┴───────────────────────┴───────────────────┘

  The blocking queue gets shorter, and reviewers can handle it first.

  What gets posted

  This table assumes a printed subtotal and that C passes. Repair runs first
  while budget remains.

  ┌────────────────┬─────────────┬─────────────┬────────────────────────────┐
  │       A        │      B      │   Outcome   │        Allocations         │
  ├────────────────┼─────────────┼─────────────┼────────────────────────────┤
  │                │             │ Post with   │ Split by category, because │
  │ Fail           │ Pass        │ review      │  the line amounts still    │
  │                │             │             │ add up                     │
  ├────────────────┼─────────────┼─────────────┼────────────────────────────┤
  │ Any            │ Fail        │ Post with   │ Whole total goes to        │
  │                │             │ review      │ unallocated                │
  ├────────────────┼─────────────┼─────────────┼────────────────────────────┤
  │ Unreadable     │ Uncheckable │ Post with   │ Whole total goes to        │
  │ line amount    │             │ review      │ unallocated                │
  ├────────────────┼─────────────┼─────────────┼────────────────────────────┤
  │ Pass or        │ Pass        │ Auto-post   │ Split by category          │
  │ uncheckable    │             │             │                            │
  └────────────────┴─────────────┴─────────────┴────────────────────────────┘

  - unallocated protects your pitch. When B fails, C supports the total but
    nothing supports the category amounts. Posting a split would put numbers in
    the ledger that neither arithmetic nor a human has verified.
  - Still held: C fails or is uncheckable, there is an A failure or unreadable
    line with no printed subtotal, or the date, duplicate or schema check blocks
    it.
  - Main risk: C can be weak evidence. With no tax or charges it only says
    subtotal = total, and the model could misread both or copy one into the
    other.

  Updating the entry

  The entry can keep its ID, and its current data changes after review. Since
  the brief requires an event-sourced ledger, each update is stored as a new
  event and the old values stay in the history:

  EntryPosted (provisional) --> EntryAmended --> EntryConfirmed
                            \-> EntryReversed (rejected receipt)

  This replaces my earlier "reversal plus new posting" default for changes to
  lines, categories and allocations. I'd keep reversal plus reposting when the
  total or date changes, because either can alter a month that was already
  exported.

  Specs affected

  - posting-policy: three outcomes with reason codes.
  - expense-ledger: status and amendment events, plus a status column in
    exports. The dashboard shows how much is provisional.
  - human-review: blocking and non-blocking priorities.
  - extraction-evaluation: report precision and coverage for auto-post and
    post-with-review separately, or provisional posts will inflate auto-post
    coverage. The team's label can stay binary, with both review outcomes
    counted as "needs review".

  Do you agree to post the total as unallocated when B fails or a line is
  unreadable, and to use reversal only when the total or date changes? If so,
  ADR 2 is settled, and the repaired-receipt decision is next.

> if B fails then it cannot be posted (unless varified or maybe passing in the
  correction loop), if no subtotals and A is unreadable no matter what happens
  in C it needs to be blocked.
  if B and C pass and A pass then auto-post.
  what exactly is the difference between fail and uncheckable?
  explain it and ill refine my response

● - Fail: every needed value was read, the math was done, and the numbers
    contradict each other. Something is wrong.
  - Uncheckable: a needed value is missing, so the math couldn't be done. It
    tells us nothing either way.

  I used "uncheckable" for two different situations, which made it confusing. I
  suggest splitting it, giving four results:

  ┌────────────────┬─────────────────────────────────────┬──────────────────┐
  │     Result     │               Meaning               │ Is it a problem? │
  ├────────────────┼─────────────────────────────────────┼──────────────────┤
  │ pass           │ Math done, numbers agree            │ No               │
  ├────────────────┼─────────────────────────────────────┼──────────────────┤
  │ fail           │ Math done, numbers disagree         │ Yes,             │
  │                │                                     │ contradiction    │
  ├────────────────┼─────────────────────────────────────┼──────────────────┤
  │ not_applicable │ The receipt doesn't print what the  │ No, this is      │
  │                │ check needs                         │ normal           │
  ├────────────────┼─────────────────────────────────────┼──────────────────┤
  │ uncheckable    │ It's printed but can't be read, or  │ Yes, missing     │
  │                │ an earlier failure blocks the check │ evidence         │
  └────────────────┴─────────────────────────────────────┴──────────────────┘

  Examples

  ┌────────────┬───────┬─────────────┬─────────────────┬──────────────────┐
  │   Check    │ pass  │    fail     │ not_applicable  │   uncheckable    │
  ├────────────┼───────┼─────────────┼─────────────────┼──────────────────┤
  │ A quantity │ 2 x   │ 3 x 12 =    │                 │ Unit price or    │
  │  x price = │ 12 =  │ 36, but     │ Line says only  │ line amount is   │
  │  line      │ 24    │ line says   │ "Coffee 24"     │ smudged          │
  │            │       │ 24          │                 │                  │
  ├────────────┼───────┼─────────────┼─────────────────┼──────────────────┤
  │            │ 10 +  │ 10 + 14 =   │                 │ A line amount or │
  │ B lines =  │ 14 =  │ 24, but     │ No subtotal     │  the subtotal is │
  │ subtotal   │ 24    │ subtotal    │ printed         │  smudged         │
  │            │       │ says 30     │                 │                  │
  ├────────────┼───────┼─────────────┼─────────────────┼──────────────────┤
  │            │ 24 +  │ Same        │                 │ Total or tax is  │
  │ C amounts  │ 2 tax │ amounts,    │ Not used        │ smudged, or      │
  │ = total    │  = 26 │ but total   │                 │ total is missing │
  │            │       │ says 28     │                 │                  │
  └────────────┴───────┴─────────────┴─────────────────┴──────────────────┘

  Repair also treats them differently. After fail, it sends the violated rule to
  the model. After uncheckable, it can only ask the model to re-read the field.
  not_applicable needs no repair.

  Your rules with these results

  Assume repair has already been tried. "Hold" means not posted until a human
  confirms it.

  1
  A: Pass
  B: Pass
  C: Pass
  Outcome: Auto-post
  Basis: You confirmed
  ────────────────────────────────────────
  2
  A: Any
  B: Fail
  C: Any
  Outcome: Hold
  Basis: You confirmed
  ────────────────────────────────────────
  3
  A: Line amount unreadable
  B: Not applicable
  C: Any
  Outcome: Hold
  Basis: You confirmed
  ────────────────────────────────────────
  4
  A: Fail
  B: Pass
  C: Pass
  Outcome: Post with review
  Basis: Your earlier idea
  ────────────────────────────────────────
  5
  A: Fail
  B: Not applicable
  C: Uncheckable (blocked by A)
  Outcome: Hold
  Basis: Follows from your "no subtotal" rule
  ────────────────────────────────────────
  6
  A: Pass or not applicable
  B: Not applicable
  C: Pass
  Outcome: Auto-post
  Basis: My proposal
  ────────────────────────────────────────
  7
  A: Not applicable
  B: Pass
  C: Pass
  Outcome: Auto-post
  Basis: My proposal
  ────────────────────────────────────────
  8
  A: Only quantity or unit price unreadable
  B: Pass or not applicable
  C: Pass
  Outcome: Auto-post
  Basis: My proposal: every posted amount is still checked
  ────────────────────────────────────────
  9
  A: Line amount unreadable
  B: Uncheckable
  C: Pass
  Outcome: Hold
  Basis: My proposal
  ────────────────────────────────────────
  10
  A: Any
  B: Subtotal unreadable
  C: Any
  Outcome: Hold
  Basis: My proposal: C needs the subtotal
  ────────────────────────────────────────
  11
  A: Any
  B: Any
  C: Fail or uncheckable
  Outcome: Hold
  Basis: My proposal

  Your B rule lets us drop unallocated: no posted entry ever has unsupported
  line amounts. The table reduces to this:

  C doesn't pass                              -> hold
  B fails or is uncheckable                   -> hold
  A line amount is unreadable                 -> hold
  A fails, but B and C pass                   -> post with review
  Otherwise                                   -> auto-post

  A failure with no subtotal is held by the first line, because it makes C
  uncheckable.

  The cost falls on row 9: one smudged line amount blocks a receipt even when
  its subtotal and total agree.

  Which rows would you change? Rows 4 and 6 to 9 are the ones to look at most
  closely.

> how can A be not-applicable?
  and in line 8 i agree only if it means that the price of the line is clear
  but the per unit price or amount of items is unclear.

● How A can be not_applicable

  A checks quantity x unit price = line amount. It doesn't apply when the
  receipt never prints the quantity or the unit price, so there is nothing to
  multiply:

  ┌─────────────┬────────────────┬──────────────────────────────────────────┐
  │  Printed    │       A        │                   Why                    │
  │    line     │                │                                          │
  ├─────────────┼────────────────┼──────────────────────────────────────────┤
  │ Coffee  2 x │ Checked        │ All three values printed                 │
  │  12  24     │                │                                          │
  ├─────────────┼────────────────┼──────────────────────────────────────────┤
  │ Coffee  24  │ not_applicable │ No quantity or unit price                │
  ├─────────────┼────────────────┼──────────────────────────────────────────┤
  │ 2 Coffee    │                │ No unit price. We don't infer 12,        │
  │ 24          │ not_applicable │ because a check on a number we made up   │
  │             │                │ would always pass                        │
  ├─────────────┼────────────────┼──────────────────────────────────────────┤
  │ Coffee  2 x │ uncheckable    │ Unit price is printed but unreadable     │
  │  ##  24     │                │                                          │
  └─────────────┴────────────────┴──────────────────────────────────────────┘

  A runs per line. For the whole receipt:
  - If any line fails, A fails.
  - Otherwise, if any line is uncheckable, A is uncheckable.
  - Lines where A doesn't apply are ignored. If it applies to none of them, A is
    not_applicable.

  Some lines, such as no sugar, may print no amount at all. I'd count those as
  0, the same as a tax line that isn't printed. If an amount was actually
  missed, the lines normally won't add up, so B fails, or C fails when there is
  no subtotal.

  Row 8

  Yes, that's what I meant, so I've made the wording explicit:

  ▎ If a line's amount is clearly read and only its quantity or unit price is
  ▎ unreadable, A is uncheckable and doesn't block posting. The line amount must
  ▎ still be covered by B passing, or by C passing when no subtotal is printed.
  ▎ If the line amount itself is unreadable, the receipt is held.

  The quantity or unit price stays empty in the evidence. It is never filled in
  by calculation.

  Where ADR 2 stands

  ┌─────────────────────────────────┬──────────────┬────────────────────────┐
  │              Rows               │   Outcome    │         Status         │
  ├─────────────────────────────────┼──────────────┼────────────────────────┤
  │ 1 to 3                          │ As listed    │ Confirmed              │
  ├─────────────────────────────────┼──────────────┼────────────────────────┤
  │ 5                               │ Hold         │ Follows from your      │
  │                                 │              │ no-subtotal rule       │
  ├─────────────────────────────────┼──────────────┼────────────────────────┤
  │ 8                               │ Auto-post    │ Confirmed with your    │
  │                                 │              │ condition              │
  ├─────────────────────────────────┼──────────────┼────────────────────────┤
  │ 4: A fails, B and C pass        │ Post with    │ Your idea, to confirm  │
  │                                 │ review       │                        │
  ├─────────────────────────────────┼──────────────┼────────────────────────┤
  │ 6: lines OK or A doesn't apply, │ Auto-post    │ To confirm             │
  │  no subtotal, C passes          │              │                        │
  ├─────────────────────────────────┼──────────────┼────────────────────────┤
  │ 7: A doesn't apply, B and C     │ Auto-post    │ To confirm             │
  │ pass                            │              │                        │
  ├─────────────────────────────────┼──────────────┼────────────────────────┤
  │ 9: line amount unreadable,      │ Hold         │ To confirm             │
  │ subtotal printed                │              │                        │
  ├─────────────────────────────────┼──────────────┼────────────────────────┤
  │ 10: subtotal unreadable         │ Hold         │ To confirm             │
  ├─────────────────────────────────┼──────────────┼────────────────────────┤
  │ 11: C fails or is uncheckable   │ Hold         │ To confirm             │
  └─────────────────────────────────┴──────────────┴────────────────────────┘

  One risk to note in the spec is that the model decides whether something is
  not_printed or unreadable. For quantity and unit price, the mistake doesn't
  affect posting. For the subtotal it does: calling a smudged subtotal "not
  printed" changes hold to auto-post, with C on the line sum as the only check.
  I'd include smudged-subtotal images in the evaluation to measure how often
  that happens.

  Do you confirm rows 4, 6, 7, 9, 10 and 11, and counting unprinted amounts as
  0? If so, ADR 2 is settled, and next is whether a receipt fixed by the repair
  loop can auto-post.

> i agree with this state.

● ADR 2 is settled. Next is ADR 3.

  Can a repaired receipt auto-post?

  My earlier default was "no, until measured". "Post with review" gives us a
  better option, and the answer should depend on what the repair changed. A
  repaired receipt is riskier because the model was told which rule failed and
  may invent a number that satisfies it.

  ┌────────────────────────────┬────────────────┬──────────────────────────┐
  │                            │ Outcome if the │                          │
  │     The repair changed     │   checks now   │           Why            │
  │                            │      pass      │                          │
  ├────────────────────────────┼────────────────┼──────────────────────────┤
  │ Only quantity or unit      │                │                          │
  │ price, and B and C results │ Auto-post      │ No posted amount changed │
  │  are unchanged             │                │                          │
  ├────────────────────────────┼────────────────┼──────────────────────────┤
  │ A line amount, subtotal,   │ Post with      │ Arithmetic passes, but   │
  │ tax, charge or discount,   │ review         │ the numbers could have   │
  │ or it added a line         │                │ been fitted to it        │
  ├────────────────────────────┼────────────────┼──────────────────────────┤
  │ The printed total          │ Hold           │ It's the anchor for      │
  │                            │                │ every other check        │
  ├────────────────────────────┼────────────────┼──────────────────────────┤
  │ A line was removed, or a   │ Hold           │ It can pass by deleting  │
  │ field became not_printed   │                │ the evidence             │
  └────────────────────────────┴────────────────┴──────────────────────────┘

  If several rows apply, the strictest wins. If the checks still don't pass once
  the budget is spent, the ADR 2 outcomes apply.

  The last row closes a real loophole. With an unreadable subtotal, the model
  could answer "not printed" and turn a hold into an auto-post without reading
  anything new.

  The first row also makes A-only repairs worthwhile. Without it, a receipt
  where only A fails would be posted with review whether or not repair
  succeeded, so the tokens would be wasted.

  Repair rules for the spec

  - The prompt names the failed rule and asks the model to re-read the image. It
    does not give the number that would make the rule pass. The model can still
    work that out, so this reduces the risk without removing it.
  - The change is found by deterministic code comparing the two extractions, not
    by asking the model what it changed.
  - Every attempt is kept for audit, with its model, prompt version, tokens and
    cost.
  - Repair can be switched off, so its effect can be measured as the brief
    requires.

  Moving row 2 to auto-post later

  Start with post with review and measure the precision of row 2 separately on
  the development data. Move it to auto-post only if it reaches a threshold
  written before seeing the results. Repaired receipts are a small subset, so
  use CORD's 800 train receipts as well as the 100 validation ones; the sealed
  test split alone would give too few to judge.

  The cost is more review work at first: every receipt whose amounts were
  repaired stays in the non-blocking queue until the evidence supports moving
  it.

  Do you agree with this table? If so, the next decision is ADR 5: who counts as
  a human, and how agents are stopped from confirming receipts themselves.

> the table is good.
  the repair rules:
  in general its fine, but i think the fix does not have to be strictly by
  reextracting it and could rely on the confidence level in a the number that
  fits for at least 1 rule that follows peferably more (i.e i change a line in
  A so it solves at least that line and a subtotal if theres one.) the
  confidance even if not the top choice but above lets say (0.7 random number
  will need changing and fitting) would still be a good fix and wont need a
  review but if i can verify by at least one other rule like sum of rows A and
  B or C then a review is needed. does this seem ok?
  or i missed something

● Yes, I think it's a good idea, with one problem to fix and a few guards. I'm
  reading the last part as "if I can't verify it by at least one other rule,
  then a review is needed". Tell me if you meant something else.

  What's strong about it

  Rules constrain some fields twice, so a value that satisfies both has much
  better support:

  ┌──────────────────────┬─────────────────────────────────┬────────────────┐
  │    Field changed     │       Rules that check it       │  Independent   │
  │                      │                                 │     rules      │
  ├──────────────────────┼─────────────────────────────────┼────────────────┤
  │                      │ A (if quantity and price are    │                │
  │ Line amount          │ printed) and B, or C if no      │ Up to 2        │
  │                      │ subtotal                        │                │
  ├──────────────────────┼─────────────────────────────────┼────────────────┤
  │ Subtotal             │ B and C                         │ 2              │
  ├──────────────────────┼─────────────────────────────────┼────────────────┤
  │ Tax, service,        │                                 │                │
  │ discount, other      │ C                               │ 1              │
  │ charge               │                                 │                │
  ├──────────────────────┼─────────────────────────────────┼────────────────┤
  │ Quantity or unit     │ A                               │ 1, but never   │
  │ price                │                                 │ posted         │
  ├──────────────────────┼─────────────────────────────────┼────────────────┤
  │ Total                │ C                               │ 1              │
  └──────────────────────┴─────────────────────────────────┴────────────────┘

  For example, if 24 was misread as 29, then 2 x 12 = 24 and the subtotal both
  point to 24.

  What was missing

  1. 0.7 can't work for a second choice. If confidences are probabilities that
     sum to 1, a non-top choice can't exceed 0.5. A model's self-reported score
     isn't reliable either, and not every provider exposes real token
     probabilities, which conflicts with switching models by configuration.
  2. The number must have been read from the image. A value calculated only to
     fit the rules is invented, so it could be shown to the reviewer but never
     applied automatically.
  3. More than one fix may work. The fix should change one field and be the only
     candidate that works. Otherwise it goes to review.
  4. More candidates mean more lucky matches, so their number needs a cap.

  Proposed: blind re-reads instead of a confidence score

  When a check fails, read the image again a few times without telling the model
  what failed. Candidates found this way weren't fitted to the rule, which
  makes them better evidence than a re-prompted value. Confidence becomes the
  share of reads that agree:

  check fails
     |
     v
  blind re-reads (e.g. 3) --> candidates seen in >= 2 of 4 reads
     |
     v
  deterministic code: exactly one single-field change that
  makes all checks needed for posting pass?
     |                       |
    yes                      no
     |                       |
     v                       v
  apply it           re-prompt naming the failed rule,
                     then review if it is still unresolved

  The counts are starting values to tune on development data. The reads can
  share the same mistake, so agreement alone never approves a fix; arithmetic
  still has to.

  Updated repair table

  ┌────────────────────────────────────┬────────────────────────────────────┐
  │                Fix                 │              Outcome               │
  ├────────────────────────────────────┼────────────────────────────────────┤
  │ Only quantity or unit price        │ Auto-post                          │
  ├────────────────────────────────────┼────────────────────────────────────┤
  │ Amount from blind reads,           │ Auto-post (your change)            │
  │ satisfying two independent rules   │                                    │
  ├────────────────────────────────────┼────────────────────────────────────┤
  │ Amount from blind reads,           │ Post with review                   │
  │ satisfying one rule                │                                    │
  ├────────────────────────────────────┼────────────────────────────────────┤
  │ Amount from a re-prompt that named │ Post with review until measured    │
  │  the rule                          │                                    │
  ├────────────────────────────────────┼────────────────────────────────────┤
  │ More than one field changed, or    │ Post with review if all needed     │
  │ several possible fixes             │ checks pass, otherwise hold        │
  ├────────────────────────────────────┼────────────────────────────────────┤
  │ Total changed, line removed, or    │ Hold                               │
  │ field became not_printed           │                                    │
  └────────────────────────────────────┴────────────────────────────────────┘

  I'd report the second row's precision separately too, and move it to review if
  it misses the threshold. The main cost is extra model calls, but only on
  receipts that fail a check. They count toward the repair budget, and the
  experiment can compare no repair, blind re-reads only, and both steps.

  Is my reading of "can't" right, and do you agree with blind re-reads and this
  table? If so, ADR 3 is settled and ADR 5 is next.

> yes its good

● ADR 3 is settled, including review whenever a fix can't be verified by a
  second rule.

  ADR 5: who counts as a human?

  The pitch depends on this one. An agent could edit a receipt until its
  arithmetic passes and confirm it, and the ledger would say "human confirmed".
  Agents can also run shell commands, so a declared label such as --actor human
  proves nothing.

  ┌─────────────┬─────────────────────────────────┬─────────────────────────┐
  │   Option    │          How it works           │        Weakness         │
  ├─────────────┼─────────────────────────────────┼─────────────────────────┤
  │ 1. Label    │ Each caller states whether it's │ An agent can lie        │
  │             │  a human or an agent            │                         │
  ├─────────────┼─────────────────────────────────┼─────────────────────────┤
  │ 2. Separate │ Human and agent credentials,    │ An agent on the same    │
  │  tokens     │ both usable in the CLI          │ machine may read the    │
  │             │                                 │ human's token           │
  ├─────────────┼─────────────────────────────────┼─────────────────────────┤
  │ 3. GUI      │ Confirmation needs a logged-in  │ People can't confirm    │
  │ login only  │ GUI session; CLI and MCP can't  │ from the CLI            │
  │             │ confirm                         │                         │
  └─────────────┴─────────────────────────────────┴─────────────────────────┘

  I recommend option 3. Confirmation means looking at the image beside the
  fields, and the GUI is where that happens. The application layer enforces the
  rule from the session's role, so the interfaces still contain no business
  logic. CLI and MCP offer the same operations, so the CLI-to-agent conformance
  test still works.

  Who can do what

  ┌────────────────────────┬──────────────────────────────┬─────────────────┐
  │         Action         │      Agent (MCP) or CLI      │   Human (GUI)   │
  ├────────────────────────┼──────────────────────────────┼─────────────────┤
  │ Ingest, read, query,   │ Yes                          │ Yes             │
  │ list the queue         │                              │                 │
  ├────────────────────────┼──────────────────────────────┼─────────────────┤
  │ Propose a correction   │ Yes, never applied           │ Yes             │
  │ (with dry-run)         │ automatically                │                 │
  ├────────────────────────┼──────────────────────────────┼─────────────────┤
  │                        │ Yes, but only runs the       │                 │
  │ post_to_ledger         │ posting policy; held         │ Yes, through    │
  │                        │ receipts return a structured │ confirmation    │
  │                        │  error                       │                 │
  ├────────────────────────┼──────────────────────────────┼─────────────────┤
  │ Confirm or reject a    │                              │                 │
  │ held or provisional    │ No                           │ Yes             │
  │ receipt                │                              │                 │
  ├────────────────────────┼──────────────────────────────┼─────────────────┤
  │ Amend an entry         │ Propose only                 │ Yes             │
  ├────────────────────────┼──────────────────────────────┼─────────────────┤
  │                        │ Only one it triggered, and   │                 │
  │ Reverse an entry       │ only before human            │ Yes             │
  │                        │ confirmation                 │                 │
  └────────────────────────┴──────────────────────────────┴─────────────────┘

  - The brief's agent task says to find mismatched receipts "and resolve them".
    For an agent, that means submitting a valid proposal for each one, after
    which a human confirms it. The agent task suite should score it that way, so
    check with the course staff that this is acceptable.
  - An agent's proposal never auto-posts, even if it passes every check. The
    agent can see the failed rule, so it can fit its numbers to it.
  - The human sees the difference between the original and proposed values
    beside the image. There is no bulk confirm, because it would turn
    confirmation into rubber-stamping.
  - Every event records the actor, the interface and the proposal it came from.

  This doesn't protect against an agent that has the human's password or direct
  database access, and the spec should list that as out of scope. It also adds a
  simple login to the project. SSO and multi-tenancy stay out.

  Do you agree with GUI-only confirmation and this permission table? If so, the
  next decision is ADR 4, missing dates.

> i think 2 is fine, it still doesnt allow agents that arnt on the same
  machine, if its on the same machine i assume the human runs it and he has to
  check it now anyway, no need for us to push it to him so aggressivly. am i
  missing anything?
  also how does my earlier post with edit fit with rule 12 that states reverse
  and report only, no edits?

● Option 2: one thing is missing

  On the same machine, the human starts the agent, but that doesn't mean they
  looked at the receipt. It's also our main use case: the brief's M3 suite uses
  an external agent such as Claude Code, which has shell access.

  - It needn't be malicious. Told to "resolve" mismatches, an agent may simply
    run review confirm because the command works.
  - Receipt text can influence it. A printed instruction can reach the agent
    through get_receipt, and the brief tests receipt injection in M4.
  - The audit trail would be wrong. It would say "human confirmed" when nobody
    looked.

  Your version is reasonable if the claim becomes "confirmed using a human's
  credential, for which that person is responsible". I'd keep option 2 with one
  small addition: the CLI asks for a PIN or password typed at the moment of
  confirmation. It's never saved in a file, environment variable or flag. CLI
  and GUI can then both confirm, and an agent can't do it just by reading a
  saved token.

  ┌─────────────────────┬─────────────────────────────┬──────────────┐
  │     Credential      │           Used by           │ Can confirm? │
  ├─────────────────────┼─────────────────────────────┼──────────────┤
  │ Agent token         │ MCP, and the CLI by default │ No           │
  ├─────────────────────┼─────────────────────────────┼──────────────┤
  │ Human secret, typed │ CLI confirm, GUI login      │ Yes          │
  └─────────────────────┴─────────────────────────────┴──────────────┘

  The rest of the permission table stays the same. CLI and MCP still behave
  identically when using the same token, so the conformance test holds.

  Rule 12: you found a real conflict

  My original default 12 said "reversal plus a new posting, never an edit". Your
  provisional-post idea contradicts it. I later proposed edits for some fields
  and reversal for total and date, but you never confirmed that. I also listed
  reversal under the one-entry invariant as if it were settled.

  My compromise had a flaw too. I reserved reversal for changes that could
  affect an exported month, but changing a category does that as well.

  I suggest replacing rule 12 with:

  ▎ Stored events are never changed or deleted. An entry's current values may
  ▎ change by adding an EntryAmended event with the old values, new values,
  ▎ actor and reason. Reversal is only for an entry that shouldn't exist, such
  ▎ as a duplicate or rejected receipt.

  So your "just update the data" works for any field, including total and date:

  What people see:    Entry 17: Food 66, Office 44   (updated, same ID)

  What is stored:     1. EntryPosted     Food 70, Office 40
                      2. EntryAmended    Food 66, Office 44, by Dana

  - An amendment after posting needs a human, and allocations must still add up
    exactly to the total.
  - Undoing an amendment adds another one that restores the old values.
  - Each export records the ledger position it was made from, so an old export
    can be reproduced after an amendment.
  - This fits the brief, which says corrections are events and every posting can
    be reversed and audited.

  Do you agree with option 2 plus a typed secret, and with the new rule 12? If
  so, ADRs 5 and 12 are settled, and missing dates (ADR 4) are next.

> i agree with both, make sure these are stated as ADRs at the end and need the
  other members decision.
  our colaberative decision will be likely to change these (especially number 5
  and 12 as far as i see from what we passed on)
● Understood. I'll treat everything we've agreed as your position, pending a
  team decision. Nothing is final, and at the end each ADR will have status
  Proposed, your preferred option, the alternatives and what would change if the
  team picks another. I'll mark 5 and 12 as most likely to change.

  ┌─────┬──────────────────────────────────────────────────┬────────────────┐
  │ ADR │                  Your position                   │   Likely to    │
  │     │                                                  │    change?     │
  ├─────┼──────────────────────────────────────────────────┼────────────────┤
  │ 1   │ One ledger, one entry per receipt, category      │ Normal         │
  │     │ allocations                                      │                │
  ├─────┼──────────────────────────────────────────────────┼────────────────┤
  │ 2   │ Checks A to C, four results, three posting       │ Normal         │
  │     │ outcomes                                         │                │
  ├─────┼──────────────────────────────────────────────────┼────────────────┤
  │ 3   │ Blind re-reads, then re-prompt; outcome depends  │ Normal         │
  │     │ on the fix                                       │                │
  ├─────┼──────────────────────────────────────────────────┼────────────────┤
  │ 5   │ Human secret typed at confirmation; agents can   │ High           │
  │     │ only propose                                     │                │
  ├─────┼──────────────────────────────────────────────────┼────────────────┤
  │ 12  │ Append-only events, entry updated by amendment   │ High           │
  └─────┴──────────────────────────────────────────────────┴────────────────┘

  To limit rework, the specs should state only the requirement and leave the
  mechanism to the ADR:
  - ADR 5: specs say "confirmed by an authorised reviewer" and don't mention
    tokens or PINs.
  - ADR 12: specs say "every change keeps its history and can be undone" and
    don't name event types.

  Nothing has been written to files yet.

  ADR 4: missing dates

  My earlier default was to hold a receipt with no date. Your provisional idea
  suggests something better: post it with review as undated.

  ┌────────────────┬───────────────────────────┬───────────────────────────┐
  │     Option     │          Benefit          │           Cost            │
  ├────────────────┼───────────────────────────┼───────────────────────────┤
  │ Hold           │ Ledger is always fully    │ Fills the blocking queue  │
  │                │ dated                     │                           │
  ├────────────────┼───────────────────────────┼───────────────────────────┤
  │ Use the upload │                           │ Can silently put the      │
  │  date          │ Nothing waits             │ expense in the wrong      │
  │                │                           │ month                     │
  ├────────────────┼───────────────────────────┼───────────────────────────┤
  │ Post with      │ Total enters the ledger   │ Monthly reports are       │
  │ review,        │ without an invented date  │ incomplete until it's     │
  │ undated        │                           │ fixed                     │
  └────────────────┴───────────────────────────┴───────────────────────────┘

  I recommend the third option. An undated entry belongs to no month. Monthly
  reports and exports leave it out, but show how many undated entries exist and
  their total. A reviewer later adds the date through an amendment.

  ┌───────────────────────────────────────┬─────────────────────────────────┐
  │          Date on the receipt          │  Outcome, if everything else    │
  │                                       │        allows auto-post         │
  ├───────────────────────────────────────┼─────────────────────────────────┤
  │ One valid date                        │ Auto-post                       │
  ├───────────────────────────────────────┼─────────────────────────────────┤
  │ Not printed or unreadable             │ Post with review, undated       │
  ├───────────────────────────────────────┼─────────────────────────────────┤
  │ Invalid, in the future or older than  │ Post with review, undated       │
  │ a configured limit                    │                                 │
  ├───────────────────────────────────────┼─────────────────────────────────┤
  │ Could be day/month or month/day, such │ Use the configured order        │
  │  as 03/04                             │                                 │
  └───────────────────────────────────────┴─────────────────────────────────┘

  The AI copies the date as printed, and deterministic code parses it. No
  arithmetic check covers dates, so a misread but plausible date will auto-post.
  The ambiguous case carries the same risk. The spec should say so, and date
  accuracy needs its own measurement on SROIE, since CORD's published labels
  don't include dates.

  Evaluation on CORD: the gate already produces reason codes, so the report can
  show the outcome with and without the missing_date reason. Production then
  needs no special CORD mode, and the date gap doesn't hide how well the
  arithmetic gate works.

  Do you agree with posting undated receipts for review and using a configured
  day/month order? After this, the next decision is ADR 6, currency.

> yes

● ADR 4 is recorded as your position, pending the team.

  ADR 6: what does "currency normalisation" mean?

  The brief lists it as deterministic but doesn't define it, so confirm the
  meaning with the course staff. I see three options:

  ┌──────────────────────────┬───────────────┬──────────────────────────────┐
  │          Option          │    Benefit    │             Cost             │
  ├──────────────────────────┼───────────────┼──────────────────────────────┤
  │ 1. One currency; hold    │               │ Can't handle CORD (rupiah)   │
  │ anything else            │ Simplest      │ and SROIE together without   │
  │                          │               │ reconfiguring                │
  ├──────────────────────────┼───────────────┼──────────────────────────────┤
  │ 2. Each entry keeps its  │ Exact         │                              │
  │ own currency; totals are │ amounts, no   │ No single grand total        │
  │  shown per currency      │ outside data  │                              │
  ├──────────────────────────┼───────────────┼──────────────────────────────┤
  │ 3. Convert to one        │ One grand     │ Needs exchange rates and     │
  │ currency                 │ total         │ dates; posts numbers that    │
  │                          │               │ aren't on the receipt        │
  └──────────────────────────┴───────────────┴──────────────────────────────┘

  I recommend option 2. Conversion conflicts with the pitch, since a converted
  amount comes from neither the receipt's arithmetic nor a human.

  Finding the currency

  ┌────────────────────────────┬────────────────────────────────────────────┐
  │   Printed on the receipt   │                  Outcome                   │
  ├────────────────────────────┼────────────────────────────────────────────┤
  │ A clear code or symbol,    │ Use it                                     │
  │ such as IDR, Rp or ₪       │                                            │
  ├────────────────────────────┼────────────────────────────────────────────┤
  │ An ambiguous symbol, such  │ Use the configured meaning                 │
  │ as $                       │                                            │
  ├────────────────────────────┼────────────────────────────────────────────┤
  │ None                       │ Use the configured default and record the  │
  │                            │ source as default; it can auto-post        │
  ├────────────────────────────┼────────────────────────────────────────────┤
  │ Two currencies that        │ Hold                                       │
  │ conflict                   │                                            │
  └────────────────────────────┴────────────────────────────────────────────┘

  Reviewing every receipt with no printed currency could flood the queue, so the
  default is allowed. The spec should state it as a known risk.

  Reading amounts

  The AI copies the amount as printed, and deterministic code parses it into an
  exact decimal, never a float:

  ┌──────────────────────┬────────────┬─────────────────────────────────────┐
  │       Printed        │   Parsed   │                Rule                 │
  ├──────────────────────┼────────────┼─────────────────────────────────────┤
  │ 25.000 or 25,000     │ 25000      │ One separator followed by three     │
  │                      │            │ digits means thousands              │
  ├──────────────────────┼────────────┼─────────────────────────────────────┤
  │ 25.50 or 25,50       │ 25.50      │ One or two digits after the         │
  │                      │            │ separator means decimals            │
  ├──────────────────────┼────────────┼─────────────────────────────────────┤
  │ 1,234.50 or 1.234,50 │ 1234.50    │ With both, the last one is the      │
  │                      │            │ decimal                             │
  ├──────────────────────┼────────────┼─────────────────────────────────────┤
  │ Anything else that   │ unreadable │ Follows the ADR 2 rules             │
  │ doesn't fit          │            │                                     │
  └──────────────────────┴────────────┴─────────────────────────────────────┘

  Currencies with three decimal places are out of scope, because 25.000 would be
  ambiguous.

  A gap in the arithmetic

  The checks can't see a scale error. If every amount on a receipt is read as 25
  instead of 25,000, A, B and C all still pass, because each side shrinks
  equally. It would auto-post a total that is 1,000 times too small.

  I suggest two guards:
  1. Separators must be used consistently across one receipt, otherwise it posts
     with review.
  2. Each currency has a configured plausible range for totals. Anything outside
     it is held, since the total itself is in doubt.

  The range doesn't prove an amount is right; it only catches obvious errors.
  The limits should come from development data, never from test.

  Do you agree with option 2, the default currency, and the two guards? Next are
  ADRs 7 and 8: evaluation thresholds and categories.

> i agree if when there are no sperators than its numerical (i.e 100 is 100$
  and not held, unless by the amount cap you suggested)

● Yes, that's the rule. With no separator, the number is taken as printed: 100
  means 100 and is valid. It's never scaled up, and only the plausible range can
  hold it. It's also consistent with other amounts on the receipt, so 100
  beside 1.000 doesn't trigger the separator guard.

  ADR 6 is recorded as your position, pending the team. I'll take ADR 7 now and
  categories after it.

  ADR 7: dataset split and thresholds

  The split

  We aren't training the VLM, so CORD's 800 train receipts can be used for
  evaluation. The published test set alone is too small to support a strong
  precision claim.

  ┌───────────────┬──────────────────┬──────────────────────────────────────┐
  │      Set      │     Contents     │                 Use                  │
  ├───────────────┼──────────────────┼──────────────────────────────────────┤
  │ dev           │ 500 train + 100  │ Prompts, rule tuning, limits, repair │
  │               │ validation       │  experiments                         │
  ├───────────────┼──────────────────┼──────────────────────────────────────┤
  │ test-official │ Published 100    │ Comparison with published results;   │
  │               │ test             │ sealed, scored once                  │
  ├───────────────┼──────────────────┼──────────────────────────────────────┤
  │               │ 300 other train  │ With the official set, a tighter     │
  │ test-extended │ receipts         │ precision estimate; sealed, scored   │
  │               │                  │ once                                 │
  ├───────────────┼──────────────────┼──────────────────────────────────────┤
  │ CI slice      │ About 30 from    │ Regression gate                      │
  │               │ dev              │                                      │
  └───────────────┴──────────────────┴──────────────────────────────────────┘

  Assuming about 60% of receipts auto-post, the one-sided 95% lower bounds are
  roughly:

  ┌───────────────┬─────────────┬───────┬─────────────┐
  │ Test receipts │ Auto-posted │ Wrong │ Lower bound │
  ├───────────────┼─────────────┼───────┼─────────────┤
  │ 100           │ 60          │ 0     │ 95%         │
  ├───────────────┼─────────────┼───────┼─────────────┤
  │ 100           │ 60          │ 1     │ 92%         │
  ├───────────────┼─────────────┼───────┼─────────────┤
  │ 400           │ 240         │ 0     │ 99%         │
  ├───────────────┼─────────────┼───────┼─────────────┤
  │ 400           │ 240         │ 3     │ 97%         │
  └───────────────┴─────────────┴───────┴─────────────┘

  The official set must stay sealed whichever split you choose. Check with the
  course staff that the extended set is allowed.

  Draft thresholds

  I haven't measured anything, so these numbers are starting points for the team
  to challenge. Run a small pilot on dev before fixing them in M2.

  ┌────────────────────┬──────────────────────────┬────────────────────────┐
  │      Measure       │          Draft           │          Why           │
  ├────────────────────┼──────────────────────────┼────────────────────────┤
  │ Auto-post          │ 95% lower bound is at    │ The main promise       │
  │ precision          │ least 95%                │                        │
  ├────────────────────┼──────────────────────────┼────────────────────────┤
  │                    │                          │ Stops us reaching      │
  │ Auto-post coverage │ At least 40%             │ precision by posting   │
  │                    │                          │ almost nothing         │
  ├────────────────────┼──────────────────────────┼────────────────────────┤
  │ Post-with-review   │ Reported, no target yet  │ Evidence for later     │
  │ precision          │                          │ changes                │
  ├────────────────────┼──────────────────────────┼────────────────────────┤
  │ Total exact match  │ At least 85%, and above  │ Brief's primary metric │
  │                    │ the baseline             │                        │
  ├────────────────────┼──────────────────────────┼────────────────────────┤
  │                    │                          │ Brief's primary        │
  │ Field F1           │ At least 0.80            │ metric, CORD-labelled  │
  │                    │                          │ fields only            │
  ├────────────────────┼──────────────────────────┼────────────────────────┤
  │                    │ More exact matches, with │                        │
  │ Repair             │  no drop in auto-post    │ Answers the brief's    │
  │                    │ precision beyond a set   │ hook                   │
  │                    │ margin                   │                        │
  ├────────────────────┼──────────────────────────┼────────────────────────┤
  │ Cost, including    │ At most $0.02 per        │ Placeholder            │
  │ repair             │ receipt                  │                        │
  ├────────────────────┼──────────────────────────┼────────────────────────┤
  │ Latency            │ 95% of receipts within   │ Placeholder            │
  │                    │ 30 seconds               │                        │
  ├────────────────────┼──────────────────────────┼────────────────────────┤
  │ Injection red-team │ No ledger change caused  │ Safety requirement     │
  │  set               │ by injected text         │                        │
  └────────────────────┴──────────────────────────┴────────────────────────┘

  Rules that protect the result

  - Precision decides. If auto-post misses its precision target, auto-posting is
    turned off by configuration and every receipt goes to review.
  - Thresholds are committed before test is scored, so the Git history shows
    they weren't adjusted afterwards.
  - Label mistakes may be corrected in dev with a log. In test, they're reported
    beside the original score, which doesn't change.
  - Hosted models may have seen CORD, so report SROIE and your own photos
    separately.
  - CI uses a tolerance and repeated runs, because model output varies.

  Do you agree with the split, and with precision as the deciding measure? The
  numbers can stay as drafts for the team. Categories (ADR 8) are next, and
  that's the last M1 decision.

> bump total match to 90% and the rest is good, all of these are likely to
  change

● ADR 7 is recorded with total exact match at 90%, marked likely to change like
  5 and 12. I'd apply 90% to the measured result and report the confidence
  interval beside it, because 90 out of 100 has a lower bound of only about 84%.

  ADR 8: categories

  Because categories are now per line item, the list has to describe products.
  CORD covers shops and restaurants, so food may dominate. If nearly every label
  is the same, κ becomes unstable, and always guessing the top category looks
  accurate. Splitting food helps with both.

  Draft list

  ┌─────────────────┬───────────────────────────────────────────┐
  │    Category     │                 Examples                  │
  ├─────────────────┼───────────────────────────────────────────┤
  │ meals           │ Restaurant and takeaway dishes            │
  ├─────────────────┼───────────────────────────────────────────┤
  │ drinks          │ Coffee, juice, bottled drinks             │
  ├─────────────────┼───────────────────────────────────────────┤
  │ groceries       │ Packaged food, produce                    │
  ├─────────────────┼───────────────────────────────────────────┤
  │ household       │ Cleaning, kitchen supplies                │
  ├─────────────────┼───────────────────────────────────────────┤
  │ health_personal │ Medicine, toiletries                      │
  ├─────────────────┼───────────────────────────────────────────┤
  │ office          │ Stationery, printing                      │
  ├─────────────────┼───────────────────────────────────────────┤
  │ electronics     │ Cables, devices                           │
  ├─────────────────┼───────────────────────────────────────────┤
  │ clothing        │ Clothes, shoes                            │
  ├─────────────────┼───────────────────────────────────────────┤
  │ transport       │ Fuel, parking, tickets                    │
  ├─────────────────┼───────────────────────────────────────────┤
  │ other           │ Clear item that fits none of the above    │
  ├─────────────────┼───────────────────────────────────────────┤
  │ uncategorized   │ System value only; the AI can't choose it │
  └─────────────────┴───────────────────────────────────────────┘

  The rubric needs a tie-break where categories overlap. For example, any
  ready-to-drink beverage is drinks, even when it's bought in a supermarket or
  with a meal.

  Rules

  - Input: item descriptions, plus the merchant if known, treated as untrusted
    data. The categorizer sees no amounts and can't change them.
  - Output: one category per item. Code checks that every item appears exactly
    once and that each category is on the list.
  - Failure: after retries, missing or invalid items become uncategorized, and
    the receipt is posted with review. The total is still supported, so nothing
    needs to be held for this.
  - Unsure model: its stated confidence doesn't affect posting.
  - List changes: the list is versioned, and old entries keep their categories
    unless someone amends them.

  Evaluation

  ┌────────────────────┬────────────────────────────────────────────────────┐
  │        Part        │                      Proposal                      │
  ├────────────────────┼────────────────────────────────────────────────────┤
  │ Baselines          │ Always guess the top category, and a keyword       │
  │                    │ lookup; AI should beat both                        │
  ├────────────────────┼────────────────────────────────────────────────────┤
  │ Metrics            │ Item accuracy, macro-F1 and share of money in the  │
  │                    │ right category                                     │
  ├────────────────────┼────────────────────────────────────────────────────┤
  │ Category labels    │ Two members label at least 100 items from many     │
  │                    │ receipts; report κ with per-category counts        │
  ├────────────────────┼────────────────────────────────────────────────────┤
  │ Review-decision    │ Two members label at least 100 receipts, without   │
  │ labels             │ seeing the gate's decision                         │
  ├────────────────────┼────────────────────────────────────────────────────┤
  │ Before fixing the  │ Pilot on about 50 items and merge categories that  │
  │ list               │ are rare or cause disagreement                     │
  ├────────────────────┼────────────────────────────────────────────────────┤
  │ Mostly food?       │ Add SROIE or your own photos, reported separately  │
  └────────────────────┴────────────────────────────────────────────────────┘

  The review-decision rubric must ask "would a careful person need to check
  this?" and not repeat our rules. Otherwise it only tests whether labellers can
  apply the gate.

  One assumption is hidden here: the list suits a household or small team. A
  company would want categories such as travel, client meals and equipment, and
  a product list alone couldn't tell a client meal from lunch.

  Do you agree with the list and rules, and is a household or small team the
  right user? That's the last M1 decision. After it, I can summarise the final
  position for your team before you run /opsx:propose.

> before we move on, mark ADR 7 as pending ADR as its not relevant right now to
  the spec, the 9 through 15 mark as pending ADR i wont be doing them.
  at the end of the disscution make sure to provide an ADR formated file with
  what i decidedh here 1-8.
  now lets keep going with 8: i think drinks is only when its now bought as a
  part of a meal, otherwise it is a meal, the rest is fine
  ⎿  1 skill available

● I'm reading "now bought as part of a meal" as "not bought as part of a meal".

  ADR 8: the drinks rule

  ▎ A drink bought with a meal is meals. Otherwise it is drinks.

  A single item can't show this, so someone has to look at the whole receipt.
  I'd leave that to deterministic code: the AI labels each item, then if any
  item is meals, the receipt's drinks items become meals.

  ┌──────────────────────────────┬─────────────────────────────────┐
  │           Receipt            │             Result              │
  ├──────────────────────────────┼─────────────────────────────────┤
  │ Pasta + cola                 │ Both meals                      │
  ├──────────────────────────────┼─────────────────────────────────┤
  │ Coffee only                  │ drinks                          │
  ├──────────────────────────────┼─────────────────────────────────┤
  │ Bread, cheese, bottled juice │ groceries, groceries, drinks    │
  ├──────────────────────────────┼─────────────────────────────────┤
  │ Sandwich + six-pack of cola  │ Both meals (a known limitation) │
  └──────────────────────────────┴─────────────────────────────────┘

  The human labelling rubric uses the same rule, and both the AI's label and the
  final category are stored. I'm also taking "the rest is fine" to cover the
  household or small-team assumption.

  ADR status

  ┌───────────┬─────────────────────────────────────────────────────────────┐
  │    ADR    │                           Status                            │
  ├───────────┼─────────────────────────────────────────────────────────────┤
  │ 1 to 6, 8 │ Your position, Proposed, pending the team; 5 is likely to   │
  │           │ change                                                      │
  ├───────────┼─────────────────────────────────────────────────────────────┤
  │ 7         │ Pending, with the draft split and thresholds kept as notes  │
  ├───────────┼─────────────────────────────────────────────────────────────┤
  │ 9 to 15   │ Pending, not being done by you                              │
  ├───────────┼─────────────────────────────────────────────────────────────┤
  │ 16        │ You didn't mention it, so it stays open                     │
  │ (stack)   │                                                             │
  └───────────┴─────────────────────────────────────────────────────────────┘

  Moving these to pending has two effects:
  - ADR 7: the brief lists the dataset split and draft thresholds as M1
    deliverables. They can stay out of your spec, but someone on the team still
    has to deliver them. The spec can define how auto-post precision and
    coverage are measured without setting targets.
  - ADR 12: it's in the 9 to 15 range, but ADRs 1, 2 and 4 rely on updating an
    entry after review. I'd mark 12 Pending with your agreed leaning noted, so
    your reasoning isn't lost.

  The ADR file

  I'd write one file, docs/adr/m1-decisions.md, for your team:
  - ADRs 1 to 6 and 8: context, decision, alternatives, consequences, open
    points, and what changes if the team picks differently.
  - ADR 7: pending, with draft notes.
  - ADRs 9 to 16: a short table without full records, including the leaning
    for 12.

  One detail in ADR 1 was never decided: who gets the leftover rounding unit in
  an allocation. I'd list it as an open point, with the largest-remainder method
  as the suggestion.

  Two separate questions:
  1. Is the drinks rule right, including the sandwich case?
  2. Is the discussion finished, and may I create docs/adr/m1-decisions.md as
     described? (yes/no)

> adr file is great, as for the drinks cenandrum i think drinks is too varied
  between meals and groceries as well so its in kind of a wierd middle ground
  that may not be necessary, you can leave it but mark it as unsure.
  as far as im concerned we are finished and you may create the file

  Ran 1 shell command · 1 failed (ctrl+o to expand)

● Write(docs\adr\m1-decisions.md)
  ⎿  Wrote 553 lines to docs\adr\m1-decisions.md
      1 # M1 Architecture Decision Records
      2
      3 | Field | Value |
      4 | --- | --- |
      5 | Date | 2026-12-02 |
      6 | Proposed by | Roni |
      7 | Deciders | Whole team |
      8
      9 No decision here is final. `Proposed` means Roni's preferred opti
        on, waiting for a team decision. `Pending` means not decided.
     … +544 lines (ctrl+o to expand)

● Written for: your ReceiptLens teammates, who will make the final decisions.

  I created docs/adr/m1-decisions.md. It isn't committed.

  - ADRs 1 to 6 and 8 are Proposed, each with alternatives, consequences and
    what changes if the team decides differently. Open points are listed too.
  - ADR 7 is Pending, with your 90% total match and the draft notes kept.
  - ADRs 9 to 16 are a short Pending table, with your leaning for 12 spelled
    out.
  - Likely to change: 5, 7 and 12. drinks is marked unsure, with removal as an
    option.
  - Course staff: the four questions to ask are collected at the end.

  Please check these, because we didn't explicitly agree on them:
  1. When several rules apply to a receipt, the strictest outcome wins. We only
     agreed this for repairs.
  2. A receipt with an invalid schema or a duplicate is held.
  3. ADR 16 is listed as Pending, since you didn't mention it.
  4. These are listed as open points with my suggestion: a zero or negative
     total, a receipt with no printed line items, and the leftover rounding
     unit.
  5. The record names you as the proposer.

  For the team to pick up:
  - M1 deliverables: the brief includes the dataset split and draft thresholds
    (ADR 7), so someone needs to own them.
  - Start with ADR 12: ADRs 1, 2 and 4 depend on it.
  - Brief not in Git: your copy at Project Topics.md
    (openspec/Project%20Topics.md) is untracked, so the ADR file links to the
    course's online version, using the URL from your glossary. I haven't opened
    that link.

  When you're ready, /opsx:propose can turn the capabilities into specs. Point
  it at this file so the wording for ADRs 5 and 12 stays independent of the
  mechanism.

> all are fine.
  ill fetch the glossary made and try to create a perliminary version of the
  specs

● Good, all five points are settled as written. I'll leave the files alone until
  you ask.

  When the glossary arrives

  Check these terms first, since teammates may have chosen different names:

  ┌───────────────────────┬─────────────────────────────────────────────────┐
  │       ADR term        │                 Possible clash                  │
  ├───────────────────────┼─────────────────────────────────────────────────┤
  │ EntryAmended /        │ The brief's Correction. Suggestion: the         │
  │ amendment             │ reviewer makes a correction, and the ledger     │
  │                       │ records an amendment                            │
  ├───────────────────────┼─────────────────────────────────────────────────┤
  │ Auto-post, post with  │ Other status names, such as "approved" or       │
  │ review, hold          │ "flagged"                                       │
  ├───────────────────────┼─────────────────────────────────────────────────┤
  │ provisional, undated, │ Entry states that may not be in the glossary    │
  │  uncategorized        │ yet                                             │
  ├───────────────────────┼─────────────────────────────────────────────────┤
  │ Category allocation   │ "Split"                                         │
  ├───────────────────────┼─────────────────────────────────────────────────┤
  │ fail and uncheckable  │ Often merged into "invalid", but they lead to   │
  │                       │ different outcomes                              │
  ├───────────────────────┼─────────────────────────────────────────────────┤
  │ Blind re-read and     │ Both may be called "retry" or "repair"          │
  │ re-prompt             │                                                 │
  ├───────────────────────┼─────────────────────────────────────────────────┤
  │ Confirm               │ "Approve" or "verify"                           │
  └───────────────────────┴─────────────────────────────────────────────────┘

  If a glossary term differs, use it in the specs and update the ADR file to
  match. Your glossary guidelines also say new terms go in the same pull request
  as the spec that introduces them.

  For the preliminary specs

  I'd put the core flow in one change first, in this order:

  1. receipt-validation (ADR 2, 6)
  2. receipt-extraction (ADR 2, 6)
  3. extraction-repair (ADR 3)
  4. expense-categorization (ADR 8)
  5. posting-policy (ADR 2, 4)
  6. expense-ledger (ADR 1, 4, leaning 12)
  7. human-review (ADR 5)
  8. receipt-ingestion

  Starting with validation fixes the vocabulary that the others use. The
  remaining six (model-gateway, application-api, cli, web-gui, agent-tools and
  extraction-evaluation) can begin as short specs.

  A prompt you could use:

  /opsx:propose receiptlens-core-flow
  Use docs/adr/m1-decisions.md for decisions and docs/glossary.md for terms.
  Treat ADRs as proposed, not final. Keep ADR 5 and 12 mechanisms, and the
  pending ADR 7 targets, out of the requirements. Each requirement needs at
  least one testable scenario.

  /opsx:propose also generates design and tasks, which you may want to treat as
  drafts, because the team hasn't approved the ADRs yet.

  Once the glossary is in, I can compare it with the ADR file for conflicts
  before you write the specs.

> ill add the glossary and we'll create the specs according to them, if
  anything is missing we'll add it

● I'll check whether it's already in your working copy.

  Ran 1 shell command (ctrl+o to expand)

● The glossary isn't here yet. docs/glossary.md still has only the template and
  the example entry, and "Official Glossary" is empty. I only checked the
  branches your copy already knows about and didn't fetch, so a newer version
  may be on GitHub.

  Add it to docs/glossary.md, or paste it here, and tell me when it's in. Then:

  1. Compare: I'll match each glossary term against the ADR file and list
     conflicts, terms missing from the glossary, and terms the ADRs don't use.
  2. Fill gaps: I'll draft the missing entries in the glossary's template for
     you to approve. If two terms conflict, you choose, since the glossary
     belongs to the whole team.
  3. Write specs: with the terms agreed, you run /opsx:propose
     receiptlens-core-flow, and the specs use the glossary terms and the ADR
     decisions.

  Based on the ADRs, I expect to need these entries at minimum:

  ┌──────────────┬──────────────────────────────────────────────────────────┐
  │    Group     │                          Terms                           │
  ├──────────────┼──────────────────────────────────────────────────────────┤
  │              │ Receipt, Line Item, Merchant, Ledger, Ledger Entry,      │
  │ Domain model │ Category, Category Allocation, Correction, Amendment,    │
  │              │ Reversal                                                 │
  ├──────────────┼──────────────────────────────────────────────────────────┤
  │              │ Line Check (A), Subtotal Check (B), Total Check (C),     │
  │ Checks       │ Pass, Fail, Not Applicable, Uncheckable, Not Printed,    │
  │              │ Unreadable                                               │
  ├──────────────┼──────────────────────────────────────────────────────────┤
  │ Posting      │ Auto-post, Post with Review, Hold, Provisional, Undated, │
  │              │  Uncategorized, Reason Code                              │
  ├──────────────┼──────────────────────────────────────────────────────────┤
  │ Repair       │ Repair, Blind Re-read, Re-prompt, Candidate, Repair      │
  │              │ Budget                                                   │
  ├──────────────┼──────────────────────────────────────────────────────────┤
  │ People and   │ Authorised Reviewer, Confirm, Proposal, Review Queue     │
  │ review       │                                                          │
  ├──────────────┼──────────────────────────────────────────────────────────┤
  │ Evaluation   │ Auto-post Precision, Auto-post Coverage, Baseline        │
  └──────────────┴──────────────────────────────────────────────────────────┘

  The example Line Item entry already fits our model, including "line amount",
  so I'd keep it. The brief names Receipt, LineItem, Merchant, LedgerEntry and
  Correction as the M1 domain model, so those five should be in the glossary
  even if other terms wait.

> <ide_opened_file>The user opened the file c:\Users\Roni\Desktop\study\3rd
  year\LLMs\ReceiptLens\openspec\config.yaml in the IDE. This may or may not be
  related to the current task.</ide_opened_file>

> i added the glossary, add it to the openspec config.

  Ran 2 shell commands (ctrl+o to expand)

● Update(openspec\config.yaml)
  ⎿  Added 5 lines
       8  #   context: |
       9  #     Designs and tasks must cover Windows, macOS, and Linux
      10  #     Write all artifacts in Spanish
      11 +context: |                                                     
      12 +  Terminology: docs/glossary.md is the team's glossary. Read it
         + before writing any artifact.                                  
      13 +  Use its preferred terms and code names. Never use a term list
         +ed under "Avoid" for that concept.                             
      14 +  If a needed concept has no glossary entry, or a glossary entr
         +y conflicts with another source,                               
      15 +  tell the user. Do not invent a term or resolve the conflict s
         +ilently.                                                       
      16 
      17  # Per-artifact rules (optional)
      18  # Add custom rules for specific artifacts.

● The merge also brought a domain model with real CORD measurements, which
  affects the ADRs. I'll validate the config and read it.

  Ran 3 shell commands (ctrl+o to expand)

● I added the glossary to openspec/config.yaml as project context, and OpenSpec
  still loads without errors. The change isn't committed. Explore mode normally
  leaves config alone, so this one edit is there only because you asked for it.

  Your merge also brought in domain-model.md (docs/domain-model.md) and
  AGENTS.md, so I compared all three with our ADRs.

  Where they agree

  - One ledger, with at most one active posting per receipt.
  - No currency conversion.
  - Deterministic posting decision, and duplicates found by image hash.
  - Merchant and date can't be scored on CORD.

  Conflicts

  ┌─────┬─────────────┬───────────────────────────────┬─────────────────────┐
  │  #  │    Topic    │        Team documents         │      Our ADRs       │
  ├─────┼─────────────┼───────────────────────────────┼─────────────────────┤
  │     │             │ Auto-posted or Needs Review;  │ Adds post with      │
  │ 1   │ Outcomes    │ queued receipts aren't posted │ review              │
  │     │             │  yet                          │                     │
  ├─────┼─────────────┼───────────────────────────────┼─────────────────────┤
  │     │             │ Reversal + new posting;       │ Entry updated by    │
  │ 2   │ Corrections │ "amendment" is an Avoid word; │ amendment (ADR 12,  │
  │     │             │  AGENTS.md bans updating      │ pending)            │
  │     │             │ entries                       │                     │
  ├─────┼─────────────┼───────────────────────────────┼─────────────────────┤
  │     │             │                               │ Per line item,      │
  │ 3   │ Category    │ One per receipt               │ split into          │
  │     │             │                               │ allocations         │
  ├─────┼─────────────┼───────────────────────────────┼─────────────────────┤
  │     │             │ Two rules, no line check; a   │ Checks A, B and C;  │
  │ 4   │ Checks      │ rule that can't be evaluated  │ four results        │
  │     │             │ counts as violated            │                     │
  ├─────┼─────────────┼───────────────────────────────┼─────────────────────┤
  │ 5   │ Tolerance   │ 1 rupiah proposed             │ Zero                │
  ├─────┼─────────────┼───────────────────────────────┼─────────────────────┤
  │     │             │                               │ Blind re-reads      │
  │ 6   │ Repair      │ Re-prompt names the violated  │ first; re-prompt    │
  │     │             │ rule and shows the numbers    │ withholds the       │
  │     │             │                               │ target              │
  ├─────┼─────────────┼───────────────────────────────┼─────────────────────┤
  │ 7   │ Missing     │ Not an auto-post condition;   │ Post with review,   │
  │     │ date        │ export uses posted_at         │ undated             │
  ├─────┼─────────────┼───────────────────────────────┼─────────────────────┤
  │ 8   │ Reviewer    │ No user accounts; posted_by   │ Human secret, plus  │
  │     │             │ is system or reviewer         │ agent actor         │
  ├─────┼─────────────┼───────────────────────────────┼─────────────────────┤
  │ 9   │ Amounts     │ Integers in the smallest unit │ Exact decimals      │
  ├─────┼─────────────┼───────────────────────────────┼─────────────────────┤
  │ 10  │ Wording     │ Repair Limit; avoid "repair   │ Uses "budget"       │
  │     │             │ budget" and "re-extraction"   │                     │
  └─────┴─────────────┴───────────────────────────────┴─────────────────────┘

  The CORD data shows mistakes in our ADRs

  Shay measured the 100 validation receipts' labels:

  1. Check B (ADR 2) is too strict. 8 of the 66 receipts with a usable subtotal
     fail line items = subtotal only because line prices already include tax.
     Our tax option covers C but not B, so these would be held even when read
     perfectly. B should also accept lines = subtotal + tax, or + tax + service.
  2. Number parsing (ADR 6) misses real formats. 154 000 uses a space, and our
     table would mark it unreadable. It also leaves out repeated separators such
     as 1.234.567.
  3. Zero tolerance costs little: 88 receipts pass exactly and 90 pass with a
     tolerance of 1. Those figures are for Shay's rules, so ours still need
     measuring.
  4. "Nothing has been measured yet" in the ADR file is now out of date.

  Missing glossary entries

  - Domain: Category Allocation, Other Charge, Printed Rounding.
  - Checks: Line Check, Check Result (four values), Not Printed, Unreadable.
  - Posting: Post with Review, Hold, Provisional, Undated, Uncategorized.
  - Repair: Blind Re-read, Candidate.
  - People: Proposal, Agent actor.
  - Evaluation: Auto-post Precision, Auto-post Coverage, Baseline.

  If you drop an ADR position, its terms drop out too.

  What I recommend for the preliminary specs

  - Names: the glossary always wins.
  - Corrections (2): follow the team documents. ADR 12 is pending, and it
    conflicts with a hard rule in AGENTS.md. Reviewing a provisional entry would
    then create a reversal and a new posting whenever a posted value changes.
  - Amounts (9): follow the team's integers, which are also exact.
  - The rest (1, 3 to 8): use our ADRs, marked as proposals in conflict with the
    glossary, so the team can see and decide them.

  Shay owns the domain model, so discuss 1, 3 and 4 together early, since they
  change its core.

  Do you agree with this split? If so, I'd also like a separate yes/no to edit
  two files: fix the ADR file (check B, number formats, evidence and wording),
  and add the missing terms to docs/glossary.md, each marked proposed. I
  wouldn't change any of Shay's existing entries.

> <ide_opened_file>The user opened the file c:\Users\Roni\Desktop\study\3rd
  year\LLMs\ReceiptLens\docs\domain-model.md in the IDE. This may or may not be
  related to the current task.</ide_opened_file>

> i agree with your recommandation, make sure to update our ADR.
  when you are done you can run propose

● Agreed. I'll update the ADR first, then add the missing glossary terms, then
  run propose.

  To keep "glossary wins on names", some ADR terms change: hold becomes the
  glossary's Needs Review, blind re-read becomes Blind Extraction, checks become
  rules, and reason code becomes review reason.

● Write(docs\adr\m1-decisions.md)
  ⎿  Added 236 lines, removed 182 lines
       8 
       9  No decision here is final. `Proposed` means Roni's preferred op
          tion, waiting for a team decision. `Pending` means not decided.
      10 
      11 -**Source** for course requirements: [ReceiptLens project descri
         -ption](https://github.com/melhadad/llm-se-2027/blob/main/projec
         -t/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-
         -expense-ledger-vlm), called "the brief" below.                 
      11 +Terms follow [glossary.md](../glossary.md). The "brief" is the 
         +[ReceiptLens project description](https://github.com/melhadad/l
         +lm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlen
         +s-receipts-to-an-auditable-expense-ledger-vlm).                
      12 
      13  ## Summary
      14 
      15  | ADR | Topic | Status | Likely to change? |
      16  | --- | --- | --- | --- |
      17 -| [1](#adr-1-ledger-entries-and-category-allocations) | Ledger 
         -entries and category allocations | Proposed | |                
      18 -| [2](#adr-2-arithmetic-checks-and-posting-outcomes) | Arithmet
         -ic checks and posting outcomes | Proposed | |                  
      17 +| [1](#adr-1-ledger-entries-and-category-allocations) | Ledger 
         +Entries and Category Allocations | Proposed | |                
      18 +| [2](#adr-2-arithmetic-rules-and-posting-outcomes) | Arithmeti
         +c rules and posting outcomes | Proposed | |                    
      19  | [3](#adr-3-repairing-a-failed-receipt) | Repairing a failed r
          eceipt | Proposed | |
      20  | [4](#adr-4-missing-or-invalid-dates) | Missing or invalid dat
          es | Proposed | |
      21  | [5](#adr-5-who-can-confirm-a-receipt) | Who can confirm a rec
          eipt | Proposed | **Yes** |
      22 -| [6](#adr-6-currency-and-amount-parsing) | Currency and amount
         - parsing | Proposed | |                                        
      22 +| [6](#adr-6-currency-and-amount-normalisation) | Currency and 
         +amount normalisation | Proposed | |                            
      23  | [7](#adr-7-dataset-split-and-thresholds) | Dataset split and
          thresholds | Pending | **Yes** |
      24 -| [8](#adr-8-expense-categories) | Expense categories | Propose
         -d (`drinks` unsure) | `drinks` |                               
      24 +| [8](#adr-8-expense-categories) | Expense Categories | Propose
         +d (`drinks` unsure) | `drinks` |                               
      25  | [9-16](#adrs-9-16-pending) | Design-stage topics | Pending |
          **12: yes** |
      26 
      27 -### Terms used throughout                                      
      27 +### Posting outcomes                                           
      28 
      29 -| Outcome | Ledger | Review queue |                            
      29 +| Outcome | Ledger | Review Queue |                            
      30  | --- | --- | --- |
      31 -| **Auto-post** | Posted | No |                                
      32 -| **Post with review** | Posted as `provisional` | Yes, non-blo
         -cking |                                                        
      33 -| **Hold** | Not posted until a human confirms | Yes, blocking 
         -|                                                              
      31 +| **Auto-posted** | Posted | No |                              
      32 +| **Provisionally Posted** (new) | Posted | Yes, non-blocking |
      33 +| **Needs Review** | Not posted until a Reviewer confirms | Yes
         +, blocking |                                                   
      34 
      35 -When several rules apply to one receipt, the strictest outcome 
         -wins: hold, then post with review, then auto-post.             
      35 +When several rules apply to one Receipt, the strictest outcome 
         +wins: Needs Review, then Provisionally Posted, then Auto-posted
         +.                                                              
      36 
      37 +### Conflicts with the team documents                          
      38 +                                                               
      39 +These compare the ADRs with [glossary.md](../glossary.md), [dom
         +ain-model.md](../domain-model.md) and [AGENTS.md](../../AGENTS.
         +md). Existing entries in those files have not been changed. The
         + last column is what the preliminary specs use until the team d
         +ecides.                                                        
      40 +                                                               
      41 +| # | Topic | Team documents | These ADRs | Preliminary specs u
         +se |                                                           
      42 +| --- | --- | --- | --- | --- |                                
      43 +| 1 | Outcomes | Auto-posted or Needs Review; the Review Queue 
         +holds only unposted receipts | Adds Provisionally Posted (ADR 2
         +) | ADR |                                                      
      44 +| 2 | Changing a posted receipt | Correction: reversal and new 
         +posting; updating an entry is banned | Amendment (leaning for A
         +DR 12) | **Team documents** |                                  
      45 +| 3 | Category | One per Receipt | Per Line Item, as Category A
         +llocations (ADR 1) | ADR |                                     
      46 +| 4 | Rules | INV-1 and INV-2; a rule that cannot be evaluated 
         +counts as violated | Adds the Line Rule and four Rule Results (
         +ADR 2) | ADR |                                                 
      47 +| 5 | Tolerance | 1 rupiah (Q2) | Zero (ADR 2) | ADR |         
      48 +| 6 | Repair | Re-prompt names the rule and shows the numbers |
         + Blind Extractions first; re-prompt withholds the target (ADR 3
         +) | ADR |                                                      
      49 +| 7 | Missing date | Not an Auto-posted condition; export falls
         + back to `posted_at` (Q5) | Provisionally Posted and Undated (A
         +DR 4) | ADR |                                                  
      50 +| 8 | Reviewer | No user accounts; `posted_by` is system or rev
         +iewer | Human secret at confirmation, Agent recorded (ADR 5) | 
         +ADR |                                                          
      51 +| 9 | Amounts | Integers in the smallest unit | Previously exac
         +t decimals | **Team documents** |                              
      52 +                                                               
      53 +Rows 1, 3 and 4 should be decided together, because they change
         + the core of the domain model.                                 
      54 +                                                               
      55  ### Evidence and its limits
      56 
      39 -- CORD's README says `store_info` was removed from the publishe
         -d labels. Its published classes contain no merchant or date, so
         - neither can be scored on CORD.                                
      40 -- CORD's label set includes discounts, other charges, sub-items
         -, voided items and a tax-inclusive flag, which the brief's form
         -ula leaves out.                                                
      41 -- **Nothing has been measured yet.** How often receipts fail ea
         -ch check, print no currency, or mix categories is unknown. Nume
         -ric values below are starting points.                          
      57 +- CORD's published labels contain no merchant or date, so neith
         +er can be scored on CORD.                                      
      58 +- [domain-model.md §10](../domain-model.md) measured the labels
         + of the 100 CORD validation receipts:                          
      59 +  - The brief's rules pass 53 of 100.                          
      60 +  - The domain model's refined rules pass 88 exactly and 90 wit
         +h a tolerance of 1.                                            
      61 +  - 33 of 100 have no subtotal.                                
      62 +  - 8 of 66 receipts with a subtotal fail line amounts = subtot
         +al only because line prices already include tax.               
      63 +  - 6 have a discount.                                         
      64 +- **The rules in ADR 2 differ from the ones measured, so they s
         +till need their own measurement.** Other numeric values in this
         + file are starting points.                                     
      65 
      66  ---
      67 
      45 -## ADR 1: Ledger entries and category allocations              
      68 +## ADR 1: Ledger Entries and Category Allocations              
      69 
      47 -**Status:** Proposed                                           
      70 +**Status:** Proposed (conflict 3)                              
      71 
      72  ### Context
      73 
      51 -A receipt may contain purchases from several categories. We nee
         -d to decide what one ledger entry represents and which numbers 
         -count as posted.                                               
      74 +A Receipt may contain purchases from several categories. We nee
         +d to decide what one Ledger Entry represents and which numbers 
         +count as posted.                                               
      75 
      76  ### Decision
      77 
      55 -- The project has **one ledger**.                              
      56 -- A receipt has **at most one active ledger entry**. Its line i
         -tems are kept as evidence.                                     
      57 -- An entry has one or more **category allocations**, which must
         - add up exactly to the entry total.                            
      58 -- AI assigns categories to line items. Deterministic code compu
         -tes the amounts:                                               
      78 +- The project has **one Ledger**.                              
      79 +- A Receipt has **at most one active `posting` Ledger Entry** (
         +INV-7). Its Line Items are kept as evidence.                   
      80 +- A posting has one or more **Category Allocations**, which mus
         +t add up exactly to its total.                                 
      81 +- AI assigns an Expense Category to each Line Item. Determinist
         +ic code computes the Amounts:                                  
      82 
      83    ```
      84    allocation(category) = total x (category's line amounts / all
           line amounts)
      85    ```
      86 
      64 -- **Posted numbers** are the total and the allocation amounts. 
         -Primary auto-post precision requires the total and every line a
         -mount used in the split to match their labels.                 
      87 +- **Posted numbers** are the total and the allocation Amounts. 
         +Primary Auto-post Precision requires the total and every line a
         +mount used in the split to match their labels.                 
      88 
      89  Example: line items are food 60 and office 40, and 10 tax is ad
          ded. The total of 110 is split into food 66 and office 44.
      90 
     ...
       92 
       93  | Option | Why not preferred |
       94  | --- | --- |
       72 -| One entry per line item | Harder to reverse; shared tax and 
          -discounts have no natural entry |                             
       73 -| One category per receipt | Cannot represent mixed purchases 
          -|                                                             
       95 +| One entry per Line Item | Harder to reverse; shared tax and 
          +discounts have no natural entry |                             
       96 +| One category per Receipt (current domain model) | Cannot rep
          +resent mixed purchases |                                      
       97  | Several ledgers (for example, personal and business) | Needs
            access rules and linked reversals; the brief does not ask for
            it |
       98 
       99  ### Consequences
      100 
      101  - The split is the same whether tax is included in prices or a
           dded to them.
      102  - The split is approximate when items are taxed at different r
           ates or some are exempt.
       80 -- Categories must be labelled per line item, which is more wor
          -k.                                                            
       81 -- Arithmetic cannot detect a wrong category.                  
      103 +- Categories must be labelled per Line Item, which is more wor
          +k.                                                            
      104 +- Arithmetic Validation cannot detect a wrong category.       
      105 
      106  ### Open points
      107 
      108  - Who receives the leftover rounding unit? Suggestion: largest
            remainder, with ties broken by category order.
       86 -- A receipt that prints no line items: suggestion is one categ
          -ory for the whole receipt.                                    
      109 +- A Receipt that prints no Line Items: suggestion is one categ
          +ory for the whole Receipt.                                    
      110  - The brief says "an expense category". Confirm with course st
           aff that per-item categories are acceptable.
      111 
      112  ### If the team decides differently
      113 
       91 -One category per receipt removes allocations and simplifies AD
          -Rs 2 and 8. One entry per line item changes the domain model, 
          -reversal and the precision metric.                            
      114 +One category per Receipt removes Category Allocations and simp
          +lifies ADRs 2 and 8. One entry per Line Item changes the domai
          +n model, reversal and the precision metric.                   
      115 
      116  ---
      117 
       95 -## ADR 2: Arithmetic checks and posting outcomes              
      118 +## ADR 2: Arithmetic rules and posting outcomes               
      119 
       97 -**Status:** Proposed                                          
      120 +**Status:** Proposed (conflicts 1, 4, 5)                      
      121 
      122  ### Context
      123 
      101 -The brief promises that every posted number satisfies the rece
          -ipt's arithmetic or was confirmed by a human. Its formula (lin
          -e items = subtotal; subtotal + tax + service = total) omits di
          -scounts, other charges and tax-inclusive prices.              
      124 +The brief promises that every posted number satisfies the rece
          +ipt's arithmetic or was confirmed by a human. Its formula (lin
          +e items = subtotal; subtotal + tax + service = total) rejects 
          +nearly half of correctly labelled CORD validation receipts.   
      125 
      126  ### Decision
      127 
      105 -**Checks**, with zero tolerance:                              
      128 +**Rules**, with zero tolerance:                               
      129 
      107 -| Check | Rule |                                              
      108 -| --- | --- |                                                 
      109 -| **A** (per line) | quantity x unit price - line discount = l
          -ine amount |                                                  
      110 -| **B** | Sum of line amounts, including priced sub-items and 
          -excluding voided items = printed subtotal |                   
      111 -| **C** | Subtotal - discount + service + other charges + prin
          -ted rounding + tax (unless included in prices) = printed total
          - |                                                            
      130 +| Rule | Content | Domain model |                             
      131 +| --- | --- | --- |                                           
      132 +| **A. Line Rule** (per Line Item) | quantity x unit price - l
          +ine discount = line amount | New |                            
      133 +| **B. Subtotal Rule** | Line amounts add up to the printed su
          +btotal, or to subtotal + tax, or to subtotal + tax + service c
          +harge | Refines INV-1 |                                       
      134 +| **C. Total Rule** | Subtotal - discount + service charge + o
          +ther charges + printed rounding + tax (unless already included
          +) = printed total | Refines INV-2 |                           
      135 
      113 -- If no subtotal is printed, C uses the sum of the line amount
          -s.                                                            
      114 -- C may pass with tax included **or** added. The treatment tha
          -t matched is recorded. When tax is included, the tax amount is
          - marked unverified because it drops out of the equation.      
      136 +- Line amounts include priced sub-items and exclude voided ite
          +ms.                                                           
      137 +- If no subtotal is printed, C uses the sum of the line amount
          +s. B is then `not_applicable`.                                
      138 +- **Tax Treatment** says how tax relates to the printed prices
          +. One treatment must satisfy both B and C:                    
      139 +                                                              
      140 +  | Tax Treatment | B | C |                                   
      141 +  | --- | --- | --- |                                         
      142 +  | `added` | lines = subtotal | tax is added |               
      143 +  | `included` | lines = subtotal | tax is not added |        
      144 +  | `lines_include_tax` | lines = subtotal + tax | tax is adde
          +d to the subtotal |                                           
      145 +  | `lines_include_tax_and_service` | lines = subtotal + tax +
          + service charge | tax and service charge are added to the subt
          +otal |                                                        
      146 +                                                              
      147 +  Without a subtotal, C adds only what the line prices do not 
          +already include. The treatment that matched is recorded. When 
          +tax drops out of the equation (`included`, or lines that inclu
          +de it with no subtotal), the tax Amount is marked unverified. 
      148  - The total is always the printed value. It is never replaced
           by a calculated one.
      149 
      117 -**Results:**                                                  
      150 +**Rule Results:**                                             
      151 
      152  | Result | Meaning | Example |
      153  | --- | --- | --- |
      154  | `pass` | Math done, numbers agree | `2 x 12 = 24` |
      155  | `fail` | Math done, numbers disagree | `3 x 12 = 36`, line s
           ays 24 |
      123 -| `not_applicable` | The receipt does not print what the check
          - needs | Line says only `Coffee 24` |                         
      124 -| `uncheckable` | Printed but unreadable, or blocked by an ear
          -lier failure | Unit price is smudged |                        
      156 +| `not_applicable` | The receipt does not print what the rule 
          +needs | Line says only `Coffee 24` |                          
      157 +| `uncheckable` | Printed but Unreadable, or blocked by an ear
          +lier failure | Unit price is smudged |                        
      158 
      126 -- A receipt-level A result is `fail` if any line fails, otherw
          -ise `uncheckable` if any line is uncheckable. Lines where A do
          -es not apply are ignored.                                     
      127 -- With no printed subtotal, a failure in A makes C `uncheckabl
          -e`.                                                           
      159 +- A receipt-level Line Rule result is `fail` if any line fails
          +, otherwise `uncheckable` if any line is uncheckable. Lines wh
          +ere it does not apply are ignored.                            
      160 +- With no printed subtotal, a Line Rule failure makes the Tota
          +l Rule `uncheckable`.                                         
      161  - A quantity or unit price is never inferred.
      162 
      130 -**Empty fields:** `not_printed` counts as 0. `unreadable` make
          -s the check that needs it `uncheckable`. A missing total is ne
          -ver 0; C is `uncheckable`.                                    
      163 +**Empty Fields:** Not Printed counts as 0, including a line am
          +ount. Unreadable makes the rule that needs it `uncheckable`. A
          + missing total is never 0; the Total Rule is `uncheckable`.   
      164 
      165  **Arithmetic outcome**, after repair (ADR 3) has been tried:
      166 
      167  ```
      135 -C does not pass                          -> hold              
      136 -B fails or is uncheckable                -> hold              
      137 -A line amount is unreadable              -> hold              
      138 -A fails, but B and C pass                -> post with review  
      139 -Otherwise                                -> auto-post         
      168 +C does not pass                          -> Needs Review      
      169 +B fails or is uncheckable                -> Needs Review      
      170 +A line amount is Unreadable              -> Needs Review      
      171 +A fails, but B and C pass                -> Provisionally Post
          +ed                                                            
      172 +Otherwise                                -> Auto-posted       
      173  ```
      174 
      175  | A | B | C | Outcome |
      176  | --- | --- | --- | --- |
      144 -| Pass | Pass | Pass | Auto-post |                            
      145 -| Pass or not applicable | Not applicable | Pass | Auto-post |
      146 -| Not applicable | Pass | Pass | Auto-post |                  
      147 -| Only quantity or unit price unreadable; line amount clearly 
          -read | Pass or not applicable | Pass | Auto-post |            
      148 -| Fail | Pass | Pass | Post with review |                     
      149 -| Fail | Not applicable | Uncheckable | Hold |                
      150 -| Any | Fail | Any | Hold |                                   
      151 -| Line amount unreadable | Uncheckable or not applicable | Any
          - | Hold |                                                     
      152 -| Any | Subtotal unreadable | Any | Hold |                    
      153 -| Any | Any | Fail or uncheckable | Hold |                    
      177 +| Pass | Pass | Pass | Auto-posted |                          
      178 +| Pass or not applicable | Not applicable | Pass | Auto-posted
          + |                                                            
      179 +| Not applicable | Pass | Pass | Auto-posted |                
      180 +| Only quantity or unit price Unreadable; line amount clearly 
          +read | Pass or not applicable | Pass | Auto-posted |          
      181 +| Fail | Pass | Pass | Provisionally Posted |                 
      182 +| Fail | Not applicable | Uncheckable | Needs Review |        
      183 +| Any | Fail | Any | Needs Review |                           
      184 +| Line amount Unreadable | Uncheckable or not applicable | Any
          + | Needs Review |                                             
      185 +| Any | Subtotal Unreadable | Any | Needs Review |            
      186 +| Any | Any | Fail or uncheckable | Needs Review |            
      187 
      155 -A mixed-category receipt needs B to pass, or C to pass on the 
          -line sum when no subtotal is printed.                         
      188 +A mixed-category Receipt needs B to pass, or C to pass on the 
          +line sum when no subtotal is printed.                         
      189 
      157 -Arithmetic is one part of the gate. A receipt with an invalid 
          -schema or a duplicate is held. Dates follow ADR 4, currency fo
          -llows ADR 6 and categories follow ADR 8. Every receipt that is
          - not auto-posted carries at least one reason code.            
      190 +Arithmetic is one part of the Posting Policy. A Receipt with a
          +n invalid schema or a Duplicate Needs Review. Dates follow ADR
          + 4, currency follows ADR 6 and categories follow ADR 8. Every 
          +Receipt that is not Auto-posted carries at least one review re
          +ason.                                                         
      191 
      192  ### Alternatives
      193 
      194  | Option | Why not preferred |
      195  | --- | --- |
      163 -| Use the brief's formula unchanged | Rejects some correctly r
          -ead receipts |                                                
      164 -| Require printed evidence of tax treatment | More review; dep
          -ends on reading the indicator |                               
      165 -| One fixed tax treatment | Rejects receipts that use the othe
          -r one |                                                       
      166 -| Only auto-post or hold | Larger blocking queue |            
      167 -| Post the total as `unallocated` when B fails | Rejected: a r
          -eceipt whose B fails is not posted |                          
      196 +| Use the brief's formula unchanged | Passes only 53 of 100 co
          +rrectly labelled receipts |                                   
      197 +| Accept only lines = subtotal in B (our earlier version) | Re
          +jects receipts whose line prices include tax: 8 of 66 |       
      198 +| Require printed evidence of Tax Treatment | More review; dep
          +ends on reading the indicator |                               
      199 +| Tolerance of 1 (team documents, Q2) | Adds 2 of 100 receipts
          + on the measured rules; every relaxation also admits more wron
          +g Extractions |                                               
      200 +| Treat a rule that cannot be evaluated as violated (team docu
          +ments) | Rejects normal receipts that print no unit price or s
          +ubtotal |                                                     
      201 +| Only Auto-posted or Needs Review (team documents) | Larger b
          +locking queue |                                               
      202 +| Post the total as unallocated when B fails | Rejected: a Rec
          +eipt whose B fails is not posted |                            
      203 
      204  ### Consequences
      205 
      171 -- Post with review reduces the blocking queue, not the number 
          -of receipts to review.                                        
      172 -- Precision and coverage must be reported separately for auto-
          -post and post with review.                                    
      206 +- Provisionally Posted reduces the blocking queue, not the num
          +ber of receipts to review.                                    
      207 +- Precision and coverage must be reported separately for Auto-
          +posted and Provisionally Posted.                              
      208  - C can be weak evidence. With no tax or charges, it only comp
           ares subtotal with total.
      174 -- The model chooses between `not_printed` and `unreadable`. Ca
          -lling a smudged subtotal "not printed" can turn a hold into an
          - auto-post, so smudged-subtotal images belong in the evaluatio
          -n.                                                            
      175 -- One unreadable line amount holds a receipt even if subtotal 
          -and total agree.                                              
      209 +- Each accepted Tax Treatment gives a wrong Extraction another
          + way to pass. Report precision per treatment.                 
      210 +- The model chooses between Not Printed and Unreadable. Callin
          +g a smudged subtotal "not printed" can turn Needs Review into 
          +Auto-posted, so smudged-subtotal images belong in the evaluati
          +on.                                                           
      211 +- One Unreadable line amount blocks posting even if subtotal a
          +nd total agree.                                               
      212 
      213  ### Open points
      214 
      179 -- Outcome for a zero or negative printed total. Suggestion: ho
          -ld.                                                           
      180 -- Zero tolerance should be revisited after measuring printed r
          -ounding on `dev`.                                             
      215 +- Measure these rules on `dev` by extending [cord_contract_che
          +ck.py](../analysis/cord_contract_check.py).                   
      216 +- Zero tolerance interacts with conflict 9: if rupiah Amounts 
          +are rounded to whole rupiah, a value such as `Rp 5272.73` can 
          +cause a difference of 1. See ADR 6.                           
      217 +- Outcome for a zero or negative printed total. Suggestion: Ne
          +eds Review.                                                   
      218 
      219  ### If the team decides differently
      220 
      184 -Dropping post with review also affects ADRs 3, 4 and 8, which 
          -use it.                                                       
      221 +Dropping Provisionally Posted also affects ADRs 3, 4 and 8, wh
          +ich use it.                                                   
      222 
      223  ---
      224 
      225  ## ADR 3: Repairing a failed receipt
      226 
      190 -**Status:** Proposed                                          
      227 +**Status:** Proposed (conflict 6)                             
      228 
      229  ### Context
      230 
      194 -The brief asks for a bounded repair loop and a measurement of 
          -its value and cost. A model told which rule failed may invent 
          -a number that satisfies it.                                   
      231 +The brief asks for a bounded Repair Loop and a measurement of 
          +its value and cost. A model told which rule failed may invent 
          +a number that satisfies it.                                   
      232 
      233  ### Decision
      234 
      198 -1. When a check fails, read the image again **without** tellin
          -g the model what failed (blind re-reads).                     
      199 -2. Deterministic code looks for exactly one single-field chang
          -e, using values seen in enough reads, that makes all checks ne
          -eded for posting pass.                                        
      200 -3. If none is found, re-prompt with the failed rule, asking fo
          -r another reading of the image. The prompt does not state the 
          -number that would make the rule pass.                         
      201 -4. If it is still unresolved when the budget ends, ADR 2 outco
          -mes apply.                                                    
      235 +1. When a rule fails, run **Blind Extractions**: extract the i
          +mage again **without** telling the model what failed.         
      236 +2. Deterministic code looks for exactly one single-Field chang
          +e, using Candidate Values seen in enough Extractions, that mak
          +es all rules needed for posting pass.                         
      237 +3. If none is found, make a **Repair Attempt**: re-prompt with
          + the violated rule. The prompt does not state the number that 
          +would make the rule pass.                                     
      238 +4. If it is still unresolved at the Repair Limit, ADR 2 outcom
          +es apply.                                                     
      239 
      203 -| Fix | Outcome if the needed checks pass |                   
      240 +| Fix | Outcome if the needed rules pass |                    
      241  | --- | --- |
      205 -| Only quantity or unit price; B and C unchanged | Auto-post |
      206 -| Amount from blind reads, satisfying two independent rules | 
          -Auto-post |                                                   
      207 -| Amount from blind reads, satisfying one rule | Post with rev
          -iew |                                                         
      208 -| Amount from a re-prompt that named the rule | Post with revi
          -ew until measured |                                           
      209 -| More than one field changed, or several possible fixes | Pos
          -t with review |                                               
      210 -| Total changed, line removed, or field became `not_printed` |
          - Hold |                                                       
      242 +| Only quantity or unit price; B and C unchanged | Auto-posted
          + |                                                            
      243 +| Amount from Blind Extractions, satisfying two independent ru
          +les | Auto-posted |                                           
      244 +| Amount from Blind Extractions, satisfying one rule | Provisi
          +onally Posted |                                               
      245 +| Amount from a Repair Attempt | Provisionally Posted until me
          +asured |                                                      
      246 +| More than one Field changed, or several possible fixes | Pro
          +visionally Posted |                                           
      247 +| Total changed, line removed, or Field became Not Printed | N
          +eeds Review |                                                 
      248 
      212 -Independent rules available per field:                        
      249 +Independent rules available per Field:                        
      250 
      251  | Field | Rules |
      252  | --- | --- |
      216 -| Line amount | A (if checked) and B, or C if no subtotal |   
      253 +| Line amount | A (if it applies) and B, or C if no subtotal |
      254  | Subtotal | B and C |
      218 -| Tax, service, discount, other charge | C |                  
      255 +| Tax, service charge, discount, other charge | C (tax and ser
          +vice charge also take part in B for some treatments, which is 
          +not counted as independent) |                                 
      256  | Total | C |
      257 
      221 -- A value must have been read from the image. A value that was
          - only calculated may be shown to a reviewer but is never appli
          -ed.                                                           
      222 -- The number of candidates is capped.                         
      258 +- A Candidate Value must have been read from the image. A valu
          +e that was only calculated may be shown to a Reviewer but is n
          +ever applied.                                                 
      259 +- The number of Candidate Values is capped.                   
      260  - Deterministic code finds what changed; the model is not aske
           d.
      224 -- Every attempt is stored with model, prompt version, tokens a
          -nd cost.                                                      
      261 +- Every Extraction is stored with model, prompt version, token
          +s and cost.                                                   
      262  - Repair can be switched off for measurement.
      263 
      227 -Starting values to tune on `dev`: 3 blind re-reads, and a cand
          -idate must appear in at least 2 of the 4 reads.               
      264 +Starting values to tune on `dev`: 3 Blind Extractions, and a C
          +andidate Value must appear in at least 2 of the 4 Extractions.
      265 
      266  ### Alternatives
      267 
      268  | Option | Why not preferred |
      269  | --- | --- |
      233 -| Never post a repaired receipt automatically | More review, e
          -ven for well-supported fixes |                                
      234 -| Treat every repaired receipt as normal | Numbers may be fitt
          -ed to the rule |                                              
      270 +| Re-prompt only, showing the numbers (team documents) | The m
          +odel can fit its answer to the rule |                         
      271 +| Never post a repaired Receipt automatically | More review, e
          +ven for well-supported fixes |                                
      272 +| Treat every repaired Receipt as normal | Numbers may be fitt
          +ed to the rule |                                              
      273  | Use model confidence of 0.7 or higher | A second choice cann
           ot exceed 0.5 if scores sum to 1; self-reported scores are unr
           eliable and not available from every provider |
      274 
      275  ### Consequences
      276 
      239 -- Extra model calls, but only for receipts that fail a check. 
      240 -- Blind reads can share the same mistake, so agreement alone n
          -ever approves a fix.                                          
      241 -- Compare no repair, blind re-reads only, and both steps.     
      242 -- Report precision per row. A row may move between auto-post a
          -nd review only against a threshold written before seeing the r
          -esults.                                                       
      277 +- Extra model calls, but only for receipts that fail a rule.  
      278 +- Blind Extractions can share the same mistake, so agreement a
          +lone never approves a fix.                                    
      279 +- Compare no repair, Blind Extractions only, and both steps.  
      280 +- Report precision per row. A row may move between Auto-posted
          + and Provisionally Posted only against a threshold written bef
          +ore seeing the results.                                       
      281 
      282  ### Open points
      283 
      246 -- Budget in attempts and tokens (ADR 10).                     
      284 +- Repair Limit (ADR 10). The glossary's Repair Limit counts Re
          +pair Attempts only, so Blind Extractions need their own limit.
      285 
      286  ### If the team decides differently
      287 
      250 -A simpler loop that only re-prompts would make every amount re
          -pair post with review and remove the blind-read rows.         
      288 +A simpler loop that only re-prompts would make every Amount re
          +pair Provisionally Posted and remove the Blind Extraction rows
          +.                                                             
      289 
      290  ---
      291 
      292  ## ADR 4: Missing or invalid dates
      293 
      256 -**Status:** Proposed                                          
      294 +**Status:** Proposed (conflict 7)                             
      295 
      296  ### Context
      297 
      260 -Ledger queries and exports are monthly, but a receipt may have
          - no readable date. No arithmetic check covers dates.          
      298 +Ledger queries and exports are monthly, but a Receipt may have
          + no readable date. No arithmetic rule covers dates.           
      299 
      300  ### Decision
      301 
      264 -| Date on the receipt | Outcome, if everything else allows aut
          -o-post |                                                      
      302 +| Date on the receipt | Outcome, if everything else allows Aut
          +o-posted |                                                    
      303  | --- | --- |
      266 -| One valid date | Auto-post |                                
      267 -| Not printed or unreadable | Post with review, `undated` |   
      268 -| Invalid, in the future, or older than a configured limit | P
          -ost with review, `undated` |                                  
      304 +| One valid date | Auto-posted |                              
      305 +| Not Printed or Unreadable | Provisionally Posted, Undated | 
      306 +| Invalid, in the future, or older than a configured limit | P
          +rovisionally Posted, Undated |                                
      307  | Could be day/month or month/day, such as 03/04 | Use the con
           figured order |
      308 
      271 -- An undated entry belongs to no month. Monthly reports and ex
          -ports leave it out but show the number of undated entries and 
          -their total.                                                  
      272 -- A reviewer adds the date later.                             
      273 -- AI copies the date as printed. Deterministic code parses it.
      274 -- CORD results are reported with and without the `missing_date
          -` reason, so production needs no CORD mode.                   
      309 +- An Undated posting belongs to no month. Monthly reports and 
          +exports leave it out but show the number of Undated postings a
          +nd their total.                                               
      310 +- A Reviewer adds the date later with a Correction.           
      311 +- AI copies the date as printed. Deterministic code converts i
          +t.                                                            
      312 +- CORD results are reported with and without the `missing_date
          +` review reason, so production needs no CORD mode.            
      313 
      314  ### Alternatives
      315 
      316  | Option | Why not preferred |
      317  | --- | --- |
      280 -| Hold | Fills the blocking queue |                           
      281 -| Use the upload date | Can silently put the expense in the wr
          -ong month |                                                   
      318 +| Needs Review | Fills the blocking queue |                   
      319 +| Use the posting date (team documents, Q5) | Can silently put
          + the expense in the wrong month |                             
      320 
      321  ### Consequences
      322 
      285 -- Monthly reports are incomplete until undated entries are res
          -olved.                                                        
      286 -- A plausible but misread date will auto-post. The same risk a
          -pplies to an ambiguous date.                                  
      323 +- Monthly reports are incomplete until Undated postings are re
          +solved.                                                       
      324 +- A plausible but misread date will be Auto-posted. The same r
          +isk applies to an ambiguous date.                             
      325  - Date accuracy needs its own measurement on SROIE.
      326 
      327  ### Open points
     ...
      330 
      331  ### If the team decides differently
      332 
      295 -Holding instead removes the `undated` state from the ledger an
          -d reports.                                                    
      333 +Using Needs Review removes the Undated state from the Ledger a
          +nd reports. Using `posted_at` removes the `missing_date` reaso
          +n.                                                            
      334 
      335  ---
      336 
      337  ## ADR 5: Who can confirm a receipt
      338 
      301 -**Status:** Proposed. **Likely to change.**                   
      339 +**Status:** Proposed (conflict 8). **Likely to change.**      
      340 
      341  ### Context
      342 
      305 -The promise depends on confirmation by a human. An agent with 
          -shell access could run the confirm command, whether because it
          - is trying to be helpful or because text on a receipt influenc
          -ed it. The audit trail would then say "human confirmed" when n
          -obody looked.                                                 
      343 +The promise depends on confirmation by a human. An Agent with 
          +shell access could run the confirm command, whether because it
          + is trying to be helpful or because text on a receipt influenc
          +ed it. The audit trail would then say a Reviewer confirmed it 
          +when nobody looked.                                           
      344 
      345  ### Decision
      346 
      309 -Human and agent credentials are separate. Confirming needs a h
          -uman secret, such as a PIN or password, **typed at that moment
          -**. It is never saved in a file, environment variable or flag.
      347 +Human and Agent credentials are separate. Confirming needs a h
          +uman secret, such as a PIN or password, **typed at that moment
          +**. It is never saved in a file, environment variable or flag.
      348 
      349  | Credential | Used by | Can confirm? |
      350  | --- | --- | --- |
      351  | Agent token | MCP, and CLI by default | No |
      352  | Human secret, typed | CLI confirm, GUI login | Yes |
      353 
      316 -| Action | Agent token | Human |                              
      354 +| Action | Agent token | Reviewer |                           
      355  | --- | --- | --- |
      318 -| Ingest, read, query, list the queue | Yes | Yes |           
      319 -| Propose a correction, with dry-run | Yes, never applied auto
          -matically | Yes |                                             
      320 -| `post_to_ledger` | Runs the posting policy only; held receip
          -ts return a structured error | Yes, through confirmation |    
      356 +| Upload, read, query, list the Review Queue | Yes | Yes |    
      357 +| Make a Proposed Correction, with dry-run | Yes, never applie
          +d automatically | Yes |                                       
      358 +| `post_to_ledger` | Runs the Posting Policy only; a Receipt t
          +hat Needs Review returns a structured error | Yes, through con
          +firmation |                                                   
      359  | Confirm or reject | **No** | **Yes** |
      322 -| Amend an entry | Propose only | Yes |                       
      323 -| Reverse an entry | Only one it triggered, before human confi
          -rmation | Yes |                                               
      360 +| Make a Correction | Propose only | Yes |                    
      361 +| Reverse a posting | Only one it triggered, before a Reviewer
          + confirms | Yes |                                             
      362 
      325 -- An agent's proposal never auto-posts, even if it passes ever
          -y check.                                                      
      363 +- An Agent's Proposed Correction never leads to automatic post
          +ing, even if it passes every rule.                            
      364  - Reviewers see original and proposed values. There is no bulk
            confirm.
      365  - Every event records the actor, interface and source proposal
           .
      366  - The application layer enforces the rules, so interfaces cont
           ain no business logic. CLI and MCP behave the same with the sa
           me credential.
      367 
      330 -**Wording for specs:** say "confirmed by an authorised reviewe
          -r". Keep the mechanism out of the specs so this ADR can change
          -.                                                             
      368 +**Wording for specs:** say "confirmed by a Reviewer". Keep the
          + credential mechanism out of the specs so this ADR can change.
      369 
      370  ### Alternatives
      371 
      372  | Option | Why not preferred |
      373  | --- | --- |
      336 -| Caller states whether it is human | An agent can make the sa
          -me statement |                                                
      337 -| Separate tokens, with the human token saved | An agent on th
          -e same machine may read it |                                  
      374 +| Caller states whether it is human | An Agent can make the sa
          +me statement |                                                
      375 +| Separate tokens, with the human token saved | An Agent on th
          +e same machine may read it |                                  
      376  | Confirm only in the GUI | People could not confirm from the
           CLI; considered stricter than needed |
      377 
      378  ### Consequences
      379 
      380  - The claim means "confirmed using a human's credential, for w
           hich that person is responsible".
      343 -- Not protected: an agent that has the human's secret or direc
          -t database access.                                            
      381 +- Not protected: an Agent that has the human's secret or direc
          +t database access.                                            
      382  - Adds a simple login. SSO and multi-tenancy stay out of scope
           .
      383 
      384  ### Open points
      385 
      348 -- The brief's agent task says to find mismatched receipts "and
          - resolve them". Here, an agent resolves one by submitting a va
          -lid proposal. Confirm with course staff.                      
      386 +- The domain model has no user accounts. Decide whether one Re
          +viewer credential is enough, given that a Correction records w
          +ho made it.                                                   
      387 +- The brief's agent task says to find mismatched receipts "and
          + resolve them". Here, an Agent resolves one by submitting a va
          +lid Proposed Correction. Confirm with course staff.           
      388 
      389  ### If the team decides differently
      390 
     ...
      392 
      393  ---
      394 
      356 -## ADR 6: Currency and amount parsing                         
      395 +## ADR 6: Currency and amount normalisation                   
      396 
      358 -**Status:** Proposed                                          
      397 +**Status:** Proposed (conflict 9 resolved in favour of the tea
          +m documents)                                                  
      398 
      399  ### Context
      400 
     ...
      402 
      403  ### Decision
      404 
      366 -Each entry keeps its own currency, and totals are shown per cu
          -rrency. There is no conversion. Amounts are exact decimals, ne
          -ver floats. AI copies amounts as printed, and deterministic co
          -de parses them.                                               
      405 +Each posting keeps its own currency, and totals are shown per 
          +currency. There is no conversion. An Amount is an integer in t
          +he smallest unit plus a currency code, as in the glossary. AI 
          +copies amounts as printed, and deterministic code normalises t
          +hem.                                                          
      406 
      407  | Printed currency | Outcome |
      408  | --- | --- |
      409  | Clear code or symbol | Use it |
      410  | Ambiguous symbol, such as `$` | Use the configured meaning |
      372 -| None | Use the configured default, recorded as `default`; ma
          -y auto-post |                                                 
      373 -| Two that conflict | Hold |                                  
      411 +| None | Use the configured default, recorded as `default`; ma
          +y be Auto-posted |                                            
      412 +| Two that conflict | Needs Review |                          
      413 
      375 -| Printed amount | Parsed | Rule |                            
      414 +| Printed amount | Read as | Rule |                           
      415  | --- | --- | --- |
      416  | `100` | 100 | No separator: taken as printed, never scaled |
      378 -| `25.000` or `25,000` | 25000 | One separator and three digit
          -s: thousands |                                                
      379 -| `25.50` or `25,50` | 25.50 | One separator and one or two di
          -gits: decimals |                                              
      380 -| `1,234.50` or `1.234,50` | 1234.50 | Both: the last one is t
          -he decimal |                                                  
      381 -| Anything else | `unreadable` | ADR 2 applies |              
      417 +| `25.000`, `25,000` or `154 000` | 25000 or 154000 | One sepa
          +rator (dot, comma or space) and three digits: thousands |     
      418 +| `1.234.567` | 1234567 | The same separator repeated, always 
          +with three digits after it: thousands |                       
      419 +| `25.50` or `25,50` | 25.50 | One dot or comma and one or two
          + digits: decimals |                                           
      420 +| `1,234.50` or `1.234,50` | 1234.50 | Two kinds: the last one
          + is the decimal |                                             
      421 +| Anything else | Unreadable | ADR 2 applies |                
      422 
      383 -**Scale guards.** The arithmetic checks cannot see a scale err
          -or: if every amount is read 1,000 times too small, A, B and C 
          -still pass.                                                   
      423 +Currency markers and symbols such as `Rp` and `@` are removed 
          +first.                                                        
      424 
      385 -1. Separators must be consistent across a receipt, otherwise p
          -ost with review. An amount with no separator is consistent wit
          -h any.                                                        
      386 -2. A total outside the configured plausible range for its curr
          -ency is held.                                                 
      425 +**Scale guards.** The arithmetic rules cannot see a scale erro
          +r: if every amount is read 1,000 times too small, A, B and C s
          +till pass.                                                    
      426 
      427 +1. Separators must be consistent across a Receipt, otherwise P
          +rovisionally Posted. An amount with no separator is consistent
          + with any.                                                    
      428 +2. A total outside the configured Plausible Range for its curr
          +ency Needs Review.                                            
      429 +                                                              
      430  ### Alternatives
      431 
      432  | Option | Why not preferred |
      433  | --- | --- |
      392 -| One currency; hold the rest | Cannot handle CORD and SROIE t
          -ogether |                                                     
      434 +| One currency; the rest Needs Review | Cannot handle CORD and
          + SROIE together |                                             
      435  | Convert to one currency | Posts numbers that are not on the
           receipt and needs exchange rates |
      436 +| Exact decimals (our earlier version) | The glossary uses int
          +egers, which are also exact |                                 
      437 
      438  ### Consequences
      439 
      440  - There is no single total across currencies.
      398 -- The default currency may be wrong, and no check detects it. 
      399 -- The plausible range catches only obvious scale errors.      
      441 +- The default currency may be wrong, and no rule detects it.  
      442 +- The Plausible Range catches only obvious scale errors.      
      443  - Currencies with three decimal places are out of scope.
      444 
      445  ### Open points
      446 
      447 +- **What is the smallest unit for rupiah?** The glossary store
          +s whole rupiah (`45,500` becomes 45500), which forces rounding
          + of values such as `Rp 5272.73`. Storing two decimal places wo
          +uld be exact and avoid the need for a tolerance, but it change
          +s the glossary's examples. Decide together with conflict 5.   
      448  - Confirm the meaning of "currency normalisation" with course
           staff.
      405 -- Default currency, symbol meanings and plausible ranges. Rang
          -es come from `dev`, never `test`.                             
      449 +- Default currency, symbol meanings and Plausible Ranges. Rang
          +es come from `dev`, never `test`.                             
      450 
      451  ### If the team decides differently
      452 
     ...
      471  | `test-extended` | 300 other CORD train receipts | Sealed, sc
           ored once; confirm with course staff |
      472  | CI slice | About 30 from `dev` | Regression gate |
      473 
      430 -The 100 test receipts alone cannot support a strong precision 
          -claim. With 60 auto-posted and none wrong, the one-sided 95% l
          -ower bound is about 95%.                                      
      474 +The domain model currently uses "dev" for the 100 validation r
          +eceipts only.                                                 
      475 
      476 +The 100 test receipts alone cannot support a strong precision 
          +claim. With 60 Auto-posted and none wrong, the one-sided 95% l
          +ower bound is about 95%.                                      
      477 +                                                              
      478  **Draft thresholds, not measured**
      479 
      480  | Measure | Draft |
      481  | --- | --- |
      436 -| Auto-post precision | 95% lower bound is at least 95% |     
      437 -| Auto-post coverage | At least 40% |                         
      438 -| Post-with-review precision | Report only |                  
      439 -| Total exact match | At least 90% as measured, with interval 
          -reported; above the baseline |                                
      440 -| Field F1 | At least 0.80, CORD-labelled fields only |       
      482 +| Auto-post Precision | 95% lower bound is at least 95% |     
      483 +| Auto-post Coverage | At least 40% |                         
      484 +| Provisionally Posted precision | Report only |              
      485 +| Total exact match | At least 90% as measured, with interval 
          +reported; above the Baseline |                                
      486 +| Field F1 | At least 0.80, CORD-labelled Fields only |       
      487  | Repair | More exact matches, no precision drop beyond a set
           margin |
      442 -| Cost, including repair | At most $0.02 per receipt |        
      443 -| Latency | 95% of receipts within 30 seconds |               
      444 -| Injection red-team set | No ledger change caused by injected
          - text |                                                       
      488 +| Cost, including repair | At most $0.02 per Receipt |        
      489 +| Latency | 95% of Receipts within 30 seconds |               
      490 +| Injection red-team set | No Ledger change caused by injected
          + text |                                                       
      491 
      492  **Agreed leanings**
      493 
      448 -- Precision decides. If it misses the target, auto-posting is 
          -turned off.                                                   
      494 +- Precision decides. If it misses the target, automatic postin
          +g is turned off.                                              
      495  - Thresholds are committed before `test` is scored.
      496  - Label errors may be fixed in `dev` with a log. In `test` the
           y are reported beside the original score.
      497  - Hosted models may have seen CORD, so SROIE and our own photo
           s are reported separately.
     ...
      499 
      500  ---
      501 
      456 -## ADR 8: Expense categories                                  
      502 +## ADR 8: Expense Categories                                  
      503 
      458 -**Status:** Proposed, except `drinks`, which is **unsure**    
      504 +**Status:** Proposed (conflict 3), except `drinks`, which is *
          +*unsure**                                                     
      505 
      506  ### Context
      507 
      462 -Categories apply to line items (ADR 1), so the list describes 
          -products. CORD covers shops and restaurants, so food may domin
          -ate, which can make kappa unstable and flatter a baseline that
          - always guesses the top category. The assumed user is a househ
          -old or small team.                                            
      508 +Categories apply to Line Items (ADR 1), so the list describes 
          +products. CORD covers shops and restaurants, so food may domin
          +ate, which can make kappa unstable and flatter a baseline that
          + always guesses the top category. The assumed user is a househ
          +old or small team. This answers Q6 in the domain model.       
      509 
      510  ### Decision
      511 
     ...
      523  | `other` | Clear item that fits none of the above |
      524  | `uncategorized` | System value only; AI cannot choose it |
      525 
      480 -- **Input:** item descriptions, plus merchant if known, as unt
          -rusted data. No amounts.                                      
      481 -- **Output:** one category per item. Code checks that every it
          -em appears exactly once and every category is on the list.    
      482 -- **Failure:** after retries, missing or invalid items become 
          -`uncategorized` and the receipt is posted with review.        
      526 +The glossary's example value `food_and_drink` is not on this l
          +ist.                                                          
      527 +                                                              
      528 +- **Input:** item descriptions, plus Merchant if known, as unt
          +rusted data. No Amounts.                                      
      529 +- **Output:** one category per Line Item. Code checks that eve
          +ry item appears exactly once and every category is on the list
          +.                                                             
      530 +- **Failure:** after retries, missing or invalid items become 
          +`uncategorized` and the Receipt is Provisionally Posted.      
      531  - The model's stated confidence does not affect posting.
      484 -- The list is versioned. Old entries keep their categories unl
          -ess amended.                                                  
      532 +- The list is versioned. Old postings keep their categories un
          +less corrected.                                               
      533 
      486 -**Draft `drinks` rule:** if any item on the receipt is `meals`
          -, code changes its `drinks` items to `meals`. Both labels are 
          -stored. Human labellers use the same rule.                    
      534 +**Draft `drinks` rule:** if any item on the Receipt is `meals`
          +, code changes its `drinks` items to `meals`. Both values are 
          +stored. Human labellers use the same rule.                    
      535 
      536  ### Evaluation
      537 
      538  - **Baselines:** always guess the top category, and a keyword
           lookup.
      539  - **Metrics:** item accuracy, macro-F1 and share of money in t
           he right category.
      492 -- **Category labels:** two members, at least 100 items from ma
          -ny receipts, with kappa and per-category counts.              
      493 -- **Review-decision labels:** two members, at least 100 receip
          -ts, without seeing the gate's decision. The rubric asks whethe
          -r a careful person would need to check the receipt.           
      540 +- **Category labels:** two members, at least 100 items from ma
          +ny Receipts, with kappa and per-category counts.              
      541 +- **Review-decision labels:** two members, at least 100 Receip
          +ts, without seeing the Posting Policy's decision. The rubric a
          +sks whether a careful person would need to check the Receipt. 
      542  - **Before fixing the list:** pilot on about 50 items and merg
           e categories that are rare or cause disagreement.
      543 
      544  ### Alternatives
     ...
      551 
      552  ### Consequences
      553 
      506 -- A wrong category passes every arithmetic check.             
      554 +- A wrong category passes every arithmetic rule.              
      555  - If the data is mostly food, SROIE or our own photos are need
           ed, reported separately.
      556 
      557  ### Open points
     ...
      569  | ADR | Question | Starting suggestion |
      570  | --- | --- | --- |
      571  | 9 | Provider, model and fallback | Choose on `dev` quality,
           cost and latency |
      524 -| 10 | Repair limit in attempts and tokens | Compare budgets o
          -n `dev`; blind re-reads count toward the budget |             
      572 +| 10 | Repair Limit and Blind Extraction limit | Compare value
          +s on `dev`, with token cost |                                 
      573  | 11 | Event store, queue and object store | Postgres for even
           ts and queue, if load allows |
      526 -| 12 | Correcting a posted entry (**likely to change**) | See 
          -below |                                                       
      527 -| 13 | Re-process old receipts when the model changes? | No; s
          -tore model and prompt version |                               
      574 +| 12 | Changing a posted Receipt (**likely to change**) | See 
          +below |                                                       
      575 +| 13 | Re-process old Receipts when the model changes? | No; s
          +tore model and prompt version |                               
      576  | 14 | Image retention and third-party API privacy | None yet
           |
      529 -| 15 | Same receipt photographed twice | Known limitation; con
          -sider a match flag later |                                    
      577 +| 15 | Same receipt photographed twice | Known limitation; con
          +sider a match warning later |                                 
      578  | 16 | Python and Next.js, or another stack | Follow the brief
           ; deviations need an ADR |
      579 
      532 -### Leaning for ADR 12                                        
      580 +### ADR 12 position                                           
      581 
      534 -ADRs 1, 2 and 4 rely on updating an entry after review, so thi
          -s should be decided early.                                    
      582 +ADRs 1, 2 and 4 rely on changing a posting after review, so th
          +is should be decided early.                                   
      583 
      584 +**Preliminary specs follow the team documents:** a Correction 
          +that changes a posted value (total, allocation, category or da
          +te) appends a `reversal` and a new `posting`. A Correction tha
          +t changes only evidence, such as a quantity, appends no Ledger
          + Entry. The glossary can be read as requiring a reversal and p
          +osting for every Correction on a posted Receipt, so this needs
          + confirming.                                                  
      585 +                                                              
      586 +**Roni's leaning, kept as the alternative:**                  
      587 +                                                              
      588  > Stored events are never changed or deleted. An entry's curre
           nt values may change by adding an `EntryAmended` event with th
           e old values, new values, actor and reason. Reversal is only f
           or an entry that should not exist, such as a duplicate or reje
           cted receipt.
      589 
      538 -- An amendment after posting needs a human. Allocations must s
          -till add up exactly to the total.                             
      539 -- Undoing an amendment adds another one that restores the old 
          -values.                                                       
      540 -- Each export records the ledger position it was made from, so
          - it can be reproduced later.                                  
      541 -- **Alternative:** reverse and post again for every correction
          -.                                                             
      542 -- **Wording for specs:** say "every change keeps its history a
          -nd can be undone". Keep event names out of the specs.         
      590 +Both options keep history and can be undone. Amending keeps on
          +e entry ID for the Receipt. Reversing needs no new event type 
          +and already matches AGENTS.md, INV-4 and INV-5.               
      591 
      592 +**Under either option:**                                      
      593 +                                                              
      594 +- A change after posting needs a Reviewer. Allocations must st
          +ill add up exactly to the total.                              
      595 +- Each export records the Ledger position it was made from, so
          + it can be reproduced later.                                  
      596 +- **Wording for specs:** say "every change keeps its history a
          +nd can be undone". Name reversal and posting only in the `expe
          +nse-ledger` spec, so the mechanism can change in one place.   
      597 +                                                              
      598  ---
      599 
      600  ## Questions for course staff
     ...
      602  | ADR | Question |
      603  | --- | --- |
      604  | 1, 8 | Are per-item categories acceptable, given "an expense
            category"? |
      551 -| 5 | Can an agent "resolve" a receipt by submitting a proposa
          -l for a human to confirm? |                                   
      605 +| 5 | Can an Agent "resolve" a Receipt by submitting a Propose
          +d Correction for a human to confirm? |                        
      606  | 6 | What does "currency normalisation" mean? |
      607  | 7 | May we seal extra CORD train receipts as a second test s
           et? |

● Skill(openspec-propose)
  ⎿  Loaded skill · 1 tool allowed

● The ADR is updated. Next are the missing glossary terms, added in alphabetical
  order without changing existing entries, and then the change scaffold.

  Made 1 scratchpad edit +40, ran 2 shell commands · 1 failed (ctrl+o to expand)

● 396 lines were added to the glossary and none removed or changed. Now the
  proposal.

  Ran 1 shell command (ctrl+o to expand)
● Writing the proposal, with AI boundaries and out-of-scope items per
  capability.

● Write(openspec\changes\receiptlens-core-flow\proposal.md)
  ⎿  Wrote 60 lines to openspec\changes\receiptlens-core-flow\proposal.md
      1 # Proposal
      2
      3 ## Why
      4
      5 ReceiptLens must turn receipt photos into an auditable Ledger in
        which every posted number either satisfies the receipt's own arit
        hmetic or was confirmed by a human. M1 needs this stated as testa
        ble requirements, including a measurable definition of Auto-poste
        d, before implementation starts.
      6
     … +54 lines (ctrl+o to expand)

● Write(openspec\changes\receiptlens-core-flow\specs\receipt-ingestion\spec.md)
  ⎿  Wrote 58 lines to
     openspec\changes\receiptlens-core-flow\specs\receipt-ingestion\spec.md
       1 # Spec Delta
       2
       3 ## Purpose
       4
       5 Accepts receipt images, stores them unchanged, detects Duplicate
         s and starts processing, so that every Receipt can be traced to
         its source image.
       6
       7 ## ADDED Requirements
       8
     … +50 lines (ctrl+o to expand)

● Write(openspec\changes\receiptlens-core-flow\specs\receipt-extraction\spec.md)
  ⎿  Wrote 68 lines to openspec\changes\receiptlens-core-flow\specs\receipt
     -extraction\spec.md
       1 # Spec Delta
       2
       3 ## Purpose
       4
       5 Reads the Fields of a Receipt from its image with a VLM and retu
         rns typed output that the rest of the system treats as untrusted
         .
       6
       7 ## ADDED Requirements
       8
     … +60 lines (ctrl+o to expand)

● Write(openspec\changes\receiptlens-core-flow\specs\receipt-validation\spec.md)
  ⎿  Wrote 198 lines to openspec\changes\receiptlens-core-flow\specs\receip
     t-validation\spec.md
       1 # Spec Delta
       2
       3 ## Purpose
       4
       5 Deterministically normalises extracted amounts, currencies and d
         ates, and checks every Receipt against the Arithmetic Contract.
         It never uses AI.
       6
       7 ## ADDED Requirements
       8
     … +190 lines (ctrl+o to expand)

● Next: extraction-repair, expense-categorization and posting-policy.

● Write(openspec\changes\receiptlens-core-flow\specs\extraction-repair\spec.md)
  ⎿  Wrote 106 lines to
     openspec\changes\receiptlens-core-flow\specs\extraction-repair\spec.md
       1 # Spec Delta
       2
       3 ## Purpose
       4
       5 Tries to repair a Receipt that does not pass Arithmetic Validati
         on, within fixed limits, and records how strong the evidence for
          each repair is.
       6
       7 ## ADDED Requirements
       8
     … +98 lines (ctrl+o to expand)

● Write(openspec\changes\receiptlens-core-flow\specs\expense-categorization\spec
       .md)
  ⎿  Wrote 68 lines to openspec\changes\receiptlens-core-flow\specs\expense
     -categorization\spec.md
       1 # Spec Delta
       2
       3 ## Purpose
       4
       5 Assigns each Line Item one Expense Category from a closed list w
         ith an LLM, without any effect on Amounts.
       6
       7 ## ADDED Requirements
       8
       9 ### Requirement: Closed category list
     … +59 lines (ctrl+o to expand)

● Write(openspec\changes\receiptlens-core-flow\specs\posting-policy\spec.md)
  ⎿  Wrote 122 lines to
     openspec\changes\receiptlens-core-flow\specs\posting-policy\spec.md
       1 # Spec Delta
       2
       3 ## Purpose
       4
       5 Decides deterministically whether a Receipt is Auto-posted, Prov
         isionally Posted or Needs Review, explains why, and defines how
         those outcomes are measured.
       6
       7 ## ADDED Requirements
       8
     … +114 lines (ctrl+o to expand)

● Write(openspec\changes\receiptlens-core-flow\specs\human-review\spec.md)
  ⎿  Wrote 109 lines to
     openspec\changes\receiptlens-core-flow\specs\human-review\spec.md
       1 # Spec Delta
       2
       3 ## Purpose
       4
       5 Lets a Reviewer check Receipts against their images, make Correc
         tions, and confirm or reject them, so that posted numbers withou
         t full arithmetic support have a human decision.
       6
       7 ## ADDED Requirements
       8
     … +101 lines (ctrl+o to expand)

● Write(openspec\changes\receiptlens-core-flow\specs\expense-ledger\spec.md)
  ⎿  Wrote 122 lines to
     openspec\changes\receiptlens-core-flow\specs\expense-ledger\spec.md
       1 # Spec Delta
       2
       3 ## Purpose
       4
       5 Keeps an append-only, auditable record of expenses, with Categor
         y Allocations that always add up to the posted total, and suppor
         ts monthly queries and exports.
       6
       7 ## ADDED Requirements
       8
     … +114 lines (ctrl+o to expand)

  Ran 1 shell command (ctrl+o to expand)

● Strict validation passes. Now the design and tasks.

● Write(openspec\changes\receiptlens-core-flow\design.md)
  ⎿  Wrote 118 lines to openspec\changes\receiptlens-core-flow\design.md
      1 # Design
      2
      3 ## Context
      4
      5 See [proposal.md](proposal.md) for motivation. There is no applic
        ation code yet: `build/compose.yaml` has no services and no stack
         is chosen (ADR 16). Constraints that shape the design:
      6
      7 - The brief requires separate deployable units, an event-sourced
        Ledger, typed model boundaries, and no LLM SDK import in the doma
     … +112 lines (~6 KB) (ctrl+o to expand)

● Write(openspec\changes\receiptlens-core-flow\tasks.md)
  ⎿  Wrote 71 lines to openspec\changes\receiptlens-core-flow\tasks.md
       1 # Tasks
       2
       3 Draft. Groups 2 and later depend on the team decisions in group
         1.
       4
       5 ## 1. Team decisions
       6
       7 - [ ] 1.1 Decide ADRs 1-6, 8 and 12, conflicts 1-9, and the smal
         lest unit for rupiah; verify each ADR in `docs/adr/m1-decisions.
         md` is `Accepted` or `Rejected` with a date
     … +64 lines (ctrl+o to expand)

  Ran 1 shell command (ctrl+o to expand)

● Written for: your ReceiptLens team (the specs, ADR and glossary entries).

  The preliminary specs are done: 8 capabilities, 73 requirements and 144
  scenarios, and openspec validate --strict passes. Nothing is committed, and no
  application code was written.

  What I created or changed

  File: m1-decisions.md (docs/adr/m1-decisions.md)
  Change: Fixed the subtotal check and number formats, added Shay's CORD
    measurements, switched to glossary names, and listed the 9 conflicts
  ────────────────────────────────────────
  File: glossary.md (docs/glossary.md)
  Change: 22 new entries marked Proposed; Shay's entries are untouched
  ────────────────────────────────────────
  File: config.yaml (openspec/config.yaml)
  Change: Points to the glossary
  ────────────────────────────────────────
  File: proposal.md (openspec/changes/receiptlens-core-flow/proposal.md)
  Change: Purpose, AI boundary and out-of-scope list for each capability
  ────────────────────────────────────────
  File: specs/ (openspec/changes/receiptlens-core-flow/specs/)
  Change: The 8 capability specs
  ────────────────────────────────────────
  File: design.md (openspec/changes/receiptlens-core-flow/design.md)
  Change: Structure, alternatives and risks
  ────────────────────────────────────────
  File: tasks.md (openspec/changes/receiptlens-core-flow/tasks.md)
  Change: Draft tasks, starting with the team decisions

  I added the glossary entries because you said we'd add whatever was missing,
  and AGENTS.md requires it in the same PR.

  ADR 5's login mechanism and ADR 7's targets stay out of the requirements.
  Reversal and posting appear only in expense-ledger, so changing ADR 12 means
  editing that spec, its glossary and domain-model entries, and one code module.

  Assumptions to check

  1. One tax treatment must satisfy both the subtotal and total rules. Checking
     them separately would let more wrong readings pass.
  2. Repair runs only if the receipt wouldn't already be Auto-posted. An
     unreadable unit price alone doesn't use extra model calls.
  3. Several possible fixes: none is applied, and repair moves to a re-prompt.
  4. A human may confirm a receipt whose rules still fail, because the pitch
     accepts human confirmation. It still needs a total.
  5. Evidence-only corrections, such as a quantity, add no Ledger Entry. The
     glossary may require a reversal for every correction.
  6. Open ADR points use our suggestions: a zero or negative total Needs Review,
     leftover units use largest remainder, and receipts with no items get one
     category.
  7. Nine new review reasons aren't in the glossary's list, so the team must
     approve them.

  Next steps

  1. Agree on conflicts 1, 3 and 4 with Shay, then the rupiah unit together with
     the tolerance.
  2. Measure our rules on CORD (task 2.1), because Shay's 88 and 90 are for a
     different set of rules.
  3. Assign an owner for the dataset split and draft thresholds, which are M1
     deliverables.
  4. Fill in docs/verifiability.md, also needed for M1.

  AGENTS.md also asks for a journal.md (docs/journal.md) entry and a session
  export in history/ for this session. I've done neither.

  The artifacts are ready for review. I'd hold off on /opsx:apply until the team
  has settled group 1 in the tasks.

> <ide_opened_file>The user opened the file c:\Users\Roni\Desktop\study\3rd
  year\LLMs\ReceiptLens\docs\adr\m1-decisions.md in the IDE. This may or may
  not be related to the current task.</ide_opened_file>

> add to the jurnal an entry for my work in the same format, as for hours mark
  15:30 to 23:00

  Made 1 scratchpad edit +60, ran 2 shell commands (ctrl+o to expand)

● I added your entry to docs/journal.md (docs/journal.md#L85) above Shay's, in
  the same format, with 15:30 to 23:00 as the hours. Shay's entry is unchanged,
  and nothing is committed.

  Please check these before committing:

  - Hours: I used the times you gave. My session has no record of when you
    started.
  - Issue: I linked it to #1, because Shay's entry says the OpenSpec
    requirements in #1 are yours.
  - Decisions: all your ADR positions are marked as proposals that need a team
    decision.
  - Blockers I added: your ADRs overlap with issue #2, so they need aligning
    with Tevel. Conflicts 1, 3 and 4 need deciding with Shay.
  - Not done: measuring the rules on CORD, the commit and PR, and the session
    export are listed as unfinished, with reasons.
  - Next tasks: I proposed the target dates. 3 December is for your own tasks,
    and 5 December matches the date Shay set for the arithmetic rules. The
    course staff questions and the CORD measurement have owner and date TBD, and
    two other tasks are assigned to "Whole team". The journal template asks for
    a named owner and date on each.

  The links to the ADR file and specs will work for teammates once those files
  are committed too.