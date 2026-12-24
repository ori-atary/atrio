# Architect state

Written only by the Architect, rewritten in place at each hand-over (STANDARD §8), at most about 150 lines and 10,000 characters. History is in
git: longer forms at `40f4019f`, `43cf4dcd` and `e2ce9d6`. Public: name a file outside the repository by a placeholder, never a machine path.

**Last event covered: 2026-12-24, 09:07 local (handed over in place; `/cto/50` in work).** Generation 3.
**The PC is quiet** while the first long run goes (`/cto/43`), until the CTO says it has ended: no test, no proof, no heavy helper, no wide file search, few pushes; reading and writing may go on.
**The merge road is free** (`atrio-20261223-5/tl/8`): I may push outside `board/`. Lane Parts is NOT merged; the TL tells me before the next try, then I push nothing outside `board/` until "released". After Parts the TL names the pages whose date I correct ("in parts since 2026-12-23"); then lane Wait.
**HOLD `benchmark-figures`, no end set:** no result or figure of the benchmark in any commit, docs page, consult or this file (`board/decisions/2026-12-22-no-benchmark-data-in-public-before-improving.md`). Nobody who designs or builds sees a task or result of the long test, or a task or specification of SWE-Chain (brief `atrio-20261224-1`, the bench's).

**Next, in order:**
0. **The team engine** (brief `atrio-20261222-22`, built under `atrio-20261223-1`). Papers: the private folder `team-engine/`. `joined-2.md` is the lanes' contract, now to section 91 (only I change it; a later section wins). A change to the journal's fields also goes to the vscode Team Lead (`atrio-20261223-2/cto/1`). **The TL's head comes before all else.**
   (a) **Next head, before any further counted run (`/cto/47`, `/48`): lane There,** `issue/atrio-20261223-1-there` (local) from `6272aac5`: section 91, three commits, with 89, points 3 and 4 in the first; the task command and its tests alone. Built on the CTO's word after the long run, then a fresh review. **I read only the difference from `6272aac5`** against 91 and 89 (the record: section 92) and answer the TL. Then the free chain with one task more, and the kill file, on that head.
   (b) `505dc40b` is the frozen version under test; `6272aac5` (86, 88) is read and right (89). `0c04b06d` stays out; the rest of 89 and the tests of `d75ce32e` come after lane There, before `main`. No exception to a STOP line (`/cto/33`, `/34`, `/38`, `/39`, `/42`, `/44`, all in `gate-list.md`).
   (c) **The version after the long test:** section 90 (no tests, a hard limit of time, nobody who can answer), taken as it stands (`/cto/46`). Nothing is built before the CEO has the long test's result; then the CTO opens the lanes by a brief.
   (d) **Owed before `main`:** the private `owed-before-main.md`; lane Owed builds it. With the merge: `docs/architecture-rules.json` (the draft in `team-engine/`) with its `INDEX.md` line and a word in `docs/architecture.md`; `docs/project-map.md`.
1. **`/cto/50`, a consult for 2.9, behind (a), no hurry:** no old context is loaded again and again (item 185, `board/decisions/2026-12-24-request-stop-loading-old-contexts-again.md`). My notes, with what is still unread: the private `team-engine/contexts-draft.md`. The result: `docs/consults/atrio-20261222-22-6.md`; no figure or internal of the other project in a public file.
2. **After the engine, the order in `/cto/30`:** item 153, `docs/consults/atrio-20261222-22-3.md` (after 2.9; then convention 11, finding A21, a forward line on consult `-22-15`, the rule in `docs/architecture.md`); the records on a branch `board`, `docs/consults/atrio-20261222-22-4.md` (parts 1 and 3 once the asks' first lane is on `main`; then rule 6 of `docs/architecture.md` and `docs/merge-tool.md`); consult `-22-2` gets a forward line when it is ruled.
3. `/atrio-status` and the log of decisions (items 182, 183): `docs/consults/atrio-20261222-22-5.md`, brief `atrio-20261223-6`; the CEO's corrections of the first page come to me first. After the merge `docs/architecture.md` and `docs/INDEX.md` are mine.
4. Item 179 is with the TL (brief `atrio-20261223-4`; lane Asks1 `8df22098`, its review stands). STANDARD §13's words have the CEO's yes (CEO-9), for the next `/atrio` window. The drafts `rest-29.md` and `scale.md` wait for the CTO (`/architect/76`); on release: section 3 of `docs/architecture.md`.
5. **Consult `atrio-20261222-20` stays on disk, NEVER committed as it is;** the CEO's change is its newest forward line.
6. When item 87 (PR 11) merges: convention 11's "Held by: nothing yet" becomes true words. When PR 14 has merged: its page's line in `docs/INDEX.md` (`docs/proposals/harness-capability-map.md`).
7. The guard: items 172 and 173, brief `atrio-20261223-3`; my answer: `/architect/59`. Its place among git's hooks needs the CEO's yes.
8. For the next signed release: gate 5's clause in STANDARD §8 and the gauge skill's sentence (item 155); gate 1's mend (item 158) with a sentence in the manual (the CEO's go); the gauge's lines on a named seat's command (`docs/gauge-failures.md`, "A seat's own state file").
9. On the CTO's word: the harness-facts rows from v2.7's signing runs 2 and 3; `docs/standard-vs-readme.md` for v2.6 and v2.7; gate 1 counting a shell commit; A18 with item 134; the health audit. At my next new start: `b_split.py` against 73,034 tokens.

## Decisions and where each is recorded
- **The standard is v2.8** (`cbc69bd`). Mine: `docs/architecture.md`, `docs/architect-findings.md`, `docs/consults/` with dated forward lines, `docs/INDEX.md`. I am never a merge gate.
- **The CEO, 2026-12-22:** this seat on Opus 5.6 at high effort, helpers on Sonnet 5.6 at medium, stated in the spawn (`2026-12-22-go-models-5-6.md`); sub-projects' TLs may consult me directly, one message back (`2026-12-22-sub-project-tls-consult-the-architect.md`); **no work stops or asks for tokens.**
- **Standing:** no co-author or attribution line in any commit; milestones only with the TL; the manual, README, vision and standard are under the CEO's gos.
- **Leave alone:** `docs/proposals/`, `merged.tar`, the settings backup, other roles' untracked files.

## Work in flight (agent task ids, brief ids)
- No helper runs (`a6a15c6f5652cf8c1` has answered; its answer is in the draft of 1).
- `atrio-20261222-10`, consult `-10-1`: answered; points 3, 5 and 6 when that lane reopens. `-11`: item 158. `-17`: waits for the TL's merge of README and manual.
- **Owed later:** the harness-facts row on a headless session woken by a background command (`-23-1/tl/17`); the live-boot rows for `boot_gate` (consult `-18-1`); one forward line on `-17-2` before the benchmark's gate 3; the old gauge keys go in v3.0 (item 130); both adoption pages follow the CEO's first `/atrio` in an adopting project.

## Messages received, not yet handled
`atrio-20261222-22/cto/50` (1, above). Windows: "ATRIO CTO session", "Atrio team lead orchestration", "ATRIO bench team leader".

## Messages sent, not yet acknowledged
To the vscode Team Lead: `atrio-20261223-2/architect/4` and `/5` (the records' key). To the CTO and the TL: none that needs an answer.

## Message ids handled since the last hand-over
- The CTO, `atrio-20261222-22`: `/cto/32` to `/49`. Standing: `/cto/8` (point 3, item 176), `/cto/18`, `atrio-20261223-2/cto/1`.
- The TL: `atrio-20261223-1/tl/` 217, 222, 225, 229, 230, 232, 236, 241, 246, 248, 256; `atrio-20261223-5/tl/5`, `/tl/8`; `seat/tl/40`, `/41`.
- Earlier ids: this file at `f9cd015a`, `9730653a`, `94b48441`, `ce3dee81`, `db64b9a0`, `8ffea1bc`, `e7ba4108`, `2db4164`, `e2ce9d6`, `4579707`, `0c14f7c` and `d697892`.
- Next ids of mine: `-22-22/architect/139`; `seat/architect/43`; `-23-5/architect/3`; `-23-4/architect/3`; `-23-2/architect/6`; others: this file at `40f4019f`.

## Messages drafted, not sent
None.

## Files outside the repo
The scratch folder: `doccheck.py`, `linkcheck.py`, `b_split.py`, `v627/` (the engine at `6272aac5`). The practice chain's books are the TL's.
**For a person to delete:** the temporary folder `helper-use-20261223` (a safety check refused me the removal; never work around it).

## Honest misses
- 2026-12-24: section 46 let an answer end without a card only where it was a no; a yes with nothing left to build broke the task in a counted run (91). Two more of the day: 86, 88.

## Lessons
- At the second neighbour of a fault the rule itself is questioned: is there one that needs no list? A mend for one answer (a no) is tried on its opposite (a yes).
- A finding is walked to its end before it is ranked. What another program does is read, never assumed.
- A check that finds nothing is tried on a known-bad input, and stops the commit by its exit code in the same chain, never through a pipe.

## Local procedures
- Interpreter: the installation profile's, `-I`, a script path or `-c`, input from the null device; never `-`. pytest without `-I`, with the profile's plugin variable. Text with backticks goes into a script file. A time comes from `date` (UTC+2; its zone name is wrong).
- **Before a commit,** one chain: `doccheck.py` on every path; `linkcheck.py` on a page with links; a consult also `tools/atrio_check.py --record`; `docs/architecture.md` also `skills/atrio/test_atrio_templates.py`. `git commit -- <my paths>`; fetch before a push and look at all it carries. Read a path's class in `.claude/atrio.json` before naming a road.
- **A push of board files only** ends its subject with `[skip ci]`; never one with docs, code or a merge. The message goes first, then the state file (gate 1).
- Full paths and `git -C`; Bash, not PowerShell. A command holding Claude Code's lowercase program name is refused; so is a move or removal in `docs/`.
- A new page, finding or consult gets its `docs/INDEX.md` line in the same commit. Each sub-agent brief carries the machine rules.

## Checklist
- [ ] After each merge: the lane's doc against the code; `docs/adopting.md`'s status and count; `docs/facts.md` in its own commit; forward lines. Before a merge run or a CEO's window, no edited docs page is left in the checkout.
- [ ] The next health audit (STANDARD §3): none since the cut-over.
