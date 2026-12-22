# Proposal: what a role loads at its start, and what can leave it (item 55)

**Kind:** input to the Architect's consult on backlog item 55, not a build. Nothing here binds. No other file is
changed. Every wording below that touches `skills/atrio/STANDARD.md`, a `SKILL.md`, `CLAUDE.md` or a role skill is
text only and waits for the CEO's go.
**Asked by:** the CEO, 2026-12-21, with seven other pieces of work; not yet recorded in `board/decisions/`.
**Written:** 2026-12-21, on `main` at `7cbc0f0`, outside the role windows. No role window and no live run stands
behind it.
**Settled since (2026-12-22):** L1 and L2 are measured in consult `atrio-20261222-7`: today's average boot is 94,000
tokens, so 1.4 and the figures of 2.3 built on it are too high, and part 1 of that consult replaces section 8's texts.

**Marks.** *Measured*: read from this repository's transcripts or runs, by the record named. *Counted*: characters
counted here at `7cbc0f0`. *Estimate*: characters divided by 2.7, rounded up, the ratio of consult
`atrio-20261217-10` part 2. *Inferred*: worked out from the others. *Not known*: said so.

## In short

1. **The standard is the largest thing every role reads at its boot:** 14,700 to 17,400 tokens by the sections its
   skill names, 20,000 if it reads the whole file (estimate). Which one happens is not known (L2). For a fresh adopter
   it is three quarters or more of what a role reads at its boot.
2. **The printed boot load is probably already too low.** The 123,000 was measured up to midday on 2026-12-18, while
   the standard was 28,700 to 46,000 characters long. It has grown since. Today's average boot is about 99,000 to
   105,000 tokens and the floor of the setting about 299,000 to 307,000, not 293,000 (inferred). One run of a tool
   that exists settles it, with no live session (section 6, L1).
3. **About 7,000 to 17,000 tokens a boot can leave** (estimate), by role, with no rule deleted: each role reads at its
   boot the parts it needs before it can act, and the rest at a named moment. In a cycle that uses them, about 36 to
   42% of the moved parts come back (2.3). Turning the connectors off in the role windows is worth another 6,300
   (measured in print mode).
4. **A 200,000-token window still cannot run a role by the standard's rule, and no cut to what a role reads can change
   that.** A role that read nothing at all would still need a setting of about 245,000 after a compaction, or 231,000
   in a new window, with the connectors off. With cuts 1 to 4 the floor is about 275,000 to 286,000. One road comes
   close, for the TL alone, and it needs two rules changed and a person at each hand-over. It fits only if the reserve
   is dropped as well, which is not proposed (section 3).
5. **The item's premise has changed.** Claude Code's docs, read 2026-12-21, give every current model a 1,000,000-token
   window by default. A 200,000 window is now an older model, a switch someone set, or a gateway's cap (section 5). So
   the reason to cut the start is less who can run ATRIO, and more the working room and the smaller role windows of
   item 135.
6. **The step limit moves the floor more than the boot does.** Each 1,000 tokens off the average boot lowers the floor
   by 1,300; each 1,000 off the step limit lowers it by 2,000.

**Recommended order:**
1. Measure again, from the transcripts on disk (L1, L2).
2. Cuts 1 and 4, reading by section and the connectors, in one `/atrio` window. No rule leaves a role's boot list.
3. Cut 3, the state file's size, with 2.8's text.
4. Cut 2, the parts read at their moment, only after 2.8's pilot has its result, cut again on 2.8's final text and
   with its own before and after (L6). 2.8's pilot runs on its own lanes before its text binds, so it cannot watch cut
   2; applied during it, cut 2 would blur what the pilot measures.

## 1. What a role loads

### 1.1 Before it reads anything: the harness's share

| What | Tokens | Mark and source |
|---|---|---|
| First request of a new role window, reference machine | 57,000 to 61,000 | measured: consult `atrio-20261218-3`, section 1 |
| First request after a compaction, reference machine | 64,000 to 77,000 (once 144,000) | measured: the same |
| First request with 11 connector servers, a print-mode run in a scratch folder | 52,968 | measured: `docs/harness-facts.md` line 52 |
| The same with no connector server and project settings only | 46,651 | measured: the same |
| So the connectors' share | 6,300 | measured: the same; the second run also dropped the user's own settings, so a part may be theirs |
| A compaction's summary | 22,500 to 24,400 | measured: `docs/harness-facts.md` line 59, three windows |

- **What fills the 46,651 is not known.** Nothing in the repository splits it into system prompt, tool definitions,
  skill list and the rest. `/context` in a role window shows the split (L3).
- **ATRIO's own part of it is small** (estimate): `CLAUDE.md` about 700 tokens, and the descriptions of this
  repository's nine skills and five agents about 2,100 together.
