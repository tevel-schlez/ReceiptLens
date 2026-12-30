# ADR 4: Missing or invalid dates

*From the M1 decision register, dated 2026-12-02 (proposed by Roni; deciders: whole team). Terms follow [glossary.md](../glossary.md). Status words and the numbered conflicts are explained in [m1-shared-context.md](m1-shared-context.md).*

**Status:** **Accepted** (2026-12-26; conflict 7). The group approved this ADR. Two-digit years were already decided (the group agreed in the group chat, 2026-12-25): the century is not inferred, and the date is Unreadable. The day and month order and the maximum receipt age are Shay's individual decisions. Tevel agreed with both on 2026-12-29. They are not group decisions.

## Context

Ledger queries and exports are monthly, but a Receipt may have no readable date. No arithmetic rule covers dates.

## Decision

The date is **not** a posting condition, as in the team documents. It never changes the outcome.

| Date on the receipt | Outcome, if everything else allows Auto-posted |
| --- | --- |
| One valid date | Auto-posted |
| Not Printed, Unreadable or Not Extracted | Auto-posted, Undated |
| Invalid, in the future, or older than a configured limit | Auto-posted, Undated |
| Could be day/month or month/day, such as 03/04 | Use the configured order |
| Two-digit year, such as 25/5/23 *(group agreement, 2026-12-25)* | Auto-posted, Undated: the century is not inferred, so the date is Unreadable and gives `missing_date` |

- An Undated posting belongs to no month. Monthly reports and exports leave it out but show the number of Undated postings and their total, and Undated postings are listed for a Reviewer.
- A Reviewer adds the date later with a Correction.
- Every decision record says whether a valid date was found. `missing_date` is a review reason only when the Receipt Needs Review for another reason. It never sends a Receipt to Needs Review by itself (POL-07).
- The accepted date formats are the ones the Core reads in `normalise_date`. A date printed in any other format is not a valid date, so the posting is Undated.
  - **Updated on 2026-12-30, from Tevel's review of PR #26:** a weekday, in English or Indonesian, and a time may stand before or after the date, as in `Fri 25 Dec 2026` and `25/12/2026 14:30`. `Nopember` is read as November. Before this change, such a posting was Undated.
  - The weekday and the time are dropped. They are not compared with the date, so a weekday that does not fit the date is not noticed.
  - Two-digit years stay Unreadable, also with a weekday or a time.
- AI copies the date as printed. Deterministic code converts it.
- CORD v2 has no date labels. Because the date does not affect the outcome, Auto-post Coverage and Auto-post Precision on CORD do not depend on a field that cannot be measured there.

## Alternatives Considered

**Documented alternatives.** The limit of 364 days is under [Maximum receipt age](#maximum-receipt-age).

| Option | Why not preferred |
| --- | --- |
| Needs Review | Fills the blocking queue |
| Provisionally Posted, Undated (earlier draft) | Auto-post Coverage would depend on dates, which CORD cannot score (PR #6 review) |
| Use the posting date (team documents, Q5) | Can silently put the expense in the wrong month |

**Agent-proposed on 2026-12-29.** Added for completeness. There is no record that the team considered these when it decided.

| Option | Why not preferred |
| --- | --- |
| Read ambiguous dates month first | Receipts from Indonesia and Israel normally print the day first |
| Leave every ambiguous date Undated | Gives up dates that the regional assumption usually reads correctly |
| No maximum receipt age | A year misread as an earlier one would never be caught |

## Switching Conditions

**Approval:** drafted by the agent and approved by Tevel on 2026-12-29. Not a group decision. A condition below is a reason to reconsider the decision. It does not change the decision or a configured value: a change needs its own decision and, where behaviour changes, an OpenSpec change.

- **Day-first order:** reconsider it when the main source of receipts moves to a region that prints the month first, or when labelled dates (SROIE) or Corrections of the receipt date show that the order is a repeated cause of wrong dates.
- **Maximum receipt age of 365 days:** reconsider a higher limit when Reviewers repeatedly restore correct dates that were dropped only because of their age. Reconsider a lower one when Corrections show repeated postings in the wrong year.
- **Undated instead of Needs Review:** reconsider it when the Undated list is not being cleared, so that monthly reports stay incomplete.

## Consequences

- Only the reporting differs from the team documents: Undated instead of the posting date. That is what conflict 7 now covers.
- An Undated Auto-posted Receipt never reaches the Review Queue. The Undated list is the only way it gets a date.
- Monthly reports are incomplete until Undated postings are resolved.
- A plausible but misread date will be Auto-posted. The same risk applies to an ambiguous date.
- Date accuracy needs its own measurement on SROIE.

## Day and month order

**Status:** Shay's decision of 2026-12-25. Tevel agreed with Shay on 2026-12-29 to keep it. It is not a group decision. It is a configurable setting.

An ambiguous numeric date is read **day first** (DD/MM/YYYY): `03/04/2027` is 3 April 2027. A date that is valid in only one order, such as `04/25/2027`, is read in that order.

- **Regional assumption:** receipts from Indonesia and Israel, the countries of our two supported currencies, normally print the day first.
- **Limitation:** an ambiguous date on a US-style receipt may be read incorrectly. The posting could then be in the wrong month, and usually no rule notices it.
- **Not validated:** the available CORD data does not validate this choice. It has no date labels, and the saved OCR text of the 100 `dev_validation` photos has no readable numeric date.

## Maximum receipt age

**Status:** Shay's decision of 2026-12-25. Tevel agreed with Shay on 2026-12-29 to keep it. It is not a group decision. It is a configurable setting.

The limit is **365 days**. A date exactly 365 days before the upload is kept, and an older one is not a valid date, so the posting is Undated. The age never sends a Receipt to Needs Review by itself.

- **Known limitation:** a Receipt uploaded on the day of purchase, whose year is misread as exactly one year earlier, may pass the check, because the misread date is then 365 days old. The posting would be in the wrong year, and no rule notices it. This is an accepted trade-off, so that a Receipt that is exactly 365 days old keeps its date. A limit of 364 days would always catch this error, but would make such a Receipt Undated.
- **Overrule:** *The agent proposed 364 days, because it always catches that misreading; Shay chose 365 because a Receipt that is exactly 365 days old should keep its date.*
- **How far it goes:** for the upload days of 2025 to 2028, the misread date passes on 1,095 of 1,461 days. On the others a 29 February lies in between, or the misread date does not exist. The same misreading is always caught when the Receipt is uploaded one or more days after the purchase.
- **Leap years:** 365 days is one year only without a 29 February in between. A Receipt of 1 March 2027 that is uploaded on 1 March 2028 is 366 days old, so it is Undated.

The initial values of this setting and of the day and month order are in `INITIAL_SETTINGS` in `services/core/src/receiptlens_core/receipt_checks.py`, with those of ADR 6.

## Open points

None of the settings is open.

**Follow-up for Shay** (raised by Tevel, 2026-12-29): the maximum receipt age is measured from the upload, but `normalise_date` in Shay's unmerged branch for [#17](https://github.com/tevel-schlez/ReceiptLens/issues/17) takes the reference day from its caller, as `today`. When validation runs again later, for example after a Correction (REV-04), the caller has to pass the original upload date. With the current date, a date that was valid at the upload could become too old, and the posting Undated.

## If the team decides differently

Using Needs Review removes the Undated state from the Ledger and reports, and makes CORD coverage depend on dates again. Using `posted_at` removes the Undated state and the Undated list.
