# Proposal for 2.8: the TL's independence and task contracts (items 142 and 143, designed together)

**Kind:** a proposal, not a build. Nothing here binds until the CTO adopts it into the board, and every change to
`skills/atrio/STANDARD.md`, a `SKILL.md` or a role skill waits for the CEO's go on its exact text at its exact commit.
**Asked by:** the CTO's hand-over of 2026-12-20, piece D, on the CEO's direction to design items 142 and 143 together
for release 2.8. **Written:** 2026-12-20, from the records on `main` at `a23b727`, outside the role windows.
**Also folded in:** the CEO's request of 2026-12-20 that answered decisions leave Needs you, Parts 2 and 3, which the
CEO placed in 2.8 as an architectural change beside the TL's independence (section 7).
**Decided since** (the CEO's choices of 2026-12-21, recorded by the CTO in `board/decisions/2026-12-21-duet-report-choices.md`): 2.8 is a
minor release that the TL drives to the tag's door; the pilot's pass line (section 6); the guard's shell-quoting fix
(lane GuardQuote) moves from v2.7.2 into 2.8's backlog; answered decisions Part 2 goes into 2.8 and Part 3, the two
keepers, comes after 2.8's pilot; Claude Code 2.1.353 for v2.7.2's signing runs and the benchmark; and this proposal
merges last, after the cleanup PRs, v2.7.2's plan and the plugin. The sections below say so where each applies.

**Sources read** (all on `main` at `a23b727`): `board/decisions/2026-12-20-tl-independence.md` with its addendum;
`board/decisions/2026-12-20-request-task-contracts.md`; `board/BACKLOG.md` lines 157 and 158 (items 142 and 143);
`skills/atrio/STANDARD.md` §2 to §7, §10, §13 to §15; `docs/vision.md`, the five principles; the role skills under
`.claude/skills/atrio-{cto,architect,tl}/`; the templates `skills/atrio/templates/{brief,lanes,review,helper}.md`;
`board/briefs/atrio-20261219-1.md` and its `lanes.md`; `board/BOARD.md`; `docs/architecture.md`;
`docs/harness-facts.md`; `tools/atrio_spend.py`, `tools/atrio_check.py`, `tools/merge.py` and
`skills/compaction-roleopt/roleopt_gauge.py` (their heads and the lines cited); and `main`'s git history from the
brief's first commit `5c13edb` to the v2.7.1 tag's commit `6d1969f`.

**Marks.** Each figure is marked: *recorded* (a number a role wrote, cited), *counted* (counted here from git, with
the command), *inferred* (worked out from the two), or *a guess*. Nothing here was run in a role window.

## In short

- On v2.7.1 the role windows took **113.0M of 173.6M tokens, 65%**; in the last stretch before the tag they took
  **85%** of what was spent. The role windows wrote **134 of the 144 non-merge commits** on `main` for five lane
  merges. Most of that is the CTO and the TL telling each other about steps, and each told step wakes a window
  that re-reads 300k or more of context.
- **The TL's independence** moves every in-grant step to the TL alone and turns reporting into milestone reports.
  The CTO keeps the brief, the grant, the acceptance, the CEO's gos and the tag; the Architect answers when asked
  and reads the docs to fix at the release, not at every merge.
- **Task contracts** give every lane a short contract in the lane file the TL already writes: what it may touch,
  what it requires, what it ensures. The worker checks the requires before it writes; the reviewer records each
  ensures as met or not met, and an unmet line is a Must-fix, so the merge tool already refuses it. No new file,
  no new field, no new tool for the pilot.
- **They fit** because a contract is what lets the people above the TL judge a lane by its promises instead of by
  watching each step. Independence without contracts asks the CTO to trust; contracts without independence pay for
  the same oversight twice.
- **Cost:** about 0.6M tokens central, 1.2M buffered, per lane (a guess). **Pilot:** v2.8's own lanes, compared
  with v2.7.1's five merged lanes on figures `main` already records; it passes only at a role-window share of 40% or
  less, no lane merged with an unmet ensures, and findings and rework no worse than v2.7.1 (decided 2026-12-21).
- **Answered decisions:** Part 2, the close-the-ask sentence, goes into §13 rule 3 in 2.8. Part 3, the two keepers,
  comes after 2.8's pilot (decided 2026-12-21); its design is kept here for then: they start as code (the board check
  and the gauge, which already print stale records at a role's boot), and a model keeper is added only if a replay
  shows certain findings that code cannot reach. Whether a helper can stay running between its role's turns is left
  to the Architect.

## 1. The problem, measured

### What the records say

| Figure | Value | Mark and source |
|---|---|---|
| Brief `atrio-20261219-1` (v2.7.1), all windows, at PublicCheck's merge | 173.6M | recorded: `board/briefs/atrio-20261219-1/lanes.md` line 60; `board/BOARD.md` line 76 |
| Of it, the three role windows | 113.0M, 65% | recorded: the same line |
| Of it, every sub-agent (workers, reviewers, helpers) | 60.6M | recorded: the same line |
| The same brief at PathsFix's merge | 127.1M; role windows 73.4M (58%); sub-agents 53.7M | recorded: `lanes.md` line 79 |
| The same brief at GuardFix's merge | 124.3M; role windows 70.6M (57%); sub-agents 53.7M | recorded: `lanes.md` line 83 |

The TL took these figures with `tools/atrio_spend.py spend`, which sums the four usage fields per message id over
every session of the project's transcript folder and splits them by seat (its head, lines 1 to 33). **I did not run
it:** the transcripts live on the reference machine, not in the repository. Every spend figure here is the TL's
recorded one.

A dating slip in the record: `lanes.md` line 60 dates PublicCheck's merge "2026-12-20 22:25 UTC"; the merge commit
`ed349fd` is dated 2026-12-20 00:24 +0200, which is 2026-12-19 22:24 UTC. Other 12-20 lines of that file differ from
their commits the same way. The figures are unaffected; the order of events is taken from git.

### What I measured myself (counted from git)

Between PathsFix's merge (`877ceac`) and PublicCheck's merge (`ed349fd`), the brief grew by 46.5M: the role windows
by **39.6M (85%)** and the sub-agents by **6.9M** (inferred: the difference of lines 79 and 60). In that stretch
`main` took 37 commits (counted: `git log --first-parent 877ceac..ed349fd`), every one written by a role window,
since workers never push to `main`. That is about 1.1M role-window tokens per commit on `main` in that stretch
(inferred; an average, not the cost of one commit: the windows also read CI logs, review records and hand-overs).

From the brief's first commit to the tag (`git log --first-parent --no-merges 5c13edb^..6d1969f`), counted:

| What | Count |
|---|---|
| Non-merge commits on `main` | 144, of which 134 touch only `board/` |
| Lane merges | 5 (GuardFix, DocsFix, PathsFix, PublicCheck, Cut271) |
| Commits whose subject starts "CTO state", "TL state", "Architect state" | 31, 31, 5 |
| Commits touching `board/state/tl.md`, `board/state/cto.md`, `board/state/architect.md` (with other files) | 66, 54, 8 |
| Commits touching the brief's files (`board/briefs/`) | 50 |
| CTO rulings in the brief (`atrio-20261219-1/cto/n`) | 7 message ids, 6 written rulings (`/cto/1`, `/4` to `/8`) |
| Review records for the five merged lanes | 12, so 2.4 per merged lane |

So about 27 board commits per lane merge. Sorting the 31 "CTO state" commits by their subject alone (inferred: the
subjects were read, not each diff):

| Kind | Count | Examples (subjects) | Under this proposal |
|---|---|---|---|
| The CEO's go carried to the TL | 9 | "R9's go sent to the TL", "the public check's go sent" | stays: CEO-gated paths keep the CEO's go |
| A ruling on a lane event | 5 | "ruling cto/4 sent", "ruling cto/5 sent", "ruling cto/8 sent" | 3 move to the TL (fix rounds and an overrun inside the grant: `/4`, `/5`, `/8` (a)); 2 stay (`/7` took a choice to the CEO; `/8` (b) put a gauge change in v2.7.2, a release's content) |
| A confirmation of a TL step | 7 | "push confirmed to the TL" (twice), "GuardFix's merge under way", "merge hold granted", "GuardFix's merge cleared", "three v2.7.1 lanes running", "GuardFix round 2 started" | all go |
| The release road | 6 | "v2.7.1's cut pressed", "v2.7.1's docs line stands", "the TL told of the Releases" | stays, as the tag's door (section 2) |
| Other | 4 | the brief sent; a helper measuring; a limit seen twice | stays |

About 10 of the CTO's 31 recorded events are of the kind this proposal cuts, and each had a TL event beside it (the
TL's subjects show the other half: "GuardFix's verdict reported to the CTO", "CIGate1's opening sent to the CTO",
"CIGate1's overrun sent", "CIGate1's trade sent to the CTO").

### Why the role windows cost so much

Each message to a role window is a new turn in a window that holds its whole context. The consult on context lines
measured a role request adding 1.7k tokens on average and a boot costing about 0.71M (`docs/consults/atrio-20261218-3.md`
section 2), and v2.7's retro recorded about 0.5M per request at 550k (`board/briefs/atrio-20261216-2/retro.md`,
row 2). A told step costs two windows a turn each (the sender and the receiver), plus the two state commits. The
per-step cost is set by the windows' size, not by what the step says. Cutting the number of turns is what cuts the
role windows' share; making each message shorter does almost nothing.

