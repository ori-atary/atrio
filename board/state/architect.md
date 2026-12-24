# Architect state

Written only by the Architect, rewritten in place at each hand-over (STANDARD §8), at most about 150 lines and 10,000 characters. History is in
git: longer forms at `43cf4dcd` and `e2ce9d6`. Public: name a file outside the repository by a placeholder, never a machine path.

**Last event covered: 2026-12-24, 09:04 local (`/cto/50` received, in work; `seat/tl/41`: lane There is ready, its contract fits section 91).** Generation 3.
**The engine's test version** is `505dc40b` on `issue/atrio-20261223-1-never` (local), frozen (review `board/reviews/issue-atrio-20261223-1-never-505dc40b.md`, suite green). Counted runs only after a clean free chain read against the private `gate-list.md` (`board/decisions/2026-12-23-the-key-is-spent-only-behind-a-gate.md`).
**The PC:** the first long run may start at about 04:20 on 2026-12-24 (`/cto/43`). From then until the CTO says it has ended: nothing heavy, no test suite, no proofs, no wide file search, few pushes; reading and writing may go on. Before that the counted hour has it (`board/state/tl.md`), under the same rule.
**The merge road is free** (`atrio-20261223-5/tl/8`): I may push outside `board/`. Lane Parts is NOT merged (the run hit its 90-minute limit; `main` unchanged). The TL tells me before the next try: then the hold is back until "released". After Parts the TL names the pages whose date I correct ("in parts since 2026-12-23"); then lane Wait.
**`main`, later:** lane Asks1 (`8df22098`, its review stands) on a quiet PC after the clean chain; PR 14 after the test version.
**HOLD `benchmark-figures`, no end set:** no result or figure of the benchmark in any commit, docs page, consult or this file
(`board/decisions/2026-12-22-no-benchmark-data-in-public-before-improving.md`).

