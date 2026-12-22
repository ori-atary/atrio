# Brief atrio-20261222-6 (2.8): lanes (written by the TL)

**Merge order.** v2.7.2 is cut from `main`, so no lane of this brief merges before v2.7.2's tag: a 2.8 wording on
`main` would ship inside v2.7.2. The lanes are built and reviewed now, side by side, and merge after the tag. Accepted by
the CTO (`/cto/2`); put to it on 2026-12-21 22:42 UTC as the TL's one objection to the brief.

**Sizes** (lane agents, central / buffered; the TL's estimates, none measured yet):
- A 8M / 14M, its additions included (items 147 and 148, the models, 2.1.354): they are on the same branch, with the same
  worker and review, so they have no figure of their own.
- B 4M / 7M.
- C 12M / 20M (the TL, 2026-12-22, replacing the brief's guess of 25M / 38M): lane agents that evening measured 1.5M for a small build and 0.9M for its
  review; the largest build so far, Gauge272's, 5.6M. C is one large build, two reviews and up to two fix rounds. An estimate.
- D 3M / 5M: text only, no build (2M / 4M before `/cto/3` added to it).
- PublicCheck154 2M / 3M (`/cto/8`). The reviews of PR 16, 14 and 11: about 1M each, an estimate.

Role windows are measured apart: the pilot's line is a share of 40% or less.

## Lanes

- **Lane HarnessMap43**: `issue/duet-43-harness-map`, atrio PR 14 (item 43) as a document, from fbc33afb with its review's should-fixes. Only `docs/proposals/harness-capability-map.md`; the line in `docs/INDEX.md` is the Architect's. Fast class; 0.5M, 1M at most. No CEO-gated path.
- **Lane Words28**: `issue/atrio-20261222-6-words28`, the brief's lane A: all of 2.8's gated wording on one branch. CEO-gated: `skills/atrio/STANDARD.md`, `skills/atrio/SKILL.md`, `docs/vision.md`, `.github/workflows/check.yml`, `CLAUDE.md` (`/cto/3`).
- **Lane Templates28**: `issue/atrio-20261222-6-templates28`, the brief's lane B, opened from lane A's head when A is built: its tests tie the templates to the standard's new words (convention 14 of `docs/architecture.md`), so they cannot pass without them. No CEO-gated path.

- **Lane GuardQuote28**: `issue/atrio-20261222-6-guardquote28`, the brief's lane C, high-assurance: `tools/atrio_guard.py`, its copy, tests and page. One worker: every part changes the same file. No CEO-gated path. NOT pushed before its merge (`/cto/7` (e)).
- **Lane PublicCheck154**: `issue/atrio-20261222-6-publiccheck154`, item 154. CEO-gated: `.github/workflows/check.yml`; its text goes to the CTO for the CEO's go.
- **Lane Joined28**: `issue/atrio-20261222-6-joined28`, from `main` after v2.7.2's tag: lanes Words28, Templates28, SeatWords, PublicCheck154, SeatForms and SeatGuard by cherry-pick, one review, one merge run (`/cto/13`, `/cto/14`, `/cto/15`). CEO-gated texts, all approved.
- **Lane MergeLimit**: `issue/atrio-20261222-6-mergelimit`: the merge tool's limit for the full suite goes from 60 to 90 minutes, one number with its page. High class. Merges before the joined branch, on the CTO's yes (`atrio-20261222-6/tl/8`). No CEO-gated path.
- **Lane LocalMerge**: `issue/atrio-20261222-6-localmerge`: the merge tool takes, by a named option, a branch that is only in this repository, with its tests and page. High class (`/cto/35`); its merge waits for the CEO's go.
- **Lane TidyBranch87**: `issue/atrio-20261222-6-tidybranch87`, from `issue/duet-87-merge-deletes-branch`, atrio PR 11 (item 87), from outside: the merge tool deletes the branch it merged. `tools/merge.py`, its copy, a new test file, `docs/merge-tool.md`. High-assurance: it deletes. Its review here: 2M central, 4M buffered.
- **Lane GuardGaps171**: `issue/atrio-20261222-6-guardgaps171`, item 171, high-assurance: the guard's follow-up, from GuardQuote28's one commit. NOT pushed before its merge (`/cto/34`).
- **Lane Matcher28**: `issue/atrio-20261222-6-matcher28`, `ROLE_MATCHER` with Monitor in `tools/atrio_check.py`, its copy and tests. Opens when PublicCheck154 is built; merges together with D, since the check would otherwise fault the role skills.

D is text for the CEO's `/atrio` window.

**While v2.7.2 is not tagged** (`/cto/8`: nothing may slow its merge run, public check or tag): workers commit locally and push NOTHING, because each push of an
`issue/*` branch starts six public jobs in the queue v2.7.2's check needs; during a merge run they run only the test files of what they change, one at a time.
The TL pushes the branches after the tag. These agents' tokens count against this brief, not v2.7.2's 630M.

### Contract: lane Words28
- May touch: `skills/atrio/STANDARD.md`, `skills/atrio/SKILL.md`, `docs/vision.md`, `docs/manual.md`, `.github/workflows/check.yml`, `CLAUDE.md`, the version line of `docs/facts.md`, the "It sends" line of `plugins/claude-code/README.md`, the launch lines of `skills/atrio/LOCAL.example.md`, and the tests that pin their words; no outside call.
- Requires: `docs/proposals/2-8-tl-independence-and-task-contracts.md` section 5 on `main`; `board/decisions/2026-12-22-go-models-5-6.md` on `main`; ruling 5 of `docs/consults/atrio-20261222-3.md` readable.
- Ensures:
  1. Every STANDARD block of the proposal's section 5 is in place word for word, found by its words, and each place where the current text differs from what the proposal quotes is listed in the report (DoD A).
  2. STANDARD section 1's Architect row reads "strong, at high effort (Opus)", and its rule reads "Every sub-agent definition names its `model:` and its `effort:`. A role window's model and effort are in the installation profile."; `docs/vision.md`'s table and `docs/manual.md` agree (DoD A, the models decision).
  3. `skills/atrio/SKILL.md`: the setup's commits are pushed where a remote exists, and the push is named on the one page the CEO says yes to (item 147); the `ATRIO_PY` variable is written first, before the study, as ruling 5's "now" step says, and the restart text otherwise stands (item 148).
  4. `.github/workflows/check.yml` installs 2.1.354 where it installed 2.1.353, and nothing else in it changes (DoD A).
  5. No byte of STANDARD section 8, the gauge, its hooks or `skills/compaction-roleopt/` changes: `git diff` shows none (the brief's hard line).
     Changed 2026-12-21 23:12 UTC (the TL): a test file in that folder may change where the new wording removes the words it pins. The
     signed mechanism is the gauge, its hooks, their setup text and section 8 (`docs/releases.md`, step 1); tests are not in it.
  6. The tests that read the changed files pass.
  7. Each gated file has its own commit, so the CEO's page can show each change alone.
  8. STANDARD section 11's rule "A role skill is small" ends with this sentence, and nothing else in section 11 changes:
     "It may state, in one line each and with their section, the rules that nothing else holds, at most 12." (`/cto/3`)
  9. `CLAUDE.md`: "Read the standard's §0 to §2 before acting." becomes "A role reads what its role skill names; any other
     session reads the standard's §0 to §2 before acting.", and nothing else in it changes. (`/cto/3`)
  10. No text in the files this lane touches contradicts the new wording (added 2026-12-21 23:12 UTC, the TL, from the first worker's
     report; DoD A):
     - STANDARD section 10, the standing envelope: "It answers those raises in advance and does not replace the 1.5x alarm."
       becomes "It answers those raises in advance; the dated line at 1.5x and the alarm at the grant stay."
     - `docs/manual.md`, the Architect's row: "advises before building" becomes "advises when asked"; the row on a `REFUSED`
       merge: "or when a lane stops after two failed rounds and the CTO brings you options" becomes "or when a lane's next
       round needs more than its brief allows and the CTO brings you options".
     - `skills/atrio/SKILL.md`: each place that lists what a sub-agent definition names says `effort:` beside `model:`.
     - `docs/facts.md`, "Version": "**The standard:** v2.8, in force from its release tag. v2.7 is in force since its release
       tag of 2026-12-19, and v2.6 was from 2026-12-15 until then. Release v2.7.1 leaves v2.7's text unchanged."
  11. The Architect's changes 1 to 7 of `docs/consults/atrio-20261222-6.md` are in, in its words or with the same meaning (added
     2026-12-21 23:27 UTC, the TL, on `atrio-20261222-6/architect/1`). Its change 8 is not taken: the text stays as proposed. Where change 1, 2 or 6
     replaces a sentence of the proposal, ensures 1 yields to it.
  12. Every item of "Lane Words28: the fix round" below is in (added 2026-12-21 23:30 UTC, the TL, on the review of a7fe48a and the Architect's
     answer). Where an item replaces a sentence of ensures 1, 3, 8, 9 or 10, that ensures yields to it.
- Invariants: all.

### Contract: lane Templates28
- May touch: `skills/atrio/templates/brief.md`, `skills/atrio/templates/lanes.md`, `skills/atrio/templates/review.md`, `skills/atrio/test_atrio_templates.py`, and a page under `docs/` only where a test ties it to a template's words; no outside call.
- Requires: lane Words28's head a7fe48ab114e296fb600a40b9ac63214a357fa79 is this branch's base; `docs/proposals/2-8-tl-independence-and-task-contracts.md` sections 3 and 5 ("The templates") are readable in it.
- Ensures:
  1. `brief.md`: the Definition of Done reads "Definition of Done (the brief's ensures)", numbered, each item a check someone can run or read; a **Requires** line stands after Grounding; a **Reporting** line says "Milestones only (STANDARD §7)." (DoD B)
     Changed 2026-12-21 23:34 UTC (the TL): the words "the brief's ensures" stand inside the angle-bracket hint and not as text of their own. As text
     they count as content, and a brief whose items were all deleted would pass the form check.
  2. `lanes.md`: the Contract block of the proposal's section 3, one per lane, with its four lines (May touch, Requires, Ensures, Invariants); in **Report**, the Definition of Done line says "each item, met or not, with the lane ensures that met it" and keeps its evidence. (DoD B)
  3. `review.md`: a `## Contract` part after Stage 1 (each ensures line met or not met with its evidence, each invariant touched, what the worker assumed and did not check, any change to the contract since the lane opened); **Assumed** and **Not checked** are lists. The front matter the merge tool reads does not change. (DoD B)
  4. Each standard's phrase a template now carries is tied to `skills/atrio/STANDARD.md` by a test that fails when either side changes (convention 14 of `docs/architecture.md`). (DoD B)
  5. A brief, a lane file and a review record written from the new templates still pass the checks that read them (the brief form check, the board check, the merge tool's record reader); no tool changes. (DoD B)
  6. No CEO-gated path, and nothing under `skills/compaction-roleopt/`, changes against the base.
- Invariants: all.

### Contract: lane GuardQuote28
- May touch: `tools/atrio_guard.py` and its copy under `skills/atrio/tools/`, `tools/test_atrio_guard*.py`, `docs/atrio-guard.md`; no outside call.
- Requires: `main` at ec019d2 or later (Monitor149 is in); `board/reviews/issue-atrio-20261219-1-guardfix-9a9cd501.md`; ruling 1 of `docs/consults/atrio-20261222-3.md`; the private list named in `/cto/7` (e), readable on this machine.
- Ensures:
  1. One reader gives a command's words as its shell gives them: Bash's quote removal (unquoted, in double and in single quotes) and PowerShell's (the backtick included), and the path, program and `GIT_` name rules judge that reading beside the raw one.
  2. Every input under Must 1, Should 2 and "Outside this delta" 4 of the 9a9cd501 record is refused for the seats it names; Nice 3's three plain reads pass.
  3. Each item of the private list is reproduced first against `main`, then refused, with a test. Its details stand in no board file, message, report line, or pushed commit before the merge.
  4. An unlisted tool is judged by its input's shape, as ruling 1 part 2 says, its five points each with a test; an unknown name alone is never refused.
  5. Each refusal test fails on `main`'s guard. A table of ordinary commands of every seat (the guard's own existing passing tests, and the board, git, test and `gh` commands of the state files' procedures) still passes: a wrong refusal stops every role.
  6. The two guard copies are byte-identical; `docs/atrio-guard.md` says what is read, and what stays open.
  7. (added 2026-12-22 18:38 UTC by the Team lead, on `/cto/38`) No command that `main`'s guard refuses to a seat passes for that seat, but for the forms the Team lead has ruled right to pass; the regression that stopped the run is refused again, with tests that fail at 161a0a88.
- Invariants: all. Nothing under `skills/compaction-roleopt/` and no governing path changes.
- Review: two fresh reviewers at the first full head, one to pass commands that must be refused, one to find ordinary work that is refused.

### Contract: lane TidyBranch87
- Challenge: item 87 asks for it and merged branches pile up; the simpler road, GitHub's own setting, does not see merges made by this tool.
- May touch: `tools/merge.py` and its copy, `tools/test_merge_branch_tidy.py`, `docs/merge-tool.md`.
- Requires: item 87 in `board/BACKLOG.md`; `main` with LocalMerge (f958cf9d); the Architect's word on removing a lane's worktree and local branch, before the merge.
- Ensures: 1. After a merge the tool deletes the merged branch on origin, its clean worktree and its local ref, each only while it points at the merged head (item 87). 2. Nothing unmerged, changed, locked or in use is ever deleted; what is kept is named with its reason (item 87). 3. Exit codes, refusals and the pushed result are as on `main` in every case. 4. It holds together with `--local-branch` as `main` has it: a branch that was never on origin is not pushed, named to origin or lost. 5. The copies are byte-identical, the page is true, risky paths have tests that fail without them.
  Added 2026-12-22 19:24 UTC by the Team lead, copied from the Architect's ruling (`atrio-20261222-6/architect/11`; `docs/architecture.md`, convention 11): 6. Only the lane's own worktree, under the main checkout's `.worktrees/`, is removed; one kept elsewhere stays with a warning, and the local branch with it; with a test. 7. A `--local-branch` run skips the origin step whole.
  **Changed 2026-12-22 20:58 UTC by the Team lead** after two failed reviews, on `atrio-20261222-6/architect/12` (convention 11) and `/cto/44`; these replace ensures 1, 2 and 6: 1. After a merge has landed the tool deletes the merged branch on origin and its local ref, each only while it is at the merged head. 2. It removes no worktree and deletes, moves or renames no folder but its own scratch. Nothing unmerged is deleted: a local branch that any worktree has checked out, or on which a rebase or bisect is under way, stays. 6. When a worktree has the merged branch checked out, one printed line names the branch and that worktree; the page tells whoever clears it by hand what to look for first. Ensures 3, 4, 5 and 7 stand.
- Invariants: all.

### Contract: lane PublicCheck154
- May touch: `.github/workflows/check.yml`, one new test file under `tools/`, the lines of `docs/releases.md` or `docs/facts.md` that describe when the check runs (named to the Architect); no outside call.
- Requires: item 154 in `board/BACKLOG.md`; `board/decisions/2026-12-22-clear-old-public-check-runs.md`.
- Ensures:
  1. A push that changes only files under `board/` starts no run; one that changes anything else, a merge into `main` included, does.
  2. A newer push to an `issue/*` branch ends that branch's older run. No run on `main` is ever ended by a newer one, so a release's own commit keeps its run.
  3. `pull_request` and `workflow_dispatch` runs still start, and the jobs themselves do not change.
  4. A test reads the file and fails when 1 or 2 is undone; each GitHub rule it rests on is cited from GitHub's docs in the report.
  5. The finished text, as a diff, is ready for the CEO's page, in a commit of its own.
- Invariants: all.

## Lane Words28: the fix round

One list from the review (`board/reviews/issue-atrio-20261222-6-words28-a7fe48ab.md`: M, S, N) and the Architect's answer
(`docs/consults/atrio-20261222-6.md`: A), with one text where the two overlap. Quoted words are exact; a sentence may be fitted
to its paragraph if its meaning stays.

**STANDARD.md**
1. §7, the milestones bullet (M1, S8, A1), whole: "**Milestones, not steps.** Inside a brief the TL messages the CTO only at
   engineering acceptance, at a release's tag door, when the brief's grant is at risk, when a lane stops or §6 sends it to the
   CTO, for a waiver, on a CEO-gated path, after a revert (§2), on a P0 finding, on a question of scope or risk or another that is
   the CTO's to answer, and when asked. A lane's opening, verdict, fix round, merge or push is a dated line in the lane file and
   goes to no one. A hold, and its end, go only to a role whose own work must wait. Acks, check-ins and the lines of §8 stay. No
   role confirms another's step. These are reporting points, not the CEO's milestones (§10, §14 rule 5)."
2. §6, no endless loops (M1): "or need a waiver only the CEO may give" becomes "or need a waiver".
3. §3 CTO (M1): its list "the TL's milestone reports (§7), a grant at risk, a CEO-gated path or when asked" gains, after "a grant at
   risk,", "a waiver, a lane §6 sends to it,".
4. §6, the unmet ensures line (A2), whole: "An unmet ensures line is waived like any Must-fix, and only after its writer has
   changed the contract with a dated line in the lane file. The change alone waives nothing: a line loosened after a review
   found it unmet still needs the waiver."
5. §4 step 2, the lane's contract (S2), after its last sentence: "For an inherited line, its writer rules in its own file (§13
   rule 3) and the TL copies the change in, citing it."
6. §5, the worker's refusal (S4, A6): "ends with a report naming the line and what it saw" becomes "ends its turn with a report, as its
   final answer, naming the line and what it saw; that answer is its record, and the TL writes it in the lane file".
7. §5, the reviewer (S3): "a gap the worker did not list" becomes "an ensures line or a check the worker left undone and did not say so".
8. §5, the reviewer's output list (S5) gains: "the contract part: each ensures line, met or not met, with its evidence;".
9. §10, Estimates (S7): "the alarm goes to the grant's holder when" becomes "the alarm goes to the CTO when"; `docs/manual.md` the same.
10. §12, the tree (N1, A4): "(model: sonnet, effort: medium)" for the worker and the helpers, "(model: opus, effort: high)" for the reviewer.
11. §1 (N2): "A fork runs on its parent's model, so the Architect never forks." becomes "The Architect never forks: a fork runs on its
   parent's model and effort."
12. §1, Escalation (A5): "Workers never run on the deepest tier (Fable)."
13. §3 Architect (N3): "before it gives a release's docs line, or sooner when it chooses" gains "(with no release, at each milestone of §14)".

**skills/atrio/SKILL.md**
14. Section 3 step 5, the writes (M2), before "Then section 4": "Commit every file the page lists, `.claude/atrio.json` among them, by
   the road section 2 step 7 gives; never `.claude/settings.local.json`."
15. Where the one page names the push, in section 2 step 6 and section 3 step 5 (S1, A3): "Where a remote exists, it names the push of
   this window's commits (section 6), says that the record goes too, and lists every other commit on the branch that the remote
   does not have, since the push would publish those too."
16. Section 6, after the push sentence (S1, A3): "Push only if the page named it and the CEO did not exclude it. If other commits would go
   with them and the page did not list them, ask first. Never force a push. If the remote refuses it, or the CEO excluded it, the
   report says so, and says that the merge tool refuses every merge until these commits are on the remote's integration branch."
17. The variable first (S9): the paragraph moves from the top of section 3 to the end of section 1, and begins "**In either mode, before any
   study or audit,** write the `ATRIO_PY` variable where it is missing, ...". Section 2's and section 3's "nothing is written
   before this" sentences each except it. The case picked before a restart is picked the same way after it.
18. The definitions (S6): where section 3 says what they name, `effort:` has its value: medium for the worker and the helpers, high for the
   reviewer (STANDARD §12).

**The other files**
19. `docs/manual.md` part 4 step 4 (M3): "**One page before the project's files are written:**"; its list gains "the push to your remote,
   where there is one,"; and it ends "Before your yes, only one machine-local setting may be written, on a yes of its own; `/atrio` may
   then ask you to open a new window and type `/atrio` again."
20. `docs/manual.md` part 5 (M3): "names a model id for each seat" becomes "names a model id and an effort for each seat".
21. `skills/atrio/LOCAL.example.md`, the launch lines (S6): one sentence, "The Architect's line adds `--effort high`.", in the block's own style.
22. `plugins/claude-code/README.md`, "It sends" (A7): `/atrio` pushes the setup's commits once to your project's own remote, where it has
   one, on your yes.

**Added 2026-12-21 23:34 UTC, from lane Templates28's report**
23. STANDARD §5, the reviewer's output list: "the head commit it read, and one "Not checked" line" becomes "the head commit it read,
   and what it assumed and what it did not check, each on its own line". (Lane B's review template has the two lists.)

**Added 2026-12-21 23:47 UTC, from the delta review of 541f935** (`board/reviews/issue-atrio-20261222-6-words28-541f935c.md`), folded before
the CEO reads the text. Where 24, 25 or 30 replaces a sentence of items 14, 16 or 22, the newer text holds.
24. `skills/atrio/SKILL.md` section 6: the sentence "If the remote refuses it, or the CEO excluded it, the report says so, and says that
   ..." becomes "If `.claude/atrio.json` is not on the remote's integration branch when the window ends (the remote refused the push,
   the CEO excluded it, the page did not name it, git ignores the file, or it waits on a branch or a PR), tell the CEO so in the
   window's last message, and that the merge tool refuses every merge until it is there."
25. `skills/atrio/SKILL.md` section 3 step 5: "Commit every file the page lists that git does not ignore, `.claude/atrio.json` among them,
   by the road section 2 step 7 gives; never force-add one, and never commit `.claude/settings.local.json`."
26. `skills/atrio/SKILL.md`, on a compacted reviewer: "the TL tells the CTO" becomes "the TL notes it in the lane file".
27. `skills/atrio/LOCAL.example.md`, the launch lines: "Each line also names its seat's effort, `--effort <effort>`: `high` for the Architect;
   the reference runs use `medium` for the CTO and the TL."
28. `skills/atrio/SKILL.md` section 2 step 7, with its commit road: "`.claude/settings.local.json` is never committed."
29. STANDARD §5, the reviewer's output list: the contract part's line gains "each invariant touched, and any change to the contract;".
30. `plugins/claude-code/README.md`: "`/atrio:atrio` pushes the commits of its own window, at the setup and at any later run, to your project's
   own remote, where it has one, on your yes".
31. `skills/atrio/SKILL.md` section 1's heading: "## 1. Inventory, read-only, then the interpreter variable"; every reference to it follows.

**Added 2026-12-22 00:00 UTC, from the check of 51db5cc** (`board/reviews/issue-atrio-20261222-6-words28-51db5cc8.md`): the last three.
32. The sample launch line in `skills/atrio/LOCAL.example.md` and `docs/manual.md`, the same in both:
   `claude --model <model id> --effort <effort> --autocompact <autocompact>`.
33. `skills/atrio/SKILL.md` section 6, the record: "in this window, and commit it by the road section 2 step 7 gives for governing files"
   becomes "in this window, and, where git does not ignore it, commit it by the road section 2 step 7 gives for governing files;
   never force-add it".
34. `plugins/claude-code/README.md`, "It sends": after "at the setup and at any later run," comes "and any earlier unpushed commits the page
   lists,".

**Added 2026-12-22 00:11 UTC, on `/cto/4`:**
35. `skills/atrio/SKILL.md` section 2 step 6 and section 3 step 5: "says that the record goes too" becomes "says that the record goes too,
   where git does not ignore it". Nothing else is folded; what its check finds goes to the backlog.

## Notes for the lanes

- **A:** find each place in the standard by its words, not by the proposal's line numbers. Claude Code 2.1.354, not
  2.1.353. Not touched: the gauge, its hooks, their setup text, STANDARD section 8.
- **At 2.8's cut, not in lane A:** the README's badge and its "v2.7 is the working version" line; the sentence of
  `docs/facts.md` above, once the tag exists.
- **D:** the TL's line 8 and the CTO's line 12 read as `docs/consults/atrio-20261222-6.md`, "Who decides what", gives them.
- **D also carries (`/cto/3`):** in the three role skills, part 1's text of `docs/consults/atrio-20261222-7.md`, checked against
  2.8's final wording, with its condition for a window whose guard or gauge does not run; cut 7's backlog wording in the
  CTO's; the state file's cap of 10,000 characters in the three `-oldtonew` skills only. Each role skill stays under 13,000
  characters. The pilot's report states the drop in the first request from the settings window (`atrio-20261222-8`), if it
  was applied, and takes it out of the comparison.
- **C and D:** the role hook's matcher does not list Monitor (`ROLE_MATCHER` in `tools/atrio_check.py`, and the three role
  skills): the check in C, the skills in D, together.

