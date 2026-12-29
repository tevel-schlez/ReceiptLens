# ADR 12: Event-Sourced Ledger

| Field | Value |
| --- | --- |
| Status | Accepted |
| Date | 2026-12-05 |
| Author | Tevel Schlezinger ([#2](https://github.com/tevel-schlez/ReceiptLens/issues/2)) |
| Deciders | Whole team |
| Approval | Approved by the group on 2026-12-26: reversal plus replacement. The [open questions](#open-questions) that are not marked as decided or answered stay open. |
| Decides | [ADR 12](m1-shared-context.md#adr-12-position) (changing a posted Receipt) |
| Depends on | [Asynchronous receipt processing ADR](0011-asynchronous-receipt-processing.md) (Accepted): the final write and its claim guard |
| Related | [domain-model.md](../domain-model.md) INV-4 to INV-7 and INV-9; OpenSpec change [receiptlens-core-flow](../../openspec/changes/receiptlens-core-flow/): LED-03 to LED-11, LED-14, LED-16, REV-03 to REV-07; [ADR 1](0001-ledger-entries-and-category-allocations.md), [ADR 2](0002-arithmetic-rules-and-posting-outcomes.md), [ADR 4](0004-missing-or-invalid-dates.md) and [ADR 5](0005-reviewer-authorization.md) |

Terms follow [glossary.md](../glossary.md). "Database transaction" always means a PostgreSQL transaction, never a Ledger Entry.

## Context

### What the course brief specifies

The [P1 ReceiptLens brief](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm):

- **Promise:** "Every posted number either satisfies the receipt's own arithmetic or has been confirmed by a human."
- **Architecture:** "The ledger is event-sourced (corrections are events), so every posting can be reversed and audited."
- **Not AI:** "ledger posting".
- **Agent tools** include `propose_correction` (dry-run), `post_to_ledger` and `query_ledger`. The CLI has `ledger export --month 2027-01 --format csv`.
- **M1 domain model:** Receipt, LineItem, Merchant, LedgerEntry, Correction.
- **General requirement (§1.4):** the GUI is "centred on review and correction of AI output; corrections are stored and feed the improvement log".

The brief does not say what a posting holds, which Corrections change the Ledger, or how a change is written consistently.

### What the team documents say

- **AGENTS.md:** "The Ledger is append-only. Never update or delete a Ledger Entry. A change is a Correction."
- **Domain model:** INV-4 (a Ledger Entry is never updated or deleted), INV-5 (a reversal has the same amount as the posting it cancels), INV-6 (after the posting decision a Field changes only through a Correction), INV-7 (at most one active posting per Receipt), INV-9 (status and posting written in one transaction).
- **OpenSpec:**
  - LED-05 lists what a posting records.
  - LED-08 keeps the full history.
  - LED-09 appends a reversal and a new posting only when a Correction changes the total, currency, receipt date or Expense Category (Category Allocations were dropped by the group decision 2026-12-05).
  - LED-10 allows a reversal only as part of a Correction.
  - LED-11 builds monthly reports from active postings by receipt date; LED-14 reproduces an export from its recorded Ledger position.
  - REV-03 records Corrections; REV-05 posts a confirmed Receipt; REV-06 rejects a Receipt that Needs Review and appends no Ledger Entry (Provisionally Posted was not adopted, group decision 2026-12-05).
- **Async ADR (Accepted), §4:** the final write of automatic processing is one database transaction that updates the job with the claim guard, updates the Receipt Status with `WHERE status = 'received'`, and appends the posting.
- **ADR 12 (Pending when this ADR was written):** the preliminary specs follow the team documents (reversal and new posting). Roni's leaning, an `EntryAmended` event, is kept as the alternative.

### Conflicts found

| # | Where | What it says | What OpenSpec says | Resolution in this change |
| --- | --- | --- | --- | --- |
| 1 | glossary.md, **Correction** | "If the Receipt is already posted, the Correction causes a reversal Ledger Entry and a new posting Ledger Entry." Read literally: every Correction. | LED-09: only a Correction that changes the total, currency, receipt date or Expense Category. A quantity Correction appends no Ledger Entry. | **Aligned** to LED-09. Under both ADR 12 options a Correction that changes nothing the posting records has nothing to reverse or amend, so the answer does not depend on ADR 12. |
| 2 | domain-model.md §3, lifecycle | `auto_posted --> auto_posted : Correction (reversal + new posting)`, and the same for `posted`. | LED-09, as above. | **Aligned:** the arrows say "Correction that changes the posting". |
| 3 | domain-model.md §2, note under the class diagram | "A Correction made on an already-posted receipt produces up to two Ledger Entries." The diagram allows one Correction per Ledger Entry. | LED-09; and one Reviewer command may hold several Corrections (§4). | **Aligned:** the note states when it is two and when none; the multiplicity allows several Corrections to cause one pair. |
| 4 | domain-model.md §3, last paragraph | "The Correction itself is the evidence that the automatic posting was wrong, which is how auto-post precision can be counted from the Ledger." | A quantity Correction does not change the posting. The glossary defines Auto-post Precision against labels, not against the Ledger. | **Aligned:** a replacement posting is audit evidence that posted content changed; Auto-post Precision follows its glossary definition. |
| 5 | m1-decisions.md, ADR 12 | "The glossary can be read as requiring a reversal and posting for every Correction on a posted Receipt, so this needs confirming." | LED-09. | **Aligned:** ADR 12 links this ADR and records that the glossary now matches LED-09. The mechanism was decided when this ADR was accepted (2026-12-26). |
| 6 | LED-09 and design.md | The reversal and new posting form "one atomic write", but the Correction itself and the Receipt's Fields are not named in it. | — | **Aligned:** LED-09 names every write that commits together (§4). |
| 7 | domain-model.md INV-9 and glossary **Receipt Status** | Only `auto_posted` and `posted` have a posting. | LED-03, REV-06: `provisionally_posted` also has one. | **Resolved:** Provisionally Posted was not adopted (group decision 2026-12-05). Only `auto_posted` and `posted` have a posting. |
| 8 | domain-model.md §2, `LedgerEntry.expense_category` and INV-5 ("same amount") | One category per posting. | LED-07, LED-10: Category Allocations, and a reversal copies them. | **Resolved:** one Expense Category per Receipt (group decision 2026-12-05). A posting has one `expense_category`. |
| 9 | glossary.md, **Correction** "Avoid" list | Lists "amendment". | — | **Not a conflict:** in ADR 12, "amendment" names a Ledger mechanism, not a synonym for Correction. Noted so the term does not leak into specs. |

## Decision

This ADR uses **reversal plus replacement**. A Ledger Entry never changes. A Correction that changes what the active posting records cancels it with a reversal and appends a replacement posting, in the same database transaction as the Correction.

### 1. Ledger Entries and the active posting

The Ledger holds two kinds of Ledger Entry. Neither is ever updated or deleted (INV-4).

| Field | Posting | Reversal |
| --- | --- | --- |
| `entry_id` | yes | yes |
| `position` | Next Ledger position (§3) | Next Ledger position |
| `receipt_id` | yes | yes, same as the posting it reverses |
| `total`, `currency` | The Receipt's printed or corrected total (LED-05) | Same as the posting it reverses (INV-5) |
| `receipt_date` | If any; otherwise Undated (ADR 4) | Same as the posting it reverses |
| `expense_category` | The Receipt's one Expense Category, with the version of the category list (LED-05) | Same as the posting it reverses |
| `posted_at`, actor, interface | `system` or the Reviewer (LED-05) | The Reviewer |
| `cause` | `automatic_posting`, `confirmation` or `correction` | `correction` (`rejection` only if Open Question 2 allows rejecting a posted Receipt) |
| `reverses_entry_id` | — | **Required:** the posting it cancels |
| `replaces_entry_id` | Only for a replacement posting: the posting it replaces | — |
| `command_id` | The Reviewer command that caused it, if any (§4) | The Reviewer command that caused it |

A reversal does not carry a negative amount. Its `kind` says that it cancels the posting named by `reverses_entry_id`, with the same total and Expense Category.

**Active posting.** A posting is active while no reversal references it. The Receipt row stores a derived pointer, `receipts.active_posting_id`, to its active posting, or `NULL`. The Ledger is the source of truth; the pointer can be rebuilt from it.

**How INV-7 is enforced.** No single-column constraint can say "at most one unreversed posting per Receipt", so three mechanisms work together:

1. **Every Ledger write for a Receipt is serialised on that Receipt's row and checks its expected state.** The Receipt row is locked, by `SELECT … FOR UPDATE` or by a guarded `UPDATE`, in the same database transaction that appends the Ledger Entries and changes `active_posting_id`. Only one writer per Receipt can be inside that transaction at a time, and each writer states what it expects to find:

   | Writer | Guard on the Receipt row | Ledger Entries | `active_posting_id` |
   | --- | --- | --- | --- |
   | Automatic posting (Async ADR §4, final write) | `status = 'received' AND active_posting_id IS NULL`, plus the claim guard on the job | Posting | `NULL` → new posting |
   | Confirmation of a Receipt that Needs Review (REV-05) | `status = 'needs_review' AND active_posting_id IS NULL AND version = :expected` | Posting | `NULL` → new posting |
   | Correction that changes the posting (LED-09) | `active_posting_id = :E AND version = :expected` | Reversal of E, replacement posting | E → replacement |

   If the guard matches no row, the whole database transaction is rolled back and nothing is appended. For automatic posting this is the Async ADR's existing step 2 (`WHERE receipt_id = :id AND status = 'received'`), which also sets `active_posting_id`. The Accepted Async ADR is unchanged: its guard and its rollback rule already stop a second automatic posting.

2. **Constraints on the Ledger.** `reverses_entry_id` and `replaces_entry_id` are unique, so a posting can be reversed only once and replaced only once. `receipts.active_posting_id` is unique, so two Receipts cannot point to one posting. These do not by themselves limit a Receipt to one unreversed posting; they back up mechanism 1.

3. **A check at commit.** A deferred constraint trigger on `ledger_entries` checks, when the database transaction commits, that the affected Receipt has at most one posting without a reversal, and that `active_posting_id` names exactly that posting. A writer that skipped its guard is rolled back here.

The application's database role may insert into and read `ledger_entries` and `corrections`, but has no `UPDATE` or `DELETE` privilege on either.

### 2. Which Corrections change the Ledger

A Correction (REV-03) records the Field, old value, new value, Reviewer, time, optional reason and source proposal, if any. It is always stored. Deterministic code decides whether it also changes the Ledger:

1. Apply the Correction to the Receipt's current Fields.
2. Run normalisation and Arithmetic Validation again (REV-04). No model is called.
3. If the Receipt has an active posting, compute the posting content the corrected Receipt would have: total, currency, receipt date and Expense Category (LED-05).
4. Compare it with the active posting:
   - **Same:** the Correction alone is enough. No Ledger Entry is appended.
   - **Different:** append a reversal of the active posting and a replacement posting with the new content (§4).

| Corrected Field | Ledger effect |
| --- | --- |
| Total, currency, receipt date | Replacement, whenever the value changes (LED-09) |
| Expense Category | Replacement, whenever the value changes |
| Line amount, quantity, unit price, description, Merchant name, subtotal, tax, service charge | None: they are evidence, not posting content |
| Any Field of a Receipt with no active posting (`needs_review`) | None. A later confirmation posts the corrected values (REV-05). |

Comparing the computed content, rather than listing Fields, keeps the rule correct if the posting content changes later.

The Receipt Status does not change because of a Correction (LED-09). An `auto_posted` Receipt stays `auto_posted`. **A replacement posting is audit evidence that the posted content changed:** it shows which posting was replaced, by whom, when and because of which Correction. It does not by itself measure quality. Auto-post Precision is defined in the glossary against labelled data (the total and the Expense Category), and its measurement—together with a separate **Production Replacement Rate** monitoring metric—is defined in [verifiability.md §6.2](../verifiability.md#62-exact-metric-definitions-failure-accounting--error-bars) ([#4](https://github.com/tevel-schlez/ReceiptLens/issues/4)).

### 3. One order for the whole history

Every Ledger Entry, Correction, confirmation and rejection receives the next **Ledger position** when it is written. LED-08 returns a Receipt's history in this order, and LED-14 reproduces an export from a recorded position.

Positions are taken from a single `ledger_head` row, locked and incremented inside the writing database transaction, after the Receipt row is locked. They are therefore gap-free and in commit order. A PostgreSQL sequence is not used, because sequence values are assigned before commit: a transaction that took position 41 could commit after one that took position 42, so an export "at position 42" could change later.

### 4. One Reviewer command, one database transaction

Every Reviewer action (apply one or more Corrections, confirm, reject) is one **command** with a client-generated `command_id` and the `expected_version` of the Receipt the Reviewer was looking at. The application layer runs it in one database transaction:

1. Insert the command into `review_commands` (`command_id` unique). If it already exists, stop and return its stored outcome (§6).
2. Lock the Receipt row and check the guard for this writer (§1), the Reviewer (REV-07) and `version = expected_version`. On any mismatch, roll back and return a structured error.
3. Lock `ledger_head` (§3).
4. Insert each Correction, with `old_value` read from the locked Receipt.
5. Update the Receipt's current Fields, Rule Results and review information (REV-04).
6. If the posting content changed (§2):
   - insert the reversal of the active posting;
   - insert the replacement posting, with `replaces_entry_id`;
   - set `active_posting_id` to the replacement.
7. For a confirmation or rejection, also write the status change and its Ledger Entry, if any (REV-05, REV-06, INV-9).
8. Increment the Receipt's `version` and store the command's outcome.
9. Commit. The check at commit (§1) runs here.

**Everything in steps 1 to 8 commits together, or nothing does.** A failure can never leave:

- a Correction without its reversal and replacement posting;
- a reversal without its replacement posting, so the Receipt has a posted status and no active posting (INV-9);
- a replacement posting while the old posting is still active (INV-7);
- Receipt Fields that differ from the stored Corrections.

On failure the Reviewer gets a structured error, and the Receipt, its Corrections and the Ledger are exactly as before (LED-04, "Confirmation write fails").

Several Corrections in one command (for example the total and the tax) give one reversal and one replacement posting, not one pair per Field. *Proposed; see Open Question 3.*

### 5. Example: 100 ILS corrected to 110 ILS

Receipt R-0107 is Auto-posted with a total of 100.00 ILS (10000 in the smallest unit), receipt date 2027-03-14, all Line Items in `groceries`. A Reviewer later sees that the total is 110.00 ILS.

| Position | Written | Content |
| --- | --- | --- |
| 41 | Ledger Entry E-201, posting | 100.00 ILS; `groceries` 100.00; 2027-03-14; `system`; cause `automatic_posting`. R-0107 becomes `auto_posted`, `active_posting_id = E-201`. |
| 50 | (another Receipt) | A Reviewer saves the March export; it records position 50. |
| 57 | Correction C-88 | `total`: 100.00 ILS → 110.00 ILS; the Reviewer; time; reason "total misread" |
| 58 | Ledger Entry E-202, reversal | Reverses E-201; 100.00 ILS; `groceries` 100.00; cause `correction`; command K-12 |
| 59 | Ledger Entry E-203, posting | Replaces E-201; 110.00 ILS; `groceries` 110.00; 2027-03-14; the Reviewer; cause `correction`; command K-12 |

Positions 57 to 59, the new total on R-0107, its new Rule Results and `active_posting_id = E-203` commit in one database transaction.

**What remains in the audit history:** all four Ledger Entries and the Correction, in order. E-201 is never changed: it still shows that the system posted 100.00 ILS. C-88 shows who changed the total, from what, to what and when. E-202 and E-203 show the effect on the books. R-0107 stays `auto_posted`.

**Two different readings of the Ledger:**

| Reading | What it uses | R-0107 counts as |
| --- | --- | --- |
| **Current monthly report** for March (LED-11) | Active postings now, by their receipt date | **110.00 ILS**, once: E-201 is reversed and E-202 is a reversal. Summing signed entries gives the same: 100 − 100 + 110 = 110. |
| **Saved March export, reproduced at position 50** (LED-14) | Active postings as they were at position 50 | **100.00 ILS**, exactly as originally exported: positions 57 to 59 did not exist yet |

**If the receipt date is corrected too.** Suppose a later Correction C-91 changes the receipt date from 2027-03-14 to 2027-04-02. It appends a reversal of E-203 and a replacement posting E-205 dated 2027-04-02.

- The **current** March report no longer contains R-0107; the **current** April report contains 110.00 ILS for it.
- The March export saved at position 50 is still reproduced with 100.00 ILS for R-0107 in March, because it is read as of position 50.
- History shows E-201, C-88, E-202, E-203, C-91, the reversal of E-203, and E-205.

If the Reviewer later restores an earlier value, that is a new Correction with its own reversal and replacement posting. Everything above remains (REV-03, "Undo a Correction").

### 6. Retries and concurrent requests

| Situation | What happens | Why history and INV-7 hold |
| --- | --- | --- |
| The Reviewer's client sends the same command again after a lost reply | Step 1 finds `command_id` and returns the stored outcome. Nothing is written. | One Correction and one pair of entries, however often it is sent. |
| The database transaction failed, and the Reviewer sends the command again | Nothing from the first try was committed, so the command runs normally. | No half-written Correction exists to repeat. |
| Two Reviewers correct the same Receipt from the same version | The second waits for the Receipt row lock. After the first commits, the second finds a different version, is rolled back and gets a conflict error. It reloads, sees the new value, and can make its Correction against it. | Each Correction's `old_value` is the value the Reviewer saw; the second reversal of the same posting never happens. |
| A Reviewer confirms a Receipt that Needs Review twice, from two windows | The second finds `version` changed and `active_posting_id` set, and is rolled back. | One posting. |
| Automatic posting runs again (LED-04) or a job is redelivered | The Async ADR's final write matches no row once the Receipt has left `received`, so the database transaction is rolled back. A Reviewer cannot act on a `received` Receipt (INV-6), so the two never race. | Unchanged from the Async ADR. |
| A bug skips a guard | The unique `reverses_entry_id`, or the check at commit, rolls the database transaction back. | Second line of defence. |

### 7. Reversals: after a Correction, and on their own

| | Reversal with replacement | Standalone reversal |
| --- | --- | --- |
| When | A Correction changes what the active posting records (LED-09) | None in M1. It was for rejecting a Provisionally Posted Receipt (REV-06), which was not adopted (group decision 2026-12-05). Whether a Reviewer may reject a posted Receipt is Open Question 2. |
| Entries | Reversal and replacement posting | Reversal only |
| Status | Unchanged | `rejected` |
| Active posting after | The replacement | None |
| Who | A Reviewer | A Reviewer |

No other standalone reversal is allowed. An Agent can never reverse a posting (LED-10, ADR 5). The current policy has no way to remove an `auto_posted` or `posted` Receipt that should not be in the Ledger at all; see Open Question 2.

## Alternatives Considered

All alternatives in this section were documented before 2026-12-29. The agent added none.

### Amendment (ADR 12, Roni's leaning)

> Stored events are never changed or deleted. An entry's current values may change by adding an `EntryAmended` event with the old values, new values, actor and reason. Reversal is only for an entry that should not exist, such as a duplicate or rejected receipt.

| | Reversal plus replacement (chosen) | Amendment |
| --- | --- | --- |
| History kept, undoable | Yes | Yes |
| Event types | Posting, reversal | Posting, reversal, `EntryAmended` |
| Entry ID per Receipt | Changes with each replacing Correction; linked by `replaces_entry_id` | Stable |
| Current posted values | Read the active posting | Fold every amendment into the original posting |
| Current monthly report | Sum active postings by their receipt date | Sum postings after folding their amendments |
| Saved export reproduced at position P | Active postings as of P | Postings and amendments up to P, folded |
| A corrected receipt date (March → April) | Current reports: the expense moves to April. Saved March export: unchanged at its position. | Current reports: the expense moves to April. Saved March export: unchanged, if amendments after P are left out when folding. |
| Matches INV-4, INV-5, AGENTS.md, glossary, LED-09, LED-10 | Already | Needs new wording in each |
| Mechanisms for removing a posting | One (reversal), also used by rejection if Open Question 2 allows it | Two (amendment and reversal) |
| Active-posting invariant | Pointer moves to the replacement under the Receipt lock | Pointer never moves; amendments are serialised on the same lock |

Both are append-only, both keep saved exports reproducible, and both move a re-dated expense in current reports. This ADR chooses reversal plus replacement because:

- every reader (current report, saved export, Agent `query_ledger`) needs only the postings active at a position, with no folding logic to get wrong;
- one mechanism covers Corrections, and rejections too if Open Question 2 allows them;
- it matches the invariants, glossary and specs that already exist, so accepting it changes no requirement's meaning;
- it follows the usual accounting practice of reversing entries.

The stable entry ID that amendment offers is available here through `receipt_id` and the `replaces_entry_id` chain. As design.md already requires, only the Ledger module knows the mechanism, so switching later changes one module and LED-09 and LED-10.

### Other options

| Option | Why not chosen |
| --- | --- |
| **Update the posting in place** | Banned by AGENTS.md and INV-4; loses the original posting. |
| **Every Correction on a posted Receipt appends a reversal and a posting** | A quantity Correction would produce two Ledger Entries with identical content, and replacements would no longer mean that posted content changed. |
| **Save the Correction first, then update the Ledger in a separate step or an outbox** | Between the two, the Receipt's Fields and its active posting disagree, and a crash could leave the Correction without its effect. |
| **Store the reversal as a negative posting** | Contradicts INV-5 ("same amount") and makes "active posting" a calculation instead of a link. |
| **Rely only on a unique constraint for INV-7** | A unique `active_posting_id` stops two Receipts sharing a posting, not two unreversed postings for one Receipt. |
| **Ledger positions from a PostgreSQL sequence** | Not in commit order, so a reproduced export could change (§3). |
| **Last write wins for concurrent Corrections** | The second Reviewer's `old_value` would be wrong, and the first Correction's effect would be silently replaced. |

## Switching Conditions

**Approval:** drafted by the agent and approved by Tevel on 2026-12-29. Not a group decision. A condition below is a reason to reconsider the decision. It does not change it: a change needs its own decision and, where behaviour changes, an OpenSpec change.

- **Reversal plus replacement instead of amendment:** reconsider it when a consumer needs an entry ID that stays the same after a Correction, and `receipt_id` with the `replaces_entry_id` chain does not serve it.
- **One `ledger_head` lock for all Ledger writes:** reconsider it when the M4 throughput test shows that waiting for this lock, and not the model calls, limits posting. A replacement has to keep Ledger positions in commit order, so that exports stay reproducible (LED-14).
- **Event store:** nothing to switch from yet. It is chosen when the persistence layer is implemented ([Open Questions](#open-questions), item 8).

Whatever is reconsidered, these guarantees stay: Ledger Entries are append-only (INV-4), a reversal cancels its posting with the same amount (INV-5), a Receipt has at most one active posting (INV-7, LED-06), the Receipt Status and the posting are written together or not at all (INV-9, LED-03), and repeated or concurrent Reviewer actions are safe (LED-16).

## Consequences

### Positive

- The original posting, every Correction, and every reversal and replacement stay visible in one order.
- Current reports read only active postings; a saved export is reproduced exactly from its position, even after later Corrections move an expense to another month.
- A failed or repeated Reviewer command never leaves part of a Correction saved, and no writer can create a second active posting.
- Corrections that do not change posted content do not touch the Ledger, so a replacement posting always means the posted content changed.
- The Accepted Async ADR's final write keeps its guard and rollback rule; it also sets the active-posting pointer.

### Negative

- Every Ledger write takes the `ledger_head` lock, so Ledger writes are serialised. At M1 scale this is acceptable; it is a known limit for the M4 throughput test.
- Each replacing Correction adds two Ledger Entries, and the posting's `entry_id` changes.
- Reviewers can get a conflict error and must reload when two people work on one Receipt.
- `active_posting_id` is a derived value, kept correct by guarded writes and the check at commit.

## Open Questions

1. **ADR 12 itself. Decided** (accepted 2026-12-26): reversal plus replacement, not amendment. The item stays in the list so that items 2 to 8 keep their numbers.
2. **Removing a posted Receipt.** A Reviewer cannot reject an `auto_posted` or `posted` Receipt, so a posting that should not exist at all (not a receipt, a missed Duplicate) cannot be reversed without a replacement. Should a Reviewer be able to reject it (reversal, status `rejected`)?
3. **Several Corrections in one command** give one reversal and one replacement (§4). Confirm, and confirm that the GUI sends them as one command. (The CLI does not offer Corrections: ADR 5, REV-07.)
4. **Rule Results after a Correction on a posted Receipt.** LED-09 keeps the status even if the new values fail a rule. Should such a Receipt return to the Review Queue?
5. **Fields outside the posting in exports.** If an export shows the Merchant name, reproducing it at a position (LED-14) needs the Merchant name as of that position: either replay Corrections up to the position, or copy the Merchant name into the posting. The Merchant name can appear in the CSV export (LED-15), but a posting does not record it (LED-05).
6. **Reviewer identity.** [ADR 5](0005-reviewer-authorization.md) (accepted 2026-12-26) gives each Reviewer their own user account and does not use a typed secret. Still open: what identifies the Reviewer on a Correction and a posting?
7. **Measuring Auto-post Precision. Answered (Proposed in #4):** defined in [verifiability.md §6.2](../verifiability.md#62-exact-metric-definitions-failure-accounting--error-bars) and [glossary.md](../glossary.md#production-replacement-rate). Labelled `Auto-post Precision` is measured strictly against ground-truth labels (with the safety gate in [ADR 7](0007-dataset-split-and-thresholds.md)); production replacements are reported separately as **Production Replacement Rate** for L5 drift monitoring and never conflated with labelled precision.
8. **Event store (ADR 11).** Not decided. This ADR assumes PostgreSQL tables, as the Async ADR does. That is an assumption of its mechanisms (row locks, the deferred constraint trigger, the `ledger_head` row, database privileges), not an accepted choice of the event store. Tevel's position of 2026-12-29 is to defer the choice until the persistence layer is implemented, with PostgreSQL as a candidate ([ADR 11, open points](0011-asynchronous-receipt-processing.md#open-points)). Another event store has to give the same guarantees (INV-4, INV-7, INV-9, LED-16).
9. **What `post_to_ledger` does.** Open, for discussion with Roni and the team. [ADR 5](0005-reviewer-authorization.md#decision) says that it runs the Posting Policy only, and LED-02 that it returns a structured error for a Receipt that Needs Review. What it does for a Receipt that is `received` or already posted is not stated. Under both alternatives, it never bypasses the Posting Policy and never confirms a Receipt.

   | Alternative | Implications |
   | --- | --- |
   | **A. It never writes.** It reports the outcome: the existing posting, the review reasons, or that the Receipt is still being processed. | No Ledger Entry is caused by an Agent, so LED-05 and the writers in §1 stay as they are. A repeated call changes nothing. The name promises more than the tool does. |
   | **B. It can cause a posting** when the Posting Policy finds the Receipt eligible. | It matches the name. It needs a new writer in §1 with a guard against the worker, which decides the same `received` Receipt. LED-05 records only the system or a Reviewer as the poster, so the actor of a call by an Agent has to be defined. |

## References

- [P1 ReceiptLens project brief](https://github.com/melhadad/llm-se-2027/blob/main/project/Project%20Topics.md#p1--receiptlens-receipts-to-an-auditable-expense-ledger-vlm)
- [AGENTS.md](../../AGENTS.md), hard rules
- [Asynchronous receipt processing ADR](0011-asynchronous-receipt-processing.md) (Accepted), [§4 Claim ownership](0011-asynchronous-receipt-processing.md#4-claim-ownership)
- [ADR index](README.md): [ADR 1](0001-ledger-entries-and-category-allocations.md), [ADR 2](0002-arithmetic-rules-and-posting-outcomes.md), [ADR 4](0004-missing-or-invalid-dates.md), [ADR 5](0005-reviewer-authorization.md), [ADR 12](m1-shared-context.md#adr-12-position)
- OpenSpec: [expense-ledger](../../openspec/changes/receiptlens-core-flow/specs/expense-ledger/spec.md), [human-review](../../openspec/changes/receiptlens-core-flow/specs/human-review/spec.md), [posting-policy](../../openspec/changes/receiptlens-core-flow/specs/posting-policy/spec.md), [design.md](../../openspec/changes/receiptlens-core-flow/design.md), [tasks.md](../../openspec/changes/receiptlens-core-flow/tasks.md)
- [domain-model.md](../domain-model.md) §2, §3, §5; [glossary.md](../glossary.md): Auto-post Precision, Correction, Ledger, Ledger Entry, Posting, Production Replacement Rate, Receipt Status