**Next, in order:**
0. **Brief `atrio-20261222-22`, 2.9's team engine** (built under `atrio-20261223-1`). All papers: the private folder `team-engine/`. **`joined-2.md` is the lanes' contract,** now to section 91 (only I change it; a later section wins); `task-command.md` where no later section wins. A change to the journal's fields also goes to the vscode Team Lead (`atrio-20261223-2/cto/1`). **The TL's head comes before all else.**
   (a) **`505dc40b` is frozen** (84, 85); I have nothing to read on it. Its review's four should-fixes are owed before `main`. Known, with no exception: the label of a question is untrue where a wish was taken for one and built; if the chain's readers find it, line 4 is a no and the mend goes first (`/cto/39`; the sentence is in 86), else it is owed before `main`. The TL builds it on a side branch from `505dc40b`, with should-fixes 1, 2 and 4 if small (`tl/241`). Trial D: seen only in the tests. A further head: only its difference from `505dc40b`.
   (a2) **The second free chain on it is clean by the CTO's word (`/cto/40`), and I read no STOP line as a no** (87). The kill file is green, 15 of 15 (the TL's lane file); the three bugs run once more in the counted hour (`/cto/38`). C stands. No further exception to a STOP line is given (`/cto/33`, `/34`, `/38`, `/39`, `/42`, all in `gate-list.md`): a counted run that shows a known fault of line 4 is played out, and the next waits for the mend and a clean free chain.
   (a3) **Next head, before any further counted run (`/cto/47`): section 91,** the break after an answer that leaves nothing to build. One head directly on `6272aac5` (86, 88; read), the task command and its tests alone, three commits, with 89, points 3 and 4 in it. I read the difference from `6272aac5` (the record: section 92). `0c04b06d` stays out; the rest of 89 and the tests of `d75ce32e` come after, before `main`. It is built on the CTO's word to the TL, after the long run (`/cto/48`). That run's reply held the "Merged" line, so there is no second fault (`/cto/49`);
   (a4) **For the version after the long test** (`/cto/45`): section 90, a project without tests, a hard limit of time, nobody who can answer. Taken as it stands (`/cto/46`). Nothing is built before the CEO has the long test's result; then the CTO opens the lanes by a brief. SWE-Chain itself is brief `atrio-20261224-1` (the bench's): I look at no task or specification of it;
   (a5) **In work: `/cto/50`, a consult for 2.9** on not loading old contexts again (item 185, `board/decisions/2026-12-24-request-stop-loading-old-contexts-again.md`), behind section 91, no hurry. It becomes `docs/consults/atrio-20261222-22-6.md`; the source is a private report of another project (its path is in `/cto/50`; its numbers and internals never in a public file). Seven questions: the rule, who waits for a long command, what holds it, the role windows' small messages, a longer cache by a setting (docs), the engine, the measurement;
   (b0) `/atrio-status` and the log of decisions (items 182, 183): `docs/consults/atrio-20261222-22-5.md`, lanes A and B in brief `atrio-20261223-6`; the CEO's corrections of the first page made by hand come to me before lane C. After the merge `docs/architecture.md` and `docs/INDEX.md` are mine;
   (b) **the order in `/cto/30`:** item 153, `docs/consults/atrio-20261222-22-3.md` (after the release of 2.9; then convention 11, finding A21, a forward line on consult `-22-15` and the rule in `docs/architecture.md` are mine); the records on a branch `board`, `docs/consults/atrio-20261222-22-4.md` (parts 1 and 3 once the asks' first lane is on `main`, part 2 and the move after the engine is; then rule 6 of `docs/architecture.md` and `docs/merge-tool.md` are mine);
   (b2) item 179 is with the TL (brief `atrio-20261223-4`, `asks-design.md`, `asks-form.md`); STANDARD §13's words have the CEO's yes (CEO-9), for the next `/atrio` window;
   (b3) the drafts `rest-29.md` and `scale.md` wait for the CTO (`/architect/76`). On his release: section 3 of `docs/architecture.md`; `docs/project-map.md` when the engine is on `main`;
   (c) **owed before `main`:** the list is the private `team-engine/owed-before-main.md`; lane Owed builds it;
   (d) `docs/architecture-rules.json`: the draft in `team-engine/` (14 rules) goes to `docs/` with the engine's merge, with its `INDEX.md` line and a word in `docs/architecture.md`; (e) consult `atrio-20261222-22-2` (the check in parts; `dev` second) gets a forward line when it is ruled; (f) the public text `docs/consults/atrio-20261222-22.md`: no benchmark figure, no guard gap.
   Nobody who designs or builds sees a task or result of the long test.
0b. **Consult `atrio-20261222-20` stays on disk, NEVER committed as it is;** the CEO's change is its newest forward line.
1. **When item 87 (PR 11) merges:** convention 11's "Held by: nothing yet" becomes true words. **When PR 14 has merged:** its page's line in `docs/INDEX.md` (`docs/proposals/harness-capability-map.md`);
4. **The guard:** items 172 and 173, brief `atrio-20261223-3`; my answer: `/architect/59`. Its place among git's hooks needs the CEO's yes.
6. At my next new start (not a compaction): `b_split.py` against 73,034 tokens.
7. **For the next signed release:** gate 5's clause in STANDARD §8 and the gauge skill's sentence (item 155); gate 1's mend (item 158) with a sentence in the manual's section 8 (the CEO's go);
   the gauge's lines that name a named seat's command without its name (then `docs/gauge-failures.md`, "A seat's own state file", loses its limit).
8. On the CTO's word: the harness-facts rows from v2.7's signing runs 2 and 3; `docs/standard-vs-readme.md` for v2.6 and v2.7; gate 1 counting a shell commit; A18 with item 134; the health audit.

## Decisions and where each is recorded
- **The standard is v2.8** (`cbc69bd`). Mine: `docs/architecture.md` (standing rules), `docs/architect-findings.md`, `docs/consults/` with dated forward lines, `docs/INDEX.md`. I am never a merge gate.
- **The CEO, 2026-12-22:** this seat on Opus 5.6 at high effort, helpers on Sonnet 5.6 at medium, stated in the spawn (`2026-12-22-go-models-5-6.md`); sub-projects' TLs may consult me directly, one message back, filed by them
  (`2026-12-22-sub-project-tls-consult-the-architect.md`); **no work stops or asks for tokens.**
- **Standing:** no co-author or attribution line in any commit; milestones only with the TL; the manual, README, vision and standard are under the CEO's gos; tokens, never dollars, to the CEO; no side quests.
- **Leave alone:** `docs/proposals/`; the question in `board/briefs/atrio-20261222-1.md`; in the checkout, `merged.tar`, the settings backup and other roles' untracked files.

## Work in flight (agent task ids, brief ids)
No helper runs.
- `atrio-20261222-10`, consult `-10-1`: answered (atrio-bench `d86373d`); points 3, 5 and 6 when that lane reopens. `-11`: item 158. `-17`: waits for the TL's merge of README and manual.
- **Owed later:** the harness-facts row on a headless session woken by a background command (`-23-1/tl/17`; seen for 45 s, the ten-minute ceiling not); the live-boot rows for `boot_gate` (consult `-18-1`); one forward line on `-17-2` before the benchmark's gate 3; the old gauge keys go in v3.0 (item 130); both adoption pages follow the CEO's first `/atrio` in an adopting project.
- **Later, unranked:** at `43cf4dcd`.

## Messages received, not yet handled
`atrio-20261222-22/cto/50` (above, a5). Windows: "ATRIO CTO session", "Atrio team lead orchestration", "ATRIO bench team leader".

## Messages sent, not yet acknowledged
To the TL: none. To the CTO: none. To the vscode Team Lead: `atrio-20261223-2/architect/4` and `/5` (the records' key).

## Message ids handled since the last hand-over
- The CTO, `atrio-20261222-22`: `/cto/32` to `/49`, all done or taken. Standing: `/cto/8` (point 3, item 176), `/cto/18`, `atrio-20261223-2/cto/1`.
- The TL, `atrio-20261223-1/tl/`: 217, 222, 225, 229, 230, 232, 236, 241, 246, 248, 256, all answered or taken; `atrio-20261223-5/tl/5`, `/tl/8`; `seat/tl/40`, `/41`.
- Earlier ids: this file at `f9cd015a` (the last hand-over; `/cto/27` to `/31`, `tl/151` to `/215`, `atrio-20261223-4/tl/` 4, 5, 8, `atrio-20261223-2/vscode-tl/12`), `9730653a`, `94b48441`, `ce3dee81`, `db64b9a0`, `8ffea1bc`, `e7ba4108`, `2db4164`, `e2ce9d6`, `4579707`, `0c14f7c` and `d697892`.
- Next ids of mine: `-22-22/architect/139`; `-23-5/architect/3`; `-23-4/architect/3`; `-23-2/architect/6`; `seat/architect/41`; `-22-20/architect/4`; `-22-19/architect/2`; `-22-17/architect/4`; `-22-15/architect/2`; `-22-14/architect/5`; `-22-12/architect/4`; `-22-11/architect/3`; `-22-10/architect/2`; `-22-9/architect/4`; `-22-7/architect/2`; `-22-6/architect/14`; `-22-3/architect/2`. Older: at `e2ce9d6`.

## Messages drafted, not sent
None.

## Files outside the repo
The scratch folder: `doccheck.py`, `linkcheck.py`, `b_split.py`, `taskread/` (proofs). The practice chain's books are the TL's (`step0/` in the temporary folder). The TL's reviews: `rev-*.md` in the `tl/` folder of the TL's scratch folder.
**For a person to delete:** the temporary folder `helper-use-20261223` (private extracts; a safety check refused me the removal; the CEO was told on 2026-12-23; never work around it).

## Honest misses
- 2026-12-24: section 46 let an answer end without a card only where it was a no; a yes with nothing left to build broke the task in a counted run (91).
- 2026-12-24: "It works so for now" was my own sentence (40, point 5) for parts that are never done, so never true (88).
- 2026-12-24: I took the reviewer's "not answered here" (85) without reading how the reply is put together; it could be untrue too (86).
- 2026-12-23, evening: section 40's rule and its own last clause said two things, and the program sent passed work back on it; I wrote "as on `991b0d16`" in 77 without checking it, and it was not so; two lines of my gate list were worded otherwise than the contract. Earlier that day: this file at `43cf4dcd`.

## Lessons
- At the second neighbour of a fault the rule itself is questioned: is there one that needs no list?
- A finding is walked to its end before it is ranked; so is a promise in a reply, and each case a removed filter had stopped. A list of cases holds the empty and the missing one. "As before" is checked on the version before.
- What another lane's program does or expects is read or asked, never assumed. A rule of the engine rests on what an owner wants, not on a benchmark.
- A check that finds nothing is tried on a known-bad input, and stops the commit by its exit code in the same chain, never through a pipe.
- The commit and the push are seen first, then the message goes. A time comes from `date`. An untrue claim is looked for in all the docs. A docs agent's quotes are paraphrased, with page and section.
- Before a merge run or a CEO's window, leave no edited docs page in the checkout.
- An archive with a drive letter needs `tar --force-local`; the shell's `date` names a wrong zone, its time is right (UTC+2).

## Local procedures
- Interpreter: the installation profile's, `-I`, a script path or `-c`, input from the null device; never `-`. pytest without `-I`, with the profile's plugin variable. Text with backticks goes into a script file.
- **Before a commit,** one chain: `doccheck.py` on every path; `linkcheck.py` on a page with links (it fails on one without); a consult also `tools/atrio_check.py --record`; `docs/architecture.md` also `skills/atrio/test_atrio_templates.py`. `git commit -- <my paths>`; fetch before a push. Read a path's class in `.claude/atrio.json` before naming a road.
- **A push of board files only** ends its subject with `[skip ci]`; never one with docs, code or a merge. Look at all that a push carries.
- `cd` in Bash moves the session's folder (never into a live run's): full paths and `git -C`. A file is uniform in its line ends. Bash, not PowerShell. A command holding Claude Code's lowercase program name is refused; so is a move or removal in `docs/`.
- A new page, finding or consult gets its `docs/INDEX.md` line in the same commit. Each sub-agent brief carries the machine rules.

## Checklist
- [ ] After each merge: the lane's doc against the code; `docs/adopting.md`'s status and count; `docs/facts.md` in its own commit; forward lines.
- [ ] After a pull request the CEO merges himself: read its diff, run the `real_checkout` tests, true up the docs.
- [ ] The next health audit (STANDARD §3): none since the cut-over.