- **The role skill's body** (2,600 to 2,900) arrives with the role command. After a compaction the harness puts it
  back by itself, and calling it again adds a short note and no second copy (docs, skills page, "Skill content
  lifecycle", read 2026-12-21). So it is part of the first request above, not a read on top.
- **The summary is larger than the step between the two first requests** (about 7,000 to 16,000). What the harness
  leaves out after a compaction to make up the difference is not known.

### 1.2 What each role is told to read, in this repository

From the role skills' boot steps, `CLAUDE.md` and STANDARD §8 "The boot". Characters counted, tokens estimated.

| File | Characters | CTO | Architect | TL | When |
|---|---|---|---|---|---|
| `skills/atrio/STANDARD.md`, whole | 53,908 | 19,966 | 19,966 | 19,966 | every boot, if read whole |
| the same, only the sections the role skill names | - | 15,939 | 14,701 | 17,399 | every boot, if read by section |
| `LOCAL.md` (the public example's size; the real one is private) | 6,352 | 2,353 | 2,353 | 2,353 | every boot |
| `board/state/<role>.md` | 9,649 / 23,758 / 12,119 | 3,574 | 8,800 | 4,489 | every boot; after a compaction its head comes from the gauge's hook |
| **Sum, the standard by section** | | **21,866** | **25,854** | **24,241** | every boot |
| **Sum, the standard whole** | | **25,893** | **31,119** | **26,808** | every boot |
| The role skill | 7,093 / 6,945 / 7,944 | 2,628 | 2,573 | 2,943 | a new window; after a compaction, see 1.1 |
| `README.md` and `docs/vision.md` | 14,303 and 36,040 | 18,647 | 18,647 | 18,647 | "at session start" (`CLAUDE.md`) |
| `board/BACKLOG.md`, whole | 60,753 | 22,502 | - | - | the CTO's step 4 names it; whole or searched is not known |

**Nothing checks today that a role read the standard:** the gauge's `booted` looks for the seat file, the state file,
the profile and the check-ins. **Not counted:** what the reconcile step's commands print (`git log`, worktrees,
listings), the guard's test, the check-ins. No record separates them.

**Does the sum fit the measured boots?** In the measured time the boot ended at 94,500 on average, and its first
request carried 64,000 to 77,000, so the boot's own reads came to about 17,500 to 30,500 (inferred). The standard, the
example profile and a state file at its middle size then, come to about 16,000 to 24,000 (estimate). That fits a role
that reads those three and little else. It leaves little room for the README, the vision page or the whole backlog at
the usual boot after a compaction. Which files a boot really opens is in the transcripts (L2).

### 1.3 What a fresh adopter's role loads

| File | Characters | Tokens | Mark |
|---|---|---|---|
| The standard, whole; by the sections named | 53,908 | 19,966; 14,701 to 17,399 | estimate; the role skills `/atrio` writes name sections too |
| `LOCAL.md`, as the installer writes it from the example | 6,352 | 2,353 | estimate |
| The state file, as `/atrio` first writes it | 594 | 220 | estimate (the template) |
| The charter, about 60 lines | not known | about 1,500 | a guess; the empty template is 1,347 characters |
| The backlog and the CEO's page, new | 1,816 | about 700 | estimate (the templates); the CTO |
| **Sum of the reads** | | **about 24,000 to 25,000; by section about 19,000 to 21,500** | |
| The role skill, under about 80 lines | about 7,500 | about 2,800 | inferred from this repository's three |

- **The difference from this repository:** no README, no vision page, no 60,000-character backlog and no grown state
  file. The standard is what is left, three quarters to four fifths of the reads.
- **The adopter's own instruction files come on top** and can be larger than all of it. `/atrio`'s start-load audit
  (`skills/atrio/atrio_startload.py`) measures those. It counts none of the reads in this table, because a role makes
  them after its first word.
- **A new window's boot on a lean machine** then ends near 46,700 to 53,000 plus 22,000 to 28,000: about 69,000 to
  81,000 (inferred). After a compaction the first request is about 7,000 to 16,000 larger, net (inferred: the two
  first-request rows of 1.1). No adopter's boot has been measured.

### 1.4 How far the printed numbers have moved

- The 94,500 is the average of 29 boots up to 2026-12-18, 12:38 UTC (consult `atrio-20261218-3`, "Measured for it",
  at `e6763f0`).
- The standard's size in that time, counted from git: 28,703 characters on 2026-12-13, 38,658 on 2026-12-15 and 45,867
  at `e6763f0`. Today 53,908. So a boot is about 3,000 to 9,300 tokens heavier than those boots by this file
  (inferred; 3,000 to 8,800, on the average of the three, for roles that read only their named sections).
- The three state files, today against the median of the versions `main` held in that time: 9,649 against about 10,300
  (CTO), 23,758 against about 13,100 (Architect), 12,119 against about 9,000 (TL). On the average of the three, about
  1,600 tokens more (inferred).
- Together that puts today's average at about 99,000 to 105,400. By the standard's own rule (a load is 1.3 times its
  average) the boot load is about 128,700 to 137,000 and the floor of the setting about 298,700 to 307,000.
- **2.8 adds to it.** The wording proposed in `docs/proposals/2-8-tl-independence-and-task-contracts.md` section 5
  makes the standard about 4,300 characters longer, about 1,600 tokens (counted roughly, its quoted blocks only).

## 2. What can leave the start

**The test used.** A part of the standard can leave the boot when one of two things holds: code says it or refuses at
the moment it matters (the guard, the gauge, the merge tool, `atrio_check.py`), or it is needed only for one named act
that the role knows it is about to do. A rule that only the role can keep, and that no moment announces, stays.

### 2.1 The cuts

Tokens saved at each boot, estimate unless marked.

| # | Cut | CTO | Architect | TL | What it risks | What catches a miss |
|---|---|---|---|---|---|---|
| 1 | Read the sections the role skill already names, by line range, not the whole file | 4,027 | 5,265 | 2,567 | nothing the role's own list holds; it saves nothing if roles do this already (L2) | - |
| | less what finding the lines costs (cut 2's command in section 8 prints 2,133 characters; cut 1's alone 1,283, about 475 tokens) | -800 | -800 | -800 | | |
| 2 | Read the parts of 2.2 at their moment, not at the boot | 6,760 | 7,896 | 6,635 | a rule not seen at the boot may be broken, part by part in 2.2 | by part in 2.2 |
| 3 | Hold the state file to about 10,000 characters, not only 150 lines | 0 | 5,096 | 785 | a fact cut that the next boot needed. A lost message id makes a role act twice (STANDARD §7). So handled ids, unacknowledged messages and agent ids are never what is cut | nothing: gate 3 counts lines and headings, and a role does not know that a line is gone |
| | **Sum of 1 to 3** | **9,987** | **17,457** | **9,187** | | |
| 4 | Turn the connectors off in the role windows | 6,300 | 6,300 | 6,300 (measured in print mode) | a role that uses a connector loses it; in the project's settings file it also turns them off for every other session there | the role meets the missing tool (inferred) |
| 5 | Take the built-in tools a role never uses out of its context | not known | not known | not known | a tool missing when needed | the same; L4 measures it |
| 6 | The README and the vision page: read the five principles at a new window, the rest before weighing a direction | 17,641 | 17,641 | 17,641 (new windows only) | the roles drift from the CEO's intent | nothing does. The CEO's choice |
| 7 | The CTO's backlog at the boot: its opening lines and the P0 rows | about 18,100 (only if read whole today) | - | - | a P1 or P2 item overlooked. The 11 P0 rows are spread over the file, and "In flight" at its top still names v2.7 | in part STANDARD §14 rule 4, ranking at each acceptance; nothing when the CTO picks work without one |
| 8 | In `LOCAL.example.md`, put the explanation of the values and the `/atrio` window's model last, under a heading a role stops at | 1,393 | 1,393 | 1,393 (an adopter; the reference machine's file is private) | a role that must edit the values reads on | the installer checks the block |

