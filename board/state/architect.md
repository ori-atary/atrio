# Architect state

Written only by the Architect, rewritten in place at each hand-over (STANDARD §8); history is in git (the longer form of
this file: `d697892`). This file is public: name a file outside the repository by a placeholder, never a machine path.

**Last event covered: 2026-12-22, 01:47 local: handed over in place, with consult `atrio-20261222-9` begun** (acked 01:45;
brief `board/briefs/atrio-20261222-9.md`; 8M central, 12M ceiling; one file of at most about 200 lines; the CEO sleeps, so
questions go to the CTO). My notes for it are under "Work in flight". Three consults (`-22-3`, `-22-6`, `-22-7`) and
`docs/facts.md` wait uncommitted in the working tree: the TL's docs hold stands (CIGate1's second merge run). The settings of
`-22-7` part 3 are applied (`fee4416`): Bash, not PowerShell.
**Generation 3;** the CTO is generation 4, the TL generation 3.

**Next, in order:** (0) go on with consult `-22-9`; the docs commit of (1) comes first when the TL says "released".
1. **On the TL's "released"** (asked at about 00:45: hold every docs commit; CIGate1's merge run;
   the TL's word is what counts, not the lock): fetch and fast-forward; commit
   `docs/facts.md` alone, its count and commit first brought to CIGate1's merge message; run `p2_adopting.py` (scratch
   folder, count, commit, date), `p3_small.py`, `p4_arch.py`, `p5_index.py` from the root; add the index row for
   `atrio-20261222-7`; read CIGate1's lines on the gauge page; run `doccheck.py` on every path,
   `tools/test_docs_release_true.py` and `skills/atrio/test_atrio_templates.py`; commit the rest with both consults
   (`-22-3`, `-22-6`, `-22-7`; index rows for the last two) and this file; push at once, unless the lock is taken again (PR 9 merges next).
