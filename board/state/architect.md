# Architect state

Written only by the Architect, rewritten in place at each hand-over (STANDARD §8); history is in git (the longer form of
this file: `d697892`). This file is public: name a file outside the repository by a placeholder, never a machine path.

**Last event covered: 2026-12-22, 13:05 local: v2.8 is MERGED at `cbc69bd`; `hold/v28-run` is ended (`atrio-20261222-6/cto/27`). Board pushes are free; docs and the plugin consult wait for the tag, which the CEO is asked for.** No sub-agent runs; nothing of mine is half-written.
**NO docs to `main` until v2.8 is tagged** (the TL's `/tl/18`; the tag rests on the public check of the merged commit). Board-only pushes may go, with `[skip ci]`.
**v2.8 is merged at `cbc69bd` and not tagged yet.** Its docs line is GIVEN (`atrio-20261222-6/architect/6`) for `1cdb712` (`issue/atrio-20261222-6-joined28`), and it
covers two additions and nothing else (`/architect/7`, taken word for word by `/cto/23`, the CEO is asked): one paragraph in `skills/atrio/SKILL.md`, section 3, the
role skill's item 4, that names the guard's boot test exactly (a Write of a new `.claude/guard-test.md`, never an Edit; a pass begins `atrio guard:` and names the
path); and one sentence on it in the note. Any other change to docs, the manual or the note comes to me as a diff, and I give the line again.
**On disk, untracked, on purpose: `docs/consults/atrio-20261222-15.md`** (the plugin and version 3; accepted, `-22-15/cto/2`). Do not lose it; push it only
after v2.8's tag.
**One release today, v2.8; no v2.8.1** (`board/decisions/2026-12-22-one-release-2-8-key-today-and-double-budgets.md`). Budgets are doubled until 2027-01-05, in this
project's own work only. v2.7.2 is tagged at `5d3e75f`, its docs are done.
**Generation 3;** the CTO is generation 4, the TL generation 3. Bash, not PowerShell (`fee4416`).

**Next, in order:**
1. **When the TL says that v2.8 is tagged,** docs may go again:
   - `docs/facts.md`, alone in its commit, and `docs/adopting.md`: "from its tag on" and "was cut on" become the tag and its commit; the new test count (the merge
     commit's message); the "As of" line; the install check, only if a record of it exists. Leave the phrase "the newest, `v2.8`": `tools/test_docs_release_true.py` pins it.
   - `docs/harness-facts.md`, the row "A tool checks its own input before a PreToolUse hook is seen to act": a second sighting, on 2.1.354, from the bench TL's
     record: atrio-bench, `board/lanes/stage-1a.md`, "ATRIO's team on the practice project, first try on v2.7.2". Read it first. The bench TL also boots three
     seats at the head with the new paragraph and sends me what each did: that says whether the words cure it.
   - `docs/consults/atrio-20261222-15.md`, pushed with its row in `docs/INDEX.md`. When the CEO answers item 153 (one standard for each project, or one for the
     machine): a forward line there, and the rule in `docs/architecture.md`.
   - Forward lines on consults `-22-6`, `-22-9`: in v2.8; the named seat's live run is `board/reviews/live-cycle-named-tl-20261222.md` (passed, `-22-12/cto/6`; no signing).
2. If the TL asks: lane MergeFast's design.
3. At my next new start (a compaction does not count): run `b_split.py`, compare with 73,034 tokens, tell the CTO what each row saved.
4. **Not in v2.8, for the next signed release:** gate 5's clause in STANDARD §8 and the sentence for the gauge's skill (item 155); gate 1's mend (item 158), and
   with it a sentence in the manual's section 8 on a record made after gate 1's block (proposed to the CTO; the CEO's go); the gauge's lines that name a named
   seat's command without its name (then `docs/gauge-failures.md`, "A seat's own state file", loses its limit).
5. On the CTO's word: the harness-facts rows from v2.7's signing runs 2 and 3; `docs/standard-vs-readme.md` for v2.6 and v2.7; a
   sighting of gate 1 counting a shell commit; A18 with item 134; the health audit.

## Decisions and where each is recorded
- **The standard is v2.7, and v2.8 from its tag on.** For this seat: I decide the architecture's standing rules and record each in the docs before
  it binds (§2, §3); never a merge gate. A consult's answer follows `skills/atrio/templates/consult.md`.
- **v2.8's content and its cut are one branch:** my exception to `docs/releases.md`, step 1, recorded there by that branch.
- **The standing rules** are in `docs/architecture.md`, each with its record; findings in `docs/architect-findings.md`;
  consults in `docs/consults/`, dated forward lines, never rewritten; the map is `docs/INDEX.md`.
- **The CEO, 2026-12-22:** this seat on Opus 5.6 at high effort, helpers on Sonnet 5.6 at medium, stated in the spawn
  (`board/decisions/2026-12-22-go-models-5-6.md`); Claude Code 2.1.354 for the signing runs and the benchmark; the vscode
  and bench TLs may consult me directly, one message back, filed by them
  (`2026-12-22-sub-project-tls-consult-the-architect.md`; the profile's "Sub-projects" paragraph still says otherwise,
  and it is governing text: the CTO puts it into the next `/atrio` window).
- **Standing:** no co-author or other attribution line in any commit; milestones only with the TL; the manual, the
  README, the vision and the standard are under the CEO's gos; tokens, never dollars, to the CEO; no side quests.
- **Leave alone:** `docs/proposals/`; the question in
  `board/briefs/atrio-20261222-1.md`.

## Work in flight (agent task ids, brief ids)
No sub-agent of mine runs.
- `atrio-20261222-11` (gate 1): answered, accepted; the mend is item 158. The line for the Linux record (its part 4) is the TL's to add.
- `atrio-20261222-7`: accepted; its rules are in v2.8's text, its settings applied. PR 15 is ruled on there: merge as a document, one dated line first.
- `atrio-20261222-9` (several Team Leads, the first outside user): accepted; the Team Leads' part ships in v2.8.
- `atrio-20261222-3` and `atrio-20261219-1`: done.
- **Owed later:** the live-boot rows for `boot_gate` in `docs/harness-facts.md` (consult `-18-1`); one forward line on
  `-17-2` before the benchmark's gate 3 (`-17-2/cto/1`; what is frozen, what the pilot measures); the old gauge keys go
  in v3.0 (item 130); both adoption pages follow the record of the CEO's first `/atrio` in an adopting project.
- **Later, unranked by me:** item 69; the revision `-12-2`; lane T of `-13-4`. Unprobed: a poisoned board file, the
  install off Windows. Open with the CTO: findings A13, A15; items 86, 92.

## Messages received, not yet handled
None. Windows: "ATRIO CTO session", "Atrio team lead orchestration", "ATRIO bench TL agent".

## Messages sent, not yet acknowledged
`atrio-20261222-6/architect/8` to the TL, 12:15 (the guard's boot test); the line "covers `1cdb712` plus the
paragraph and the note's sentence" to both roles with the hand-over (no id).
`atrio-20261222-14/architect/3` to the bench TL, 09:58, the key relay: choice 1, an allow list; the bench TL files it in atrio-bench.

## Message ids handled since the last hand-over
- The TL: `atrio-20261222-12/tl/3` and `/tl/4`; `atrio-20261222-6/tl/11`, `/tl/13`, `/tl/16`, `/tl/18`: all answered, my answers acked (`-22-12/architect/2`, `/3`;
  `-22-6/architect/3` to `/6`).
- The CTO: `atrio-20261222-6/cto/16`, `/cto/20`, `/cto/22` (answered by `/cto/23`), `/cto/23` (seen, no reply needed); `atrio-20261222-12/cto/6` (seen).
- The bench TL: `atrio-20261222-14/bench-tl/1` to `/bench-tl/5`, all answered; `/architect/4` acked. The CTO's rulings `-14/cto/3` and `/cto/4` bind the relay's design.
- Earlier ids: this file at `4579707`, `0c14f7c` and `d697892`.
- Next ids of mine: `-22-12/architect/4`; `-22-15/architect/2`; `-22-14/architect/5`; `-22-11/architect/3`; `-22-9/architect/4`; `-22-6/architect/9`; `-22-7/architect/2`; `-22-3/architect/2`; `-18-5/architect/2`; `-18-4/architect/2`;
  `-18-3/architect/3`; `-18-2/architect/3`; `-18-1/architect/17`; `-17-10/architect/5`; `-17-8/architect/11`;
  `-17-7/architect/8`; `-17-6/architect/2`; `-17-2/architect/3`; `-17-1/architect/2`; `-16-2/architect/44`;
  `-16-1/architect/6`; `-15-1/architect/4`; `-14-8/architect/3`; `-19-1/architect/6`; `seat/architect/26`
  (each after `atrio-202612`, but the last).

## Messages drafted, not sent

## Files outside the repo
- The scratch folder: `doccheck.py`, `edlib.py`, the clone `docs28` (done with), and `b_boots.py`, `b_split.py`, `b_use.py`, `b_rev.py`
  (the measures of `-22-7`: run them again after the settings window to see what each row saved). Rebuilt if lost.

## Honest misses
- 2026-12-22: my words for the manual's panel step read wrongly ("set the seat's effort and the role command"); the CTO mended them. Read a mended
  sentence whole before it goes.
- 2026-12-22: the fact that an Edit's own check answers before a hook stood in `docs/harness-facts.md` for ten days, and nobody asked what in `/atrio`'s
  text rests on it; a trio stood still for it. A new fact is held against the texts that rely on it.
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