Two habits made the turns. The brief itself asked for them: "**Reporting.** To the CTO in one line per merge and per
decision" (`board/briefs/atrio-20261219-1.md` line 140), and the TL "reports the role windows' share at each merge"
(its Cost line). And the standard asks the TL to take each second failed round to the CTO (§6, "No endless loops",
line 376), which made GuardFix's rounds three rulings.

## 2. The TL's independence

The direction (`board/decisions/2026-12-20-tl-independence.md`) and `docs/vision.md` already agree: the vision's
governance table gives "Engineering decisions within an approved brief" to the Team Lead (line 422), and principle 2
says "the process is proportional". What is missing is
the standard saying who does **not** step in, and the brief template no longer asking for per-step reports.

### What the TL decides alone, inside a brief

- How the brief is cut into lanes, their order, their classes and their contracts (section 3).
- Starting, holding and stopping a lane; fix rounds, including a third round, inside the lane's buffered size.
- An overrun of a lane, while the brief's forecast stays inside its grant.
- Merges through the merge tool on §6's conditions, and reverts (already the TL's, §2).
- Which worker and reviewer tier a lane gets, within the brief's lean rules.
- Recording each of these in the lane file, which is the record (§7: the file is the record, the message a pointer).

### When it reports: milestones only

The TL messages the CTO only for:
1. **The brief at engineering acceptance**, with the report of §4 step 7.
2. **A release ready at the tag's door** (below).
3. **The grant at risk:** the brief's forecast passes its grant, or a lane would pass its ceiling.
4. **A CEO-gated or governing path** that needs the CEO's go, and a Must-fix that only the CEO may waive.
5. **A scope question:** the brief's outcome, its Definition of Done or a contract line it inherited cannot be met
   as written.