2. One line to the CTO: the docs pass is done, both consults are on `main`, findings A20 and A21.
3. **2.8, before its docs line:** the pages the new standard makes untrue (`docs/architecture.md`, `docs/adopting.md`,
   `docs/standard-vs-readme.md`; v2.7.2 in `docs/facts.md`'s version line). Part D's text on the TL's or the CTO's word.
4. The finding from `-22-7` (the TL's look for a compacted reviewer is never made; a tool should make it; item 150, P2) into
   `docs/architect-findings.md` as A22; a `docs/harness-facts.md` row: 60,000 characters of an opened skill came back
   after a compaction on 2.1.354, where the docs say 5,000 tokens a skill.
5. On the CTO's word: the harness-facts rows from signing runs 2 and 3; `docs/standard-vs-readme.md` for v2.7; a
   sighting of gate 1 counting a shell commit; A18 with item 134; the health audit.
6. v2.7.2 and 2.8 each need a docs line at their cut (`docs/releases.md` step 1).

**What the docs pass covers** (since v2.7.1): the plugin; the public check on macOS (six jobs passed at `882976c`); the
status rows; two boundaries in `docs/architecture.md`; A20 (release step 6 has a command the guard refuses); A21 (a
plugin install keeps one standard per machine, against the CEO's decision of 2026-12-13); R10 and V7 on the wording page.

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
No sub-agent of mine runs (the docs lookup `ad7a9341b57f94dc1` ended; its answer is used in `-22-7`).
- `atrio-20261222-3`: five rulings, answered, gist with the CTO, uncommitted. The `Monitor` lane joins v2.7.2 (item 149).
- `atrio-20261222-7`: accepted, uncommitted. Part 1 goes into 2.8 (`atrio-20261222-6/cto/3`; the state-file cap only in
  the hand-over skills, §8 untouched); part 3 is applied. At my next start: run `b_split.py`, tell the CTO each row's saving. PR 15 is ruled on there: merge as a document, one dated line first.
- **`atrio-20261222-9`, what is read and found** (code at `d339ff4`; exists unless marked):
  - The first design is `docs/consults/atrio-20261212-2.md` part 1; the CEO accepted it on 2026-12-12: one skill, a typed
    name (`/<p>-tl backend`), seat `tl-backend`, its own state file, a brief's `to:` and `area:`, no TL talks to a TL.
  - Built since: the gauge claims a named seat when the role's entry in `.claude/roleopt.json` has `named: true` (not set
    here); one seat per window; the guard finds the seat by session id, takes the kind's rules, and fills `{seat}` in a
    write pattern (this config still says `tl.md`); the merge tool has its run lock (exit 5 when busy); `--caps` reads every
    state file in the folder.
  - Missing in the gauge: `state_file_of` takes `state_file` as it stands, with no `{seat}`, so gates 1 to 4 and 6 and the
    start text would read `tl.md` for `tl-backend`; the check-in count and the "type /role again" lines know no name. That
    touches the gauge, so a new signing (`docs/releases.md` step 1). To check: does an accepted board-only move of the base
    save a merge run (part 1.7, change 2); do the guard's rules on starting a session (`who != "tl"`) get the kind; `area:`
    is not in the merge tool (no hit in a search).
  - The bench and vscode TLs are the living proof: two more TLs under one CTO, but in their own repositories.
  - PR 16 at `7befe93` (`tools/empty_start.py`, 606 lines, tests 324): approach right (one capped headless sitting, a scripted
    person, marks PASS, FAIL, READ, NOT REACHED). To raise: it must set `ATRIO_PY` in its environment or answer 2.8's new
    first step (item 148: variable first, then "close this window"), and count that write as allowed before the yes; it
    tests the charter only, not the first request to a merged change, which is where a stranger's first value is.
  - Still to read: items 48 and 49's remaining work (`board/BOARD.md`), section 6 of the 2.8 proposal (the pilot's measure),
    `docs/adopting.md`'s status, `skills/atrio/SKILL.md` on what a first user meets.
- **Owed later:** the live-boot rows for `boot_gate` in `docs/harness-facts.md` (consult `-18-1`); one forward line on
  `-17-2` before the benchmark's gate 3 (`-17-2/cto/1`; what is frozen, what the pilot measures); the old gauge keys go
  in v3.0 (item 130); both adoption pages follow the record of the CEO's first `/atrio` in an adopting project.
- **Later, unranked by me:** item 69; the revision `-12-2`; lane T of `-13-4`. Unprobed: a poisoned board file, the
  install off Windows. Open with the CTO: findings A13, A15; items 86, 92.

## Messages received, not yet handled
None. Windows: "ATRIO CTO session", "Atrio team lead orchestration".

## Messages sent, not yet acknowledged
- None. The TL acked `atrio-20261222-6/architect/1`: changes 1 to 7 in lane A's fix round, 8 left; two lines into part D.

## Message ids handled since the last hand-over
- The CTO: `atrio-20261222-7/cto/1` (acked), its acceptance of `/architect/1`, its ruling on `-22-3` (the `Monitor` lane), `atrio-20261222-9/cto/1` (acked 01:45). The TL: the docs-commit hold of
  about 00:45 (acked); `atrio-20261222-6/tl/1` (answered). The bench TL: `atrio-20261218-5/bench-tl/1` (answered). Earlier ids: this file at `d697892`.
- Next ids of mine: `-22-9/architect/1`; `-22-6/architect/2`; `-22-7/architect/2`; `-22-3/architect/2`; `-18-5/architect/2`; `-18-4/architect/2`;
  `-18-3/architect/3`; `-18-2/architect/3`; `-18-1/architect/17`; `-17-10/architect/5`; `-17-8/architect/11`;
  `-17-7/architect/8`; `-17-6/architect/2`; `-17-2/architect/3`; `-17-1/architect/2`; `-16-2/architect/44`;
  `-16-1/architect/6`; `-15-1/architect/4`; `-14-8/architect/3`; `-19-1/architect/5`; `seat/architect/26`
  (each after `atrio-202612`, but the last).

## Messages drafted, not sent

## Files outside the repo
- The scratch folder: `doccheck.py`, `edlib.py`, `p2` to `p5`, and `b_boots.py`, `b_split.py`, `b_use.py`, `b_rev.py`
  (the measures of `-22-7`: run them again after the settings window to see what each row saved). Rebuilt if lost.

## Honest misses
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