- **Cut 3, why characters:** the Architect's file is 148 lines, inside the cap, and 23,758 characters, because its
  lines run to 2,651. The CTO's was 20,443 characters on 2026-12-18. A line cap does not hold a file whose lines have
  no limit.
- **Cut 4, how:** the docs give the setting `disableClaudeAiConnectors` and, for one launch, the variable
  `ENABLE_CLAUDEAI_MCP_SERVERS=false` (MCP page, read 2026-12-21). The variable is the better one here, because it
  touches the role windows alone. They cover the claude.ai connectors only; servers a project configures itself have
  their own switches. By the same page they govern terminal and VS Code sessions. The desktop app's local sessions
  obey the setting only from managed settings.
- **Cut 5, how:** the docs say a deny rule that is a bare tool name "removes the matching tools from Claude's context"
  (CLI page, `--disallowedTools`). No size is given anywhere, so none is claimed.
- **Cut 6 reaches further than the roles.** Every sub-agent but the built-in reading ones loads `CLAUDE.md` (item
  118). One that obeys it reads STANDARD §0 to §2, the README and the vision page: about 21,800 tokens (estimate)
  before its brief. The one helper measured did not, when its brief told it to read nothing else.
- **Looked at and left out:** the guard's step in the three role skills (1,389 characters each; shortening it saves
  about 350 tokens and it is what makes a boot's guard test correct), and the descriptions of `/atrio` and
  `/roadmap-page` (about 600 tokens together; hiding them stops the CTO from starting `/roadmap-page` itself).
- **A shorter compaction summary** may save part of its 22,500 to 24,400. The docs allow a "Compact
  instructions" part in `CLAUDE.md`. It would also reach the workers, for whom the summary is all they have, so it is
  a question for L5, not a cut.

### 2.2 Which parts of the standard, by role

"Moves" means: stays where it is in the standard, and the role skill names when to read it.

