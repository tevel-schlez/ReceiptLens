
> /openspec-propose go over my issue on the repo and go over changes necessary
for F3.
also go over the pull requests that where merged for M2 and see if any of them
is relevant to my work, if so pull from main.

● I'll start by looking at your GitHub issue, the M2 PRs, and the OpenSpec
  project state.

  Ran 6 shell commands (ctrl+o to expand)

● Issue #20 is yours. F3 says: "Write the CLI and GUI changes as separate
  OpenSpec changes, and validate them." Next I'll read the M1 feedback text and
  see how the current OpenSpec change is laid out.

  Ran 2 shell commands (ctrl+o to expand)

● Your branch already has F4/F6/F11/F14 edits to the same spec files that PR #21
  changed on main. Before pulling, I'll check whether the merge conflicts.

  Ran 1 shell command (ctrl+o to expand)

● Both M2 PRs touch your work: #21 edits the specs and domain model (marked
  pending Roni's review), and #22 splits the ADRs, breaking links in design.md.
  I'm merging main into m1_feedback_fixes next and will resolve the 8
  conflicting files by hand. · summary

  Ran 2 shell commands (ctrl+o to expand)

● The conflicts fall into three groups: open decision markers that main removed
  while your branch added to them, the same spots with different additions on
  each side, and journal and design.md text. I'll check what main's
  marker-removal commit actually removed before resolving. · summary

  Ran 1 shell command (ctrl+o to expand)

● All the main-branch markers belonged to ADRs now marked Accepted, so I'm
  dropping them per F6, keeping your Priority lines and Shay's new markers in
  the specs. Next I'll check the human-review conflicts in context. · summary

  Ran 1 shell command (ctrl+o to expand)

● There's a history/feedback-fixes.txt. It probably holds the grader's feedback,
  so I'll check it for F3's full wording.

  Ran 3 shell commands (ctrl+o to expand)

● The grader's F3 text isn't in the repo, so I'm working from the issue wording,
  which means writing and validating the cli and web-gui OpenSpec changes. I'm
  finishing the merge first, keeping Priority, dropping the resolved markers,
  and keeping both sides' added scenarios. · summary

  Ran 3 shell commands (ctrl+o to expand)

● Specs are resolved. Next are the ingestion intro, design.md and the journal.

  Ran 1 shell command (ctrl+o to expand)

● No conflict markers are left. Tevel's journal entry warned that your branch
  has 4 links to the old ADR filenames, so I'll find and fix those.

  Ran 2 shell commands (ctrl+o to expand)

● The journal hits are only link text in older entries, and their targets are
  already updated. The one real broken link is in ING-08's scenario. I'll fix
  it, then validate.

  Ran 1 shell command (ctrl+o to expand)

● The change validates, and no relative links are broken. I'll commit the merge.
  Your untracked history export isn't part of the merge, so I'm leaving it
  alone.

  Ran 1 shell command (ctrl+o to expand)

● Merge committed (local only, not pushed). Now for F3. I'll read the core-flow
  proposal, design and tasks, plus the glossary and domain model, to see what
  the CLI and GUI changes have to cover.

  Ran 2 shell commands (ctrl+o to expand)

● ADR 5 already limits confirm, reject and apply to the GUI, and Tevel's
  agent-tools change may overlap with a cli change, so I'm checking the ADRs,
  glossary, course brief and Tevel's branch next. · summary

  Ran 1 shell command (ctrl+o to expand)

● The brief's interface rules (§1.4) are quoted in ADR 11 and ADR 12, so I'm
  pulling the original wording and the glossary entries for Agent, Reviewer,
  Review Queue and Agent token from the course repo. · summary

  Ran 3 shell commands (ctrl+o to expand)

● The glossary and ADR 5 disagree on whether the CLI is an Agent interface, and
  the core-flow proposal assigns MCP and CLI tools to Tevel's agent-tools
  change. I'm checking whether the Extractor returns field locations and reading
  ADR 5 in full before I ask you about it. · summary

  Ran 1 shell command (ctrl+o to expand)

● Two questions would change the scope: whether the CLI belongs to Tevel's
  agent-tools change or its own cli change, and how to highlight fields on the
  image when the Extractor interface returns no image locations. I'll leave out
  the questions the documents already settle. · summary

● Answered Claude's questions:
  ⎿  · F3 asks for separate CLI and GUI OpenSpec changes. The core-flow proposal
     currently says Tevel's (unwritten) `agent-tools` change 'also defines the
     MCP and CLI tools', while also listing `cli` as its own change. How should
     the CLI be split from agent-tools? → Shared core, split by owner
     · The brief asks for a GUI with the 'image with extracted fields
     highlighted side by side', but the Extractor interface (ADR 17) and EXT
     requirements return no field locations in the image. How should web-gui
     handle highlighting? → Side by side, no boxes (Recommended)

● The CLI split is settled: the cli change owns the shared shell and operator
  commands, while Tevel's agent-tools keeps the Agent-specific commands. The GUI
  will show the image beside the Fields with no boxes, recorded as a gap. I'm
  checking the glossary's Avoid lists before writing the new specs. · summary

  Ran 1 shell command (ctrl+o to expand)
● I'll create both changes, using the names already reserved in the core-flow
  proposal: cli and web-gui.

  Ran 2 shell commands (ctrl+o to expand)

● Before drafting, I'll read the core-flow requirement texts the new specs will
  cite (ING, REV, LED, POL-08, EXT-07), so the citations are accurate.

  Ran 1 shell command (ctrl+o to expand)

● I have the requirement texts. One more quick check: the priorities of the core
  requirements the GUI and CLI build on, so the new requirements don't
  contradict them.

  Ran 1 shell command (ctrl+o to expand)

● Starting the cli change. First, the proposal.

● Write(openspec\changes\cli\proposal.md)
  ⎿  Wrote 73 lines to openspec\changes\cli\proposal.md
      1 # Proposal
      2
      3 ## Why
      4
      5 The course brief asks for a CLI (`receipts ingest ./photos/*.jpg
        --json`, `receipts review list`, `ledger export --month 2027-01 -
        -format csv`) that is "idempotent where possible". [receiptlens-c
        ore-flow](../receiptlens-core-flow/proposal.md) states what the s
        ystem does, but not how its CLI behaves, and its proposal leaves
        `cli` for a later change. M1 feedback F3 asks for the CLI and the
     … +69 lines (~5 KB) (ctrl+o to expand)