6. **When asked.**

A lane's opening, a review verdict, a fix round, a merge, a push or a hold is written in the lane file and sent to no
one. The CTO reads the lane file when it chooses; reading costs the CTO one turn that it chose to spend.

### What stays with the CTO

The brief (outcome, Definition of Done, out of scope); the grant and any raise (§10); product acceptance (§4 step 8);
the CEO's gos, recorded in `board/decisions/` before the TL acts on them; the release's content (what a release
carries, as `/cto/8` (b) ruled); and the tag, with the GitHub Release (`docs/releases.md`). The CTO does not confirm
pushes, holds, routine merges or fix rounds.

### What the Architect does

Answers when asked: by the TL before or during a lane (§4), by the CTO before a brief. Its docs pass moves from each
merge to the release: the TL still names in each merged lane's line the docs the merge made untrue (§4 step 5), and
the Architect reads those lines and corrects the docs before it gives the release's docs line (`docs/releases.md`,
"The docs are true for it"), or sooner when it chooses. It is not woken at each merge.

### Releases

A patch (x.y.z) or a minor release (x.y) is the TL's to drive to the tag's door: content merged, the public check
green on the commit, the release note written and reviewed on the cut lane, the Architect's docs line asked and
given, the signing run done where the mechanism changed (`docs/releases.md` step 1). At the door the TL sends one
milestone report. The CTO brings the note to the CEO, takes his go, tags and publishes. A major release (v3) keeps
today's closer touch: the CTO plans it with the TL and the Architect lane by lane.

**Decided (the CEO, 2026-12-21, `board/decisions/2026-12-21-duet-report-choices.md`, point 2):** 2.8 is a minor release, driven by the TL to the
tag's door (by the numbering in `docs/releases.md` it is one, since it changes the standard). The CEO-gated text in it
still needs his go at its head, so nothing gated loses a gate.

### The records and messages to cut