## Lane Joined28: the one fix round (from 6d2708c)
From the Architect (`atrio-20261222-6/architect/4`), all taken as written; the review's findings are added when they come.
1. `docs/releases.md`, step 6: "**v2.7.2 skips this step:** it ships without the plugin files, and its note says" becomes "**v2.7.2 and v2.8 skip this step:** they ship without the plugin files, and their notes say".
2. `docs/releases.md`, "Limits", last line: "and v2.7.2 skips it" becomes "and v2.7.2 and v2.8 skip it".
3. `docs/releases.md`, step 1, after "A release is never cut from a branch.": "**One exception, decided by the Architect on 2026-12-22:** v2.8's content and its cut are one branch, with one review and one merge run (brief `atrio-20261222-6`). What the rule protects still holds: the tag is on a merge commit on `main`."
4. `docs/facts.md`, "Install", and `docs/adopting.md`, step 2: "the newest, `v2.8`" becomes "the newest, `v2.8`, from its tag on".
5. `docs/facts.md`, "As of", the first two sentences and the list become: "2026-12-22, for v2.8's cut. The whole page was read that day at `5d3e75f`, the commit tagged `v2.7.2`; for v2.8, "Version", "Install" and the public check under "Limitations" were changed." The last sentence stays.
6. `docs/manual.md`, part 10, the row on "no seat file": "type the role command again in the window that should hold the seat" gets ", with its name for a second team lead". **6 to 8: one commit of their own, on the CEO's go only.**
7. `docs/manual.md`, part 5: "is launched with its model and its auto-compact setting, both from your profile" becomes "is launched with its model, its effort and its auto-compact setting, all from your profile"; in "In the VS Code panel", after "type `/model <the seat's model>`": ", set the seat's effort".
8. `docs/manual.md`, part 12: "**Seat:** one of the three roles, held by one window at a time." becomes "**Seat:** a role's place, held by one window at a time: the CTO's, the Architect's, the TL's, and one more for each further team lead."
9. `skills/atrio/RELEASE.md`, the `/atrio` bullet, one more sentence: "It also sets the interpreter variable first, so that the restart this needs comes before any work."
10. The note, from the CTO (`/cto/18`): the live run's result and the weak spot are in at deaf5b2b; the 90 minutes only if MergeLimit merged first.
11. `docs/gauge-failures.md`, the bullet "A seat's own state file (v2.7.2)" (`atrio-20261222-6/architect/5`): its last sentence ("No setting of this repository uses it, and no signing run has seen a named seat.") becomes: "No setting of this repository uses it. In one headless trial on Windows 11 on 2026-12-22 a named seat went through one whole cycle on its own seat file and state file (`board/reviews/live-cycle-named-tl-20261222.md`). That trial is not a signing, and no signing run has seen a named seat. **A limit:** the gauge's lines at a hand-over, a compaction and a resume name the role's command or skill without the seat's name ("boots again as /<p>-tl"). In the window that holds the named seat this keeps the seat. In a new window, type the command with the name: without it, it takes the plain seat. The mend waits for the next release that is signed."
12. `skills/atrio/RELEASE.md`, "The weak spot", last sentence: "After either, run section 7 again, before anyone types that command."
13. From the review (`board/reviews/issue-atrio-20261222-6-joined28-deaf5b2b.md`): S1, N1 and N2.

