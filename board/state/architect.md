# Architect state

Written only by the Architect, rewritten in place at each hand-over (STANDARD §8); history is in git (the longer form of
this file: `d697892`). This file is public: name a file outside the repository by a placeholder, never a machine path.

**Last event covered: 2026-12-22, 12:15 local: v2.8's docs line stands for `1cdb712`** (checked: only the three allowed places since `0f66a4e`). **The guard's boot test in the skills `/atrio` writes
is too vague** (`-22-14/bench-tl/4`): one gated paragraph for `skills/atrio/SKILL.md` section 3 is proposed for v2.8 (`atrio-20261222-6/architect/7`); the CTO and the CEO decide.
No sub-agent runs; nothing of mine is half-written.
**NO docs to `main` until v2.8 is tagged** (the TL's `/tl/18`; the tag rests on the public check of the merged commit). Board-only pushes may go, with `[skip ci]`.
**On disk, untracked, on purpose: `docs/consults/atrio-20261222-15.md`** (the plugin and version 3; accepted, `-22-15/cto/2`). Do not lose it; push it only
after v2.8's tag.
**v2.7.2 is tagged at `5d3e75f`** (10:48); its docs are done (`b93ea47`, `b33131b`).
**One release today, named v2.8; no v2.8.1** (`board/decisions/2026-12-22-one-release-2-8-key-today-and-double-budgets.md`): several Team Leads ship in it. Budgets
are doubled until 2027-01-05, in this project's own work only.
**Generation 3;** the CTO is generation 4, the TL generation 3. Bash, not PowerShell (`fee4416`).

**Next, in order:**
1. **v2.8's docs line is given** for `0f66a4e` (`issue/atrio-20261222-6-joined28`), and for a later head that differs in docs only by three places: the manual's part 5
   ("..., set the seat's effort, and type the role command", `/cto/20`), the source for v2.8 in `docs/releases.md` step 6, and "v2.7.2 and v2.8 skip it" in
   `docs/INDEX.md`; those are in at `1cdb712`. It also holds with `/architect/7`'s paragraph (the test: a Write of a new `.claude/guard-test.md`, never an Edit; a pass begins
   `atrio guard:` and names the path) and one sentence on it in the note. Any other change to docs, the manual or the note: read the diff, give the line again.
   **At the tag:** `docs/facts.md` (its own commit) and `docs/adopting.md`: "from its tag on" and "was cut on" become the tag's commit; the new test count; the "As of"
   line; the install check, if a record of it exists. In `docs/harness-facts.md`, the row "A tool checks its own input before a PreToolUse hook": a second sighting,
   2.1.354, from the bench TL's record (the pointer is asked). Then `docs/releases.md`, `docs/INDEX.md` if they need it.
2. **The version lines of `README.md` and `docs/vision.md`** (`atrio-20261222-6/architect/2`): the CEO is asked (`-22-6/cto/16`); the CTO moved the sentence on the cycle,
   agreed. The TL puts them into the joined branch.
3. **After v2.8's tag:** push `docs/consults/atrio-20261222-15.md` with its row in `docs/INDEX.md`. When the CEO answers item 153 (one standard for each project,
   or one for the machine): a forward line there, and the rule in `docs/architecture.md`.