| Cut | Today | After |
|---|---|---|
| The CTO's confirmations of TL steps | "push confirmed", "merge cleared", "merge hold granted", "lanes running", "round started" | none: no message, no CTO state commit |
| The TL's per-event messages | lane opened, verdict, overrun, trade, ack of a carried ruling | none: a lane-file line, sent to no one |
| Rulings on fix rounds and in-grant overruns | `/cto/4`, `/cto/5`, `/cto/8` (a) | the TL's decision, a dated lane-file line |
| §6's stop after two failed rounds going to the CTO | a ruling per stop | the TL decides further rounds inside the lane's buffered size; it goes to the CTO only on a grant, scope or CEO-only waiver |
| Per-merge reports and spend shares | "one line per merge" (the brief's Reporting line) | the share is written in the lane file at each merge (one tool run, no message); the CTO reads it when it wants |
| The Architect's per-merge docs pass | woken at each merge | the release's docs line, or when asked |
| The CEO's page refreshed after each merge | `board/BOARD.md`, 11 commits in the v2.7.1 part | refreshed at milestones, at the CEO's ask, and when a decision waits |
| The 1.5x alarm per lane as news to the CTO | brief's Cost line: "news within the hour" | a lane's 1.5x is a lane-file line; a message only when the brief's forecast passes the grant |

Two cuts I leave to the Architect, because they touch a mechanism: one board commit per event instead of the lane
line and the state file in two (halves the commits, but gate 1 judges a state file against the decisions after it,
and CIGate1 found that gate's timing fragile: `lanes.md` lines 66 and 74); and the gauge showing each role only the
stale records it owns (section 7).

### How this relates to item 95 (autonomy levels)

Item 95 (branch `design/autonomy-levels`) changes who answers the decisions §2 gives the **CEO**. Item 142 changes who
steps in **under** the CTO, inside a brief. They do not overlap: nothing here moves a CEO decision.

## 3. Task contracts

The request (`board/decisions/2026-12-20-request-task-contracts.md`) asks for requires and ensures on every brief, in
the files that exist, in plain checkable words. Most of the parts exist already under other names; the design is
mostly naming them and closing two gaps.

### Where the lines live (no new file)

| Level | Requires | Ensures | Where |
|---|---|---|---|
| A CEO request | the request's own constraints | its outcome, and each finding's acceptance check (as the v2.7.1 request already gave) | `board/decisions/` (exists) |
| An Architect design | the design's assumptions | its ensures lines | the consult file in `docs/consults/` (exists) |
| The CTO's brief | the Grounding facts marked exists or designed that the work cannot start without | the Definition of Done, each item a check someone can run or read, numbered | the brief file (exists; a numbering and a word added) |
| A lane | what must be true to start (a merged lane, a file, a test green) | each line a check, citing the brief's Definition-of-Done item, consult or request line it serves | a **Contract** block per lane in `lanes.md` (exists; a block added) |

The worker's brief is a message from the TL, not a file (§4 step 4: it "names the brief's file and the lane file, its
lane"). So the lane's contract lives in the lane file and the worker reads it there; the message never restates it.

A lane's contract block, the whole of it:

```
### Contract: lane <name>
- May touch: <paths, as globs>; <tools or outside calls beyond the worker's usual, or "none">
- Requires: <each a check: a commit on main, a file present, a test green>
- Ensures: <each a check, with what it serves: (DoD 2), (consult atrio-20261218-3 §2), (request finding 7)>
- Invariants: all (or: all but <n>, because <why>)
```

A fast-class lane may have one line each. Lines are written in the project's glossary words (idea 2).

### The worker: refuse on an unmet requires

Before writing, the worker checks each requires line. If one is not met it writes nothing, pushes nothing, and ends
with a report naming the line and what it saw. This fits §5's rule that a sub-agent's work counts only from what it
hands over: a refusal is a report with no branch.

### The review: each ensures, met or not met

The reviewer adds a **Contract** part to its record, between Stage 1 and the findings: each ensures line, met or not
met, with its evidence; each invariant the lane touches; what the worker assumed and what it did not check; any change
to the contract since the lane opened. **An unmet ensures line is a Must-fix.** So the merge tool already refuses it:
a Must-fix is either resolved at a new head or waived (`tools/merge.py` lines 777 to 787 and 1067 to 1073). The one
rule added: an unmet ensures is waived only by its writer changing the contract, recorded in the lane file with a
dated line (§13 rule 5), which is how a goalpost move stays visible. No new front-matter field and no code for the
pilot.

### Inheritance

A lane's ensures cite what they serve. The TL's report maps each Definition-of-Done item to the lane ensures that
met it (it already lists each item "met or not, with its evidence", §4 step 7). A lane line inherited from the
brief, a consult or a request can be changed only by that line's writer: the CTO, the Architect, or the CEO through
the CTO.

### The six ideas

1. **What work may touch.** The May-touch line. Held today by the worker's guard (`.claude/atrio.json`,
   `sub_agents.atrio-worker`: no governing write, no push to `main`) and by the reviewer's Stage 1 ("is it the
   right module?"). A mechanism later, if the pilot shows it pays: the merge tool reads the lane's May-touch globs
   from `main` (it already reads every record from origin's integration branch, `docs/architecture.md` rule 7) and
   refuses a path outside them. That is code, about 10M central, 15M buffered (a guess), and an Architect question.
2. **The glossary as vocabulary.** Contract lines use the project's glossary words. The glossary is item 94's
   (branch `design/ceo-decisions-and-glossary`, not yet built); until it exists, the brief's Definitions part. 143
   depends on 94 for this one idea and does not wait for it.
3. **Standing invariants.** They exist: §2's invariants I1 to I9 and the architecture's standing rules
   (`docs/architecture.md`, its numbered rules and conventions). Add only the project rules that are true of every
   lane and live nowhere yet, such as "`main` stays green" and the public-repository rule (already convention 9).
   The reviewer checks the ones a lane touches; the contract restates none of them.
4. **Judge by the contract, not the body.** The TL's engineering acceptance and the CTO's product acceptance read the
   contract table, the invariants and the "not checked" lists. Reading the diff is the reviewer's job. The CTO
   already never reads code (§3 CTO); this makes the TL's acceptance the same shape.
5. **Nothing hidden.** The worker's report already ends with what was not checked (§5) and the reviewer's record with
   a "Not checked" line. Made whole: every report lists everything assumed and everything not checked, not one line,
   and a gap the reviewer finds that the worker did not list is a Must-fix.
6. **No moving the goalposts.** Held today by a mechanism for the lane file: `board/**` is main-only, a lane branch
   that touches it is refused (`tools/merge.py` line 78 and line 1008), and a worker may not push to `main`. So a
   worker cannot change its contract through its branch. Added: the reviewer compares the contract block at the
   lane's opening commit with `main` now and names any change and its writer; an unexplained change is a Must-fix.

### What this is not

Not a proof system, not a new language, no new dependency. A contract stops drift and mistakes, like the guards; it is
no security boundary, and nothing here says a lane is correct, only that its stated checks were run and recorded.

## 4. How the two fit

Independence answers "who steps in"; contracts answer "what they judge by". Without contracts, the CTO's only way to
know a lane is on course is to be told each step, which is the 65%. With contracts, the CTO reads the promises once
(the brief's Definition of Done, which it wrote) and the outcome once (the report's map from each item to the lane
ensures that met it), and everything between is the TL's. The request puts the CEO's own attention the same way: he reads
promises and assumptions, not code. The CEO reads the brief-level contract; the CTO reads the lane contracts if it chooses; the TL reads the review's contract table;
the reviewer reads the code.

A contract also makes the TL's independence safe to grant: a lane with an unmet line does not merge, by the merge
tool, whoever is watching.

## 5. The proposed wording (proposed, needs the CEO's go)

**Proposed, needs the CEO's go. None of these files is edited by this PR.** `skills/atrio/STANDARD.md` and every
`skills/*/SKILL.md` are CEO-gated; the role skills under `.claude/skills/` are governing and change only in an
`/atrio` window the CEO opens. Each block gives the current text, then the proposed text. The standard's version
line moves to v2.8 with them.

### STANDARD §2, the authority table (line 82)

Current:
> | Engineering decisions in a brief, engineering acceptance, merging code to the integration branch | TL |

Proposed:
> | Engineering decisions in a brief: its lanes, their order, classes and contracts, fix rounds, and overruns while the brief's forecast stays inside its grant; engineering acceptance; merging code to the integration branch | TL, recorded in the lane file; reported at milestones (§7) |

### STANDARD §3 CTO, after "Rules on scope, order, budget and CEO questions" (line 124)

Add:
> - **Inside a brief it does not step in.** It does not confirm the TL's pushes, holds, merges or fix rounds, and
>   gives no ruling on a step inside the grant. It reads the lane file when it chooses, and acts on the TL's
>   milestone reports (§7), a grant at risk, a CEO-gated path or when asked.

### STANDARD §3 Architect, "Acts before building" (line 146)

Current, its first clause:
> **Acts before building and through the record, never as a merge gate:** it is consulted by the TL per §4, and by
> the CTO on direction and fit when needed

Proposed:
> **Acts when asked and through the record, never as a merge gate:** it is consulted by the TL per §4, and by the CTO
> on direction and fit when needed. It reads the docs each merge made untrue from the lane files and corrects them
> before it gives a release's docs line, or sooner when it chooses; it is not woken at each merge.

### STANDARD §3 Team lead, after "Owns the engineering decisions inside its brief" (line 160)

Add:
> - **Runs its brief alone.** Inside the brief and its grant it decides lanes, order, classes, contracts, fix rounds,
>   overruns and merges without asking or reporting each step; each is a dated line in the lane file. It reports at
>   milestones (§7). A patch or minor release is its to drive to the tag's door; a major release is planned with the
>   CTO and the Architect.

### STANDARD §4 step 1, after **Grounding** (line 177)

Add:
> **Requires and ensures.** The Grounding facts marked exists or designed that the work cannot start without are the
> brief's requires. Its Definition of Done is its ensures: numbered items, each a check someone can run or read,
> written in the project's glossary words. Lanes inherit from them (step 2).

### STANDARD §4 step 2, after the challenge questions (line 205 on)

Add:
> **The lane's contract.** For each lane the TL writes a contract in the lane file: what the lane may touch (paths,
> and tools or outside calls beyond the usual); its requires; its ensures, each citing the Definition-of-Done item,
> consult or request line it serves; and the invariants it is checked against (all, unless it names why not). Only a
> line's writer changes it, with a dated line: the TL for its own lines, the CTO, the Architect or the CEO for a line
> it inherited.

### STANDARD §4 step 4 (line 221)

Current, its first sentence:
> A worker's brief names the brief's file and the lane file, its lane, its worktree and branch, the class, the tests
> to run, and the machine's rules and shared resources

Proposed:
> A worker's brief names the brief's file and the lane file, its lane and that lane's contract, its worktree and
> branch, the class, the tests to run, and the machine's rules and shared resources

### STANDARD §4 step 7 (line 227)

Current:
> 7. **Report (TL → CTO):** up to 5 lines, with the brief id and the evidence for product acceptance.

Proposed:
> 7. **Report (TL → CTO):** at engineering acceptance, up to 5 lines, with the brief id and the evidence for product
>    acceptance. The report maps each Definition-of-Done item to the lane ensures that met it, with their review
>    records.

### STANDARD §4 step 8 (line 231)

Add, at its end:
> The CTO accepts on the contract: the Definition of Done's items as met in the report, the invariants, and what the
> report lists as assumed or not checked. It does not read the diffs.

### STANDARD §5 The worker, after "Before writing, it reads the task and the code it touches." (line 250)

Add:
> First it checks each requires line of its lane's contract. If one is not met, it writes nothing, pushes nothing, and
> ends with a report naming the line and what it saw. It never edits its contract: a line it finds wrong goes back to
> the TL in its report.

And replace "End the report with one line on what was not checked." (line 278) with:
> - End the report with everything it assumed and everything it did not check, each on its own line.

### STANDARD §5 The reviewer, after Stage 1 (line 298)

Add:
> **The contract, after Stage 1:** each ensures line of the lane's contract, met or not met, with its evidence; each
> invariant the lane touches; what the worker assumed and did not check; and any change to the contract since the
> lane opened, with its writer. An unmet ensures line, a gap the worker did not list, and an unexplained change to
> the contract are each a Must-fix.

### STANDARD §6, Must-fix findings

Add, after the waiver paragraph:
> An unmet ensures line is waived only by its writer changing the contract, recorded in the lane file with a dated
> line, before the waiver is written.

### STANDARD §6, No endless loops (line 376)

Current:
> **No endless loops.** After two failed rounds, or when the budget runs out, the lane stops. The TL challenges it again
> with the Architect, or brings the CTO options.

Proposed:
> **No endless loops.** After two failed rounds the TL challenges the lane again, with the Architect when it needs
> one, and decides the next round itself while the lane stays inside its buffered size. It brings the CTO options
> when the next round would pass that size or the brief's grant, change the scope, or need a waiver only the CEO may
> give.

### STANDARD §7, after "The file is the record; the message is a pointer." (line 390 on)

Add:
> - **Milestones, not steps.** Inside a brief the TL messages the CTO only at engineering acceptance, at a release's
>   tag door, when the brief's grant is at risk, on a CEO-gated path or a CEO-only waiver, on a scope question, and
>   when asked. A lane's opening, verdict, fix round, merge, push or hold is a dated line in the lane file and goes to
>   no one. No role confirms another's step.

### STANDARD §10, Estimates (line 601)

Current:
> Size work by part, and raise an alarm at 1.5x.

Proposed:
> Size work by part. A part at 1.5x of its estimate is a dated line in its record; the alarm goes to the grant's
> holder when the whole forecast passes the grant.

### STANDARD §13 rule 3 (line 662), the answered-decisions request, Part 2

Add, after "a request in the brief or the backlog line it opens.":
> When the CTO records the CEO's answer, it closes the ask where it was asked, in the same commit: it removes the
> bullet from the CEO's page's "Decisions waiting", marks the brief's decision item
> `Answered (<date> <time>): <the decision in a few words>; <where it is recorded>`, and rewrites any line of its own
> state that waited on it. Records are corrected forward (rule 5): the item stays, marked.

(The CEO's own sentence from the request, word for word.)

### STANDARD §15, the handoff table

Add a row:
> | A lane's contract | TL: the lane file's Contract block | worker: its requires checked, or its refusal; reviewer: the contract part of its record | §4 step 2; §5 |

### The role skills (governing; an `/atrio` window)

`.claude/skills/atrio-tl/SKILL.md`, "This repository", after **Workers:**, add:
> - **Your brief is yours to run.** Inside it you decide and record each step in the lane file; message the CTO only
>   at the milestones of STANDARD §7. Each lane's contract goes in the lane file before its worker starts
>   (STANDARD §4 step 2); the worker's brief names it and never restates it.

And in **Reviewers:**, after "never your conclusion.", add:
> Tell it to record the lane's contract part (STANDARD §5).

`.claude/skills/atrio-cto/SKILL.md`, "This repository", after **Briefs**, add:
> - **Inside a brief you do not step in** (STANDARD §3 CTO): no confirmation of the TL's steps. A brief's Reporting
>   line asks for milestones only, and its Definition of Done is numbered, each item a check.

`.claude/skills/atrio-architect/SKILL.md`: one line, at the place it describes the docs after a merge:
> - **The docs after merges** are read from the lane files' lines and corrected before you give a release's docs
>   line, or sooner when you choose (STANDARD §3 Architect).

`skills/atrio/SKILL.md` (CEO-gated): no change needed beyond its standard version, unless `/atrio` writes the templates
below into projects, which it does; the templates change with it.

### The templates (code class: reviewed, not gated)

By convention 14 of `docs/architecture.md`, a template that carries the standard's words is tied to them by a test, so
each change below comes with its test.
- `skills/atrio/templates/brief.md`: "Definition of Done" becomes "Definition of Done (the brief's ensures),
  numbered: each item a check someone can run or read"; a **Requires** line after Grounding; and a **Reporting**
  line: "Milestones only (STANDARD §7)".
- `skills/atrio/templates/lanes.md`: the Contract block above, per lane; in **Report**, "each item, met or not, with
  the lane ensures that met it".
- `skills/atrio/templates/review.md`: a `## Contract` part after Stage 1, and "**Assumed.**" and "**Not checked.**"
  as lists instead of one line.

## 6. Cost and pilot

### The overhead per lane (a guess, with its reasoning)

| Who | Added work | Central | Buffered |
|---|---|---|---|
| TL | writes the Contract block inside the lane-opening turn it already takes: one extra write at about 300k context | 0.3M | 0.5M |
| Worker | checks the requires: two or three calls at about 150k | 0.2M | 0.45M |
| Reviewer | the contract part: one or two more calls at 100k to 200k | 0.1M | 0.25M |
| **Per lane** | | **about 0.6M** | **about 1.2M** |

Against v2.7.1's build lanes, estimated at 6M to 35M central (PublicCheck, GuardFix, PathsFix, DocsFix and GaugeFix,
`lanes.md` lines 14 to 24), that is 2% to 10% of a lane. The
counted tokens are mostly cached reads, so the cost model of the context consult would weigh them lower.

### What independence may save (a guess)

About 10 of the CTO's 31 recorded events in the v2.7.1 part, each with its TL half, are of the kinds cut (section 1).
At the last stretch's average of about 1.1M role-window tokens per commit on `main`, and two to three commits per
round trip, that is about 20M to 35M of the 113.0M, before the Architect's per-merge passes and the per-merge spend
reports. A guess from averages; the pilot measures it.

### The size of building 2.8's part of this (a guess)

| Part | Central | Buffered |
|---|---|---|
| The standard and role-skill text, in an `/atrio` window, on the CEO's go | 8M | 12M |
| The three templates and their tests (convention 14) | 6M | 9M |
| Answered decisions Part 2: the §13 rule 3 sentence is in the text row above; the CTO's habit, no code | 0 | 0 |
| Measuring the pilot (section below) | 2M | 3M |
| The role windows, under the new rules | 30M | 45M |
| **Total** | **about 46M** | **about 69M** |

Not in it:
- Lane GuardQuote, the guard's shell-quoting reader, now in 2.8's backlog (decision of 2026-12-21, point 1): about 25M
  central, 38M buffered by its last estimate (`atrio-20261219-1/cto/7`), to be sized again by the TL.
- The keepers of section 7, after 2.8's pilot: the board check's new stale records (12M central, 18M buffered), the
  replay (8M, 12M) and the gauge showing each role only its own records (6M, 9M; a gauge change, so its release
  re-signs, `docs/releases.md`). All guesses.
- The signing runs, shared with any release that changes the gauge. v2.7.2's runs and the benchmark use Claude Code
  2.1.353 (decision of 2026-12-21, point 3); a signing run in 2.8 names its version when it is planned.
- The merge tool's May-touch check (idea 1, about 10M central, 15M buffered, phase 2 only).

### The pilot

**Where:** v2.8's own lanes. The standard text cannot bind before 2.8 is tagged, but the brief can ask for it: the
CTO's v2.8 brief says "Reporting: milestones only" and asks for a Contract block per lane, and the reviewer's brief
asks for the contract part. The decision of 2026-12-20 already has the CTO applying independence in practice.

**Compared with:** v2.7.1's five merged lanes, on figures `main` already holds, so nothing is added only for the
comparison:

| Figure | v2.7.1 (the baseline) | How it is taken |
|---|---|---|
| Role windows' share of the brief's spend | 65% (113.0M of 173.6M) | `tools/atrio_spend.py spend` at each merge |
| Commits on `main` per lane merge | about 29 (144 for 5) | `git log --first-parent --no-merges` over the brief |
| CTO events per lane merge | about 6 (31 for 5) | the "CTO state" subjects |
| Review records per merged lane, and their fix rounds (findings and rework) | 2.4 (12 for 5) | `board/reviews/` |
| Defects found after a merge, by the brief that made them | 1 known (CIGate1's gate-1 defect, found by the public check) | the fix briefs' grounding (§10) |
| The CEO's operational interventions | as §10 counts them | §10 |

**The pass line (decided: the CEO, 2026-12-21, `board/decisions/2026-12-21-duet-report-choices.md`, point 2).** The pilot passes only when all
three hold:
- the role windows' share of spend is at most 40% (it was 65% on v2.7.1);
- no lane merges with an unmet ensures;
- review findings and rework are no worse than on v2.7.1.

Otherwise it stays a pilot. The standard's wording of section 5 still needs the CEO's go at its head.

### The risks

- **The TL drifts on scope with no one watching each step.** Held by the brief's Definition of Done, the inherited
  lines only their writer changes, and the milestone report on any scope question. Watch: lanes opened outside the
  Definition of Done, read at acceptance.
- **Contracts turn into ritual or easy lines.** A TL can write ensures that are easy to meet. Held by inheritance:
  every lane line cites the Definition-of-Done item it serves, and the report maps every item; an item no lane met
  shows at acceptance.
- **The TL's window carries more.** More decisions in one window may bring its hand-overs sooner. Watch: the TL's
  hand-overs per brief, against v2.7.1's (two "TL state: handed over in place" commits in its part of the brief).
- **A security-sensitive lane loses an eye.** GuardFix's three failed rounds went to the CTO, and the third to the
  CEO. Under this proposal a round past the lane's size, or a waiver only the CEO may give, still goes up; a guard
  lane is high-assurance (§4 classes), where the Architect is consulted before building.
- **Small lanes pay the overhead.** A fast-class lane takes one line each; the pilot reports overhead by class.
- **The measurement is thin.** One baseline brief of five merges. The pilot names its sample size and calls it what
  it is.

## 7. Answered decisions, Parts 2 and 3 (the CEO's request of 2026-12-20)

The CEO placed Parts 2 and 3 in 2.8 as an architectural change, beside the TL's independence, the Architect consulted
on Part 3 first. **Decided since** (the CEO, 2026-12-21, `board/decisions/2026-12-21-duet-report-choices.md`, point 5): **Part 2 goes into 2.8; Part 3,
the two keepers, comes after 2.8's pilot.** The keepers' design below is kept for then. Part 1 (the VS Code panel's
answered card) is not ATRIO's and does not wait for 2.8.

**Part 2** is the §13 rule 3 sentence in section 5, word for word from the request: one edit per answer, in files the
CTO already writes at that moment. Its marker (`Answered (` or `Decided (`, or a whole item struck through) is what
the panel reads.

**Part 3, the two keepers.** The request splits them by owner: the CTO's for the board, the decisions and the state
files that feed the CEO's view; the TL's for git hygiene. The CEO's rules for them, from the request: code before
agents; report only what is certain; never interrupt; cost almost nothing; do no harm (a helper writes nothing, §2
I9); replayed before it runs, with no wrong finding.

**Why the CTO's keeper exists** (the CEO's words, 2026-12-21, in the request): it is brief-focused, so the CEO's view
stays live and accurate (the VS Code panel and the visuals read these same records) without the CTO spending its own
context on looking and tidying. The keeper fixes ATRIO's own records; the panel being right is the side effect, so
this keeps the CEO's rule of 2026-12-18 (no work done only for the panel). The TL's keeper does the same at the TL's
scope: git and the lane and task files.

**What exists already, read in the code:**
- `tools/atrio_check.py --board` already reports stale records, one line each with its owner (its usage, lines 32 to
  41; `board_faults`, line 1335). It checks the CEO's page's refresh time against the newest decision, and each lane's
  state line. Its exit is 1 when a record is stale, 0 otherwise; the request asks for exit 0 always ("a report,
  never a gate"). I go by the repository: no gate reads that exit today (the gauge reads the check's lines, not its
  exit, and never fails on it, `roleopt_gauge.py` lines 1726 to 1756; the public check does not run `--board`), so it
  gates nothing as it stands. The Architect may still prefer 0.
- The gauge already runs `--board` at each role's boot, at a re-boot after a compaction, and at most every 30
  minutes on a prompt, and prints up to five stale records with their owners (`roleopt_gauge.py` lines 106 to 109,
  191 to 197). That is the "natural break" delivery the request asks for, at no model cost.

**So the keepers, after 2.8's pilot, start as code:**
1. **The new checks in `--board`**, as the request lists them, each with its owner: for the CTO, a page bullet whose
   brief is accepted or whose item is marked answered, a decision quoting the CEO's answer with the item still
   unmarked, an accepted brief still in flight, a waiting line in the CTO's state older than the decision that
   answers it; for the TL, worktrees and local branches of merged lanes, a branch with no lane, a lane line behind
   its branch, `main` red where CI runs. Each is a rule with its source line, so each finding is certain.
2. **The gauge shows each role only its own lines.** Today every role sees every owner's lines, which is the
   distraction the CEO's rule 3 forbids. A gauge change, so the release that carries it re-signs.
3. **The fix inside the act.** When the CTO records an answer, Part 2's sentence makes the close part of the same
   commit. When the TL's merge tool merges a lane, it could remove that lane's worktree and local branch. Today the
   tool never prunes another worktree's entry (`docs/merge-tool.md`, the run lock), so this is an Architect question:
   a change to the tool's own rule.
4. **Replay before it runs** (the CEO's rule 6): run the new checks over `main`'s history, commit by commit; every
   finding must be one the owner would have accepted, and one wrong finding fails the lane. Report the CTO's added
   context per day from it.

**Then a model keeper, only if the replay asks.** After 1 to 4, what is left for a model is reading what the check
cannot settle, which the CEO's rule 2 says is not reported. So the expected work for a model keeper is near zero. The
proposal: build no model keeper unless the replay shows certain findings that need reading to state. If it
does, the keeper is the role's existing helper (`<p>-cto-helper`, `<p>-tl-helper`), started at the role's natural
breaks, under a small cap the role sets.

**The open question for the Architect: keeping a helper alive.** Not settled, and not answered here. What
`docs/harness-facts.md` records: a background sub-agent ran on through its parent's compaction, and an ended sub-agent
was resumed by its id after two compactions with its history (line 51: measured in print-mode runs on the economical
tier, 2026-12-17; the Claude Code version not recorded); background sub-agents keep running through a compaction
(line 85: from the docs, not tested live). Nothing records a sub-agent that waits idle for new work between its
role's turns. Item 114 adds a risk: a role window idle for about an hour is compacted. Options to compare, from the
request: restart at boot and at set moments; resume by id (cheaper start, but its history grows); a background
sub-agent if the harness supports one; last, a small window of its own, which is a new role and needs the CEO's go.

## 8. What this proposal leaves open

- **For the CEO:** the wording of section 5 (each block), at its head.
- **For the Architect:** the merge tool's May-touch check (phase 2); one commit per event against gate 1. After 2.8's
  pilot, with the keepers: keeping a helper alive; the merge tool removing a merged lane's worktree; `--board`'s exit
  status.
- **For the CTO:** adopting this into the board; the v2.8 brief that carries the pilot and lane GuardQuote. The order
  is decided: this proposal comes last, after the cleanup PRs, v2.7.2's plan and the plugin.
- **Not checked here:** every spend figure is the TL's recorded one, not re-run; the event sorting reads commit
  subjects, not each diff; no role window ran any of it; the overhead, saving and size figures are guesses from the
  averages shown.