| Part | Characters | Tokens | CTO | Architect | TL | Read it when | Who catches a miss |
|---|---|---|---|---|---|---|---|
| §2, the invariants table | 2,790 | 1,034 | moves | moves | moves | a guard refuses you, other than at the boot's own test, or you are asked what one holds | the guard, for file tools, spawns, messages and merges. For shell commands it is a drift guard, so §3's "never" lines and "What no guard covers" stay at the boot |
| §8, from "The context plan" to the end of "The session-start text" | 7,690 | 2,849 | moves | moves | moves | a gate refuses you and its own words are not enough | the gauge says each line and what to do at it, and a gate's refusal names every reason. **Nobody for one rule:** the TL sizes a lane to end under the hand-over line, and that number, 330,000, stands only here, so the TL's skill carries it |
| §8, the TL's drain | 1,232 | 457 | moves | moves | stays | the TL is draining | the TL's own |
| §4, steps 2 to 6 | 1,337 | 496 | moves | with the row below | stays | before you write a brief, or a lane is in question | nobody. Step 2 says a brief never makes the TL's decisions |
| §4, all but the consult paragraph | 5,219 | 1,933 | with the row above, in part | moves | stays | a consult or a brief reaches you | nobody. Low: the Architect acts on request |
| §5, the worker and the reviewer | 5,016 | 1,858 | not named | not named | moves | before you brief one, and before you record a verdict | the worker and the reviewer read §5 themselves. **Nobody checks that the TL looked for a compaction in the reviewer's transcript** |
| §6, integration | 2,785 | 1,032 | moves | not named | stays | before a waiver, a go or an overrule, or when a stopped lane reaches you | the merge tool, in form only. Whether a finding is the CEO's to waive it knows only where the TL wrote `ceo_only`, so the CTO's skill keeps that rule |
| §14, the work cycle | 1,969 | 730 | stays | moves | stays | you are asked about order | nobody. Low |
| §15, handoffs | 2,420 | 897 | moves | moves | moves | before you point to a brief, a lane file, a consult, a review or a decision | `atrio_check.py --record`, only if the role runs it. No tool or role skill calls it today, and §15 is where the rule to run it stands, so the skill carries the command |
| **Moves, in all** | | | **6,760** | **7,896** | **6,635** | | |
| **Read at the boot, after cuts 1 and 2** | | | **9,179** | **6,805** | **10,764** | | |

**What stays for every role, and why:** §0 and §1 (what the organisation is), §2's authority table, its own part of
§3, §7 (messages and recovery: no code holds it), §8's opening, step rule, own clock, hand-over, "Between hand-overs"
and boot, §13. The CTO and the Architect keep §9; the CTO and the TL keep §10 and §14; the Architect keeps §11.