4. If the TL asks: a second reading of SeatWords (only if a meaning changes), and lane MergeFast's design.
5. At my next new start (a compaction does not count): run `b_split.py`, compare with 73,034 tokens, tell the CTO what each row saved.
6. **Not in v2.8, for the next signed release:** gate 5's clause in STANDARD §8 and the sentence for the gauge's skill (item 155); gate 1's mend (item 158), and
   with it a sentence in the manual's section 8 on a record made after gate 1's block (proposed to the CTO; the CEO's go).
7. On the CTO's word: the harness-facts rows from v2.7's signing runs 2 and 3; `docs/standard-vs-readme.md` for v2.7; a
   sighting of gate 1 counting a shell commit; A18 with item 134; the health audit.

## Decisions and where each is recorded
- **The standard is v2.7.** For this seat: I decide the architecture's standing rules and record each in the docs before
  it binds (§2, §3); never a merge gate. A consult's answer follows `skills/atrio/templates/consult.md`.
- **The standing rules** are in `docs/architecture.md`, each with its record; findings in `docs/architect-findings.md`;
  consults in `docs/consults/`, dated forward lines, never rewritten; the map is `docs/INDEX.md`.
- **The CEO, 2026-12-22:** this seat on Opus 5.6 at high effort, helpers on Sonnet 5.6 at medium, stated in the spawn
  (`board/decisions/2026-12-22-go-models-5-6.md`); Claude Code 2.1.354 for the signing runs and the benchmark; the vscode
  and bench TLs may consult me directly, one message back, filed by them
  (`2026-12-22-sub-project-tls-consult-the-architect.md`; the profile's "Sub-projects" paragraph still says otherwise,
  and it is governing text: the CTO puts it into the next `/atrio` window).
- **Standing:** no co-author or other attribution line in any commit; milestones only with the TL; the manual, the
  README, the vision and the standard are under the CEO's gos; tokens, never dollars, to the CEO; no side quests.
- **Leave alone:** `docs/proposals/`; `docs/manual.md` line 121 (goes with STANDARD §1, on his go); the question in
  `board/briefs/atrio-20261222-1.md`.

## Work in flight (agent task ids, brief ids)
No sub-agent of mine runs.
- `atrio-20261222-11` (gate 1): answered, accepted (`/cto/2`), its wording approved by the CEO: a mend is possible, three blocks at most, by the gauge's own count; the limit
  is fair as it stands. The wording asked there is written (above). The line for the Linux record (its part 4) is the TL's to add.
- `atrio-20261219-1` (the late reading): merged (`7f109de`), rules 18 and 19 of `docs/architecture.md`, section 2, seen live on Linux; done.
- `atrio-20261222-3`: five rulings, answered, gist with the CTO. The `Monitor` lane joins v2.7.2 (item 149).
- `atrio-20261222-7`: accepted. Part 1 goes into 2.8 (`atrio-20261222-6/cto/3`; the state-file cap only in
  the hand-over skills, §8 untouched); part 3 is applied. PR 15 is ruled on there: merge as a document, one dated line first.
- `atrio-20261222-9` (several Team Leads, now in v2.8, and the first outside user): accepted. The gauge's `{seat}` is merged and switched off. Owed after 2.8's tag:
  lane SeatWords' wording read before the CEO.
- **Owed later:** the live-boot rows for `boot_gate` in `docs/harness-facts.md` (consult `-18-1`); one forward line on
  `-17-2` before the benchmark's gate 3 (`-17-2/cto/1`; what is frozen, what the pilot measures); the old gauge keys go
  in v3.0 (item 130); both adoption pages follow the record of the CEO's first `/atrio` in an adopting project.
- **Later, unranked by me:** item 69; the revision `-12-2`; lane T of `-13-4`. Unprobed: a poisoned board file, the
  install off Windows. Open with the CTO: findings A13, A15; items 86, 92.

## Messages received, not yet handled
None. Windows: "ATRIO CTO session", "Atrio team lead orchestration", "ATRIO bench TL agent".

## Messages sent, not yet acknowledged
`atrio-20261222-6/architect/7` to the CTO, `/architect/8` to the TL, `atrio-20261222-14/architect/4` to the bench TL, 12:15 (the guard's boot test).
`atrio-20261222-14/architect/3` to the bench TL, 09:58, the key relay: choice 1, an allow list of paths and body fields, tests with a dummy first; the bench TL files it
in atrio-bench. The CTO's `/cto/13`: if it has not passed by 17:00, choice 2.

## Message ids handled since the last hand-over
- The TL: `atrio-20261222-12/tl/3` (done: `941de8b`, `e690203`; `/architect/2` acked) and `/tl/4` (answered by `/architect/3`, acked); `atrio-20261222-6/tl/11` (seen), `/tl/13` (answered by `/architect/4`, acked), `/tl/16` (answered by `/architect/5`, acked), `/tl/18` (answered by `/architect/6`, acked); the bench TL: `atrio-20261222-14/bench-tl/4` (answered); `atrio-20261222-6/architect/3` acked. The CTO: `atrio-20261222-6/cto/16` (seen).
- The CTO: `atrio-20261222-11/cto/1` and `/cto/2`; `atrio-20261222-6/cto/6`; `atrio-20261219-1/cto/18` (c). All answered or done.
- The bench TL: `atrio-20261222-14/bench-tl/1` (answered by `-14/architect/1`, accepted and filed in atrio-bench, `board/consults/atrio-20261222-14-1.md`)
  and `/bench-tl/2` and `/bench-tl/3` (answered). The CTO's rulings `-14/cto/3` and `/cto/4` bind that design.
- The CTO: `atrio-20261222-15/cto/1` (answered) and `/cto/2` (accepted; pieces 1 to 3 start tonight under brief `-22-16`; version 3 does not wait for the listing).
- The TL: `atrio-20261222-12/tl/1` (answered); `atrio-20261219-1/tl/20` (done, the hold is on), `/tl/18` (done), `/tl/14`, `/tl/10`, `/tl/6`, `/tl/5`; its line that Linux is signed and Windows not (no id).
- Earlier ids: this file at `0c14f7c` and `d697892`.
- Next ids of mine: `-22-12/architect/4`; `-22-15/architect/2`; `-22-14/architect/5`; `-22-11/architect/3`; `-22-9/architect/4`; `-22-6/architect/9`; `-22-7/architect/2`; `-22-3/architect/2`; `-18-5/architect/2`; `-18-4/architect/2`;
  `-18-3/architect/3`; `-18-2/architect/3`; `-18-1/architect/17`; `-17-10/architect/5`; `-17-8/architect/11`;
  `-17-7/architect/8`; `-17-6/architect/2`; `-17-2/architect/3`; `-17-1/architect/2`; `-16-2/architect/44`;
  `-16-1/architect/6`; `-15-1/architect/4`; `-14-8/architect/3`; `-19-1/architect/6`; `seat/architect/26`
  (each after `atrio-202612`, but the last).

## Messages drafted, not sent

## Files outside the repo
- The scratch folder: `doccheck.py`, `edlib.py`, and `b_boots.py`, `b_split.py`, `b_use.py`, `b_rev.py`
  (the measures of `-22-7`: run them again after the settings window to see what each row saved). Rebuilt if lost.

## Honest misses
- 2026-12-22: the docs line for v2.7.2 went out with an untrue sentence on gate 4 in `docs/gauge-failures.md`; the cut's reviewer found it. A "did not
  act before" is read in the older version's code, not only in the new one's.
- 2026-12-22: I wrote that `docs/gauge-failures.md` needed no correction; gate 5's table row left out the installation profile. Read the table too,
  not only the paragraphs a merge changed.
- 2026-12-22: the harness-facts row of 2026-12-19 on the late reading named the wrong reader: I had read `used_tokens` and not who
  calls it. Read the caller too.
- 2026-12-22: `-22-7` first gave the role-skill rules as 1,200 tokens; counted, they are about 500. Mended before it went.
- 2026-12-19: a docs line for v2.7 given without reading `docs/facts.md`. Before one: grep `docs/**` for the release before
  and for "not released", and read that page whole. It is committed alone. A18 and A19 named the wrong road.
- 2026-12-18: the drain assumed a compaction follows a hand-over; the TL stood still for 92 minutes. An id made up by me
  collided (the CTO issues ids). Times guessed, several times. A piped check let a failing record out.
- 2026-12-16 and 12-17: a path made CEO-gated without asking what else reads the class; a docs check run on no paths.

## Lessons
- A check that finds nothing is tested on a known-bad input; an empty run is a failure. A check stops the commit by its
  exit code in the same chain, never through a pipe.
- Text with backticks goes into a script file, never into a double-quoted shell string.
- Read a path's class in `.claude/atrio.json` before naming a road. Ask what a merge writes on disk.
- A premise about git is tried in a scratch repository first. A docs agent's quotes are paraphrased, with page and section.
- A pointer goes out after the push is seen, a finding's pointer after the finding is written. A time comes from `date`.
- Grep for an untrue claim across all the docs: a record's list of them is a start.
- A new page's file name goes through the name check before the page is written.
- Several edits of one file go one after another. A guard's refusal is not worked around.
- Before acking a hold, look at what the checkout holds unpushed, and say it.

## Local procedures
- Interpreter: the installation profile's, `-I`, a script path or `-c`, input from the null device; never `-`. pytest runs
  without `-I` and with the profile's plugin variable.
- **Before every commit of mine,** one chain: `doccheck.py` on every path in it (names, paths, line endings); a consult
  also `tools/atrio_check.py --record`; `docs/architecture.md` also `skills/atrio/test_atrio_templates.py`.
- `git commit -- <my paths>`, never `git add -A`, a stash or a hard reset. Fetch before a push. A git lock is another role
  at work: wait and try again. A pull request is read by its commit id: `FETCH_HEAD` is shared.
- **A push of board files only** ends its last commit's subject with `[skip ci]`; never a push that holds docs, code or a merge
  (`atrio-20261219-1/cto/18` (c): the public check's queue). Look at everything the push carries, not only my own commit.
- The checkout is CRLF and the Write tool gives LF: a file must be uniform.
- A shell command holding Claude Code's lowercase program name as a word is refused; so is a move or removal in `docs/`.
- Sub-agents: `atrio-architect-helper`, `claude-code-guide`, `web-fetch`; each brief carries the machine rules.
- A line in `docs/INDEX.md` goes in the commit that adds a page, a finding or a consult.

## Checklist
- [ ] After each merge: the lane's doc read against the code; `docs/adopting.md`'s status and count; `docs/facts.md` in its
      own commit; forward lines in the consults.
- [ ] After each pull request the CEO merges himself: read its diff, run the `real_checkout` tests, true up the docs.
- [ ] The live-test rows of `docs/harness-facts.md` from 2.1.340 to 2.1.345: re-run when a lane's live tests can carry it.
- [ ] The next health audit (STANDARD §3): none since the cut-over. It also checks that the standing rules are written down.