## Lane states
- 2026-12-22 21:32 UTC Lane TidyBranch87: the third review PASSES f0d628ba0821d570c7d432ee1c85d5b77359194e with minors (Opus 5.6, 105k tokens of context, no compaction): no must-fix, 13 of 13 injected faults caught. Merging on its verdict board/reviews/issue-atrio-20261222-6-tidybranch87-f0d628ba.md. The minors do not hold the merge: nothing is lost by them, and a new head would cost a fourth review. Left for the backlog, one small change: the message and the page say 'first-parent line' (S1), the page names the second warning form (S2), update-ref with --no-deref (N1), detached commits in the by-hand list (N2), one long line (N3). N4 is the Architect's.
- 2026-12-22 21:07 UTC Lane TidyBranch87: the worktree removal is out, pushed at f0d628ba0821d570c7d432ee1c85d5b77359194e (43 passed: its own tests and the copy comparison). A fresh Opus 5.6 review of that head is on, the third; it also shows whether a test fails when the removal is brought back, which the worker could not try.
- 2026-12-22 21:03 UTC Lane HarnessMap43: PASS-WITH-MINORS at c2be42da2cd1ae3a718ad78747cfef524f60c2d5; the one minor is a line of the Architect's consult, not of the branch. Merging on its verdict board/reviews/issue-duet-43-harness-map-c2be42da.md, once the bench's hold ends.
- 2026-12-22 21:01 UTC Lane HarnessMap43 (PR 14): free since cto/43; a worker makes the one edit (judging unlisted tools comes with v2.9), then a short fresh check and the merge run, which waits for the bench's early look. The footers of PR 14 and PR 11 are taken off.
- 2026-12-22 20:58 UTC Lane TidyBranch87: narrowed to the two branch deletes (architect/12, cto/44); the contract's ensures 1, 2 and 6 are replaced, dated. One fresh Sonnet 5.6 worker takes the worktree removal out of the code, the tests and the page; then a fresh Opus 5.6 review. 2M central, 3M at most for both.
- 2026-12-22 20:57 UTC Lane TidyBranch87: the second review FAILS db912a86 (Opus 5.6, 112k tokens of context, no compaction): four must-fixes, each shown, all in the removal of the worktree; the deletes on origin and of the local ref held. Record `board/reviews/issue-atrio-20261222-6-tidybranch87-db912a86.md`. Lane so far 5.1M. Challenged again (STANDARD section 6): what piled up was branches; each round finds another way in which removing a folder loses work. Proposal: the tool deletes the two branches, a checked-out local branch is kept with its worktree and named in one line, and no folder is ever removed. Put to the Architect and the CTO (atrio-20261222-6/tl/48); no worker before the answer.
- 2026-12-22 20:49 UTC Lane TidyBranch87: the fix round is done and pushed at db912a86f3e2905f56dad0992a152acef8ad3432; the merge tests at 84e848c0: 417 passed, 3 skipped, 2 failed on one test's name, renamed since and passing. A fresh Opus 5.6 review of that head is on, beside the probe; it runs no large test set. Open question from the worker: outside Windows a worktree in use is still removed.
- 2026-12-22 20:12 UTC Lane HarnessMap43: free by `/cto/43`: one edit (judging unlisted tools comes with 2.9), one short check, its merge run, behind the probe of brief `atrio-20261222-21`.
- 2026-12-22 19:52 UTC Lane TidyBranch87: our review FAILS fc7f9943 (Opus 5.6, 99k tokens of context, no compaction): five must-fixes, two should-fixes; record `board/reviews/issue-duet-87-merge-deletes-branch-fc7f9943.md`. Its six commits are moved onto today's `main` without a conflict, on `issue/atrio-20261222-6-tidybranch87`; a fix round is open there (a fresh Sonnet 5.6 worker), then a fresh Opus 5.6 review of the merged result. Fix round and review: 3M central, 5M buffered.
- 2026-12-22 19:24 UTC Lane TidyBranch87: the Architect says yes to the rule, on two conditions (ensures 6 and 7); the head predates both, so a fix round on today's `main` follows its review in any case. The Team lead ends a lane's worker before its merge run.
- 2026-12-22 19:21 UTC Lane TidyBranch87: opened for our own review at fc7f99432e5a1bdf829b62a1631743814c668e21; it merges into `main` without a conflict. One fresh Opus 5.6 review, on the head and on its merge with `main`; the author's own reviews do not stand for ours.
- 2026-12-22 19:21 UTC Lane HarnessMap43 (PR 14): by `/cto/42` it waits for the CEO's answer on the guard, then one edit, one short check, one merge run.
- 2026-12-22 19:20 UTC Lane HarnessMap43 (PR 14): HELD by the Team lead before its merge run; the reason is with the CTO (`atrio-20261222-6/tl/46`). One sentence of the page, on what the guard is to do next, is also no longer true since GuardQuote28 stopped, so it needs one small edit and a short check first.
- 2026-12-22 19:09 UTC Lane GuardQuote28: STOPPED, unmerged, by `/cto/39`: the short review FAILS e68c21050954cab9cdaa81509387d43144d3a7f5 with one must-fix; record `board/reviews/issue-atrio-20261222-6-guardquote28-e68c2105.md` (Opus 5.6, 111k tokens of context, no compaction). `main` keeps its guard; the branch stays local, never pushed. This round measured 2.2M against 3M / 5M. What stays open, with a proposal, is with the CTO, privately.
- 2026-12-22 18:45 UTC Lane GuardGaps171: CLOSED unmerged by `/cto/39`; its branch stays local at 8d5005afef61500aa14c4ea0e61ab50ceb5def2f, never pushed. Measured 37.6M tokens against 9M central, 14M buffered. The Team lead went once through what it leaves open against the CEO's bar (72 commands judged): five kinds could be typed by mistake; they are named to the CTO privately, with a recommendation; the rest are named limits. The guard's page gets the freeze from the Architect.
- 2026-12-22 18:44 UTC Lane GuardQuote28: the fix is built at e68c21050954cab9cdaa81509387d43144d3a7f5, one commit, LOCAL (Sonnet 5.6, 102k tokens of context; 3482 passed, 1 skipped); over 6,251 judged commands nothing refused at 161a0a88 passes. Five that `main` refuses pass, as before; the Team lead rules them right to pass or a named limit under `board/decisions/2026-12-11-guard-review-bar.md`. One short fresh Opus 5.6 review is running on that bar.
- 2026-12-22 18:43 UTC Lane GuardGaps171: the Architect has answered (`atrio-20261222-6/architect/10`, `docs/consults/atrio-20261222-6-2.md`): freeze the reader of shell text at the plain forms the page lists, hold the rules at the push and the merge, and next refuse less ordinary work. Its advice on item 171: phase 1 is not merged and gets no further round, phase 2 is dropped, phase 3 becomes two narrow readings. The Team lead agrees and takes it to the CTO: (a) close the lane, its branch kept local as a source; (b) the page's freeze sentence and the bar of `board/decisions/2026-12-11-guard-review-bar.md` in every guard review's brief, about 1M; (c) the two readings, 3M / 5M, a new lane; (d) the check at the push and the rest with 2.9. The sizes are the Architect's guesses.
- 2026-12-22 18:38 UTC Lane GuardQuote28: `/cto/38` takes option A: the one must-fix by its tried fix (one Sonnet 5.6 worker), a short fresh Opus 5.6 review, then the run by the private road; 3M / 5M. Item 171 RESTS at 8d5005af, local; the Architect is asked one question on the root (`atrio-20261222-6/tl/40`, 3M / 6M), its details in the private folder.
- 2026-12-22 18:35 UTC Lane GuardGaps171, CHALLENGED AGAIN after its second failed round (STANDARD §6). Measured: 37.6M tokens for phase 1 (build 6.9M, its two reviews 6.0M, the fix round 14.2M, the two delta reviews 10.5M) against 9M central, 14M buffered; the fix round alone passed the lane's buffered size and the Team lead saw it only after the reviews. Does it serve the outcome: yes, but each round that mends one spelling opens or misreads another. So no further round starts without the CTO. Options: **A (recommended):** GuardQuote28 alone gets its one must-fix (a narrow edit that only adds a reading, already tried), a short review and its merge run, 3M / 5M; phase 1 of item 171 waits as it is, local, and the Architect is asked whether a guard that reads shell text by hand is the right root before anything more is spent on it. **B:** one last round that folds both tried sets of fixes into phase 1, two delta reviews, and one merge with GuardQuote28, 14M / 22M; phases 2 and 3 are sized anew. **C:** both lanes stop; `main`'s guard stays as it is.
- 2026-12-22 18:34 UTC Lane GuardGaps171: phase 1's fix round FAILED both delta reviews at 8d5005afef61500aa14c4ea0e61ab50ceb5def2f (Opus 5.6, 205k and 284k tokens of context, no compaction): one must-fix each, one of them inherited from GuardQuote28; every must-fix and should-fix has a tried fix, and with each set the guard tests pass (3796 passed, 1 skipped). Second failed round: the lane is challenged again before any other.
- 2026-12-22 18:34 UTC Lane GuardQuote28: its merge run was STOPPED by the Team lead at 18:34 UTC, before anything was merged or pushed: a later review found one must-fix in 161a0a88 itself, a regression against `main`, and the Team lead reproduced it. The record of 161a0a88 now says FAIL. That head does not merge.
- 2026-12-22 18:11 UTC Lane GuardQuote28: Merging on its verdict `board/reviews/issue-atrio-20261222-6-guardquote28-161a0a88.md` at 161a0a887968793aae2ec1e5b7d5ce85fc781491, on `atrio-20261222-6/cto/37`, with `--local-branch`: the branch was never pushed. No CEO-gated path.
- 2026-12-22 18:11 UTC Lane LocalMerge MERGED at f958cf9de24627df77f0595e1cf6bd41399ade3e: required check 6264 passed, 5 skipped in 43:16, and one board-only re-merge.
- 2026-12-22 17:23 UTC Lane LocalMerge: Merging on its verdict `board/reviews/issue-atrio-20261222-6-localmerge-6a1c4337.md` at 6a1c43379450a644eff499f3abed459120d7b5f1 (branch head 0ec1f9b63d6f3b95fea687ec0b374d99c52ff409, one docs commit on top) and the CEO's go `board/decisions/2026-12-22-go-local-branches-in-the-merge-tool.md`, on `atrio-20261222-6/cto/37`.
- 2026-12-22 17:02 UTC Lane README (brief atrio-20261222-17, part B): built by a Sonnet 5.6 worker (104k tokens of context) and reviewed (Opus 5.6, 97k): PASS-WITH-MINORS at 0d648d1fc5c67b89c12877e09d28af258453a96a, no must-fix; both texts equal the approved page. READY; it waits for the go record and its turn.
- 2026-12-22 16:58 UTC Lane GuardGaps171: phase 1's fix round is open: a fresh worker on Opus 5.6, since the first round failed both reviews.
- 2026-12-22 16:41 UTC Lane GuardGaps171: side A's review FAILED phase 1 too (Opus 5.6, 227k tokens of context): two must-fixes, both with tried fixes. One fix round for both reviews is next.
- 2026-12-22 16:41 UTC Lane GuardGaps171: side B's review FAILED phase 1 (ordinary work refused; Opus 5.6, 172k tokens of context): one must-fix with a tried fix. Side A still runs. One fix round for both follows, after the Team lead's hand-over.
- 2026-12-22 16:37 UTC Lane LocalMerge: PASS-WITH-MINORS at 6a1c43379450a644eff499f3abed459120d7b5f1 (Opus 5.6, 100k tokens of context), no must-fix; record `board/reviews/issue-atrio-20261222-6-localmerge-6a1c4337.md`. Its three docs points are in at 0ec1f9b63d6f3b95fea687ec0b374d99c52ff409. READY; it waits for the CEO's go.
- 2026-12-22 16:27 UTC Lane LocalMerge: built and pushed at 6a1c43379450a644eff499f3abed459120d7b5f1 (Sonnet 5.6, 177k tokens of context; test_merge.py 305 passed, 3 skipped): the option `--local-branch`. In review (Opus 5.6, high). For the backlog: the guard lets every role window run the merge tool, not only the Team lead's, today as well.
- 2026-12-22 16:20 UTC Lane GuardGaps171: phase 1 is built (Sonnet 5.6, 222k tokens of context; 3672 passed, 1 skipped) and is in two Opus 5.6 reviews, one for each side.
- 2026-12-22 16:09 UTC Lane GuardQuote28: PASS at 161a0a887968793aae2ec1e5b7d5ce85fc781491, the lane in one commit, the guard's code unchanged since the Team lead's tests; record `board/reviews/issue-atrio-20261222-6-guardquote28-161a0a88.md`. READY; it stays local until the CEO's answer or the merge tool's new way.
- 2026-12-22 16:03 UTC Lane GuardGaps171 (item 171): opened by `atrio-20261222-6/cto/34` on a local branch from GuardQuote28's one commit, never pushed. High-assurance; 9M / 14M, limit 18M; three phases, one Sonnet 5.6 worker on the first. Its brief and findings are private until it merges.
- 2026-12-22 15:45 UTC Lane LocalMerge: opened by `atrio-20261222-6/cto/35`, one Sonnet 5.6 worker (medium): the merge tool takes, by a named option, a branch that is only in this repository. High class; 3M central, 5M at most. Its merge waits for the CEO's go on the reviewed head.
- 2026-12-22 15:45 UTC Lane GuardQuote28: its merge run was refused at once and nothing changed: the merge tool takes a branch only from origin, and this one stays local by `/cto/7` (e). By `atrio-20261222-6/cto/34` it waits for the CEO's answer; meanwhile it becomes one commit with a short review of the new head. Item 171's lane opens on a local branch from that head, never pushed.
- 2026-12-22 15:42 UTC Lane GuardQuote28: Merging on its verdict `board/reviews/issue-atrio-20261222-6-guardquote28-c8f0b2ca.md` at c8f0b2ca815eeb645fed6ec2d9f94f29c4fdcbd5, on `atrio-20261222-6/cto/33`. The Team lead's guard tests on that head: 3461 passed, 1 skipped; 42 passed; 10 passed; the replay of 57,225 answers to real commands frees nothing and refuses nothing newly to the seat that ran it. No CEO-gated path. The branch goes public with this merge.
- 2026-12-22 15:35 UTC Lane MergeLimit MERGED at 09fe10353d6b6a3e2631174998742f97399324c4: required check 6250 passed, 5 skipped in 35:30. The merge tool's limit is 90 minutes from now on. The Architect's docs line, if any, may go.
- 2026-12-22 15:28 UTC Lane GuardQuote28: choice A is built and reviewed: PASS-WITH-MINORS at c8f0b2ca815eeb645fed6ec2d9f94f29c4fdcbd5, no must-fix; record `board/reviews/issue-atrio-20261222-6-guardquote28-c8f0b2ca.md`. Three Sonnet 5.6 rounds (96k, 93k, 57k tokens of context) and three Opus 5.6 reviews (110k, 198k, 59k). The branch stays local until its merge. Left: the Team lead's large guard tests, after MergeLimit's run.
- 2026-12-22 14:59 UTC Lane MergeLimit: Merging on its verdict `board/reviews/issue-atrio-20261222-6-mergelimit-a8e0632d.md` at a8e0632deea1c9e173f5dd9cd9052ab07884da04 and the CEO's yes `board/decisions/2026-12-22-go-merge-limit-90-minutes.md`; its public check is green; both holds ended by `atrio-20261222-6/cto/31`; the Architect holds nothing. This run is itself still under the 60-minute limit.
- 2026-12-22 12:47 UTC Lane GuardQuote28: the delta review FAILS e170db3 (Opus 5.6, high; about 142k of context, no compaction): three must-fixes, all in the round's one loosened reading; the rest of the round is right; record `board/reviews/issue-atrio-20261222-6-guardquote28-e170db3c.md`. The lane STOPS: `/cto/29` allows no further round. The TL proposes to take that one reading out, back to what two reviews passed at 30a73ac, and to keep the rest (`atrio-20261222-6/tl/32`).
- 2026-12-22 12:41 UTC Lane D: the `/atrio` window's texts are READY: the last short check passes with two sentences on the steps page (Opus 5.6, high; about 67k of context, no compaction), both replaced in the reviewer's words. The window waits for NamedTests' merge, and so for the end of `hold/bench-atrio-run`.
- 2026-12-22 12:39 UTC Lane GuardQuote28: fix round 2, the last, is in at e170db3 (Opus 5.6; about 202k of context), local; its new reading is narrower than the reviewer's proposal, and the TL rules that this stands: a few forms stay refused, and the guard's page names them. A fresh Opus 5.6 delta review of both sides is running.
- 2026-12-22 12:35 UTC Lane D: the `/atrio` window's texts: the delta review passes part A, part B and the steps with minors (Opus 5.6, high; about 145k of context, no compaction), no must-fix. Its four should-fixes come with exact words (a too strong sentence on the public check, a hold for the other roles during the window, what follows a failure between the two commits, no machine path in the record); a Sonnet 5.6 worker makes them and tries the real commits on a scratch copy. Then a short check of the changed lines, and "ready" to the CTO.
- 2026-12-22 12:30 UTC Lane D: the `/atrio` window's texts: fix round 1 is done (Sonnet 5.6; about 183k of context): all findings of both lists; the window now writes in two commits, so that the second Team Lead can be taken back alone, and its check catches each of 34 blocks when it is taken out. A fresh Opus 5.6 delta review is running.
- 2026-12-22 12:27 UTC Lane GuardQuote28: both fresh reviews pass 30a73ac with minors, no must-fix (Opus 5.6, high; about 181k and 160k of context, no compaction); record `board/reviews/issue-atrio-20261222-6-guardquote28-30a73acb.md`. One last narrow round is with an Opus 5.6 worker (the lane failed a round before), local commits only; then a delta review, the large tests after the hold, and the merge at a time the CTO names. The leftovers are proposed as a lane of their own (`atrio-20261222-6/tl/30`).
- 2026-12-22 12:24 UTC Lane GuardQuote28: the first of two reviews at 30a73ac: PASS-WITH-MINORS (Opus 5.6, high; about 181k of context, no compaction): no must-fix and no regression against `main`; seven should-fixes, and a few sentences of the guard's page that are not fully true. It also names six older gaps outside the lane, for the CTO to rank. All details are kept privately. The second review, on ordinary work refused, is running; the record is written when both are in.
- 2026-12-22 12:24 UTC Lane D: the `/atrio` window's texts: the Opus 5.6 review (high; about 191k of context, no compaction) gives part A PASS-WITH-MINORS, part B FAIL and the steps FAIL, one must-fix each: a Team Lead is not told to leave another's lanes alone, and the CEO is not asked in words about two settings files. The Architect's six findings (`atrio-20261222-6/architect/9`) overlap. One fix round for both lists is with a fresh Sonnet 5.6 worker; then a fresh delta review.
- 2026-12-22 12:21 UTC Lane HarnessMap43: PASS at 9e7eb21 (Opus 5.6, high; no compaction), nothing to fix; record `board/reviews/issue-duet-43-harness-map-9e7eb21e.md`. READY; it merges after `hold/bench-atrio-run`, behind NamedTests and MergeLimit, since nothing waits for it.
- 2026-12-22 12:19 UTC Lane HarnessMap43: the fixes are in at 9e7eb21 (Sonnet 5.6; about 86k of context); a fresh Opus 5.6 delta review is running.
- 2026-12-22 12:17 UTC Lane HarnessMap43: opened on `/cto/28` (3): the AGENTS.md draft stays in the page, with a note on top; one Sonnet 5.6 worker makes should-fixes 1, 3, 4, 5 and the three Nices of `board/reviews/duet-item-43-harness-map-fbc33afb.md`.
- 2026-12-22 12:16 UTC PR 14: PASS-WITH-MINORS at fbc33afb, no must-fix, five should-fixes; record `board/reviews/duet-item-43-harness-map-fbc33afb.md`. One question on its AGENTS.md draft is with the CTO; the fixes follow the answer.
- 2026-12-22 12:16 UTC Lane D: the `/atrio` window's texts are drafted outside the repository and in review (the Architect; a fresh Opus 5.6 reviewer). Nothing is applied before the CEO's window.
- 2026-12-22 12:13 UTC Lane GuardQuote28: moved onto `main` at 451b1b1d with no conflict, its five commits unchanged; head 30a73acb, local. Two fresh Opus 5.6 reviews are running (what gets past; ordinary work refused), reading and small probes only while `hold/bench-atrio-run` is on. The guard's larger test files run after the hold. PR 14's document review runs beside them.
- 2026-12-22 12:07 UTC Lane Joined28: v2.8 IS TAGGED at cbc69bdf (the CTO, on the CEO's go). Lane D's texts and the steps for the CEO's `/atrio` window are being prepared outside the repository by a Sonnet 5.6 worker.
- 2026-12-22 11:27 UTC Lane Joined28: the public check on cbc69bdf is green on Windows, Linux and macOS (run 51041111003, six jobs). The tag waits for the CEO's go.
- 2026-12-22 11:04 UTC Lane Joined28: MERGED at cbc69bdf2e2a4f2cc5b4f19c8b9436c4ef83c5ae. The suite: 6250 passed, 5 skipped, in 34 minutes 6 seconds. The TL's two board commits during the run made the tool merge once more onto the new base; its 45 marked tests passed there. The public check on the merge runs (51041111003). Spend of this day so far, all seats and all work (v2.7.2 and v2.8 together, not told apart): 413.6M, of it the TL's sub-agents 75.6M; the named seat's live run, 12.2M, is not in that figure.
- 2026-12-22 10:28 UTC Lane Joined28: Merging on its verdict `board/reviews/issue-atrio-20261222-6-joined28-1995a319.md` at 1995a3194783cd942f535a96d65098f2614d9ea1 and the CEO's go `board/decisions/2026-12-22-go-v2-8-joined-branch.md` (`/cto/25`).
- 2026-12-22 10:22 UTC Lane Joined28: PASS-WITH-MINORS at 1995a319 (Opus 5.6, high; about 78k of context), no must-fix; record `board/reviews/issue-atrio-20261222-6-joined28-1995a319.md`. One should-fix in the gated paragraph (its retry has no end in rare states): the CTO decides, with the TL's advice to leave it for the backlog unless the benchmark's practice shows a stall.
- 2026-12-22 10:18 UTC Lane Joined28: one commit on 1cdb712a, head 1995a319, pushed: the Architect's paragraph on the guard's test in `skills/atrio/SKILL.md` (gated; `/cto/23`, word for word by script) and one line in the note. It comes out alone on the CEO's no. In a short review (Opus 5.6).
- 2026-12-22 09:41 UTC Lane GuardQuote28: fix round 1 is written, local (Opus 5.6; about 209k of context): all must-fixes mended, each with a test; 1527, 628 and 1271 tests pass in the guard's four test files. One kind of command stays refused although it can be ordinary work: the TL rules that this stands, since the refusal says why and what to type. Next, after v2.8's merge: the move onto `main`, then a fresh review.
- 2026-12-22 09:38 UTC Lane Joined28: the fix round PASSES at 1cdb712a (Opus 5.6, high; about 98k of context), no finding; record `board/reviews/issue-atrio-20261222-6-joined28-1cdb712a.md`. Three places are not in the list above: the manual's sentence reads "set the seat's effort, and type the role command" (`/cto/20`); `docs/releases.md` step 6 has a second source and `docs/INDEX.md`'s row on it says v2.7.2 and v2.8 (`/architect/6`). READY: the merge waits for the CEO's yes on the version lines and the manual, the CTO's go record and the quiet hold.
- 2026-12-22 09:38 UTC Lane Joined28: head 1cdb712a, pushed: since 0f66a4e9 only three docs places (the manual's clearer sentence, `/cto/20`; two from the Architect). THE DOCS LINE for v2.8 is given (`atrio-20261222-6/architect/6`), and it holds for this head. The small review is sent the new head.
- 2026-12-22 09:36 UTC Lane Joined28: the one fix round is in at 0f66a4e9, pushed (Sonnet 5.6, medium; about 106k of context; three commits, the manual last and alone). All items are placed; the TL mended one sentence of the note (its known defects are all in 2.7.2 too). Its tests pass. A fresh Opus 5.6 reviewer reads the delta from deaf5b2b.
- 2026-12-22 09:36 UTC Lane MergeLimit: its public check is green at a8e0632d. It waits for the CEO's yes.
- 2026-12-22 09:32 UTC Lane Joined28: REVIEWED PASS-WITH-MINORS at deaf5b2b (Opus 5.6, high; about 160k of context), no must-fix; record `board/reviews/issue-atrio-20261222-6-joined28-deaf5b2b.md`. All 28 undone rules were caught; no guard decision changed over 22,500 cases. The one fix round is with a fresh Sonnet 5.6 worker: wording only, the manual in a commit of its own; then a small review of that delta, since the release note ships.
- 2026-12-22 09:24 UTC Lane Joined28: v2.8's cut is on it, head 6d2708c, pushed (Sonnet 5.6, medium; about 172k of context; five commits, the version lines alone in 099379b). Moved onto today's `main`; one docs conflict, settled with the Architect's v2.8 words. The gauge's code and section 8 are unchanged since v2.7.2. The public check starts on a push and a second push ended the first run, as the CEO asked to see. In its one review (Opus 5.6) and with the Architect for the docs line.
- 2026-12-22 09:24 UTC Lane GuardQuote28: fix round 1 is open (Opus 5.6, after a failed review); local, never pushed before its merge.
- 2026-12-22 09:06 UTC Lane Joined28: BUILT and pushed at af18d839 (Sonnet 5.6, medium; about 103k of context; 45 commits: the six lanes' 42 and three small ones for `docs/facts.md`, `docs/INDEX.md` and the brief's template). The gated files equal their approved heads but for `main`'s own approved lines (compared by the TL). 16 test files pass after one mend; the whole suite has not run. The push started a public run. Next: v2.8's cut on top, then the one review; the named seat's live cycle runs beside them on this head.
- 2026-12-22 09:02 UTC Lane MergeLimit: reviewed PASS-WITH-MINORS at a8e0632 (Opus 5.6, high; about 61k of context), no must-fix; record `board/reviews/issue-atrio-20261222-6-mergelimit-a8e0632d.md`. READY: its merge run starts on the CEO's yes. For the backlog: a project's own check whose child process hangs is not ended at the limit on Windows (there before).
- 2026-12-22 08:58 UTC Lane MergeLimit: built and pushed at a8e0632 (Sonnet 5.6, medium; about 74k of context; one commit): 3600 becomes 5400 in the tool and its copy, one dated docs line follows it. Nothing else depends on the limit by its worker's search. In a short review (Opus 5.6, high); its merge waits for the CEO's yes.
- 2026-12-22 08:57 UTC Lane MergeLimit: opened, one Sonnet 5.6 worker (medium). Why: the same 6,207 tests took 36 minutes at 05:51 UTC and 56 at 07:09 UTC, every part 1.6 to 2.2 times slower; the machine's speed varies, the virus scanner is the likeliest cause and not proven, and the new tests cost a few minutes at most. Running the tests in parallel is for the next release.
- 2026-12-22 08:52 UTC Lane Joined28: the worker stopped where `main` had changed a gated file too (`docs/vision.md`, 3c47bca, approved by the CEO for v2.7.2). The two approved changes stand on different lines and need no new words, so both are kept; the same for `check.yml` (Words28's version line, PublicCheck154's rules). It goes on.
- 2026-12-22 08:50 UTC Lane Joined28: opened on the CTO's "tagged" and the CEO's three goes; one Sonnet 5.6 worker (medium).
- 2026-12-22 08:17 UTC Lane GuardQuote28: OUT of v2.8 (`/cto/14`). The second review (Opus 5.6, high; about 150k of context) also fails 404daa2: one must-fix, ordinary work wrongly refused, and two should-fixes; it had a compaction, so it counts as findings and not as a verdict. All findings are kept privately; one fix round and a fresh review follow once the joined branch is in review.
- 2026-12-22 08:17 UTC The probe of `/cto/12` (for the Architect, `docs/harness-facts.md`): Claude Code 2.1.354, Linux, Haiku 5.5, two print-mode sessions with `--input-format stream-json` held open, each with `--name`, `--settings` holding `crossSessionInbound: "accept"`, bypassPermissions, one configuration folder. A message sent by the one with SendMessage started a turn in the other, idle one, with no input of its own (the stream shows the message's origin as `peer`); a user line "/ping" sent afterwards on its input ran that project skill. Seen once; not tried: two messages at once, a message inside a turn, a compaction. About 0.15M tokens, counted for `atrio-20261222-14`.
- 2026-12-22 08:17 UTC The lab's leftovers are gone (`/cto/11`): 1,188 files of evidence checked by hash against a private copy first.
- 2026-12-22 08:10 UTC Lane GuardQuote28: the first review FAILS 404daa2 (Opus 5.6, high; about 182k of context): four must-fixes, eight should-fixes; record `board/reviews/issue-atrio-20261222-6-guardquote28-404daa24.md`, its details kept privately. The second review, on wrong refusals, is running; both lists go into one fix round.
- 2026-12-22 07:12 UTC Lane GuardQuote28: both reviewers have read 404daa2 whole and hold their probes for the quiet hold's end; no verdict yet. Each expects to confirm at least one must-fix.
- 2026-12-22 07:04 UTC Lane GuardQuote28: built at 404daa2 (local; Sonnet 5.6, medium; about 227k of context; four commits): its worker reports all six ensures met; the six guard and copy test files pass at the last full run. Replaying this machine's own commands through both guards, six of 66,782 answers were newly refused: two rightly, two mended, two not yet confirmed as mended. In two reviews (Opus 5.6, high), reading first. Left for after the quiet hold: `test_merge.py -k guard`, `test_atrio_check.py -k "guard or probe"`, and the replay.
- 2026-12-22 06:42 UTC Lane GuardQuote28: opened (`/cto/9`), one Sonnet 5.6 worker (medium), local commits only; then two fresh Opus 5.6 reviews. The reviews of PR 16, 14 and 11 start when v2.7.2's merge run is over.
- 2026-12-22 06:52 UTC Lane PublicCheck154: S1, N1 and N2 are in, head 54a574e (local; Sonnet 5.6, medium; about 80k of context; two commits, one comment line in `check.yml` alone in the first); targeted tests passed. Its diff goes to the CTO on one page with SeatWords; the joined branch's review reads the three changes.
- 2026-12-22 06:50 UTC Lane PublicCheck154: reviewed PASS-WITH-MINORS at 3eeca7d (Opus 5.6, high; about 69k of context), no must-fix; record `board/reviews/issue-atrio-20261222-6-publiccheck154-3eeca7d2.md`. S1, N1 and N2 are folded by a fresh Sonnet worker before the CEO's page, and the joined branch's review reads them. S2 is a condition of the merge: a run of the expression seen on GitHub, after v2.7.2's tag.
- 2026-12-22 06:48 UTC Lane PublicCheck154: built at 3eeca7d (local; Sonnet 5.6, medium; two commits, `check.yml` alone in the first): board-only pushes start no run, a newer push to an issue branch ends the older run, `main`'s runs share no group. Its test, 3 passed, fails on seven ways of undoing the rules. In review (Opus 5.6, high). Not seen live yet: that needs a push, after v2.7.2's tag.
- 2026-12-22 06:42 UTC Lane PublicCheck154: opened, one Sonnet 5.6 worker (medium), local commits only; then one Opus 5.6 review and its page for the CEO.
- 2026-12-22 06:43 UTC Lane Matcher28: not opened; it needs D's text in the same step, so it waits with D for the release after 2.8.1 (`atrio-20261222-12/cto/2`).
- 2026-12-22 04:07 UTC Lane Words28: `/cto/5` is withdrawn by `/cto/6`. The branch is put back to eff3746886d0d6c21c5bee9dadb0340075213ffb, here and on origin (no new commit); its verdict stands (`board/reviews/issue-atrio-20261222-6-words28-eff37468.md`), and it is READY FOR THE CEO at that head. The withdrawn commit is 62f1b76b5befd600982ed162362de7a0e519b6ec, kept for item 155 under a local ref in the main checkout's repository, `refs/keep/item155-gate5-clause`; its review record stays on main.
- 2026-12-22 03:58 UTC Lane Words28: PASS-WITH-MINORS at 62f1b76 (Opus 5.6, high; no compaction), no Must-fix and no Should-fix, two Nices for the backlog; record `board/reviews/issue-atrio-20261222-6-words28-62f1b76b.md`. READY FOR THE CEO at 62f1b76b5befd600982ed162362de7a0e519b6ec, sent to the CTO (`atrio-20261222-6/tl/4`). It merges after his go and after v2.7.2's tag.
- 2026-12-22 03:57 UTC Lane Words28: the last clause of `/cto/5` is built at 62f1b76 (Sonnet 5.6, medium; one commit on eff3746): STANDARD §8, gate 5, the ordered words only, and the test that pins the sentence, now to its full stop; `skills/atrio` 208 passed, the test fails on the old text. One fresh Opus 5.6 reviewer is reading that commit.

- 2026-12-22 00:13 UTC Lane Words28: PASS at eff3746886d0d6c21c5bee9dadb0340075213ffb (Opus 5.6, high; about 31k of context), nothing open; record `board/reviews/issue-atrio-20261222-6-words28-eff37468.md`. READY FOR THE CEO, sent to the CTO (`atrio-20261222-6/tl/3`). It merges on the CEO's go at this head, after v2.7.2's tag.
- 2026-12-22 00:12 UTC Lane Words28: item 35 is in, head eff3746886d0d6c21c5bee9dadb0340075213ffb (Sonnet 5.6, medium; about 51k of context; one commit, one file); 176 targeted tests passed, 1 skipped. In its one-commit check (Opus 5.6, high).
- 2026-12-22 00:11 UTC Lane Words28: `/cto/4`: the open should-fix goes in before the CEO reads (item 35). A fresh Sonnet 5.6 worker from a7c7cfb, one commit; then one short check, and the new head to the CTO.
- 2026-12-22 00:09 UTC Lane Words28: PASS-WITH-MINORS at a7c7cfb46c119aa5eeee2fdc561a261224afd6d5 (Opus 5.6, high; about 53k of context), no must-fix; record `board/reviews/issue-atrio-20261222-6-words28-a7c7cfb4.md`, with the list of gated files. READY FOR THE CEO, through the CTO. One should-fix is left open on purpose: the setup's page says that its record is pushed, also where git ignores it; it promises more than is sent and leaks nothing. The lane merges after v2.7.2's tag, on the CEO's go at this head.
- 2026-12-22 00:08 UTC Lane Words28: items 32 to 34 are in, head a7c7cfb (Sonnet 5.6, medium; about 63k of context; two commits); 540 targeted tests passed, 1 skipped. In its last, tiny check (Opus 5.6, high); on a pass the head goes to the CTO for the CEO.
- 2026-12-22 00:06 UTC Lane Templates28: delta review PASS-WITH-MINORS at 93dcbea (Opus 5.6, high; about 54k of context), no must-fix and no should-fix; record `board/reviews/issue-atrio-20261222-6-templates28-93dcbea0.md`. It agrees with lane Words28's standard at 51db5cc. READY: it merges after lane Words28, both after v2.7.2's tag. One nice (a tie for the "Not done" words) goes to the backlog.
- 2026-12-22 00:00 UTC Lane Words28: checked PASS-WITH-MINORS at 51db5cc (Opus 5.6, high; about 81k of context), no must-fix; record `board/reviews/issue-atrio-20261222-6-words28-51db5cc8.md`, with the list of gated files for the CEO's page. Items 32 to 34 are folded before the CEO reads: 33 keeps a private record from being force-added and pushed. A fresh Sonnet 5.6 worker, then a check of those three; nothing more is folded after it unless it is a must-fix.
- 2026-12-21 23:59 UTC Lane Templates28: the two should-fixes and nice 1 are in, head 93dcbea (Sonnet 5.6, medium; about 73k of context; one commit). Each of the lane's ties was tried on a scratch copy, on both sides where it has two, and its test failed each time; one tie that was held on the template only is now held on the standard too. 134 targeted tests passed. In a small delta review (Opus 5.6, high), which also reads it against lane Words28's 51db5cc.
- 2026-12-21 23:55 UTC Lane Templates28: REVIEWED PASS-WITH-MINORS at e384ed8 (Opus 5.6, high; about 97k of context), no must-fix; record `board/reviews/issue-atrio-20261222-6-templates28-e384ed8c.md`. The TL cut the review short at its hand-over: ensures 4 was read and not tried. Next, by a fresh Sonnet worker: its two should-fixes and first nice; then a delta review that also changes each tied phrase to see its test fail.
- 2026-12-21 23:55 UTC Lane Words28: items 24 to 31 are in, head 51db5cc (Sonnet 5.6, medium; about 76k of context; four commits); section 8 and the gauge's folder unchanged; 471 targeted tests passed, 1 skipped; one pin changed in `test_atrio_charter.py`. For the check to weigh: item 27 says that each launch line names its effort, and the sample line in `skills/atrio/LOCAL.example.md` and `docs/manual.md` (held equal by a test) shows none. A fresh Opus 5.6 reviewer checks 541f935..51db5cc after the TL's re-boot; then the head goes to the CTO.
- 2026-12-21 23:51 UTC Lane Templates28: moved onto 541f935 and changed, head e384ed8 (Sonnet 5.6, medium; about 100k of context; one commit): the ensures words stand in the hint, and the Reporting line moved below Messages, since above it the form check read it as the Definition of Done's content; a new test holds that an emptied brief fails. The templates follow the standard's newer words on gaps and inherited lines. 174 targeted tests passed. In review (Opus 5.6, high).
- 2026-12-21 23:47 UTC Lane Words28: delta review PASS-WITH-MINORS at 541f935 (Opus 5.6, high; about 107k of context), no must-fix; record `board/reviews/issue-atrio-20261222-6-words28-541f935c.md`. Its four should-fixes and four nices are items 24 to 31, folded now so that the CEO reads the final text once: a fresh Sonnet 5.6 worker, then a check of those eight items. Its backlog list goes to the CTO with the lane's report.
- 2026-12-21 23:42 UTC Lane Templates28: a fresh Sonnet 5.6 worker moves it onto lane Words28's head 541f935 and makes ensures 1's change; then its Opus review.
- 2026-12-21 23:42 UTC Lane Words28: fix round 1 done at 541f935 (Sonnet 5.6, medium; about 141k of context; four commits). Items 1 to 16 and 18 to 23 are in, fitted at 13, 15, 18 and 22; of 17, the part on section 2 is left out, since section 2 has no such sentence. Section 8 and the gauge's folder unchanged against a7fe48a; 405 targeted tests passed, 1 skipped. In a delta review by a fresh Opus 5.6 reviewer. What the worker's read-through of `SKILL.md` named and did not change:
  - from these items: section 1 is headed "read-only" and now ends with a write; section 6 has the report speak of a refused push, but the
    report and the record come before the push; "commit every file the page lists" cannot be done where a project ignores `.claude/`;
    item 14's exception for `settings.local.json` is not said for an audit;
  - there before this lane: section 2 step 7 sends other files by the project's PR road, while section 6 expects the setup on the
    integration branch; section 4 step 5 does not name `.claude/roleopt.json`; a remote first added during the writes is not on the
    page; section 0 says that the writes begin with `git init`.
- 2026-12-21 23:34 UTC Lane Templates28: BUILT at 6ced688 (Sonnet 5.6, medium; about 132k of context; one commit): its six ensures met as first written, 173 tests passed. Two things follow before its review: ensures 1 is changed (above), and the lane moves onto lane Words28's new head. One fresh Sonnet worker does both when lane A's fix round is in; then its Opus review. Outside the lane, for the CTO to rank: the form check reads a Requires line as part of the last Grounding fact, so a mark in brackets there fails the brief (the template's hint warns of it).
- 2026-12-21 23:30 UTC Lane Words28: REVIEWED FAIL at a7fe48a (Opus 5.6, high; about 152k of context): three must-fixes, all of wording, nine should-fixes, three nices; record `board/reviews/issue-atrio-20261222-6-words28-a7fe48ab.md`. Fix round 1 of this lane, with the Architect's changes in the same list (above): a fresh Sonnet 5.6 worker, then a delta review.
- 2026-12-21 23:27 UTC Lane Words28: the Architect read a7fe48a: sound, with four changes that must be made before the CEO sees it and three smaller ones, all taken (ensures 11). They wait for the reviewer's findings and go into one fix round. No second reading by the Architect is needed if the meaning stays.
- 2026-12-21 23:23 UTC Lane Templates28: opened from lane Words28's head a7fe48a; a Sonnet 5.6 worker, then one Opus 5.6 review. Merges after lane Words28, both after v2.7.2's tag.
- 2026-12-21 23:23 UTC Lane Words28: its second worker is done at a7fe48a (Sonnet 5.6, medium; about 81k of context; five commits): ensures 5, 6, 8, 9 and 10 met; 4,295 targeted tests passed, 2 skipped. Not fixed, for the readers to weigh: section 12's file tree shows a definition's `model:` and not its `effort:`. In review (Opus 5.6, high), and with the Architect for its reading, side by side.
- 2026-12-21 23:16 UTC Lane Templates28: not open yet; it opens from lane Words28's head when that lane's second worker is done.
- 2026-12-21 23:12 UTC Lane Words28: BUILT at e910c74 (Sonnet 5.6, medium; about 172k of context; six commits, one per gated file). Ensures 1 to 4 and 7 met. Ensures 5 was written too wide (corrected above). Ensures 6 is open: `tools/test_docs_release_true.py` fails on the version line of `docs/facts.md`, which was outside the lane. A fresh Sonnet worker does ensures 8, 9 and 10 and closes 6; then the review.
- 2026-12-21 23:01 UTC Lane Words28: ensures 8 and 9 added (`/cto/3`), before its review. The first worker built ensures 1 to 7 (six commits, tests running, about 162k of context); a fresh narrow Sonnet worker adds these two.
- 2026-12-21 22:44 UTC Lane Words28: opened from main; a Sonnet 5.6 worker, then one Opus 5.6 review, the Architect's reading, then the CEO's page through the CTO. Merges after v2.7.2's tag.

## Left for the backlog

Not yet given to the CTO; moved here from the TL's state file on 2026-12-22.

- From the merged lanes: the guard-test paragraph's three nices (record at 1995a319); the worker's and reviewer's definitions ask for one "not checked" line where v2.8's §5 asks for a line each (governing, an `/atrio` window); a project's own check with a hung child is not ended at the merge tool's limit on Windows (MergeLimit's record); the two-seats refusal's way back may not work in the same window (SeatGuard's lane line); PR 12's two Shoulds and three nices (record at 99cb172d); finding 18's smaller gauge faults, first the gate skipped without a word when the state lock is busy (`docs/proposals/v2-7-2-trimmed.md`; no entry in the backlog today); Gauge272's items 3 and 8 and its Nices (records at 5e85486e, 29178139, 5c11fd2f, 136931c1); Monitor149's two nices; Checker79's two; Spend127's three; CIGate1's open case; PathsFix's nice 3; the plugin's nices 5-6; Words28's backlog list (records at 541f935, 62f1b76b); the form check not knowing the new parts (Templates28) and its "Not done" tie.
- From the `/atrio` window's Open list: item 166's rest (who removes a test file that went through; the skill's hook off with no seat file); section 7 of `skills/atrio/SKILL.md` lists neither the sentence on another Team Lead's work nor the seat's name in the hand-over lines, so another project gets neither; "`install.ps1` links `skills/`" is out of date in the skills, the worker and the profile; `Monitor` in the role hooks' matcher; item 49's guard allowance, overtaken by item 152.

## How a signing run is started

- Config `<scratchpad>/sign_config_run3.json` (tuned; not the tracked one). Build a new folder, read the launch by `sign_fixture.py command`, start it capped in the background with
  DISABLE_AUTOUPDATER=1, medium effort and `ANTHROPIC_DEFAULT_HAIKU_MODEL=claude-haiku-5-5` in its environment; read the key source (`none`) from the first event at once.
- In the lab also: `env -i`, the config folder variable `~/atrio-lab/signin`, the program's folder on PATH; the clone `~/atrio-lab/atrio` pulled first. Launch lines: tasks `bzs1zzqh4` (lab), `bkp9dbp3l` (Windows).
- Then `sign_marks.py run`; one fresh reviewer; `sign_marks.py record`. Tokens: only input, output, cacheRead and cacheCreation of the stream's last `modelUsage`; add them by hand to every spend figure.
- **A lab run's launch:** the program in its plain capped form on the visible command line, `env -i` with each variable named, the prompt piped in and the stream
  piped out through `tee` in the lab (the shell cannot open the lab's file share); lab scripts go in by `bash -s < file`. The line is in the transcript, task `bab24chz0`.