**Six conditions on cut 2:**
1. **Only where the gauge and the guard run, and the role checks that itself.** With the gates off, the text is the
   only thing that says the rule. A role whose guard test did not pass or was not run, or whose entry in
   `.claude/roleopt.json` has no `state_file`, reads every section its skill names. A "no seat file" refusal is not a
   pass, and with no gauge hook there is no seat file, so a fresh clone without its local hooks falls on the safe side
   (inferred from the role skills' step 1; not run).
2. **The role skill keeps what no moment brings back:** the TL's look for a compaction in a reviewer's transcript
   (this repository's skill does not have it), the hand-over line's number for sizing a lane, and the CEO's right to
   waive a security or data-loss finding.
3. **It keeps three meanings** that the parts left at the boot use and the moved parts define: the warning is the
   short-step line; the step limit is 50,000; a record is a commit, a push or a sent message.
4. **A part is read once after each boot,** not at every brief and verdict. Four lanes would otherwise read §5 eight
   times, about 14,900 tokens, against 6,635 saved.
5. **`CLAUDE.md` changes with it.** Its line 4 tells every session to read "§0 to §2 before acting", which would bring
   the invariants table back at each boot.
6. **A pointer can be ignored.** Nobody has measured how often a role reads a section at its moment when it was not
   made to at the boot. L6 is how to see it.

### 2.3 The boot after the cuts

Averages at the end of a boot, the three roles counted equally (inferred). Each range runs from the smallest to the
largest figure that 1.4 allows, whether the roles read the standard whole today (then cuts 1 to 3 save 12,200 on
average) or already by section (then 9,100).

| | Average boot | Boot load (1.3 times) | Floor of the range (+ 2 step limits) | Floor of the setting (+ 70,000) |
|---|---|---|---|---|
| Printed today (29 boots to 2026-12-18) | 94,500 | 123,000 | 223,000 | 293,000 |
| Today, with the files as they are now | 99,000 to 105,400 | 128,700 to 137,000 | 228,700 to 237,000 | 298,700 to 307,000 |
| After cuts 1, 3 and 4: nothing moved | 87,600 to 96,600 | 113,900 to 125,600 | 213,900 to 225,600 | 283,900 to 295,600 |
| After cuts 1 to 3 | 86,800 to 95,800 | 112,800 to 124,500 | 212,800 to 224,500 | 282,800 to 294,500 |
| After cuts 1 to 4 | 80,500 to 89,500 | 104,700 to 116,400 | 204,700 to 216,400 | 274,700 to 286,400 |

The 70,000 is the hand-over room (16,000), the reserve (20,000) and the harness gap (34,000), STANDARD §8.

**The boot figures are gross.** In a cycle that briefs, reviews or records, moved parts come back: §4 steps 2 to 6, §6
and §15 for the CTO (2,425), §4 and §15 for the Architect (2,830), §5 and §15 for the TL (2,755). That is about 36 to
42% of cut 2. They then sit in the working room and not in the boot load. A cycle that also has to open §8's moved
range (2,849) keeps only about 1,000 to 2,200 of cut 2's 6,600 to 7,900. So the wording opens it only when a gate's
own words are not enough: the gauge's lines already say what to do.

**What it buys at the present 400,000 setting:** the working room, from the boot to the hand-over line at 330,000,
grows by about 6,400 to 9,500 tokens net on about 230,000, so 3 to 4%. The consult's cost model, rebuilt here from
its published parameters (it comes within 3% of the consult's five figures), gives about 2 to 3% fewer tokens per
token of work, before that return, from cuts 1 to 3 and about 4 to 5% with the connectors off. That is a small saving.
The larger use is item 135: its cheapest priced range is near 225,000, which by today's inferred boot sits under the
floor of the range, and after the cuts sits at or above it.

## 3. Can a 200,000-token window run a role after the cuts?

**No, by the standard's rule.** With the cuts here the floor is 75,000 or more above it.

1. **The lines at a 200,000 setting,** from the gauge's own `place_lines`: the short-step line at 80,000, the
   hand-over line at 130,000, the compaction point at 166,000. A run held to a 200,000 window was compacted at 165,050
   (run E200, `board/briefs/atrio-20261216-2/lanes.md` line 678).
2. **What a boot may weigh there:** the hand-over line less two step limits, 130,000 less 100,000: a boot load of
   30,000, so an average boot of about 23,000. The harness brought 46,651 at its leanest, and a compaction's summary
   alone was 22,500 to 24,400.
3. **With nothing read at all,** the first request after a compaction is 64,000 to 77,000. 1.3 times that, plus
   170,000, is a setting of about 253,000 to 270,000, or about 245,000 to 262,000 with the connectors off. Even a new
   window on the lean machine, with no summary and no read, gives about 231,000. So no cut to the standard, the state
   or the board reaches 200,000. Cut 5 is the one of unknown size. It would have to take more than half of the
   harness's own share, with no summary and nothing read.
4. **What would happen if someone tried:** a role would end its boot past the short-step line. Where the role has a
   `state_file`, gate 4 then refuses the TL every sub-agent until it hands over (`roleopt_gauge.py`, `gate4`), so it
   would have to hand over right after each boot, and work in short steps from there to the compaction. The gauge says
   once that the setting is below the floor and carries on. That is a limp, and it has never been run.
5. **Only the context plan could change the answer.** The largest step limit L that fits a 200,000 setting is
   (130,000 less 1.3 times the average boot) divided by 2:

| Average boot | Largest step limit at 200,000 | Against the measured 99th percentile of steps |
|---|---|---|
| 99,000 to 105,400, today | 700 or less | under all three |
| 80,500 to 89,500, after cuts 1 to 4 | 6,800 to 12,700 | under all three |
| about 67,500, the TL alone: a new window each time, a lean machine, cuts 1 to 4, and cut 6 in this repository | about 21,000 | just under the TL's 22,000 |
| 64,000, reading nothing | 23,400 | just over the TL's 22,000; under the CTO's 38,000 and the Architect's 74,000 |

The percentiles are consult `atrio-20261218-3`'s, section 2. Cost is not the obstacle: its model says a smaller range
is cheaper as counted, all the way down. The obstacle is that the work does not come in pieces that small.

**The other roads, and why none is recommended:**
- **The nearest one: the TL alone, in a new window at each hand-over,** with its own step limit of about 21,000. A new
  window carries no summary: 46,651 lean, the role skill, and the reads after the cuts come to about 67,500 (inferred,
  with the example profile's size). In this repository that also takes cut 6: a new window that reads the README and
  the vision page boots near 86,000. It fits with nothing to spare, and it breaks two rules: one set of values for
  every role, and a new window only when the CEO or the CTO asks (§8). A person must open each window, and the TL's
  running sub-agents end with the old one. The CTO's and the Architect's steps do not fit at all.
- **No reserve:** the TL after cuts 1 to 4, at a step limit of 22,000, would still need about 202,000 to 212,000. With
  the road above as well it comes to about 182,000 and fits. It is not proposed: the reserve is what covers the
  request that crosses a line, a gap larger than assumed and a hand-over larger than any seen (§8), so without it a
  compaction can come before the hand-over is written, and that is the loss the whole plan exists to prevent.
- **`/clear` in place of a compaction:** it ends the role skill's guard (STANDARD §2), and the gauge's session-start
  hook acts only on `compact` and `resume`, so nothing would tell the window to boot again.
- **Auto-compact off:** by the docs the session then stops at 200,000 with an error in place of a compaction.
- **The gates off:** gate 4's refusal goes, and so does everything else the gates hold. The lines do not move.

## 4. What can run a role

- **Any model with a 1,000,000-token window, at a setting over the floor.** By the docs that is each current model by
  default, and the setting of 400,000 is where Claude Code itself compacts them when nobody sets anything.
- **A smaller setting than today's, seat by seat,** if the Architect gives the TL its own step limit. The TL's steps
  are the smallest of the three (99th percentile 22,000, largest 44,000). At a limit of 25,000 its floor would be
  about 248,000 to 256,000 with today's boot, and about 228,000 to 238,000 after cuts 1 to 4 (inferred, with the TL's
  own state file and cuts on the average of all three roles' boots). STANDARD §8 says one set of values serves every
  role until values per model are measured, so this is a change of the rule and belongs with item 135.

## 5. Who has a 200,000 window today

From Claude Code's docs, model configuration, "Extended context", "Turn off 1M context" and "Default auto-compact
thresholds", read 2026-12-21 and paraphrased. How many users are in each row is not known.

| Who | What they can do |
|---|---|
| Users of the current models (the Fable models, Sonnet 5 and later, Haiku 5.5, Opus 4.7 and later) | nothing to do: 1,000,000 by default, on the big cloud providers too |
| Opus 4.6 without its 1M variant | pick the variant, included on Max, Ultra, Team and Enterprise and on usage credits on Pro, or a current model |
| Sonnet 4.6 without its 1M variant | the variant, on usage credits on every subscription plan, or a current model |
| Older models with no 1M variant, such as Haiku 4.5 | pick a current model |
| Someone who set `CLAUDE_CODE_DISABLE_1M_CONTEXT`, or whose company did | unset it, where it is theirs to unset; otherwise ATRIO's roles do not fit |
| A company gateway that refuses requests over 200,000 | ATRIO's roles do not fit |

Item 55 ranks P1 on "many Claude Code users have smaller windows". The CTO may want to rank it again on section 2.3's
reasons, or join it to item 135.

## 6. What only a live window or the transcripts can settle

| # | Question | How | Live? |
|---|---|---|---|
| L1 | Today's average boot, and so the floor | `tools/atrio_spend.py measures --json` on the reference machine; each entry of a role's `boots` has its `kind`, its time (`ts`), its first request (`start`) and its end (`load`). Take those of kind `compact` since 2026-12-19, as the 94,500 did | no: transcripts on disk |
| L2 | Which files a boot opens: the standard whole or by section, the README, the vision page, the backlog | the Read calls between a boot's start and its first message, in the same transcripts; about 30 lines of script | no |
| L3 | What fills the harness's share | `/context` in each role window right after a boot | yes, one command each |
| L4 | What the unused built-in tools cost | two capped print-mode first requests, with and without the deny list | yes, small |
| L5 | How much of the compaction summary can go | one compaction with compact instructions, one without, in a scratch project | yes |
| L6 | Whether a moved part is read at its moment | after cut 2: in the transcripts, the read of §5 before the first lane's brief, of §6 before a waiver, of §15 before a record; and review findings that name a rule in a moved part. A line in the gauge's log for each read of `STANDARD.md` would show it without transcripts, and L2 too (a gauge change, so not before 2.8) | yes, then read from disk |
| L7 | A fresh adopter's boot on a lean machine | a role window started, with the connectors off, in the project that item 145's empty-folder run leaves behind | yes: a step added to that run |

**L1 and L2 come first.** They need no session, and they decide whether cut 1 saves anything and what the floor is.

## 7. Where each change belongs

| Change | File | Class | Where |
|---|---|---|---|
| Measure again (L1, L2) | none | - | stands alone, now |
| Cut 1, read by range | the three role skills; `skills/atrio/SKILL.md` section 3 step 2 for adopters | governing; CEO-gated | 2.8 changes both files. It can also go alone in any `/atrio` window |
| Cut 2, read at the moment | the same, `CLAUDE.md` line 4, and a new template file for adopters | the same; CEO-gated; code | **after 2.8's pilot,** on 2.8's final text: 2.8 rewrites §4 to §7, and puts a new duty of the CTO and the Architect into §4 step 2, which moves here |
| Cut 3, the state file's size: the sentence | STANDARD §8, step 3 of the hand-over; the three `-oldtonew` skills, step 3; `skills/atrio/templates/state.md` | CEO-gated; governing; code | with 2.8 |
| Cut 3: a warning over about 10,000 characters | `tools/atrio_check.py --caps`, its copy and tests | code | with or after the sentence: that check holds "the caps the standard fixes, and no other". Not in the gauge, which v2.7.2 is changing |
| Cut 4, connectors | the launch lines in the private profile; for the VS Code panel, the setting in a settings file | private; governing | stands alone, an `/atrio` window |
| Cut 6, the README and the vision page | `CLAUDE.md` | CEO-gated, and the CEO's own wish (`board/decisions/2026-12-11-roadmap-and-vision.md`) | stands alone, his choice |
| Cut 7, the backlog | the CTO's role skill, step 4 | governing | with 2.8 |
| Cut 8, the example profile | `skills/atrio/LOCAL.example.md` | code class | stands alone |
| The new boot load and floor | the gauge's `BOOT_TOKENS`, STANDARD §8, `docs/facts.md`, `docs/gauge-failures.md`, `docs/manual.md`, `docs/adopting.md`, `README.md`, `plugins/claude-code/README.md`, `LOCAL.example.md`, and the tests that tie them | mixed | after L1. It changes the gauge, so it rides with a release that is signed anyway: 2.8, not v2.7.2 |

Splitting the standard into two files was considered. It would need a second file in every install, a second stable
copy on a plugin install (`atrio_adopt.py` copies `STANDARD.md` alone) and changes to the tests that pin §8's text.
Reading by range gets the same saving with none of that.

## 8. The wording, as text only

Proposed, for the Architect to correct and the CEO to decide. None of these files is edited here.

**For cut 1 alone,** each role skill keeps its "Your rules" sentence and gains:
> Read those sections by line range, all in one turn, and not the whole file; this finds their lines:
> `grep -nE '^(#|\*\*)' skills/atrio/STANDARD.md | cut -c1-24`

**For cut 2, the TL's role skill,** in place of its "Your rules" sentence:
> Your rules are in `skills/atrio/STANDARD.md`; they are not copied here. At every boot read §0, §1, §2 without its
> invariants table, §3 Team lead, §4, §6, §7, §8's opening and then from "The step rule" on, §10, §13 and §14. Read
> all the ranges in one turn; this finds their lines:
> `grep -nE '^(#|\*\*|./<p>|[0-9]\. \*\*|   \*\*B)' skills/atrio/STANDARD.md | cut -c1-24`
> Read the rest once after each boot, when its moment comes: §5 before the first worker or reviewer you brief and
> before the first verdict you record; §15 before you point to a brief, a lane file, a consult, a review or a
> decision, and then run `"<PY>" -I tools/atrio_check.py --record <file>` on it; §2's invariants when a guard refuses
> you, other than at the boot's own test; §8 from "The context plan" to the end of "The session-start text" when a
> gate refuses you and its own words are not enough. In what you read at the boot, the warning is the short-step line,
> the step limit is 50,000 tokens, and a record is a commit, a push or a sent message. Size a lane so that its
> sub-agent ends under your hand-over line, 330,000 tokens here. Before a reviewer's verdict counts, look for a
> compaction in its transcript (§5). Where your guard test did not pass or was not run, or your role has no
> `state_file` in `.claude/roleopt.json`, read every section named here at the boot.

**The CTO's,** the same, with:
> At every boot read §0, §1, §2 without its invariants table, §3 CTO, §4 steps 1, 7 and 8 and the classes, §7, §8's
> opening and then from "The step rule" on without the TL's drain (it ends where the hand-over's steps begin), §9,
> §10, §13 and §14. Once after each boot, at its moment: §4 steps 2 to 6 before you write a brief or when a lane is in
> question; §6 before a waiver, a go or an overrule, or when a stopped lane reaches you; §15 before you point to a
> brief, a lane file, a consult, a review or a decision, and then run `"<PY>" -I tools/atrio_check.py --record <file>`
> on it; §2's invariants when a guard refuses you, other than at the boot's own test; §8 from "The context plan" to
> the end of "The session-start text" when a gate refuses you and its own words are not enough; the TL's drain when
> the TL is draining. A waiver of a security or data-loss finding is the CEO's (§6).

and in its step 4, in place of "`board/BACKLOG.md`":
> the opening lines of `board/BACKLOG.md` and its P0 rows (`grep '| P0 |' board/BACKLOG.md`); the whole of it before
> you rank, or pick or brief the next item (STANDARD §14)

**The Architect's,** the same, with:
> At every boot read §0, §1, §2 without its invariants table, §3 Architect, §4's paragraph on consulting the
> Architect, §7, §8's opening and then from "The step rule" on without the TL's drain (it ends where the hand-over's
> steps begin), §9, §11 and §13. Once after each boot, at its moment: the rest of §4 when a consult or a brief reaches
> you; §14 when you are asked about order; §15 before you point to a brief, a lane file, a consult, a review or a
> decision, and then run `"<PY>" -I tools/atrio_check.py --record <file>` on it; §2's invariants when a guard refuses
> you, other than at the boot's own test; §8 from "The context plan" to the end of "The session-start text" when a
> gate refuses you and its own words are not enough; the TL's drain when the TL is draining.

"The same" takes in the command, the meanings and the last sentence of the TL's text. `<PY>` is the interpreter the
role skill already names.

**STANDARD §8, step 3 of the hand-over,** and the same words in the three `-oldtonew` skills, step 3, and in
`skills/atrio/templates/state.md`, in place of "at most about 150 lines":
> at most about 150 lines and 10,000 characters. Never cut a handled message id, an unacknowledged message or an agent id
> to fit.

**`CLAUDE.md`,** for cut 2, in place of "Read the standard's §0 to §2 before acting.":
> A role reads what its role skill names. Any other session reads the standard's §0 to §2 before acting.

and for cut 6, in place of "Read them at session start and weigh work against it.":
> Read the vision's five principles at session start, and the rest before you weigh a direction, a design or a
> release.

**`skills/atrio/SKILL.md` section 3 step 2, item 2,** for the role skills it writes: the three role texts above, as a
template file under `skills/atrio/templates/`, and not a rule for each drafting agent to work out. The lists of
sections and moments are the same in every project. These are filled in:
- the standard's path: where the skill was installed; on a plugin install
  `${CLAUDE_CONFIG_DIR:-$HOME/.claude}/atrio/STANDARD.md`;
- the check's path, `.claude/atrio/tools/atrio_check.py` in an adopting project, and the board's folder;
- the hand-over line's number, from the project's own setting;
- the interpreter, `"$ATRIO_PY"` in the role skills `/atrio` writes.

The `<p>` inside the line command is the standard's own text and stays as it is: with the project's name in its place,
the end of the TL's drain is not found. The check on the guard and the `state_file` matters more there: the role
skills are drafted before either exists, so only the role can tell, at its boot. Cut 7's text is for this repository
only. An adopter's backlog, as the template writes it, has a `## P0` heading and no level column, so the search above
would find nothing.

## 9. What this does not answer

- The real size of the private profile, and anything about the reference machine since 2026-12-19.
- Whether 2.7 characters a token holds for these files. The measured range is 2.13 to 2.93, median 2.74, so the true
  count can be about 8% under an estimate here or 27% over it. The ratio came from reads that carried line numbers,
  and the counts here are of the bare text; if its characters included them, the standard is about 1,000 tokens more.
- Whether the cost model rebuilt for 2.3 matches the tool's own: the tool was not run.
- Whether a role works as well from the smaller start. No measure of quality against the start exists.
- The sub-agents' windows. Consult `atrio-20261218-3` part 4 left them as they are.

## Appendix: how to count this again

Run from the repository root with `python -I`. It prints each role's boot part and what moves.

```python
import math, re
tokens = lambda n: math.ceil(n * 10 / 27)
text = open("skills/atrio/STANDARD.md", encoding="utf-8").read()
sec = {}
for part in re.split(r"(?m)^(?=## )", text):
    m = re.match(r"## (\d+)\.", part)
    sec[int(m.group(1)) if m else "head"] = part
def cut(s, a, b=None):
    i = s.index(a)
    return len(s[i:s.index(b, i + 1)] if b else s[i:])
three = {"cto": cut(sec[3], "### CTO", "### Architect"), "architect": cut(sec[3], "### Architect", "### Team lead"),
         "tl": cut(sec[3], "### Team lead")}
named = {"cto": [0, 1, 2, 4, 6, 7, 8, 9, 10, 13, 14, 15], "architect": [0, 1, 2, 4, 7, 8, 9, 11, 13, 14, 15],
         "tl": [0, 1, 2, 4, 5, 6, 7, 8, 10, 13, 14, 15]}  # the role skills' "Your rules" lines, less section 3
inv = cut(sec[2], "**Invariants.**", "**What no guard covers.**")
plan = cut(sec[8], "**The context plan,**", "**The step rule.**")
drain = cut(sec[8], "**The TL's drain.**", "`/<p>-<role>-oldtonew`, in place:")
steps = cut(sec[4], "2. **Challenge", "7. **Report")
consult = cut(sec[4], "   **Before the brief, the CTO may", "2. **Challenge")
moves = {"cto": [inv, plan, drain, steps, len(sec[6]), len(sec[15])],
         "architect": [inv, plan, drain, len(sec[4]) - consult, len(sec[14]), len(sec[15])],
         "tl": [inv, plan, len(sec[5]), len(sec[15])]}
print("whole", len(text), tokens(len(text)))
for role in named:
    n = sum(len(sec[k]) for k in named[role]) + three[role]
    boot = n - sum(moves[role])
    print(role, "named", tokens(n), "boot part", tokens(boot), "saved", tokens(len(text)) - tokens(boot))
```
