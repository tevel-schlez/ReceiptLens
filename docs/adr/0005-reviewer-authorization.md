# ADR 5: Who can confirm a receipt

*From the M1 decision register, dated 2026-12-02 (proposed by Roni; deciders: whole team). Terms follow [glossary.md](../glossary.md). Status words and the numbered conflicts are explained in [m1-shared-context.md](m1-shared-context.md).*

**Status:** **Accepted** (2026-12-26; conflict 8). The group approved this ADR in the group chat. *Who decided what* shows where each point came from, and which points the group had already approved before.

## Context

The promise of ReceiptLens depends on confirmation by a human. An Agent with shell access could run a confirm command, whether because it is trying to be helpful or because text on a receipt influenced it. The history would then say that a Reviewer confirmed the Receipt when nobody looked.

The earlier text of this ADR let a Reviewer confirm from the CLI with a secret typed at that moment. An Agent on the same machine could obtain that secret.

## Decision

1. **Several Reviewers.** Each Reviewer has an individual user account with Reviewer permission. There is no shared account. All human users currently have Reviewer permission.
2. **Only in the GUI.** Confirming, rejecting and applying a Correction are possible only in the GUI. The CLI and MCP do not offer these actions.
3. **A login is enough.** The Reviewer logs in to the GUI. An authenticated Reviewer session is sufficient, without entering the password again for each action.
4. **Checked in the application layer.** The application layer checks the Reviewer on every request. The GUI alone is not the protection.
5. **Corrections.** A Reviewer can apply their own Corrections. An Agent can only make a Proposed Correction. It cannot apply or approve one.
6. **Rejection.** A rejected Receipt gets the status `rejected`. The reason for the rejection is required and is kept in the Receipt's history. REV-06 requires it since 2026-12-28.
7. **Confirmation.** A confirmed Receipt is recorded as the existing requirements say (REV-05, LED-03).

| Action | Agent (CLI or MCP) | Reviewer |
| --- | --- | --- |
| Upload, read, query, list the Review Queue | Yes | Yes |
| Make a Proposed Correction, with dry-run | Yes, never applied automatically | Yes |
| `post_to_ledger` | Only reports the outcome of a Receipt and never posts (approved by the whole team on 2026-12-30, [ADR 12](0012-event-sourced-ledger.md#open-questions), question 9). A Receipt that Needs Review returns a structured error (LED-02) | Posts a Receipt that Needs Review only by confirming it |
| Confirm or reject | **No** | **Only in the GUI** |
| Apply a Correction | **No** | **Only in the GUI** |
| Reverse a posting | **No** | Only through a Correction |

These points of the earlier text stay:

- An Agent's Proposed Correction never leads to automatic posting, even if it passes every rule.
- An Agent cannot reverse a posting. A reversal without a new posting would leave the Receipt with no active posting and no valid status under INV-9.
- Reviewers see the original and the proposed values. There is no bulk confirm.
- Every event records the actor, the interface and the source proposal. For a Reviewer, the actor is their own account.

**How an Agent resolves a mismatch.** The course brief asks an Agent to find mismatched receipts "and resolve them". Here, the Agent does this by making a Proposed Correction, and a Reviewer applies it. This is our reading of the brief. Course staff have not confirmed it.

## Who decided what

The group approved the points in this table, except those already in the requirements. The points kept from the earlier text were not part of those approvals. The group approved them with the whole ADR on 2026-12-26.

| Point | Where it came from | Group |
| --- | --- | --- |
| 1: several Reviewers with individual accounts, no shared account | Proposed by Shay | Agreed before the other points. The date is not recorded |
| 1: all human users currently have Reviewer permission | Shay's decision | Approved on 2026-12-25 |
| 2: only in the GUI | Shay's decision | Approved on 2026-12-25 |
| 3: a login is enough | Shay's decision | Approved on 2026-12-25 |
| 4: the check in the application layer | Shay's decision, with the explicit agreement of Tevel and Roni | Approved on 2026-12-25 |
| 5: Reviewers apply their own Corrections, and Agents only propose | Shay's decision, with the explicit agreement of Tevel and Roni | Approved on 2026-12-25 |
| How an Agent resolves a mismatch | Shay's decision | Approved on 2026-12-25 |
| 6: a required reason for a rejection, kept in the history | Shay's decision | Approved on 2026-12-25 |
| The condition for switching | Suggested by the coding agent at Shay's request, and accepted by Shay | Approved on 2026-12-25 |
| 6: the status `rejected`, and 7: recording a confirmed Receipt | Already in the requirements (REV-05, REV-06, LED-03) | Not a new decision |

The [journal](../journal.md) has the details.

## Alternatives considered

| Alternative | Why not |
| --- | --- |
| **Reviewer actions in the CLI as well, authenticated for each action** (second-best) | With a typed secret, an Agent could obtain the secret. Shay: "an Agent must never be able to confirm a Receipt." |
| A saved Reviewer token | An Agent on the same machine may read it. |
| The caller states whether it is human | An Agent can make the same statement. |
| One shared Reviewer account | The history would not show which person acted. |
| The password again for each action in the GUI | The group approved that a session is sufficient. The cost is the third limit in the Consequences below. |

## When to switch

Allow Reviewer actions in the CLI as well only when both are true:

1. **Need:** Reviewers have to work somewhere the GUI can't be used, such as a server without browser access, and Receipts stay in the Review Queue because of it.
2. **Safety:** each action needs an approval that an Agent on the same machine can't give or read, such as a hardware key or an approval on another device. A typed password is not enough. The REV-07 tests must show that an Agent is refused even when it has the Reviewer's password.

## Consequences

- "Confirmed by a Reviewer" means "confirmed from the account of a person who is responsible for it".
- The history shows which Reviewer acted, not only that a Reviewer did.
- Reviewers cannot confirm, reject or apply a Correction from the CLI.
- The system needs user accounts and a login in the GUI. SSO and multi-tenancy stay out of scope.
- The earlier text kept the credential mechanism out of the specs. REV-07 now names the GUI and the user account, so a change of this decision also changes the specs.
- **Limits.** This ADR does not protect against:
  1. an Agent that has a Reviewer's login;
  2. an Agent with direct access to the database;
  3. an Agent that controls a browser where a Reviewer is already logged in;
  4. an Agent that can read a Reviewer's [Personal CLI Token](../glossary.md#personal-cli-token). It can upload, read, export, make a Proposed Correction and call `post_to_ledger` in that Reviewer's name, so the history can name a Reviewer for an action that an Agent made. It still cannot confirm, reject or apply a Correction, because the application layer refuses this token for them (REV-07).
- Limit 4 was added on 2026-12-28 by Roni, with the [cli](../../openspec/changes/cli/design.md#risks--trade-offs) change that lets a Reviewer use the CLI in their own name. The risk is discussed in the group chat. The Decision above is unchanged: this token is not the rejected saved Reviewer token, because it allows no Reviewer action.
- The application layer can check who the Reviewer is. It cannot prove that a request came from the GUI.

## Open points

- How user accounts are created and removed.
- Whether a posted Receipt can be rejected ([Event-Sourced Ledger ADR](0012-event-sourced-ledger.md#open-questions), question 2).