● Update(openspec\changes\cli\proposal.md)
  ⎿  Added 1 line, removed 1 line
      15 
      16  ## Split with `agent-tools`
      17 
      18 -The group agreed (Roni, 2026-12-28, for F3) that the CLI is spl
         -it by owner:                                                   
      18 +Roni decided on 2026-12-28, for F3, that the CLI is split by ow
         +ner. Tevel, who owns `agent-tools`, has not confirmed it yet (*
         +*Open decision**, Tevel, #18, due 2026-12-30):                 
      19 
      20  | Change | Owner | CLI part |
      21  | --- | --- | --- |

● Next, the cli spec.

● Write(openspec\changes\cli\specs\cli\spec.md)
  ⎿  Wrote 225 lines to openspec\changes\cli\specs\cli\spec.md
       1 # CLI
       2
       3 ## Purpose
       4
       5 The command-line interface of ReceiptLens: how every command aut
         henticates, prints its output and reports errors, and the comman
         ds that upload receipt images, list the Review Queue and export
         the Ledger. It never confirms, rejects or applies a Correction.
       6
       7 ## ADDED Requirements
     … +218 lines (ctrl+o to expand)

● I'll validate the spec before writing the design, to catch format problems
  early.

  Ran 1 shell command (ctrl+o to expand)

● The cli spec validates. Before writing the design, I'll check how the uv
  workspace is laid out, so I know where a CLI package would go.

  Ran 2 shell commands (ctrl+o to expand)

● Now the cli design.

● Write(openspec\changes\cli\design.md)
  ⎿  Wrote 92 lines to openspec\changes\cli\design.md
      1 # Design
      2
      3 ## Context
      4
      5 See [proposal.md](proposal.md) for why. Current state:
      6
      7 - The repository is a uv workspace with `services/core` and `serv
        ices/ai` ([ADR 16](../../../docs/adr/0016-technology-stack.md), a
        ccepted for the Python part). There is no application API yet, an
        d `build/compose.yaml` has no services.
     … +85 lines (ctrl+o to expand)

● Update(openspec\changes\cli\design.md)
  ⎿  Added 1 line, removed 1 line
      81  - **A person and an Agent look the same to the system** → Accep
          ted under ADR 5. The history records the token's name, so a tea
          m can give each person and each Agent their own token.
      82  - **The hash lookup and the upload are two requests** → A file
          uploaded by someone else in between becomes a Duplicate (ING-09
          ), which CLI-08 reports. Nothing is lost.
      83  - **`schema_version` changes break Agent scripts** → Fields are
           only added within a version. A breaking change raises the vers
          ion and is noted in the README.
      84 -- **Receipt text in the output can carry a prompt injection to 
         -an Agent** → CLI-07 keeps it in string values and escapes contr
         -ol characters, but an Agent can still read the words. The Agent
         - cannot act on them through the CLI (CLI-02), and ADR 14 record
         -s the risk of what an Agent reads.                             
      84 +- **Receipt text in the output can carry a prompt injection to 
         +an Agent** → CLI-07 keeps it in string values and escapes contr
         +ol characters, but an Agent can still read the words. The Agent
         + cannot act on them through the CLI (CLI-02), and ADR 14 is to 
         +record what an Agent reads as a risk (core-flow proposal, US-A1
         +).                                                             
      85 
      86  ## Migration Plan
      87 

● Write(openspec\changes\cli\tasks.md)
  ⎿  Wrote 33 lines to openspec\changes\cli\tasks.md
      1 # Tasks
      2
      3 Draft. Group 2 and later need the `application-api` change: its A
        gent Token check, the Review Queue, upload, image-hash lookup and
         export endpoints. Until it exists, tests run against a fake API
        server. Requirement IDs refer to [specs/cli/spec.md](specs/cli/sp
        ec.md).
      4
      5 ## 1. Decisions and documents
      6
     … +27 lines (ctrl+o to expand)

  Ran 1 shell command (ctrl+o to expand)

● The cli change is complete and validates. Next is web-gui, starting with its
  proposal.

● Write(openspec\changes\web-gui\proposal.md)
  ⎿  Wrote 73 lines to openspec\changes\web-gui\proposal.md
      1 # Proposal
      2
      3 ## Why
      4
      5 Under [ADR 5](../../../docs/adr/0005-reviewer-authorization.md) (
        accepted 2026-12-26), the GUI is the only place where a Reviewer
        confirms, rejects or applies a Correction. Every Receipt that Nee
        ds Review therefore waits for it. The course brief asks for a GUI
         with the "image with extracted fields highlighted side by side,
        review queue, monthly dashboard", "centred on review and correcti
     … +69 lines (~5 KB) (ctrl+o to expand)

● Update(openspec\changes\web-gui\proposal.md)
  ⎿  Added 1 line, removed 1 line
      57 
      58  ## Out of scope
      59 
      60 -- Creating, changing and removing user accounts, and password r
         -eset (ADR 5, open point). Accounts are made by an administratio
         -n command until a later change.                                
      60 +- Creating, changing and removing user accounts, and password r
         +eset (ADR 5, open point). How accounts are created is left to `
         +application-api`.                                              
      61  - SSO, several organisations, roles other than Reviewer (ADR 5)
          .
      62  - Any Agent use of the GUI. Agents use the CLI and MCP.
      63  - Bulk confirmation (REV-08), assignment of Receipts to a Revie
          wer, AI-suggested Corrections.

● Next, the web-gui spec.

● Write(openspec\changes\web-gui\specs\web-gui\spec.md)
  ⎿  Wrote 275 lines to openspec\changes\web-gui\specs\web-gui\spec.md
       1 # Web GUI
       2
       3 ## Purpose
       4
       5 The Reviewer's web interface: logging in with an individual user
          account, working the Review Queue, checking a Receipt's image s
         ide by side with its Fields, making Corrections, confirming and
         rejecting, and viewing and exporting monthly totals.
       6
       7 ## ADDED Requirements
     … +268 lines (ctrl+o to expand)

  Ran 1 shell command (ctrl+o to expand)

● The web-gui spec validates; I'm changing one scenario to say no Correction is
  stored, since the GUI will preview through the API, and then moving on to the
  design. · summary

  Ran 1 shell command (ctrl+o to expand)

● Write(openspec\changes\web-gui\design.md)
  ⎿  Wrote 96 lines to openspec\changes\web-gui\design.md
      1 # Design
      2
      3 ## Context
      4
      5 See [proposal.md](proposal.md) for why. Current state:
      6
      7 - [ADR 16](../../../docs/adr/0016-technology-stack.md) accepted P
        ython for the core and the AI component; the web front end is an
        open point. The repository has an empty pnpm workspace (`package.
        json`, `pnpm-workspace.yaml`) and no front end code. `build/compo
     … +90 lines (~9 KB) (ctrl+o to expand)

  Ran 1 shell command (ctrl+o to expand)
● The web-gui design is done. Now its tasks.

● Write(openspec\changes\web-gui\tasks.md)
  ⎿  Wrote 48 lines to openspec\changes\web-gui\tasks.md
      1 # Tasks
      2
      3 Draft. Group 2 and later need the front end stack (task 1.1) and
        the `application-api` change. Until the API exists, tests run aga
        inst a fake API. Requirement IDs refer to [specs/web-gui/spec.md]
        (specs/web-gui/spec.md).
      4
      5 ## 1. Decisions and documents
      6
      7 - [ ] 1.1 Decide the web front end in ADR 16, with the proposal i
     … +42 lines (~5 KB) (ctrl+o to expand)

● Both changes now have all four artifacts. I'm updating the four places in the
  core-flow change that still list cli and web-gui as "later", so the documents
  stay consistent. · summary

  Ran 1 shell command (ctrl+o to expand)

● All three changes validate under --strict, and no links are broken. A last
  pass checks the new files for glossary Avoid words.

  Ran 1 shell command (ctrl+o to expand)

● Most hits are established technical terms that core-flow uses too ("object
  store", a Field's "state"). I'll change the two real ones: fix and the example
  reason flagged.

  Ran 1 shell command (ctrl+o to expand)

● I wrote F3 as two new OpenSpec changes, cli and web-gui, and merged main into
  your branch first because both M2 PRs touch your files. All three changes pass
  openspec validate --strict and no relative links are broken. I didn't apply
  anything, and the new work isn't committed.

  Your issue (#20). F3 says: "Write the CLI and GUI changes as separate OpenSpec
  changes, and validate them." The core-flow proposal already listed cli and
  web-gui as changes still to be written, so I used those names.

  The M2 PRs, merged into m1_feedback_fixes. The merge is committed locally as
  d28da03 but not pushed.
  - #21 rewrote parts of the specs, glossary and domain model, and its spec
    edits are marked "pending Roni's review". It conflicted with your
    F4/F6/F11/F14 commit in 8 files. I resolved them like this:
    - Your Priority lines stay.
    - The Open decision markers for ADRs 3, 4, 5, 12 and the Event-Sourced
      Ledger are gone. Main removed them because those ADRs are now Accepted,
      which is what F6 asks for.
    - Shay's new markers stay. They don't have the "#issue, due" form yours
      used.
    - REV-02 keeps both new scenarios: the deleted image and the unsupported
      currency.
    - The journal keeps both entries, newest on top.
  - #22 split the ADRs into numbered files. I updated the two ADR 15 links in
    ING-08 and the ADR index link in design.md to the new file names.

  cli change: proposal, spec, design and tasks; 12 requirements (CLI-01 to
  CLI-12), split by owner as you chose.
  - What cli owns:
    - The shared shell: Agent Token login only, --json, exit codes 0–5,
      structured errors, and safe printing of receipt text.
    - The brief's three commands: receipts ingest, receipts review list and
      ledger export.
  - What agent-tools keeps: the Agent commands, in both CLI and MCP.
  - Re-running ingest: receipts ingest looks up each image's hash before
    uploading. Running it again creates nothing new, instead of filling the
    Review Queue with Duplicates.

  web-gui change: proposal, spec, design and tasks; 16 requirements (GUI-01 to
  GUI-16).
  - It covers the Reviewer login, protection against requests from other sites,
    the Review Queue and the side-by-side review screen.
  - Reviewer actions: Correction, confirm (asking a second time when a rule
    fails), reject with a Rejection Reason, apply a Proposed Correction, and
    correct a posted Receipt. A view that changed meanwhile is refused and
    reloaded.
  - It also covers the Monthly Dashboard, export, upload, and showing receipt
    text as plain text.
  - Highlighting: there are no boxes on the image, as you chose. The design
    records why and when to add them.

  I also edited the core-flow change. Its "left for later" list, the US-A1 gap
  text and its traceability row now point to the two new changes.

  Things to decide or check:
  - Tevel hasn't confirmed the CLI split. It's marked as an Open decision for
    him.
  - Glossary gaps you own:
    - There's no "Agent Token" entry.
    - The Agent entry says "a software agent", but anyone using the CLI, a
      person included, acts as an Agent under ADR 5. I marked this as an Open
      decision for the group.
    - "Monthly Dashboard" has no entry.
  - REV-06 doesn't require a Rejection Reason in core-flow, though ADR 5 does.
    GUI-08 requires one, and web-gui task 1.2 adds it to REV-06.
  - The web front end stack is still open in ADR 16. The design suggests
    Next.js; that's a proposal, not a decision.
  - Due date. I gave the new Open decisions the due date 2026-12-30, the same as
    your earlier ones. Change it if it doesn't fit.

  AGENTS.md still asks for a journal entry and a session export for this
  session. Your 2026-12-26 export in history/ is also untracked.

  The plan is ready for review. When you're ready, ask me to apply it.

> run all decisions by me and rewrite it as decided.

● I'll take you through every decision in the two changes, four at a time. After
  the last round I'll rewrite the artifacts so they record your answers as
  decisions.

● Answered Claude's questions:
  ⎿  · CLI split: the `cli` change owns the shared CLI shell (auth, --json, exit
     codes, errors) plus `receipts ingest`, `receipts review list` and `ledger
     export`; Tevel's `agent-tools` owns the Agent commands (read a Receipt,
     propose_correction, post_to_ledger, query_ledger) in CLI and MCP. It's
     currently marked 'Open decision: Tevel to confirm'. How should it be
     recorded? → pass it over to Tavel's confirmations with my opinion writen.
     the current split matches my opinion.
     we pass it over to Tavel in a pr and jurnal entry, she will respond
     accordingly.
     · Under ADR 5 the CLI has no Reviewer login, only an Agent Token. So a
     person who runs `receipts ingest` is recorded as an Agent. The glossary's
     Agent entry says 'a software agent'. What should the glossary and specs
     say? → CLI for agents only is acceptable only if any command possible
     through CLI is possible to use functionaly through the GUI, if at any point
     that fails we will need to reconfigure these options
     · Running `receipts ingest ./photos/*.jpg` twice: how should the CLI avoid
     filling the Review Queue with Duplicates? → Skip by hash, always
     · Which optional CLI features should be in the `cli` change? (Select all
     that apply; unselected ones are listed as out of scope.) → --reason filter,
     Directory input, --wait on ingest

● Noted the round 1 decisions: CLI split stays open for Tevel via PR and
  journal, CLI-only use depends on GUI parity, re-ingest always skips by hash,
  and --reason, directory input and --wait are in while --month is out. Round 2
  is next. · summary

● Answered Claude's questions:
  ⎿  · GUI confirm: a Reviewer confirms a Receipt whose Line, Subtotal or Total
     Rule still gives `fail` or `uncheckable` (allowed by REV-05; the failed
     rules are stored with the confirmation). What should the GUI do? → for a
     recipt to be approved the line that must be confirmed is the total.
     in case there are errors require the user to confirm/enter the total as
     confirmation.
     · ADR 5 says a rejection needs a Rejection Reason, kept in the history
     (REV-06 doesn't require it yet; I'd add it). What form should the Rejection
     Reason take in the GUI? → Fixed list + text
     · The brief names a 'monthly dashboard' for the GUI, but the core
     requirements behind it (LED-11 monthly reporting, LED-12 totals per
     currency) are Should. What priority should the GUI's Monthly Dashboard
     (GUI-12) get? → Should
     · `receipts ingest --wait` waits until each Receipt has its decision
     (auto_posted or needs_review). What happens when a Receipt is still
     `received` when the wait time runs out? → Exit 4, report received

● Round 2 settled four points: a failed rule now needs the Reviewer to type the
  total before confirmation, rejection reasons use a fixed list plus free text,
  the Monthly Dashboard is marked Should, and --wait exits with code 4 and
  reports unfinished Receipts as received. Round 3 is next. · summary

● Answered Claude's questions:
  ⎿  · Rejection Reason as a fixed list plus text: which list? (Codes go into
     the glossary's Rejection Reason entry and REV-06; `other` always requires
     text.) → 4 codes
     · Web front end stack (ADR 16 leaves it open). What should web-gui's design
     propose for ADR 16? → Leave to ADR 16 owner
     · Can a Reviewer dismiss an Agent's Proposed Correction without applying it
     (it stays in the history, marked dismissed, and leaves the review screen)?
     → No, ignore only
     · How long can a Reviewer's GUI session stay idle before it ends (ADR 5: a
     login is enough, no password per action)? → A setting

● Rounds 1–3 settled four points: the four rejection codes, the front end choice
  left to ADR 16, corrections with no dismiss action, and session idle time set
  in application-api. Round 4 covers GUI parity scope and technical defaults.
  · summary

● Answered Claude's questions:
  ⎿  · Your condition: the CLI is for Agents only, as long as everything
     possible through the CLI is also possible in the GUI. Which CLI commands
     must have a GUI equivalent? → all functionality reletaed commands (i.e.
     passing a folder must be possible but --wait can also be running in the
     background and notified via nontification)
     · CLI technical decisions in the design. Which do you accept as written?
     (Unselected ones I will ask about again.) → Exit codes 0-5, JSON
     schema_version, Token: env/config only
     · GUI technical decisions in the design. Which do you accept as written?
     (Unselected ones I will ask about again.) → One origin, /api proxy, Cookie
     + anti-forgery, Corrections via preview, Text-only rendering
     · The CLI split stays an Open decision for Tevel, raised through the PR and
     a journal entry. What due date should the marker carry? → 2026-12-30

● Accepted the CLI exit codes, schema_version, token source, and all four GUI
  defaults, and Tevel's open decision is due 2026-12-30. I'm now asking about
  the Python clients/cli package, which you haven't accepted yet. · summary

● Answered Claude's questions:
  ⎿  · You didn't accept 'Python package `clients/cli` in the uv workspace'.
     What should the cli design say about the CLI's language and place? (Either
     way it calls only the application API, with no database, object store or
     LLM dependency.) → Leave to ADR 16 owner

● The CLI's language and folder are left to the ADR 16 owner. Your answers raise
  three smaller decisions I'd otherwise have to make myself, so here they are:

● Answered Claude's questions:
  ⎿  · The CLI skips an image whose hash is already uploaded (reports
     `existing`). GUI upload must offer the same function. Should the GUI also
     skip already-uploaded images? → Skip, same as CLI
     · Folder upload (CLI directory input and GUI folder upload): which files
     inside a folder are taken? → Top level, images only
     · The GUI equivalent of `--wait`: processing runs in the background and the
     Reviewer is notified when each uploaded Receipt has its decision. Where is
     the notification? → make it a choise of the user, allow email option

● That covers every decision. Next I'll rewrite both changes so each one is
  recorded as decided, with who decided it and when.

● Write(openspec\changes\cli\proposal.md)
  ⎿  Added 29 lines, removed 18 lines
       2 
       3  ## Why
       4 
       5 -The course brief asks for a CLI (`receipts ingest ./photos/*.jp
         -g --json`, `receipts review list`, `ledger export --month 2027-
         -01 --format csv`) that is "idempotent where possible". [receipt
         -lens-core-flow](../receiptlens-core-flow/proposal.md) states wh
         -at the system does, but not how its CLI behaves, and its propos
         -al leaves `cli` for a later change. M1 feedback F3 asks for the
         - CLI and the GUI as separate OpenSpec changes. This change is t
         -he CLI half; [web-gui](../web-gui/proposal.md) is the other.   
       5 +The course brief asks for a CLI (`receipts ingest ./photos/*.jp
         +g --json`, `receipts review list`, `ledger export --month 2027-
         +01 --format csv`) that is "idempotent where possible". [receipt
         +lens-core-flow](../receiptlens-core-flow/proposal.md) states wh
         +at the system does, but not how its CLI behaves, and its propos
         +al left `cli` for a later change. M1 feedback F3 asks for the C
         +LI and the GUI as separate OpenSpec changes. This change is the
         + CLI half; [web-gui](../web-gui/proposal.md) is the other.     
       6 
       7  **Status: preliminary.** The requirements follow [ADR 5](../../
          ../docs/adr/0005-reviewer-authorization.md) (accepted 2026-12-2
          6), which decides that the CLI never confirms, rejects or appli
          es a Correction. The application API they call is not written y
          et (`application-api`).
       8 
       9  ## What Changes
      10 
      11 +- Define the CLI as an Agent interface, and require that every 
         +function it offers is also possible in the GUI.                
      12  - Define the shared CLI shell that every command follows, inclu
          ding the Agent commands of the `agent-tools` change: authentica
          tion with an Agent Token, `--json` output, exit codes, structur
          ed errors, and safe printing of receipt text.
      12 -- Define the three commands of the brief: `receipts ingest`, `r
         -eceipts review list` and `ledger export`.                      
      13 +- Define the three commands of the brief: `receipts ingest` (fi
         +les and folders, with `--wait`), `receipts review list` (with `
         +--reason`) and `ledger export`.                                
      14  - Make `receipts ingest` idempotent: running it again on the sa
          me files creates no new Receipts.
      15  - State that the CLI offers no Reviewer action, and reaches the
           system only through the application API.
      16 
      17 +## Decisions                                                   
      18 +                                                               
      19 +Roni Ostrovsky decided these on 2026-12-28 for F3 (#20). The [d
         +esign](design.md) gives the alternatives.                      
      20 +                                                               
      21 +| Decision | Requirements |                                    
      22 +| --- | --- |                                                  
      23 +| The CLI is an Agent interface only. It authenticates with an 
         +Agent Token, and people use the GUI | CLI-01 |                 
      24 +| **Condition:** this holds only while every function of the CL
         +I is also possible in the GUI (parity). If a CLI function has n
         +o GUI equivalent, the decision is reopened | CLI-14, GUI-17 |  
      25 +| `receipts ingest` always looks up the image hash first, and s
         +kips a file that is already uploaded | CLI-09 |                
      26 +| `receipts ingest` accepts a folder: the JPEG and PNG files di
         +rectly in it, without subfolders | CLI-08 |                    
      27 +| `receipts ingest --wait` waits for each decision up to a time
         + limit; a Receipt still `received` makes the command exit with 
         +code 4 | CLI-13 |                                              
      28 +| `receipts review list --reason` filters by review reason. A f
         +ilter by month is out of scope | CLI-10 |                      
      29 +| Exit codes 0 to 5, a `schema_version` in every JSON result, a
         +nd the Agent Token only from the environment or the configurati
         +on file | CLI-01, CLI-03, CLI-04 |                             
      30 +| The CLI's language and folder are left to the owner of ADR 16
         + | (design) |                                                  
      31 +                                                               
      32  ## Split with `agent-tools`
      33 
      18 -Roni decided on 2026-12-28, for F3, that the CLI is split by ow
         -ner. Tevel, who owns `agent-tools`, has not confirmed it yet (*
         -*Open decision**, Tevel, #18, due 2026-12-30):                 
      34 +**Open decision:** the split below is Roni's position, sent to 
         +Tevel, who owns `agent-tools`, in the PR of this change and in 
         +the journal (Tevel, #18, due 2026-12-30).                      
      35 
      36  | Change | Owner | CLI part |
      37  | --- | --- | --- |
      22 -| `cli` (this change) | Roni Ostrovsky | The shell (CLI-01 to C
         -LI-07, CLI-12) and the brief's three commands (CLI-08 to CLI-11
         -) |                                                            
      23 -| `agent-tools` | Tevel Schlezinger | The Agent commands in MCP
         - and in the CLI: reading a Receipt, making a Proposed Correctio
         -n with dry-run, `post_to_ledger` and `query_ledger`. Their CLI 
         -form follows the shell of this change |                        
      38 +| `cli` (this change) | Roni Ostrovsky | The shell (CLI-01 to C
         +LI-07, CLI-12, CLI-14) and the brief's three commands (CLI-08 t
         +o CLI-11, CLI-13) |                                            
      39 +| `agent-tools` | Tevel Schlezinger | The Agent commands in MCP
         + and in the CLI: reading a Receipt, making a Proposed Correctio
         +n with preview, `post_to_ledger` and `query_ledger`. Their CLI 
         +form follows the shell of this change, and each needs a GUI equ
         +ivalent (CLI-14) |                                             
      40 
      41  `receipts review list` gives an Agent read access to the Review
           Queue through the CLI. It covers the CLI half of the first cri
          terion of US-A1 in the core-flow proposal; the MCP tool `list_r
          eview_queue` stays in `agent-tools`.
      42 
     ...
      44 
      45  ### New Capabilities
      46 
      31 -- `cli` (CLI): the command-line interface: its shell (authentic
         -ation, output, exit codes, errors) and the commands `receipts i
         -ngest`, `receipts review list` and `ledger export`.            
      47 +- `cli` (CLI): the command-line interface: its shell (authentic
         +ation, output, exit codes, errors), its parity with the GUI, an
         +d the commands `receipts ingest`, `receipts review list` and `l
         +edger export`.                                                 
      48 
      49  ### Modified Capabilities
      50 
     ...
      56 
      57  ## Users
      58 
      43 -Anyone who runs the CLI acts as an **Agent**: the CLI has no Re
         -viewer login (ADR 5 rejected a saved Reviewer token, because an
         - Agent on the same machine could read it). A person who runs `r
         -eceipts ingest` is therefore recorded as an Agent with interfac
         -e `cli`. This is the reason for the glossary change below.     
      59 +The CLI is for Agents. The system records every CLI action with
         + actor Agent and interface `cli`. People use the GUI, which off
         +ers every function of the CLI (GUI-17).                        
      60 
      61  | Story (core-flow proposal) | Requirements here |
      62  | --- | --- |
      63  | US-A1 Read the Review Queue and a Receipt | CLI-10 (the Revie
          w Queue part) |
      64  | US-M1 An Agent tries to decide a Receipt | CLI-02 |
      49 -| US-R6 Report a month and export it | CLI-11 (the export, for 
         -a script or an Agent; a Reviewer uses the GUI) |               
      65 
      66  ## Glossary
      67 
      53 -The glossary's Agent entry already says "through the CLI with a
         -n Agent token", but there is no entry for the token, and the de
         -finition says an Agent is "a software agent". This change needs
         -:                                                              
      68 +- **Agent Token** (new): the credential that the CLI and MCP se
         +nd. It carries the permissions of an Agent and nothing more. Th
         +e glossary's Agent entry already mentions it ("through the CLI 
         +with an Agent token") and stays as it is. Roni owns the glossar
         +y and adds the entry in the PR of this change.                 
      69 
      55 -- **Agent Token** (new, proposed): the credential that the CLI 
         -and MCP send. Whoever holds it acts as an Agent.               
      56 -- **Agent** (change, proposed): also a person who uses the CLI 
         -acts as an Agent, because the system cannot tell the two apart.
      57 -                                                               
      58 -Roni owns the glossary and adds both in the PR of this change. 
         -**Open decision:** whether the group accepts that a person at t
         -he CLI is an Agent (Roni, #20, due 2026-12-30).                
      59 -                                                               
      70  ## Out of scope
      71 
      72  - Any Reviewer action in the CLI: confirm, reject, apply a Corr
          ection, reverse (ADR 5; its switching condition decides when th
          is could change).
      73  - Reading one Receipt, Proposed Corrections, `post_to_ledger` a
          nd `query_ledger` (`agent-tools`).
      64 -- Waiting in `receipts ingest` until a Receipt is processed. Th
         -e upload returns at once (ING-08).                             
      74 +- A filter of the Review Queue by month.                       
      75 +- Walking subfolders in `receipts ingest`.                     
      76  - Creating and revoking Agent Tokens: an administration task, l
          eft to `application-api`.
      77  - Shell completion, colours and a configuration wizard.
      78 
      79  ## Impact
      80 
      70 -- **Code:** a new CLI package that calls the application API ov
         -er HTTP. It imports neither `services/core` internals nor an LL
         -M library.                                                     
      71 -- **Depends on:** `application-api` (endpoints, Agent Token che
         -ck, OpenAPI contract), including a lookup of a Receipt by image
         - hash for CLI-09.                                              
      72 -- **Documents:** glossary entries above; claims for CLI-01 to C
         -LI-12 in `docs/verifiability.md` (Aviel); the core-flow proposa
         -l's "Left for later changes" and the US-A1 gap now point here. 
      81 +- **Code:** a new CLI package that calls the application API ov
         +er HTTP. It imports neither `services/core` internals nor an LL
         +M library. Its language and folder wait for ADR 16.            
      82 +- **Depends on:** `application-api` (endpoints, Agent Token che
         +ck, OpenAPI contract), including a lookup of a Receipt by image
         + hash (CLI-09) and the status of several Receipts (CLI-13).    
      83 +- **Documents:** the Agent Token glossary entry; claims for CLI
         +-01 to CLI-14 in `docs/verifiability.md` (Aviel); the core-flow
         + proposal's "Left for later changes" and the US-A1 gap point he
         +re.                                                            
      84  - **Feedback:** F3 of M1 (#20).

● Next, the cli spec: folder input, --wait, parity, and exit code 4 for
  unfinished items.

  Ran 1 shell command (ctrl+o to expand)

● The spec validates. Now the cli design, rewritten to match.

● Write(openspec\changes\cli\design.md)
  ⎿  Added 30 lines, removed 19 lines
       2 
       3  ## Context
       4 
       5 -See [proposal.md](proposal.md) for why. Current state:         
       5 +See [proposal.md](proposal.md) for why, and its Decisions table
         + for what Roni decided on 2026-12-28. Current state:           
       6 
       7 -- The repository is a uv workspace with `services/core` and `se
         -rvices/ai` ([ADR 16](../../../docs/adr/0016-technology-stack.md
         -), accepted for the Python part). There is no application API y
         -et, and `build/compose.yaml` has no services.                  
       8 -- [ADR 5](../../../docs/adr/0005-reviewer-authorization.md) dec
         -ides that the CLI is an Agent interface: Reviewer actions exist
         - only in the GUI, and the application layer checks the actor on
         - every request. Its listed limit 2 is an Agent with direct data
         -base access.                                                   
       7 +- The repository is a uv workspace with `services/core` and `se
         +rvices/ai` ([ADR 16](../../../docs/adr/0016-technology-stack.md
         +), accepted for the Python part). The web front end is an open 
         +point of ADR 16. There is no application API yet, and `build/co
         +mpose.yaml` has no services.                                   
       8 +- [ADR 5](../../../docs/adr/0005-reviewer-authorization.md) dec
         +ides that Reviewer actions exist only in the GUI, and that the 
         +application layer checks the actor on every request. Its listed
         + limit 2 is an Agent with direct database access.              
       9  - The core-flow change makes an exact-byte re-upload a Duplicat
          e in the Review Queue (ING-05), and keeps upload idempotency ke
          ys out of scope.
      10 
      11  ## Goals / Non-Goals
     ...
      14  - One CLI shell that the commands of this change and of `agent-
          tools` share, so an Agent learns one output and error format.
      15  - A CLI that can be given to an Agent without giving it any way
           past ADR 5.
      16  - A batch upload that is safe to run again.
      17 +- No function that only the CLI offers.                        
      18 
      19  **Non-Goals:**
      20 +- The CLI's language and folder. The owner of ADR 16 decides th
         +em with the web front end.                                     
      21  - The application API's endpoints and the OpenAPI contract (`ap
          plication-api`). This design names what the CLI needs from it.
      22  - The Agent commands of `agent-tools`.
      23  - Packaging for distribution outside the repository.
      24 
      25  ## Decisions
      26 
      27 +### An Agent interface, with parity to the GUI                 
      28 +                                                               
      29 +The CLI authenticates only with an Agent Token, so every CLI ac
         +tion is an Agent's action. People use the GUI. This is acceptab
         +le only because the GUI offers every function of the CLI (CLI-1
         +4, GUI-17); the parity table is in the [web-gui design](../web-
         +gui/design.md#parity-with-the-cli).                            
      30 +                                                               
      31 +**Alternative:** a person at the CLI also acts as an Agent, and
         + the glossary's Agent definition is widened to include people. 
         +Rejected: the history would then call a person an Agent. **Alte
         +rnative:** a new glossary term for whoever holds a CLI token. R
         +ejected: one more term for the same permissions.               
      32 +                                                               
      33 +**Condition for switching:** if a CLI function has no GUI equiv
         +alent and cannot get one, the decision is reopened. Reviewer ac
         +tions in the CLI stay governed by ADR 5's own condition.       
      34 +                                                               
      35  ### A thin client over the application API
      36 
      27 -The CLI is a separate package, `clients/cli`, a member of the u
         -v workspace. It calls the application API over HTTP and depends
         - on no other workspace package. It shares no code with `service
         -s/core`: the JSON it prints is built from API responses.       
      37 +The CLI is a separate package that calls the application API ov
         +er HTTP and depends on no other package of the repository. It s
         +hares no code with `services/core`: the JSON it prints is built
         + from API responses. Its language and folder are chosen with AD
         +R 16; whatever is chosen, its argument parser must support subc
         +ommands and return exit code 2 on a usage error.               
      38 
      39  **Alternative:** call `services/core` and the database from the
           CLI process. Rejected: whoever runs the CLI would hold databas
          e credentials, which is ADR 5's limit 2, and the brief asks for
           separate deployable units. **Alternative:** put the CLI in `se
          rvices/core`. Rejected because `core` would then depend on an H
          TTP client and the CLI would install the domain core.
      40 
      31 -Python, because ADR 16 accepted Python for the backend and the 
         -team already works in it. The argument parser library is chosen
         - at implementation time; it must support subcommands and return
         - exit code 2 on a usage error.                                 
      32 -                                                               
      41  ### The Agent Token
      42 
      43  The CLI reads the token from the environment variable `RECEIPTL
          ENS_AGENT_TOKEN`, or else from the `token` key of a configurati
          on file in the user's configuration directory (`%APPDATA%\recei
          ptlens\config.toml` on Windows, `~/.config/receiptlens/config.t
          oml` elsewhere). The API address is read the same way (`RECEIPT
          LENS_API_URL`, key `api_url`). A `--token` option does not exis
          t (CLI-01), because a command-line argument is visible in shell
           history and in the process list.
      44 
      37 -The API records each action with actor Agent, the token's name 
         -and interface `cli`. A token carries the Agent permissions of A
         -DR 5 and nothing more, whoever uses it. How tokens are issued a
         -nd revoked belongs to `application-api`.                       
      45 +The API records each action with actor Agent, the token's name 
         +and interface `cli`. A token carries the Agent permissions of A
         +DR 5 and nothing more. How tokens are issued and revoked belong
         +s to `application-api`.                                        
      46 
      39 -**Alternative:** a Reviewer login in the CLI for reading. Rejec
         -ted: ADR 5 rejected a saved Reviewer token, because an Agent on
         - the same machine could read it, and reading needs no Reviewer 
         -permission.                                                    
      47 +**Alternative:** a Reviewer login in the CLI for reading. Rejec
         +ted: ADR 5 rejected a saved Reviewer token, because an Agent on
         + the same machine could read it.                               
      48 
      49  ### Output contract
      50 
      43 -Each command has a result type with a JSON Schema in `clients/c
         -li/schemas/`, and `schema_version` starts at `1`. A field that 
         -is added keeps the version. A field that is removed or changes 
         -meaning raises it. Tests validate each command's `--json` outpu
         -t against its schema.                                          
      51 +Each command has a result type with a JSON Schema in the CLI pa
         +ckage, and `schema_version` starts at `1`. A field that is adde
         +d keeps the version. A field that is removed or changes meaning
         + raises it. Tests validate each command's `--json` output again
         +st its schema.                                                 
      52 
      53  The human-readable output is a table or a short summary. It is
          not a contract (CLI-03).
      54 
     ...
      58  | 1 | Any other error |
      59  | 2 | Usage error: unknown command or option, bad argument (no
          request is sent) |
      60  | 3 | Authentication or permission refused |
      53 -| 4 | Some items failed and others succeeded (only `receipts in
         -gest` has items) |                                             
      61 +| 4 | At least one item failed, or did not finish within the `-
         +-wait` time limit (only `receipts ingest` has items) |         
      62  | 5 | The application API cannot be reached or does not answer
          in time |
      63 
      56 -**Alternative:** exit code 1 for every error. Rejected: an Agen
         -t needs to tell "change your command" (2) from "try again later
         -" (5) without reading the message. 2 matches the convention of 
         -common argument parsers.                                       
      64 +**Alternative:** exit code 1 for every error. Rejected: an Agen
         +t needs to tell "change your command" (2) from "try again later
         +" (5) without reading the message. 2 matches the convention of 
         +common argument parsers. **Alternative for `--wait`:** a separa
         +te exit code 6 for a time limit. Rejected by Roni: 4 already me
         +ans "some items did not succeed", and the JSON shows which.    
      65 
      66  ### Idempotent `receipts ingest`
      67 
      60 -For each file, in path order, the CLI computes the SHA-256 of t
         -he file bytes and asks the API for a Receipt with that image ha
         -sh. If one exists, it reports `existing` and does not upload (C
         -LI-09). Otherwise it uploads. The server still runs Duplicate d
         -etection (ING-05, ING-09), so two runs at the same moment give 
         -one original and one Duplicate, which CLI-08 reports.          
      68 +The CLI builds its list of files first: each named file, and ea
         +ch file directly in a named folder whose name ends in `.jpg`, `
         +.jpeg` or `.png` in any case. Other files in a folder are repor
         +ted as `skipped` and not sent; subfolders are not read. For eac
         +h file, in path order, the CLI computes the SHA-256 of the byte
         +s and asks the API for a Receipt with that image hash. If one e
         +xists, it reports `existing` and does not upload (CLI-09). Othe
         +rwise it uploads. The server still runs Duplicate detection (IN
         +G-05, ING-09), so two runs at the same moment give one original
         + and one Duplicate, which CLI-08 reports.                      
      69 
      70  This needs one endpoint from `application-api`: a lookup of a R
          eceipt by image hash. It returns what `receipts review list` wo
          uld show anyway, so it gives an Agent no new information.
      71 
      64 -**Alternative:** always upload and let the server make Duplicat
         -es. Rejected: running a batch again would put one Duplicate per
         - file in the Review Queue, so the command would not be idempote
         -nt. **Alternative:** upload idempotency keys. Rejected for now:
         - the core-flow change keeps them out of scope, and the image ha
         -sh already identifies the bytes.                               
      72 +**Alternative:** always upload and let the server make Duplicat
         +es. Rejected: running a batch again would put one Duplicate per
         + file in the Review Queue. **Alternative:** skip only with a `-
         +-skip-existing` option. Rejected: the default would not be idem
         +potent, as the brief asks. **Alternative:** walk subfolders. Re
         +jected: a folder of receipts is flat in the brief's example, an
         +d walking could pick up unrelated images.                      
      73 
      74 +### `--wait`                                                   
      75 +                                                               
      76 +After the uploads, the CLI asks the API for the status of all i
         +ts Receipts every 2 seconds, until none is `received` or `--tim
         +eout` seconds (default 300) have passed. Files reported as `exi
         +sting` or as a Duplicate are not waited for. Processing on the 
         +server does not depend on the CLI: stopping the CLI or reaching
         + the limit stops only the waiting (CLI-13, ING-08).            
      77 +                                                               
      78 +**Alternative:** a server push (such as server-sent events). Re
         +jected for the CLI: polling needs only a read endpoint, and the
         + interval is far below the processing time.                    
      79 +                                                               
      80  ### Safe printing
      81 
      68 -The human-readable formatter passes every string that comes fro
         -m a receipt through one escaping function, which replaces contr
         -ol characters (including ESC) with visible escapes such as `\x1
         -b`. JSON output uses the standard encoder, which already escape
         -s them (CLI-07). Receipt text is never placed in a message temp
         -late that is then interpreted.                                 
      82 +The human-readable formatter passes every string that comes fro
         +m a receipt through one escaping function, which replaces contr
         +ol characters (including ESC) with visible escapes such as `\x1
         +b`. JSON output uses a standard encoder, which escapes them (CL
         +I-07). Receipt text is never placed in a message template that 
         +is then interpreted.                                           
      83 
      84  ### Review Queue listing
      85 
     ...
       92  ## Risks / Trade-offs
       93 
       94  - **An Agent that has shell access can read the Agent Token**
           → It only gets Agent permissions, which is what it already has
           . The token is never a Reviewer credential.
       81 -- **A person and an Agent look the same to the system** → Acce
          -pted under ADR 5. The history records the token's name, so a t
          -eam can give each person and each Agent their own token.      
       95 +- **A CLI function is added without a GUI equivalent** → CLI-1
          +4 forbids it, and the CLI's command list test compares the com
          +mands with the parity table.                                  
       96  - **The hash lookup and the upload are two requests** → A file
            uploaded by someone else in between becomes a Duplicate (ING-
           09), which CLI-08 reports. Nothing is lost.
       97  - **`schema_version` changes break Agent scripts** → Fields ar
           e only added within a version. A breaking change raises the ve
           rsion and is noted in the README.
       98  - **Receipt text in the output can carry a prompt injection to
            an Agent** → CLI-07 keeps it in string values and escapes con
           trol characters, but an Agent can still read the words. The Ag
           ent cannot act on them through the CLI (CLI-02), and ADR 14 is
            to record what an Agent reads as a risk (core-flow proposal,
           US-A1).
       99 +- **The CLI's language is not decided** → The tasks after grou
          +p 1 wait for ADR 16. The requirements do not depend on the lan
          +guage.                                                        
      100 
      101  ## Migration Plan
      102 
      103  None. There is no existing CLI.
       89 -                                                              
       90 -## Open Questions                                             
       91 -                                                              
       92 -- Whether `receipts ingest` also accepts a directory and walks
          - it. The brief's example uses a shell glob, which works withou
          -t it.                                                         

  Ran 1 shell command (ctrl+o to expand)

● Write(openspec\changes\cli\tasks.md)
  ⎿  Added 14 lines, removed 12 lines
       1  # Tasks
       2 
       3 -Draft. Group 2 and later need the `application-api` change: its
         - Agent Token check, the Review Queue, upload, image-hash lookup
         - and export endpoints. Until it exists, tests run against a fak
         -e API server. Requirement IDs refer to [specs/cli/spec.md](spec
         -s/cli/spec.md).                                                
       3 +Draft. Group 2 and later need the CLI's language from ADR 16 (t
         +ask 1.2) and the `application-api` change: its Agent Token chec
         +k, the Review Queue, upload, image-hash lookup, Receipt status 
         +and export endpoints. Until the API exists, tests run against a
         + fake API server. Requirement IDs refer to [specs/cli/spec.md](
         +specs/cli/spec.md).                                            
       4 
       5  ## 1. Decisions and documents
       6 
       7 -- [ ] 1.1 Ask Tevel to confirm the CLI split with `agent-tools`
         - (proposal, "Split with `agent-tools`"); verify his answer is i
         -n the journal and the Open decision line is removed or changed 
       8 -- [ ] 1.2 Add the glossary entry Agent Token and the change to 
         -the Agent entry (proposal, "Glossary"), and ask the group wheth
         -er a person at the CLI is an Agent; verify both entries have a 
         -status and a source, and the Open decision line names the outco
         -me                                                             
       9 -- [ ] 1.3 List the endpoints the CLI needs in the `application-
         -api` change: Agent Token check, upload, lookup by image hash, R
         -eview Queue with a reason filter, monthly export with a Ledger 
         -Position; verify each is a requirement there with an ID        
      10 -- [ ] 1.4 Ask Aviel to add claims for CLI-01 to CLI-12 to `docs
         -/verifiability.md`; verify each ID appears there with a verific
         -ation method                                                   
       7 +- [ ] 1.1 Send the CLI split to Tevel in the PR of this change 
         +and in the journal entry of the session, with Roni's position (
         +proposal, "Split with `agent-tools`"); verify Tevel's answer is
         + in the journal and the Open decision line is removed or change
         +d by 2026-12-30                                                
       8 +- [ ] 1.2 Ask the owner of ADR 16 to choose the CLI's language 
         +and folder together with the web front end; verify ADR 16 recor
         +ds the choice as Accepted                                      
       9 +- [ ] 1.3 Add the glossary entry Agent Token; verify it has a s
         +tatus, a code name and a source, and the Agent entry links to i
         +t                                                              
      10 +- [ ] 1.4 List the endpoints the CLI needs in the `application-
         +api` change: Agent Token check, upload, lookup by image hash, s
         +tatus of several Receipts, Review Queue with a reason filter, m
         +onthly export with a Ledger Position; verify each is a requirem
         +ent there with an ID                                           
      11 +- [ ] 1.5 Ask Aviel to add claims for CLI-01 to CLI-14 to `docs
         +/verifiability.md`; verify each ID appears there with a verific
         +ation method                                                   
      12 
      13  ## 2. Shell
      14 
      14 -- [ ] 2.1 Add `clients/cli` to the uv workspace with a `receipt
         -s` and a `ledger` entry point; verify `uv run receipts --help` 
         -and `uv run ledger --help` run and the package has no database,
         - object store or LLM dependency (CLI-12, test on the dependency
         - list)                                                         
      15 +- [ ] 2.1 Create the CLI package with a `receipts` and a `ledge
         +r` entry point; verify `receipts --help` and `ledger --help` ru
         +n and the package has no database, object store or LLM dependen
         +cy (CLI-12, test on the dependency list)                       
      16  - [ ] 2.2 Read the Agent Token and API address from the environ
          ment or the configuration file, with no `--token` option; verif
          y tests for no token (exit 3, no request sent), a refused token
           (exit 3) and `--token` (exit 2) (CLI-01)
      17  - [ ] 2.3 Implement the result types with JSON Schemas, `--json
          ` on every command, diagnostics on standard error, the exit cod
          es and structured errors; verify a test runs every command with
           `--json` against the fake API and validates standard output ag
          ainst its schema, and a table test covers exit codes 0 to 5 (CL
          I-03, CLI-04, CLI-05)
      18  - [ ] 2.4 Implement the escaping of receipt text in human-reada
          ble output; verify tests with an ANSI escape sequence and with
          JSON-like text in a Merchant name (CLI-07)
      18 -- [ ] 2.5 Add a test that lists every command and option of the
         - CLI and fails if one confirms, rejects, applies a Correction o
         -r reverses; verify it fails when a `receipts confirm` command i
         -s added on purpose, and that `receipts confirm R-0042` exits 2 
         -(CLI-02)                                                       
      19 +- [ ] 2.5 Add a test that lists every command and option of the
         + CLI, fails if one confirms, rejects, applies a Correction or r
         +everses, and fails if one that reads or changes ReceiptLens is 
         +missing from the parity table of the `web-gui` design; verify i
         +t fails when a `receipts confirm` command, or a command not in 
         +the table, is added on purpose (CLI-02, CLI-14)                
      20 
      21  ## 3. Commands
      22 
      22 -- [ ] 3.1 Implement `receipts ingest` with the hash lookup befo
         -re each upload; verify tests for new files, an invalid file (ex
         -it 4), a Duplicate made by the server, a repeated run (all `exi
         -sting`, no upload sent) and a renamed file (CLI-08, CLI-09)    
      23 -- [ ] 3.2 Implement `receipts review list` with `--reason`; ver
         -ify tests for oldest-first order, all review reasons, the filte
         -r, an unknown reason (exit 2) and that no Reviewer identity is 
         -printed even when the API response is given one by mistake (CLI
         --10)                                                           
      24 -- [ ] 3.3 Implement `ledger export` with `--month`, `--format c
         -sv`, `--position` and `--output`; verify the CSV bytes are writ
         -ten as received, the Ledger Position is reported, `--format xls
         -x` exits 2, and two runs at the same position give the same byt
         -es (CLI-06, CLI-11)                                            
      25 -- [ ] 3.4 Document the commands, the Agent Token setup and the 
         -exit codes in the README; verify each documented example runs a
         -gainst the fake API as written                                 
      23 +- [ ] 3.1 Implement `receipts ingest` for files and folders, wi
         +th the hash lookup before each upload; verify tests for new fil
         +es, an invalid file (exit 4), a folder with a text file and a s
         +ubfolder (text file `skipped`, subfolder not read), a Duplicate
         + made by the server, a repeated run (all `existing`, no upload 
         +sent) and a renamed file (CLI-08, CLI-09)                      
      24 +- [ ] 3.2 Implement `--wait` and `--timeout`; verify tests for 
         +all Receipts decided (exit 0), one still `received` at the limi
         +t (exit 4, reported as `received`), and an `existing` file repo
         +rted without waiting (CLI-13)                                  
      25 +- [ ] 3.3 Implement `receipts review list` with `--reason`; ver
         +ify tests for oldest-first order, all review reasons, the filte
         +r, an unknown reason (exit 2) and that no Reviewer identity is 
         +printed even when the API response is given one by mistake (CLI
         +-10)                                                           
      26 +- [ ] 3.4 Implement `ledger export` with `--month`, `--format c
         +sv`, `--position` and `--output`; verify the CSV bytes are writ
         +ten as received, the Ledger Position is reported, `--format xls
         +x` exits 2, and two runs at the same position give the same byt
         +es (CLI-06, CLI-11)                                            
      27 +- [ ] 3.5 Document the commands, the Agent Token setup and the 
         +exit codes in the README; verify each documented example runs a
         +gainst the fake API as written                                 
      28 
      29  ## 4. Integration
      30 
      29 -- [ ] 4.1 Once `application-api` and the core are running under
         - `docker compose up`, run `receipts ingest` twice on five CORD 
         -`dev` images, then `receipts review list --json` and `ledger ex
         -port`; verify the second run creates no Receipt, the actor of e
         -very upload is Agent with interface `cli`, and the export's Led
         -ger Position reproduces it (CLI-01, CLI-09, CLI-11)            
      31 +- [ ] 4.1 Once `application-api` and the core are running under
         + `docker compose up`, run `receipts ingest` with `--wait` twice
         + on a folder of five CORD `dev` images, then `receipts review l
         +ist --json` and `ledger export`; verify the first run reports a
         + decision for each, the second creates no Receipt, the actor of
         + every upload is Agent with interface `cli`, and the export's L
         +edger Position reproduces it (CLI-01, CLI-09, CLI-11, CLI-13)  
      32 
      33  ## Workflow follow-up
      34 
● The cli change is rewritten. Next is the web-gui proposal.

● Write(openspec\changes\web-gui\proposal.md)
  ⎿  Added 36 lines, removed 19 lines
       2 
       3  ## Why
       4 
       5 -Under [ADR 5](../../../docs/adr/0005-reviewer-authorization.md)
         - (accepted 2026-12-26), the GUI is the only place where a Revie
         -wer confirms, rejects or applies a Correction. Every Receipt th
         -at Needs Review therefore waits for it. The course brief asks f
         -or a GUI with the "image with extracted fields highlighted side
         - by side, review queue, monthly dashboard", "centred on review 
         -and correction of AI output". [receiptlens-core-flow](../receip
         -tlens-core-flow/proposal.md) states what a Reviewer can do (REV
         -, LED), but not what the GUI shows or how it protects those act
         -ions, and it leaves `web-gui` for a later change. M1 feedback F
         -3 asks for the CLI and the GUI as separate OpenSpec changes. Th
         -is is the GUI half; [cli](../cli/proposal.md) is the other.    
       5 +Under [ADR 5](../../../docs/adr/0005-reviewer-authorization.md)
         + (accepted 2026-12-26), the GUI is the only place where a Revie
         +wer confirms, rejects or applies a Correction. Every Receipt th
         +at Needs Review therefore waits for it. Since the CLI is an Age
         +nt interface only (see [cli](../cli/proposal.md)), the GUI is a
         +lso where people do everything else: upload, list the Review Qu
         +eue and export. The course brief asks for a GUI with the "image
         + with extracted fields highlighted side by side, review queue, 
         +monthly dashboard", "centred on review and correction of AI out
         +put". [receiptlens-core-flow](../receiptlens-core-flow/proposal
         +.md) states what a Reviewer can do (REV, LED), but not what the
         + GUI shows or how it protects those actions, and it left `web-g
         +ui` for a later change. M1 feedback F3 asks for the CLI and the
         + GUI as separate OpenSpec changes. This is the GUI half.       
       6 
       7 -**Status: preliminary.** The web front end stack is still open 
         -in [ADR 16](../../../docs/adr/0016-technology-stack.md), and th
         -e application API it calls is not written yet (`application-api
         -`). The requirements do not depend on either choice.           
       7 +**Status: preliminary.** The web front end stack is still open 
         +in [ADR 16](../../../docs/adr/0016-technology-stack.md), and th
         +e application API it calls is not written yet (`application-api
         +`). The requirements do not depend on either.                  
       8 
       9  ## What Changes
      10 
      11  - Define the Reviewer's login with their own user account, and
          the protection of Reviewer actions against requests from other
          sites.
      12 -- Define the Review Queue screen and the review screen: the rec
         -eipt image side by side with its Fields, Rule Results, review r
         -easons, repair changes and Proposed Corrections.               
      13 -- Define how a Reviewer makes a Correction, confirms, rejects w
         -ith a Rejection Reason, applies a Proposed Correction and corre
         -cts a posted Receipt, and what the GUI shows when the Receipt c
         -hanged meanwhile.                                              
      12 +- Define the Review Queue screen, with a filter by review reaso
         +n, and the review screen: the receipt image side by side with i
         +ts Fields, Rule Results, review reasons, repair changes and Pro
         +posed Corrections.                                             
      13 +- Define how a Reviewer makes a Correction, confirms (entering 
         +the total when the arithmetic does not back it), rejects with a
         + Rejection Reason from a closed list, applies a Proposed Correc
         +tion and corrects a posted Receipt, and what the GUI shows when
         + the Receipt changed meanwhile.                                
      14  - Define the Monthly Dashboard with totals per currency, Undate
          d postings and the export.
      15 -- Define upload from the GUI.                                  
      15 +- Define upload of several images or a folder, without uploadin
         +g an image twice, and a notification when each uploaded Receipt
         + has its decision, in the GUI and optionally by email.         
      16 +- Require that the GUI offers every function of the CLI.       
      17  - State that receipt text is always shown as text, and that the
           GUI reaches the system only through the application API.
      18 
      19 +## Decisions                                                   
      20 +                                                               
      21 +Roni Ostrovsky decided these on 2026-12-28 for F3 (#20). The [d
         +esign](design.md) gives the alternatives.                      
      22 +                                                               
      23 +| Decision | Requirements |                                    
      24 +| --- | --- |                                                  
      25 +| Side by side, without regions on the image: the Extractor int
         +erface ([ADR 17](../../../docs/adr/0017-shared-extractor-interf
         +ace.md)) returns no position of a Field. Selecting a Field high
         +lights it and the Rule Results that use it | GUI-04 |          
      26 +| The GUI offers every function of the CLI, including the Agent
         + commands of `agent-tools`. This is the condition for the CLI b
         +eing an Agent interface only | GUI-17, CLI-14 |                
      27 +| When a rule gives `fail` or `uncheckable`, or the Total Rule 
         +does not give `pass`, the Reviewer confirms by entering the tot
         +al. The confirmation is sent only when it equals the Receipt's 
         +total | GUI-07 |                                               
      28 +| A Rejection Reason is one of `not_a_receipt`, `unreadable_ima
         +ge`, `same_receipt_twice` and `other`, with text; `other` requi
         +res the text | GUI-08 |                                        
      29 +| A Proposed Correction cannot be dismissed. It stays listed un
         +til the Receipt is confirmed or rejected | GUI-09 |            
      30 +| Upload, like `receipts ingest`, takes several images or the J
         +PEG and PNG files directly in a folder, and skips an image that
         + is already uploaded | GUI-14 |                                
      31 +| The equivalent of `receipts ingest --wait`: processing runs i
         +n the background and the Reviewer gets a notification for each 
         +decision. Each Reviewer chooses whether to also get it by email
         + | GUI-18 |                                                    
      32 +| The Monthly Dashboard is Should, as LED-11 and LED-12 are | G
         +UI-12 |                                                        
      33 +| The front end stack is left to the owner of ADR 16. The sessi
         +on's idle time is a setting of `application-api` | (design) |  
      34 +| One origin with `/api` forwarded, a session cookie with an an
         +ti-forgery token, Corrections through the preview, and text-onl
         +y rendering | GUI-02, GUI-06, GUI-15 |                         
      35 +                                                               
      36  ## Capabilities
      37 
      38  ### New Capabilities
      39 
      22 -- `web-gui` (GUI): the Reviewer's web interface: login, Review 
         -Queue, review screen, Reviewer actions, Monthly Dashboard and u
         -pload.                                                         
      40 +- `web-gui` (GUI): the Reviewer's web interface: login, Review 
         +Queue, review screen, Reviewer actions, Monthly Dashboard, uplo
         +ad with notifications, and parity with the CLI.                
      41 
      42  ### Modified Capabilities
      43 
      26 -None. `openspec/specs/` is still empty: the core-flow change is
         - not archived. The requirements here cite core-flow IDs (REV, L
         -ED, ING) and do not change them. One gap in core-flow is listed
         - below.                                                        
      44 +None. `openspec/specs/` is still empty: the core-flow change is
         + not archived. The requirements here cite core-flow IDs (REV, L
         +ED, ING) and do not change them. REV-06 in the core-flow change
         + does not yet require a Rejection Reason, which ADR 5 point 6 d
         +ecided; Roni owns that change and adds it there (task 1.2).    
      45 
      46  ### Requirement IDs, types and priorities
      47 
      30 -As in the core-flow proposal: a stable ID with the prefix `GUI`
         -, a type and a MoSCoW priority on every requirement. A requirem
         -ent for a part of the GUI that the brief names is Must, even wh
         -en the core requirement behind it is Should.                   
      48 +As in the core-flow proposal: a stable ID with the prefix `GUI`
         +, a type and a MoSCoW priority on every requirement.           
      49 
      32 -## Decisions taken in this change                              
      33 -                                                               
      34 -- **Side by side, without regions on the image** (Roni, 2026-12
         --28). The Extractor interface ([ADR 17](../../../docs/adr/0017-
         -shared-extractor-interface.md)) returns no position of a Field 
         -in the image, so the GUI cannot draw a box around it. The GUI s
         -hows the image next to the Fields. Selecting a Field highlights
         - its entry and the Rule Results that use it (GUI-04). [design.m
         -d](design.md) gives the alternatives and the condition for addi
         -ng positions.                                                  
      35 -- **A rejection needs a Rejection Reason** in the GUI (GUI-08),
         - as ADR 5 point 6 decided. REV-06 in the core-flow change does 
         -not require it yet. Roni owns that change and adds it there (ta
         -sk 1.2).                                                       
      36 -                                                               
      50  ## User stories
      51 
      52  The Reviewer stories of the core-flow proposal are carried out
          in the GUI:
     ...
      62  | US-R7 Apply an Agent's Proposed Correction | GUI-09 |
      63  | US-M1 An Agent tries to decide a Receipt | GUI-01, GUI-02 |
      64 
      52 -GUI-14 to GUI-16 belong to no story: upload is shared with the 
         -CLI, and the last two constrain how the GUI is built.          
      65 +GUI-14, GUI-17 and GUI-18 follow from the CLI decisions rather 
         +than from a story; GUI-15 and GUI-16 constrain how the GUI is b
         +uilt.                                                          
      66 
      67  ## Glossary
      68 
      56 -- **Monthly Dashboard** (new, proposed): the GUI screen with on
         -e month's totals per currency and its Undated postings. The bri
         -ef names it; the glossary has no entry. Roni owns the glossary 
         -and adds it in the PR of this change.                          
      69 +Roni owns the glossary and makes these changes in the PR of thi
         +s change:                                                      
      70 
      71 +- **Monthly Dashboard** (new): the GUI screen with one month's 
         +totals per currency and its Undated postings. The brief names i
         +t.                                                             
      72 +- **Rejection Reason** (change): its code name becomes the clos
         +ed list `not_a_receipt`, `unreadable_image`, `same_receipt_twic
         +e`, `other`, and the note that REV-06 does not ask for it is re
         +moved once task 1.2 is done.                                   
      73 +                                                               
      74  ## Out of scope
      75 
      76  - Creating, changing and removing user accounts, and password r
          eset (ADR 5, open point). How accounts are created is left to `
          application-api`.
      77  - SSO, several organisations, roles other than Reviewer (ADR 5)
          .
      78  - Any Agent use of the GUI. Agents use the CLI and MCP.
      63 -- Bulk confirmation (REV-08), assignment of Receipts to a Revie
         -wer, AI-suggested Corrections.                                 
      64 -- Drawing Field positions on the image (see the decision above)
         -.                                                              
      79 +- Bulk confirmation (REV-08), assignment of Receipts to a Revie
         +wer, AI-suggested Corrections, dismissing a Proposed Correction
         +.                                                              
      80 +- Drawing Field positions on the image (see Decisions).        
      81 +- Notifications for uploads made through the CLI, and channels 
         +other than the GUI and email.                                  
      82  - Charts beyond the monthly totals, and mobile layouts.
      83 
      84  ## Impact
      85 
      86  - **Code:** a new web front end, a separate deployable unit in
          `build/compose.yaml`. Its stack is chosen in ADR 16 first (task
           1.1).
      70 -- **Depends on:** `application-api`: Reviewer login and session
         -, the check of the Reviewer on every request (ADR 5 point 4), a
         -nd the endpoints for the queue, a Receipt, Corrections, confirm
         -, reject, Proposed Corrections, monthly totals and export.     
      87 +- **Depends on:** `application-api`: Reviewer login and session
         +, the check of the Reviewer on every request (ADR 5 point 4), t
         +he endpoints for the queue, a Receipt, previews, Corrections, c
         +onfirm, reject, Proposed Corrections, monthly totals, export an
         +d upload, the lookup by image hash, and notifications with an e
         +mail setting per account.                                      
      88  - **Core-flow change:** REV-06 gets the Rejection Reason (task
          1.2).
      72 -- **Documents:** the Monthly Dashboard glossary entry; claims f
         -or GUI-01 to GUI-16 in `docs/verifiability.md` (Aviel); the cor
         -e-flow proposal's "Left for later changes" now points here.    
      89 +- **Documents:** the glossary changes above; claims for GUI-01 
         +to GUI-18 in `docs/verifiability.md` (Aviel); the core-flow pro
         +posal's "Left for later changes" points here.                  
      90  - **Feedback:** F3 of M1 (#20).

● Now the web-gui spec. I'll replace the changed requirement blocks whole, and
  add GUI-17 (parity) and GUI-18 (notifications).

  Ran 1 shell command (ctrl+o to expand)

● The spec validates. Now the web-gui Purpose line and the design.

  Ran 1 shell command (ctrl+o to expand)

● Write(openspec\changes\web-gui\design.md)
  ⎿  Added 60 lines, removed 24 lines
       2 
       3  ## Context
       4 
       5 -See [proposal.md](proposal.md) for why. Current state:         
       5 +See [proposal.md](proposal.md) for why, and its Decisions table
         + for what Roni decided on 2026-12-28. Current state:           
       6 
       7  - [ADR 16](../../../docs/adr/0016-technology-stack.md) accepted
           Python for the core and the AI component; the web front end is
           an open point. The repository has an empty pnpm workspace (`pa
          ckage.json`, `pnpm-workspace.yaml`) and no front end code. `bui
          ld/compose.yaml` has no services.
       8  - [ADR 5](../../../docs/adr/0005-reviewer-authorization.md) dec
          ides individual Reviewer accounts, Reviewer actions only in the
           GUI, a login session being enough, and the check of the Review
          er in the application layer on every request. It lists three li
          mits: an Agent with a Reviewer's login, with database access, o
          r controlling a browser where a Reviewer is logged in.
       9 +- The [cli](../cli/proposal.md) change makes the CLI an Agent i
         +nterface only, on condition that the GUI offers every function 
         +of the CLI.                                                    
      10  - The Extractor interface ([ADR 17](../../../docs/adr/0017-shar
          ed-extractor-interface.md)) returns Fields with their printed t
          ext and state, but no position in the image.
      11  - REV-09 already gives a preview of a Proposed Correction witho
          ut storing it. The GUI uses the same preview for a Reviewer's o
          wn changes.
      12 
     ...
      15  **Goals:**
      16  - Every rule about who may decide stays in the application laye
          r. The GUI shows and asks; it is not the protection (ADR 5 poin
          t 4).
      17  - A Reviewer can decide a Receipt from one screen, without anot
          her tool.
      18 +- A person never needs the CLI.                                
      19  - Receipt text and Agent text can never act in the browser.
      20 
      21  **Non-Goals:**
      20 -- Choosing the front end framework. This design proposes one fo
         -r ADR 16; its owner decides (task 1.1).                        
      21 -- The application API's endpoints and session store (`applicati
         -on-api`). This design names what the GUI needs from them.      
      22 -- Live updates of the Review Queue while it is open. The screen
         - loads the current state when it is opened or after an action. 
      22 +- Choosing the front end framework. The owner of ADR 16 decides
         + it, together with the CLI's language (task 1.1).              
      23 +- The application API's endpoints, session store and session id
         +le time (`application-api`; the idle time is a setting there). 
         +This design names what the GUI needs from it.                  
      24 +- Live updates of the Review Queue while it is open. The screen
         + loads the current state when it is opened or after an action. 
         +Notifications of decisions (GUI-18) are the one exception.     
      25 
      26  ## Decisions
      27 
      28 +### Parity with the CLI                                        
      29 +                                                               
      30 +The CLI is an Agent interface only because the GUI offers each 
         +of its functions (GUI-17, CLI-14). Options that change only the
         + output, such as `--json`, need no equivalent.                 
      31 +                                                               
      32 +| CLI command or option | Change | GUI equivalent |            
      33 +| --- | --- | --- |                                            
      34 +| `receipts ingest <files>` | `cli` | Upload of several images 
         +(GUI-14) |                                                     
      35 +| `receipts ingest <folder>` | `cli` | Upload of a folder (GUI-
         +14) |                                                          
      36 +| `existing` outcome (hash lookup) | `cli` | "Already uploaded 
         +as R-…" (GUI-14) |                                             
      37 +| `receipts ingest --wait` | `cli` | Notifications of decisions
         +, in the GUI and optionally by email (GUI-18) |                
      38 +| `receipts review list` | `cli` | Review Queue screen (GUI-03)
         + |                                                             
      39 +| `receipts review list --reason` | `cli` | Filter by review re
         +ason (GUI-03) |                                                
      40 +| `ledger export --month --format csv` | `cli` | Export from th
         +e Monthly Dashboard (GUI-13) |                                 
      41 +| `ledger export --position` | `cli` | Export again at an earli
         +er Ledger Position (GUI-13) |                                  
      42 +| Read a Receipt | `agent-tools` | Review screen (GUI-04, GUI-0
         +5) |                                                           
      43 +| Proposed Correction with preview | `agent-tools` | Preview of
         + a change before the Correction (GUI-06); a Reviewer applies di
         +rectly |                                                       
      44 +| `query_ledger` | `agent-tools` | Monthly Dashboard and its Un
         +dated list (GUI-12). Any query beyond monthly totals needs a GU
         +I equivalent in `agent-tools` |                                
      45 +| `post_to_ledger` | `agent-tools` | The Posting Policy runs af
         +ter upload without anyone asking; a Reviewer posts a Receipt th
         +at Needs Review by confirming it (GUI-07) |                    
      46 +                                                               
      47 +The `agent-tools` rows follow the scope in the core-flow propos
         +al. When Tevel writes that change, each of its commands is chec
         +ked against this table.                                        
      48 +                                                               
      49 +**Condition for switching:** if a CLI function has no GUI equiv
         +alent and cannot get one, the decision that the CLI is an Agent
         + interface only is reopened (proposal of `cli`).               
      50 +                                                               
      51  ### One origin for the GUI and the API
      52 
      53  The browser loads the GUI and sends every API request to the sa
          me origin: the GUI unit serves the pages and forwards `/api/*`
          to the application API. The application API is not exposed to t
          he browser on another origin.
     ...
      56 
      57  ### Session and protection against requests from other sites
      58 
      34 -Login goes to the application API, which creates a server-side 
         -session and sets a cookie that is `HttpOnly`, `Secure` and `Sam
         -eSite=Strict`. Each session also has an anti-forgery token, whi
         -ch the GUI sends in a header with every Reviewer action. The ap
         -plication API refuses a Reviewer action with a missing or wrong
         - token, or with an `Origin` header that is not the GUI's (GUI-0
         -2). Logout deletes the session on the server (GUI-01).         
      59 +Login goes to the application API, which creates a server-side 
         +session and sets a cookie that is `HttpOnly`, `Secure` and `Sam
         +eSite=Strict`. Each session also has an anti-forgery token, whi
         +ch the GUI sends in a header with every Reviewer action. The ap
         +plication API refuses a Reviewer action with a missing or wrong
         + token, or with an `Origin` header that is not the GUI's (GUI-0
         +2). Logout deletes the session on the server (GUI-01). How long
         + an idle session lasts is a setting of `application-api`.      
      60 
      61  GUI-02 is about other sites in the same browser. It does not pr
          otect against ADR 5's three limits, and does not try to: an Age
          nt that controls the Reviewer's browser sends requests from the
           GUI's own pages.
      62 
      38 -**Alternative:** a bearer token kept in browser storage. Reject
         -ed: any script on the page can read it, so one injected script 
         -would take the session. **Alternative:** the cookie alone with 
         -`SameSite=Strict`. Rejected as the only protection: it depends 
         -on browser behaviour, so the anti-forgery token is a second, se
         -rver-checked layer.                                            
      63 +**Alternative:** a bearer token kept in browser storage. Reject
         +ed: any script on the page can read it, so one injected script 
         +would take the session. **Alternative:** the cookie alone with 
         +`SameSite=Strict`. Rejected as the only protection: it depends 
         +on browser behaviour, so the anti-forgery token is a second, se
         +rver-checked layer. **Alternative for the idle time:** a fixed 
         +30 minutes or 8 hours in the specs. Rejected by Roni: it is a s
         +etting, not a behaviour.                                       
      64 
      65  ### Side by side, without regions on the image
      66 
      42 -The review screen has two panes: the image, which can be zoomed
         - and moved, and the Fields grouped as on a receipt (header, Lin
         -e Items, subtotal, Other Charges, total), with the Rule Results
         - and review reasons. Selecting a Field highlights it and each R
         -ule Result that uses it. The mapping from a Field to the rules 
         -that use it follows the ADR 2 rules: quantity and unit price → 
         -Line Rule; a line amount → Line Rule and Subtotal Rule; the sub
         -total → Subtotal Rule and Total Rule; tax, service, Other Charg
         -es and the total → Total Rule. The system returns it with the R
         -ule Results, so the GUI does not hard-code it.                 
      67 +The review screen has two panes: the image, which can be zoomed
         + and moved, and the Fields grouped as on a receipt (header, Lin
         +e Items, subtotal, Other Charges, total), with the Rule Results
         + and review reasons. Selecting a Field highlights it and each R
         +ule Result that uses it. Which Fields a rule uses follows the A
         +DR 2 rules: quantity and unit price → Line Rule; a line amount 
         +→ Line Rule and Subtotal Rule; the subtotal → Subtotal Rule and
         + Total Rule; tax, service, Other Charges and the total → Total 
         +Rule. The system returns this with the Rule Results, so the GUI
         + does not hard-code it.                                        
      68 
      44 -**Alternative:** require Field positions and draw a box on the 
         -image. Rejected for now: ADR 17 would need a position for every
         - Field, the VLM prompt and the Baseline would change, and the p
         -ositions would need their own evaluation, since CORD v2 labels 
         -have them but the Extractor does not use them. **Alternative:**
         - draw a box when an Extraction gives a position. Rejected for n
         -ow: no extractor gives one, so it would be untested code.      
      69 +**Alternative:** require Field positions and draw a box on the 
         +image. Rejected by Roni: ADR 17 would need a position for every
         + Field, the VLM prompt and the Baseline would change, and the p
         +ositions would need their own evaluation. **Alternative:** draw
         + a box when an Extraction gives a position. Rejected: no extrac
         +tor gives one, so it would be untested code.                   
      70 
      71  **Condition for switching:** add optional positions to ADR 17 (
          its owner decides) when the GUI's own timing shows that Receipt
          s with many Line Items take a Reviewer more than twice as long
          per Receipt as the rest, or when Reviewers record in the improv
          ement log that they could not find a Field on the image.
      72 
     ...
       78 
       79  **Alternative:** parse and validate in the browser for a faste
           r answer. Rejected: two implementations of normalisation would
            drift, and the deterministic rules belong to the core (AGENTS
           .md).
       80 
       56 -### Confirming a Receipt whose rules do not pass              
       81 +### Confirming by entering the total                          
       82 
       58 -The confirm action is available when the Receipt has a total a
          -nd an Expense Category (LED-07). If a rule gives `fail` or `un
          -checkable`, the GUI lists those Rule Results and asks the Revi
          -ewer to confirm a second time (GUI-07). The system stores the 
          -failed rules with the confirmation (REV-05).                  
       83 +The confirm action is available when the Receipt has a total a
          +nd an Expense Category (LED-07). When the Total Rule gives `pa
          +ss` and no rule gives `fail` or `uncheckable`, one action conf
          +irms. Otherwise the arithmetic does not back the total, so the
          + GUI lists the Rule Results that are not `pass` and asks the R
          +eviewer to type the total, the one value that every posting re
          +cords. The GUI normalises the typed text through the preview a
          +nd sends the confirmation only when it equals the Receipt's to
          +tal; otherwise it says that the totals differ and sends nothin
          +g (GUI-07). The system stores the failed rules with the confir
          +mation (REV-05).                                              
       84 
       60 -**Alternative:** no confirmation until every rule passes. Reje
          -cted: REV-05 allows it, and a correct receipt can fail exact c
          -omparison, such as the 2 of 100 CORD `dev` receipts that round
          - without a rounding line.                                     
       85 +**Alternative:** ask the Reviewer to confirm a second time. Re
          +jected by Roni: a second click can be made without reading; ty
          +ping the total makes the Reviewer look at the receipt. **Alter
          +native:** require a written reason for confirming anyway. Reje
          +cted: it adds text to review without checking the value that i
          +s posted. **Alternative:** no confirmation until every rule pa
          +sses. Rejected: REV-05 allows it, and a correct receipt can fa
          +il exact comparison, such as the 2 of 100 CORD `dev` receipts 
          +that round without a rounding line.                           
       86 
       87 +### Rejection Reasons                                         
       88 +                                                              
       89 +The GUI offers the four codes of GUI-08 and a text box; `other
          +` requires the text. `same_receipt_twice` is for ADR 15's case
          +: two photos of one paper receipt are two Receipts, and the Re
          +viewer rejects one. The codes let the improvement log count re
          +jections by cause.                                            
       90 +                                                              
       91 +**Alternative:** free text only. Rejected by Roni: rejections 
          +could not be counted by cause. **Alternative:** a fifth code f
          +or a personal purchase. Rejected by Roni: it goes under `other
          +` with text.                                                  
       92 +                                                              
       93 +### Proposed Corrections are not dismissed                    
       94 +                                                              
       95 +A Proposed Correction stays on the review screen until the Rec
          +eipt is confirmed or rejected. A Reviewer who disagrees does n
          +ot apply it (GUI-09).                                         
       96 +                                                              
       97 +**Alternative:** a dismiss action that keeps the proposal in t
          +he history. Rejected by Roni: it needs a new state of a Propos
          +ed Correction and a REV-09 change, and a Receipt rarely has ma
          +ny proposals.                                                 
       98 +                                                              
       99 +### Upload and notifications                                  
      100 +                                                              
      101 +The upload screen accepts several files or one folder. As in t
          +he CLI, it takes only `.jpg`, `.jpeg` and `.png` files directl
          +y in the folder, shows other files as skipped, computes the SH
          +A-256 of each image in the browser and asks the API for an exi
          +sting Receipt with that hash before uploading (GUI-14).       
      102 +                                                              
      103 +After the upload, the Reviewer can leave the screen. The appli
          +cation API records a notification for the Reviewer when each R
          +eceipt they uploaded leaves `received`. The GUI asks for new n
          +otifications every few seconds on any screen and shows them gr
          +ouped by upload; the upload screen lists every Receipt of the 
          +Reviewer's recent uploads with its Receipt Status (GUI-18). In
          + their account settings, a Reviewer can turn on email: one ema
          +il per upload, sent when its last Receipt leaves `received`, w
          +ith the count per Receipt Status and a link to the GUI. Email 
          +is off until the Reviewer turns it on. The email holds no rece
          +ipt text, because that text is untrusted and can hold personal
          + data.                                                        
      104 +                                                              
      105 +**Alternative:** notifications in the GUI only. Rejected by Ro
          +ni: a Reviewer who uploads a large folder and leaves should be
          + able to choose email. **Alternative:** always upload and let 
          +the server make Duplicates. Rejected by Roni: it would differ 
          +from the CLI, and a repeated folder upload would fill the Revi
          +ew Queue.                                                     
      106 +                                                              
      107  ### Explaining review reasons
      108 
      109  The GUI has one table of explanations, keyed by review reason
           code, in the order of the glossary's Needs Review entry. A tes
           t fails if a code of that list has no explanation. An unknown
           code is shown as the code itself, so a new reason is never hid
           den.
     ...
      116 
      117  All receipt and Agent text is inserted as text, using the fram
           ework's default escaping. Raw HTML insertion is not allowed in
            the GUI code, and a lint rule or test fails on it. Links are
           made only from `receipt_id`s that the system returns, never fr
           om text. A Content Security Policy that allows no inline scrip
           t is a second layer (GUI-15).
      118 
       74 -### Proposed stack for ADR 16                                 
       75 -                                                              
       76 -TypeScript with Next.js, in the existing pnpm workspace as `cl
          -ients/web`, with end-to-end tests in a headless browser. Reaso
          -ns: the team's position is to follow the brief's Python and Ne
          -xt.js stack, and a deviation needs an ADR ([m1-shared-context.
          -md](../../../docs/adr/m1-shared-context.md), question 16), and
          - the pnpm workspace is already in the repository. The GUI call
          -s only the API, so the framework can be changed without changi
          -ng any requirement here.                                      
       77 -                                                              
       78 -**Alternative:** server-rendered pages from the Python API, wi
          -th no JavaScript framework. Simpler to deploy, but the side-by
          --side screen with zoom and Field selection needs client-side c
          -ode anyway, and the GUI would then not be a separate deployabl
          -e unit (GUI-16).                                              
       79 -                                                              
      119  ## Risks / Trade-offs
      120 
      121  - **The front end stack is not decided** → Tasks after group 1
            wait for ADR 16. The requirements and the API contract do not
            depend on the framework.
       83 -- **An Agent controlling a logged-in browser can confirm** → A
          -DR 5 limit 3, accepted by the group. The history records the R
          -eviewer's account, so the action is attributed to the person w
          -hose session was used.                                        
      122 +- **A CLI function has no GUI equivalent** → GUI-17 and the pa
          +rity table; the `agent-tools` rows are checked when that chang
          +e is written.                                                 
      123 +- **An Agent controlling a logged-in browser can confirm** → A
          +DR 5 limit 3, accepted by the group. The history records the R
          +eviewer's account, so the action is attributed to the person w
          +hose session was used. Typing the total does not stop such an 
          +Agent, because it can read the total from the screen.         
      124  - **Without regions on the image, a Reviewer looks for each Fi
           eld** → Field selection highlights the rules, the image can be
            zoomed, and the switching condition above says when to add po
           sitions.
       85 -- **A session stays valid while the browser is open** → ADR 5 
          -accepted that a login is enough. The session lifetime is a set
          -ting of `application-api`.                                    
      125 +- **Email can reach the wrong person or be read by others** → 
          +It is off by default, goes only to the Reviewer's own account 
          +address, and holds counts and a link, no receipt text.        
      126 +- **A session stays valid while the browser is open** → ADR 5 
          +accepted that a login is enough. The idle time is a setting of
          + `application-api`.                                           
      127  - **Script in receipt text** → Escaping by default, no raw HTM
           L, and a Content Security Policy (GUI-15).
      128  - **The preview and the Correction are two requests** → If the
            Receipt changes in between, the Correction is refused as outd
           ated (LED-16) and the GUI reloads (GUI-11).
      129 
      130  ## Migration Plan
      131 
      132  None. There is no existing GUI.
       92 -                                                              
       93 -## Open Questions                                             
       94 -                                                              
       95 -- Whether a Reviewer can dismiss a Proposed Correction without
          - applying it. The glossary has no term for it, and it can be a
          -dded later without changing these requirements.               
       96 -- The idle time after which a session ends. It is a setting, n
          -ot a requirement.                                             

● Write(openspec\changes\web-gui\tasks.md)
  ⎿  Added 17 lines, removed 15 lines
       4 
       5  ## 1. Decisions and documents
       6 
       7 -- [ ] 1.1 Decide the web front end in ADR 16, with the proposal
         - in [design.md](design.md) ("Proposed stack for ADR 16"), its a
         -lternatives and the condition for switching; verify ADR 16 reco
         -rds it as Accepted and its open point is closed                
       8 -- [ ] 1.2 Add the Rejection Reason to REV-06 in the core-flow c
         -hange (ADR 5 point 6), and remove the note about it from the gl
         -ossary's Rejection Reason entry; verify `openspec validate rece
         -iptlens-core-flow --strict` passes and REV-06 has a scenario fo
         -r a missing reason                                             
       9 -- [ ] 1.3 Add the glossary entry Monthly Dashboard; verify it h
         -as a status, a code name (`TBD` allowed) and a source          
      10 -- [ ] 1.4 List what the GUI needs in the `application-api` chan
         -ge: Reviewer login, logout and session with an anti-forgery tok
         -en, the `Origin` check, the Review Queue, a Receipt with the Fi
         -elds each Rule Result uses, preview of a change with its Ledger
         - effect, Correction, confirm, reject with reason, Proposed Corr
         -ections, monthly totals, export and upload; verify each is a re
         -quirement there with an ID                                     
      11 -- [ ] 1.5 Ask Aviel to add claims for GUI-01 to GUI-16 to `docs
         -/verifiability.md`; verify each ID appears there with a verific
         -ation method                                                   
       7 +- [ ] 1.1 Ask the owner of ADR 16 to decide the web front end a
         +nd the CLI's language, with alternatives and a condition for sw
         +itching; verify ADR 16 records them as Accepted and its open po
         +int is closed                                                  
       8 +- [ ] 1.2 Add the Rejection Reason to REV-06 in the core-flow c
         +hange: required, one of `not_a_receipt`, `unreadable_image`, `s
         +ame_receipt_twice` and `other`, with text that `other` requires
         + (ADR 5 point 6); verify `openspec validate receiptlens-core-fl
         +ow --strict` passes and REV-06 has scenarios for a missing reas
         +on and for `other` without text                                
       9 +- [ ] 1.3 Add the glossary entry Monthly Dashboard, and give th
         +e Rejection Reason entry its code list; verify both have a stat
         +us, a code name and a source, and the note that REV-06 does not
         + ask for the reason is gone                                    
      10 +- [ ] 1.4 List what the GUI needs in the `application-api` chan
         +ge: Reviewer login, logout and session with an anti-forgery tok
         +en, the `Origin` check, the session idle time as a setting, the
         + Review Queue with a reason filter, a Receipt with the Fields e
         +ach Rule Result uses, preview of a change with its Ledger effec
         +t, Correction, confirm, reject with a Rejection Reason, Propose
         +d Corrections, monthly totals, export at a Ledger Position, upl
         +oad, lookup by image hash, notifications per Reviewer and the e
         +mail setting per account; verify each is a requirement there wi
         +th an ID                                                       
      11 +- [ ] 1.5 Ask Aviel to add claims for GUI-01 to GUI-18 to `docs
         +/verifiability.md`; verify each ID appears there with a verific
         +ation method                                                   
      12 
      13  ## 2. Unit, login and safety
      14 
     ...
      19 
      20  ## 3. Review Queue and review screen
      21 
      22 -- [ ] 3.1 Implement the Review Queue screen with the explanatio
         -n table of review reasons; verify tests for oldest-first order,
         - all reasons with explanations, `unsupported_currency`, an unkn
         -own code shown as itself, and that a test fails when a glossary
         - review reason has no explanation (GUI-03)                     
      22 +- [ ] 3.1 Implement the Review Queue screen with the filter by 
         +review reason and the explanation table; verify tests for oldes
         +t-first order, all reasons with explanations, `unsupported_curr
         +ency`, the filter, an unknown code shown as itself, and that a 
         +test fails when a glossary review reason has no explanation (GU
         +I-03)                                                          
      23  - [ ] 3.2 Implement the review screen with the zoomable image,
          the Fields, Rule Results, repair changes, Proposed Corrections
          and Field selection; verify tests for side by side, a selected
          subtotal highlighting the Subtotal Rule and Total Rule, a repai
          red value, and a deleted image (GUI-04)
      24  - [ ] 3.3 Show the Field states by their glossary names; verify
           a Receipt with a Not Printed tax and an Unreadable line amount
           shows neither as `0` (GUI-05)
      25 
      26  ## 4. Reviewer actions
      27 
      28  - [ ] 4.1 Implement a Correction through the preview; verify te
          sts for a Correction that makes the Total Rule pass without pos
          ting, text that is not an Amount (nothing stored), and an undo
          that stores a second Correction (GUI-06)
      29 -- [ ] 4.2 Implement confirmation with the second confirmation f
         -or failing rules and no bulk selection; verify tests for all ru
         -les passing, a failing Line Rule, a missing total or Expense Ca
         -tegory, and the Review Queue having no multi-select (GUI-07)   
      30 -- [ ] 4.3 Implement rejection with a required Rejection Reason;
         - verify tests for an empty reason (nothing sent) and a rejectio
         -n whose reason appears in the history (GUI-08)                 
      31 -- [ ] 4.4 Implement preview and apply of a Proposed Correction;
         - verify the preview stores nothing, and applying stores a Corre
         -ction that names the Reviewer and the proposal without posting 
         -the Receipt (GUI-09)                                           
      29 +- [ ] 4.2 Implement confirmation, with the entered total when t
         +he arithmetic does not back it, and no bulk selection; verify t
         +ests for one-action confirmation when the rules pass, a failing
         + Line Rule confirmed only after entering the right total, a wro
         +ng total (nothing sent), a missing total or Expense Category, a
         +nd no multi-select in the Review Queue (GUI-07)                
      30 +- [ ] 4.3 Implement rejection with the Rejection Reason list; v
         +erify tests for no reason, `other` without text (nothing sent),
         + `not_a_receipt`, and `same_receipt_twice` with text in the his
         +tory (GUI-08)                                                  
      31 +- [ ] 4.4 Implement preview and apply of a Proposed Correction;
         + verify the preview stores nothing, applying stores a Correctio
         +n that names the Reviewer and the proposal without posting the 
         +Receipt, and an unapplied proposal is still listed later with n
         +o remove action (GUI-09)                                       
      32  - [ ] 4.5 Implement the Ledger effect message for a posted Rece
          ipt; verify the 100 ILS to 110 ILS example announces a reversal
           and a new posting, and a Merchant-only Correction announces no
          ne (GUI-10)
      33  - [ ] 4.6 Handle an outdated view; verify the two-Reviewer test
           (second sees `posted`, rejection not stored) and the double-cl
          ick test (one posting) (GUI-11)
      34 
      35 -## 5. Monthly Dashboard and upload                             
      35 +## 5. Monthly Dashboard, upload and notifications              
      36 
      37  - [ ] 5.1 Implement the Monthly Dashboard; verify tests for sep
          arate IDR and ILS totals and for the Undated count, total and l
          ist, with a link that opens each Receipt (GUI-12)
      38 -- [ ] 5.2 Implement the export download with its Ledger Positio
         -n; verify the downloaded file equals the system's export for th
         -e month (GUI-13)                                               
      39 -- [ ] 5.3 Implement upload of several images; verify tests for 
         -a new image, a Duplicate with a link to the original, and a PDF
         - that shows the system's error (GUI-14)                        
      40 -- [ ] 5.4 Document how to start the GUI, create a Reviewer acco
         -unt and log in, in the README; verify the steps work as written
         - on a fresh `docker compose up`                                
      38 +- [ ] 5.2 Implement the export download with its Ledger Positio
         +n, and the export at an earlier Ledger Position; verify the dow
         +nloaded file equals the system's export for the month, and the 
         +export at position 1204 is byte-for-byte the same after a later
         + Correction (GUI-13)                                           
      39 +- [ ] 5.3 Implement upload of several files and of a folder, wi
         +th the hash lookup in the browser; verify tests for a folder wi
         +th a text file and a subfolder, an image already uploaded (noth
         +ing created), a Duplicate made by the server, and a PDF that sh
         +ows the system's error (GUI-14)                                
      40 +- [ ] 5.4 Implement notifications of decisions and the email se
         +tting; verify tests for a notification on another screen, notif
         +ications shown after logging in again, one email per upload wit
         +h counts and no receipt text when email is on, and no email whe
         +n it is off (GUI-18)                                           
      41 +- [ ] 5.5 Document how to start the GUI, create a Reviewer acco
         +unt, log in and turn on email, in the README; verify the steps 
         +work as written on a fresh `docker compose up`                 
      42 
      42 -## 6. Integration                                              
      43 +## 6. Parity and integration                                   
      44 
      44 -- [ ] 6.1 With the core, the worker and the API running, upload
         - one CORD `dev` Receipt that Needs Review, correct it, confirm 
         -it, then correct its total once posted and export the month; ve
         -rify the Receipt's history shows each Correction with the Revie
         -wer's account, the confirmation, the reversal and the new posti
         -ng, and the export's Ledger Position reproduces it (GUI-06, GUI
         --07, GUI-10, GUI-13)                                           
      45 +- [ ] 6.1 Add a test that compares the CLI's command list with 
         +the parity table in [design.md](design.md#parity-with-the-cli);
         + verify it fails when a CLI command that reads or changes Recei
         +ptLens is missing from the table, and when a GUI equivalent nam
         +ed in the table has no end-to-end test (GUI-17)                
      46 +- [ ] 6.2 With the core, the worker and the API running, upload
         + a folder of CORD `dev` images from the GUI, wait for the notif
         +ication, correct and confirm one Receipt that Needs Review by e
         +ntering its total, correct its total once posted, and export th
         +e month; verify the Receipt's history shows each Correction wit
         +h the Reviewer's account, the confirmation, the reversal and th
         +e new posting, and the export's Ledger Position reproduces it (
         +GUI-06, GUI-07, GUI-10, GUI-13, GUI-14, GUI-18)                
      47 
      48  ## Workflow follow-up
      49 

● Both changes are rewritten. I'll validate all three changes, then search for
  leftovers from the earlier version and for glossary Avoid words.

  Ran 1 shell command (ctrl+o to expand)

● Everything validates, so I'm adding today's journal entry now, as AGENTS.md
  requires for every session, and leaving the start and end times as TODO.
  · summary

  Ran 2 shell commands (ctrl+o to expand)

● I rewrote both changes with your answers, and they now say "decided by Roni,
  2026-12-28" with the alternatives you turned down. All three changes pass
  openspec validate --strict, and no links are broken. Nothing is committed or
  pushed yet.

  cli now has 14 requirements:
  - Agent interface only. The CLI is for Agents, on your condition: everything
    it can do must also be possible in the GUI. CLI-14 forbids adding a command
    without a GUI equivalent; if one ever lacks it, the decision is reopened.
  - receipts ingest:
    - It always skips an image whose hash is already uploaded.
    - It takes a folder: only the JPEG and PNG files directly in it, no
      subfolders.
    - With --wait it waits for the decisions, up to 300 seconds by default
      (--timeout changes it). A Receipt still received at the limit means exit
      code 4.
  - Other choices:
    - --reason is in; a month filter is out.
    - Exit codes 0–5, schema_version and the token source stay as written.
    - The CLI's language and folder are left to the owner of ADR 16.
  - CLI split. It stays an Open decision for Tevel, due 2026-12-30. The proposal
    states your position, and the journal entry asks Tevel to answer in the PR.

  web-gui now has 18 requirements:
  - Confirming: when the arithmetic doesn't back the total, the Reviewer types
    the total. The confirmation is sent only if it matches.
  - Rejecting: a Rejection Reason from not_a_receipt, unreadable_image,
    same_receipt_twice or other; other requires text.
  - Proposed Corrections: they can't be dismissed and stay listed until the
    Receipt is confirmed or rejected.
  - Upload: now Must. It takes several images or a folder and skips
    already-uploaded images, the same as the CLI.
  - Decision notifications (GUI-18): this is the GUI's version of --wait. They
    always show in the GUI, and each Reviewer can choose email as well.
  - Parity (GUI-17): the design has a table matching every CLI command (Tevel's
    Agent commands included) to its GUI equivalent.
  - Monthly Dashboard: Should.
  - Left to others: the front end stack goes to the owner of ADR 16; the session
    idle time is a setting in application-api.
  - Highlighting: fields shown side by side with the image, no boxes, as decided
    earlier.

  Journal. I added today's entry in docs/journal.md. It records each decision,
  every place you overruled my proposal with your reason, and the request to
  Tevel. Its start/end times and the session export link are marked TODO for
  you.

  Three details I chose myself, not you. Tell me if you want them changed:
  - Email notifications are off until a Reviewer turns them on.
  - An email holds only counts per status and a link, never receipt text,
    because that text is untrusted and can hold personal data.
  - The CLI checks statuses every 2 seconds during --wait.

  Still open, as tasks in the changes:
  - The glossary entries: Agent Token, Monthly Dashboard, and the Rejection
    Reason codes.
  - Adding the Rejection Reason to REV-06 in the core-flow change.
  - Reviewing #21's spec changes that are marked "pending Roni's review".

  Do you want me to commit the merge, the two new changes and the journal entry
  on m1_feedback_fixes, push the branch, and open the PR to main that asks Tevel
  to answer on the CLI split?

> in decisions.md writen are the teams decisions on ADR14 and 15.
  close them as recorderd there

● I'll find decisions.md and read what the team decided on ADR 14 and ADR 15.

  Ran 1 shell command (ctrl+o to expand)

● There's no decisions.md in the working tree, and git history only has the old
  m1-decisions.md. I'll check the other branches and the folders around the
  project.

  Ran 1 shell command (ctrl+o to expand)

● Only two other course projects (w1-lab and w3-lab) have decisions.md files.
  I'm checking whether either mentions ReceiptLens or ADR 14/15, then reading
  the current ADR 14 and 15 files. · summary

  Ran 1 shell command (ctrl+o to expand)

● Neither of those files is about ReceiptLens. I'll also search every branch for
  a recorded team decision on ADR 14 or 15, in case it's on a branch I haven't
  merged.

  Ran 1 shell command (ctrl+o to expand)

● I couldn't locate the team's ADR 14 and 15 decisions: the only matches are
  pending entries in the old m1 decisions file and the ADR files, and the only
  recorded positions are your own from the core-flow session. Before I mark
  anything as a team decision, I need you to tell me where the official record
  lives. · summary

● Answered Claude's questions:
  ⎿  · Where are the team's decisions on ADR 14 (image retention, what is sent
     to a model provider) and ADR 15 (same receipt photographed twice)? I found
     no ReceiptLens decisions.md; the only written positions are in
     openspec/changes/receiptlens-core-flow/design.md, recorded in the journal
     as Roni's decisions of 2026-12-26. → design.md, team agreed

● The team's positions in core-flow's design.md settle both ADRs, so I'm closing
  them from that text. Next I'll find every spot still calling them open and
  check an accepted ADR's format. · summary

  Ran 1 shell command (ctrl+o to expand)

● Two spec markers depend on ADR 14: the ING-10 retention period, and the
  "recorded terms" part of EXT-09. I'll read those blocks, plus the glossary and
  domain-model text on Duplicates and retention.

  Ran 1 shell command (ctrl+o to expand)

● I'll write both ADRs in the same format as accepted ADR 16, since the group
  agreement's date and attendees aren't recorded anywhere, and they'll be marked
  as unknown. · summary

● Write(docs\adr\0014-image-retention-and-privacy.md)
  ⎿  Added 50 lines, removed 6 lines
       1  # ADR 14: Image retention and third-party API privacy
       2 
       3 -*From the M1 decision register, dated 2026-12-02 (proposed by R
         -oni; deciders: whole team). Terms follow [glossary.md](../gloss
         -ary.md). Status words and the numbered conflicts are explained 
         -in [m1-shared-context.md](m1-shared-context.md).*              
       3 +| Field | Value |                                              
       4 +| --- | --- |                                                  
       5 +| Status | Accepted |                                          
       6 +| Date | 2026-12-28 (recorded) |                               
       7 +| Author | Roni Ostrovsky ([#20](https://github.com/tevel-schle
         +z/ReceiptLens/issues/20), M1 feedback F4) |                    
       8 +| Deciders | Roni Ostrovsky proposed it on 2026-12-26 in the co
         +re-flow [design.md](../../openspec/changes/receiptlens-core-flo
         +w/design.md#what-reaches-a-model-provider-and-image-retention-a
         +dr-14), and the group agreed |                                 
       9 +| Approval | Approved by the group. Roni recorded it on 2026-12
         +-28. The date of the group agreement and who was present are no
         +t recorded |                                                   
      10 +| Related | [ADR 9](0009-provider-and-model.md) (provider and m
         +odel), [ADR 15](0015-duplicate-receipts.md), OpenSpec EXT-08, E
         +XT-09, ING-10, REV-02 |                                        
      11 
       5 -**Status:** Pending. Not decided.                              
      12 +Terms follow [glossary.md](../glossary.md). *This ADR started i
         +n the M1 decision register, dated 2026-12-02 (proposed by Roni;
         + deciders: whole team), with the question "Image retention and 
         +third-party API privacy" and no starting suggestion.*          
      13 
       7 -## Question                                                    
      14 +## Context                                                     
      15 
       9 -Image retention and third-party API privacy                    
      16 +- A receipt photo can show personal data, such as a customer na
         +me or the last digits of a card number, and a JPEG can carry me
         +tadata such as a GPS location.                                 
      17 +- Extraction and categorization send data to an external model 
         +provider, which is a third party (ADR 9).                      
      18 +- The Ledger must stay auditable from its stored data, and a Re
         +viewer needs the image to decide a Receipt that Needs Review.  
      19 +- M1 feedback F4 asked for requirements on what is sent to the 
         +model provider, how long images are kept, and any redaction.   
      20 
      11 -## Starting suggestion                                         
      21 +## Decision                                                    
      22 
      13 -None yet                                                       
      23 +1. **What a model request carries** (EXT-08). Only what the cal
         +l needs: the receipt image re-encoded without its metadata, the
         + versioned prompt, and the rule and Field names of a Repair Att
         +empt (REP-06) or the categorizer input (CAT-04). Identifiers (`
         +receipt_id`, content hash), Reviewer or Agent identities, Corre
         +ctions, Ledger data and other Receipts never leave the system. 
         +Re-encoding happens only on the way out: the stored image keeps
         + its uploaded bytes, so the content hash and Duplicate detectio
         +n are unaffected.                                              
      24 +2. **No redaction.** Printed content is sent as it is on the re
         +ceipt. Only the metadata is removed.                           
      25 +3. **Recorded providers only** (EXT-09). Receipt data is sent o
         +nly to a provider and model listed in the table below, with rec
         +orded terms that exclude training on the inputs and state how l
         +ong the provider keeps them. A configuration that names any oth
         +er provider or model is rejected at start-up.                  
      26 +4. **Image retention** (ING-10). The stored image is deleted 90
         + days after the Receipt first reaches `auto_posted`, `posted` o
         +r `rejected`. The period is a setting, and 90 days is its value
         +. A Receipt in the Review Queue keeps its image. The content ha
         +sh, Fields, Extractions, Corrections and Ledger Entries stay, a
         +nd the deletion is recorded with its time. A Reviewer who opens
         + the Receipt sees that the image was deleted and when (REV-02).
      27 +                                                               
      28 +### Recorded providers                                         
      29 +                                                               
      30 +| Provider | Model | Trains on inputs | How long the provider k
         +eeps inputs | Source of the terms | Recorded |                 
      31 +| --- | --- | --- | --- | --- | --- |                          
      32 +| None yet | — | — | — | Waits for ADR 9 | — |                 
      33 +                                                               
      34 +A row is added when ADR 9 chooses a provider and model, with a 
         +link to the terms it cites. Until then EXT-09 lets no model pro
         +vider be configured; the Baseline sends nothing to one.        
      35 +                                                               
      36 +## Alternatives considered                                     
      37 +                                                               
      38 +| Alternative | Why not |                                      
      39 +| --- | --- |                                                  
      40 +| Keep every image as long as its Receipt | A receipt photo can
         + show personal data, and the Ledger does not need the photo onc
         +e the Receipt is decided. |                                    
      41 +| Redact printed personal data before a model call | It needs a
         +n OCR pass before Extraction, it changes what the model reads, 
         +so a mask can hide a Field, and whether it found everything is 
         +hard to verify. |                                              
      42 +                                                               
      43 +## When to switch                                              
      44 +                                                               
      45 +- **Redaction** is reconsidered when ReceiptLens processes real
         + users' receipts rather than CORD v2, or when a provider's reco
         +rded terms allow it to keep inputs.                            
      46 +                                                               
      47 +## Consequences                                                
      48 +                                                               
      49 +- After 90 days a Reviewer cannot check a decided Receipt again
         +st its photo. Corrections remain possible from the stored Field
         +s and Extractions.                                             
      50 +- A re-upload of a deleted image is still a Duplicate, because 
         +the content hash stays (ING-05).                               
      51 +- Personal data printed on a receipt reaches the model provider
         +. The provider's recorded terms must exclude training on inputs
         +.                                                              
      52 +- No model provider can be used until ADR 9 adds a row to the t
         +able above.                                                    
      53 +                                                               
      54 +## Open points                                                 
      55 +                                                               
      56 +- The provider and model, and so the rows of the table (ADR 9, 
         +Tevel, #18).                                                   
      57 +- **Risk not covered here:** what an Agent reads through the CL
         +I or MCP goes to the Agent's own model provider, which EXT-08 a
         +nd EXT-09 do not control. The `agent-tools` change is to state 
         +what an Agent may read (core-flow proposal, US-A1).            

● Write(docs\adr\0015-duplicate-receipts.md)
  ⎿  Added 36 lines, removed 9 lines
       1  # ADR 15: Same receipt photographed twice
       2 
       3 -*From the M1 decision register, dated 2026-12-02 (proposed by R
         -oni; deciders: whole team). Terms follow [glossary.md](../gloss
         -ary.md). Status words and the numbered conflicts are explained 
         -in [m1-shared-context.md](m1-shared-context.md).*              
       3 +| Field | Value |                                              
       4 +| --- | --- |                                                  
       5 +| Status | Accepted |                                          
       6 +| Date | 2026-12-28 (recorded) |                               
       7 +| Author | Roni Ostrovsky ([#20](https://github.com/tevel-schle
         +z/ReceiptLens/issues/20), M1 feedback F6) |                    
       8 +| Deciders | Roni Ostrovsky proposed it on 2026-12-26 in the co
         +re-flow [design.md](../../openspec/changes/receiptlens-core-flo
         +w/design.md#same-receipt-photographed-twice-adr-15), and the gr
         +oup agreed |                                                   
       9 +| Approval | Approved by the group. Roni recorded it on 2026-12
         +-28. The date of the group agreement and who was present are no
         +t recorded |                                                   
      10 +| Related | [ADR 11](0011-asynchronous-receipt-processing.md#de
         +ferred), [ADR 14](0014-image-retention-and-privacy.md), [domain
         +-model.md §9](../domain-model.md#9-open-questions) Q4, OpenSpec
         + ING-05, ING-09 |                                              
      11 
       5 -**Status:** Pending. Not decided.                              
      12 +Terms follow [glossary.md](../glossary.md). *This ADR started i
         +n the M1 decision register, dated 2026-12-02 (proposed by Roni;
         + deciders: whole team), with the starting suggestion "Known lim
         +itation; consider a match warning later".*                     
      13 
       7 -## Question                                                    
      14 +## Context                                                     
      15 
       9 -Same receipt photographed twice                                
      16 +- The brief names duplicate detection by content hash, and the 
         +core detects a Duplicate by the SHA-256 of the image bytes (ING
         +-05, domain-model §9 Q4).                                      
      17 +- Two photos of one paper receipt have different bytes, so they
         + are not Duplicates. If both are processed, the same expense ca
         +n be posted twice.                                             
      18 +- ADR 11 deferred matching different photos of the same paper r
         +eceipt to this ADR.                                            
      19 
      11 -## Starting suggestion                                         
      20 +## Decision                                                    
      21 
      13 -Known limitation; consider a match warning later               
      22 +1. Only an exact match of the SHA-256 hash of the image bytes m
         +akes a Receipt a Duplicate (ING-05, ING-09).                   
      23 +2. Two photos of one paper receipt are two Receipts. The system
         + gives no warning when their Fields match, and adds no review r
         +eason for it.                                                  
      24 +3. A Reviewer who notices it rejects one of them. The [web-gui]
         +(../../openspec/changes/web-gui/proposal.md) change gives this 
         +case its own Rejection Reason, `same_receipt_twice`, so the rej
         +ections can be counted.                                        
      25 
      15 -## Related records                                             
      26 +## Alternatives considered                                     
      27 
      17 -- [ADR 11, Deferred](0011-asynchronous-receipt-processing.md#de
         -ferred): matching different photos of the same paper receipt is
         - deferred.                                                     
      18 -- [domain-model.md §9](../domain-model.md#9-open-questions), Q4
         -: exact-byte Duplicate detection.                              
      28 +| Alternative | Why not |                                      
      29 +| --- | --- |                                                  
      30 +| A perceptual hash that matches similar-looking images | Two r
         +eceipts from the same Merchant look alike, so a false match wou
         +ld hide a real expense, and the threshold would need its own la
         +belled evaluation. |                                           
      31 +| A warning when Merchant, total and date match an earlier Rece
         +ipt | Repeated purchases from the same Merchant produce the sam
         +e Fields, it would add a review reason without a measured need,
         + and the date is often Not Printed or Unreadable (ADR 4). |    
      32 +                                                               
      33 +## When to switch                                              
      34 +                                                               
      35 +Reconsider matching when re-photographed receipts appear in the
         + team's labelled receipts or in Reviewer rejections, counted by
         + the Rejection Reason `same_receipt_twice`.                    
      36 +                                                               
      37 +## Consequences                                                
      38 +                                                               
      39 +- The same paper receipt photographed twice can be posted twice
         +. This is a documented limit.                                  
      40 +- Only a Reviewer can catch it, and only for a Receipt that Nee
         +ds Review or one the Reviewer opens. An Auto-posted second phot
         +o is not queued.                                               
      41 +- Duplicate detection stays deterministic and uses no AI.      
      42 +                                                               
      43 +## Open points                                                 
      44 +                                                               
      45 +- None.                                                        

● Both ADR files are written. Now the references: the ADR index, README, ADR
  11's Deferred list, core-flow design.md and proposal, and the two spec
  markers.

  Ran 2 shell commands (ctrl+o to expand)

● The ADR index, README and ADR 11 updates are in, but design.md stopped on a
  sentence that doesn't match what I expected, so I'm checking that exact text
  before touching it. · summary
  Ran 4 shell commands (ctrl+o to expand)

● ADR 14 and ADR 15 are now marked Accepted. There was no ReceiptLens
  decisions.md, so I wrote them from the positions in core-flow's design.md,
  which you confirmed the team agreed to. All three OpenSpec changes still pass
  --strict, and no links are broken. Nothing is committed yet.

  ADR 14 (image retention and privacy):
  - What a model request carries: only the image with its metadata removed, the
    versioned prompt, and the rule and Field names or the categorizer input.
  - No redaction: printed content is sent as it is on the receipt.
  - Recorded providers only: a provider can be used only if ADR 14 records its
    terms, and those terms exclude training on inputs. The table of providers is
    empty until ADR 9 picks one, so no model provider can be configured before
    then.
  - Retention: the image is deleted 90 days after the Receipt is decided. A
    Receipt in the Review Queue keeps its image.
  - Condition for switching: redaction is reconsidered when real users' receipts
    are processed, or when a provider's terms let it keep inputs.
  - Open point: what an Agent reads reaching the Agent's own model provider is
    listed as a risk this ADR doesn't cover.

  ADR 15 (same receipt photographed twice):
  - Only an exact SHA-256 match makes a Duplicate. Two photos of one receipt are
    two Receipts, with no warning, and a Reviewer rejects one using
    same_receipt_twice.
  - Condition for switching: re-photographed receipts show up in the labelled
    data or in the same_receipt_twice rejection count.

  Updated to match:
  - The ADR index, the README decision table, ADR 11's Deferred list and
    m1-shared-context.md.
  - Core-flow's design.md and proposal.
  - ING-10 lost its Open decision marker and now names the 90 days.
  - EXT-09's marker now waits only on ADR 9.
  - Today's journal entry.

  Check these:
  - 90 days: design.md called it "the proposed period". I recorded it as the
    decided value because the team accepted that text. Tell me if the team
    settled on a different number.
  - Date and members: nothing records when the group agreed or who was present.
    Both ADRs say so, and the journal has a task for you to add the date, the
    members, the arguments and any dissent (F2).

  Do you want me to commit all of today's work on m1_feedback_fixes (the merge
  is already committed), push the branch, and open the PR to main that asks
  Tevel to answer on the CLI split?