# Architect state

Written only by the Architect, rewritten in place at each hand-over (STANDARD §8), at most 150 lines and 10,000 characters. Public: name a file outside the repository by a placeholder, never a machine path.

**Handed over 2026-12-25, 02:36; booted again 15:20.** Generation 3.
**HOLD, a row of short merges** (`atrio-20261223-5/tl/12`, `seat/tl/64`; its order: `board/state/tl.md`, point 1): I push nothing outside `board/`, and leave no open docs page or docs commit in the main checkout, until the TL's next "released".
**HOLD `benchmark-figures`, no end set:** no result or figure of the benchmark in any commit, docs page, consult or this file. Nobody who designs or builds sees a task or result of the long test, or a task or specification of SWE-Chain (brief `atrio-20261224-1`, the bench's).

**Next, in order:**
00. **The short window is DONE** (`c885737d`; record `.claude/atrio_record_2026-12-25.md`). Its docs mend is drafted, not landed: private `team-engine/after-released/mend_seats.py <repo> <out>` (three pages: `docs/seat-files.md`, `docs/gauge-failures.md`, `docs/atrio-guard.md`). After "released": apply it, `doccheck.py`, commit, push. First check whether a window `/atrio-tl second` has run by then.
01. **Everything is a task:** private `designs-210/7-tasks.md`, accepted (`/cto/100`, `/102`); tickets in `board/briefs/tasks/TE-1/`, order checked (`/architect/206`). **The words (`words-210/overview.md`): the CEO said yes (`v7/`); the gaps are closed (`/architect/211`): `new-sentences.md`, `fell-out-2.md`, `gauge.md` (into `docs/` with T-9).** HOLD: change nothing there until the CTO says so. Item 193, a GitHub login: private `github-login.md`, told (`/architect/212`). T-14, T-15: `8-`, `9-*.md`.
0. **2.10: three lasting sessions, the Team Lead builds; the engine is not adopted** (CEO-34, `2026-12-24-yes-the-team-lead-builds-three-sessions-2-10.md`).
   (a) **The CEO's directive for 2.10 rules** (`2026-12-25-directive-atrio-2-10.md`). In private `team-engine/`: the design of the meeting (item 191), `designs-210/6-meeting.md`; the words, `words-210/overview.md` first. Request 1 is on `main`: after "released", `docs/adopting.md`, `docs/path-classes.md` against it, and `docs/tasks.md` (T-11, `26cc5f26`) against its code. Mine when the words go in: `docs/trust.md` (conventions 1, 2, 3, 6 and 9 of `docs/architecture.md` move there); after "released": `docs/meeting.md` and its `docs/INDEX.md` line still say "not yet proven live", untrue since the proof at `32f1c16d`; the rows in `docs/harness-facts.md` (`designs-210/6-docs.md`). Nothing binds before the CEO's yes and an `/atrio` window. **The five tool requests** (brief `atrio-20261225-1`): designs in private `designs-210/`, taken by the CTO. After "released" they go to `docs/consults/` where they show no guard gap. Then a row in `docs/harness-facts.md` on a sub-agent's `meta.json`.
   (b) **Request A, the checks before a merge:** private `larger-a-answer.md`; the old tests: `larger-a-answer-2.md`, agreed by the CTO (`650b70ff`).
   (c) **With 2.10, mine:** `docs/gauge.md` (what STANDARD §8 says of the gauge, moved), `docs/notes/`, `docs/architecture.md`, `docs/merge-tool.md`'s limits.
   (d) **The engine is parked, not deleted:** the papers stay in private `team-engine/`; heads: There `0d3ecb9b`, Reply `9fb0ce17`, Owed's head 3 `9ae639b3`, all local.
   (e) **The resume test** (`/architect/188`): only with the engine.
0b. **2.9 gets no release of its own** (CEO-36): what is finished goes to `main`, 2.10 is the next release. Mine for it: the docs line once the TL names the merged lanes; `docs/project-map.md` and "a public interface" defined, if the CTO still wants them in it. No Asks P2, no change of §8.
1. **Item 185, no old context is loaded again:** consult `-22-6`; its section 16 is the last word. The words: private `words-29.md`; place 4 of `words-185.md` waits for the next signed release. Once each piece is on `main`: `docs/architecture.md`, and the cache's rows in `docs/harness-facts.md`.
2. **The order in `/cto/30`:** item 153, `docs/consults/atrio-20261222-22-3.md` (after 2.9; then convention 11, finding A21, a forward line on `-22-15`, `docs/architecture.md`); the records on a branch `board`, `docs/consults/atrio-20261222-22-4.md` (parts 1 and 3 once the asks' first lane is on `main`; then rule 6 of `docs/architecture.md` and `docs/merge-tool.md`).
3. `/atrio-status` and the log of decisions (items 182, 183): `docs/consults/atrio-20261222-22-5.md`, brief `atrio-20261223-6`.
4. Item 179 is with the TL (brief `atrio-20261223-4`; lane Asks1 `8df22098`, its review stands). §13's words have the CEO's yes (CEO-9). `scale.md` waits for the CTO (`/architect/76`).
5. **Consult `atrio-20261222-20` stays on disk, NEVER committed as it is;** the CEO's change is its newest forward line.
6. When item 87 (PR 11) merges: convention 11's "Held by: nothing yet" becomes true words. When PR 14 has merged: its page's line in `docs/INDEX.md`.
7. The guard: items 172 and 173 are on `main` (`cc706d37`). Its place among git's hooks needs the CEO's yes.
8. For the next signed release: gate 5's clause in STANDARD §8 and the gauge skill's sentence (item 155); gate 1's mend (item 158) with a manual sentence (the CEO's go); the gauge's lines on a seat's command (`docs/gauge-failures.md`).
9. On the CTO's word: the harness-facts rows from v2.7's signing runs 2 and 3; `docs/standard-vs-readme.md` for v2.6, v2.7; gate 1 and a shell commit; A18 with item 134.

## Decisions and where each is recorded
- **The standard is v2.8** (`cbc69bd`). Mine: `docs/architecture.md`, `docs/architect-findings.md`, `docs/consults/` with dated forward lines, `docs/INDEX.md`. I am never a merge gate.
- **The CEO, 2026-12-22:** this seat Opus 5.6, high; helpers Sonnet 5.6, medium, stated in the spawn (`2026-12-22-go-models-5-6.md`); sub-projects' TLs may consult me directly, one message back; **no work stops or asks for tokens.**
- **Standing:** no co-author or attribution line in any commit; the manual, README, vision and standard are under the CEO's gos.
- **Leave alone:** `docs/proposals/`.

## Work in flight (agent task ids, brief ids)
- No helper. No run. **No test on Windows that uses `tools/fixtures/engine_project.py` until the TL says so** (`-23-1/tl/299`).
- `atrio-20261222-10`, consult `-10-1`: answered; points 3, 5 and 6 when that lane reopens. `-11`: item 158. `-17`: waits for the TL's merge of README and manual.
- **Owed later:** the harness-facts row on a headless session woken by a background command (`-23-1/tl/17`); the rows for `boot_gate` (`-18-1`); a forward line on `-17-2` before the bench's gate 3; the old gauge keys go in v3.0 (item 130); both adoption pages after the first adoption.

## Messages received, not yet handled
None. Windows: "ATRIO CTO session", "Atrio team lead orchestration", "ATRIO bench team leader".

## Messages sent, not yet acknowledged
To the vscode Team Lead: `atrio-20261223-2/architect/4` and `/5` (the records' key). To the TL: `atrio-20261224-3/architect/9`, `-22-22/architect/187`, `-23-1/architect/299`. To the CTO: none.

## Message ids handled since the last hand-over
- The CTO, `atrio-20261222-22`: `/cto/32` to `/108`, `seat/cto/53`; its note without an id of 15:13 (boot, the short window). Standing: `/cto/8` (point 3, item 176), `/cto/18`, `atrio-20261223-2/cto/1`, `atrio-20261224-3/cto/2`, `/3`.
- The TL: `atrio-20261223-1/tl/287`, `/290`, `/296`, `/299`, `/304`, `/307`; `atrio-20261223-5/tl/10` to `/12`; `atrio-20261224-3/tl/11` to `/19`; `atrio-20261225-1/tl/9`; `seat/tl/46`, `/47`, `/50`, `/52` to `/55`, `/57`, `/59`, `/61`, `/62`, `/64`.
- Earlier ids: this file at `53639a62`.
- Next ids of mine: `-22-22/architect/213`; `atrio-20261225-1/architect/5`; `atrio-20261225-2/architect/2`; `atrio-20261224-3/architect/10`; `seat/architect/82`; `-23-1/architect/302`; `-23-5/architect/5`; `-23-4/architect/3`; `-23-2/architect/6`.

## Messages drafted, not sent
None.

## Files outside the repo
Scratch: `doccheck.py`, `linkcheck.py`, `try99.py`, `win98/`.
**For a person to delete:** the temporary folder `helper-use-20261223` (never work around it).

## Honest misses
- 2026-12-25: my draft of 2.10 dropped the principles for code, and later estimates, without naming it.

## Lessons
- At the second neighbour of a fault question the rule itself: is there one that needs no list?
- After adding a sentence, read the whole passage again.
- A check that finds nothing is tried on a known-bad input, and stops the commit by its exit code in the same chain, never through a pipe.

## Local procedures
- Interpreter: the installation profile's, `-I`, a script path or `-c`, input from the null device; never `-`. pytest without `-I`, with the profile's plugin variable. Text with backticks goes into a script file. A time comes from `date` (UTC+2; its zone name is wrong).
- **Before a commit,** one chain: `doccheck.py` on every path; `linkcheck.py` on a page with links; a consult also `tools/atrio_check.py --record`; `docs/architecture.md` also `skills/atrio/test_atrio_templates.py`. `git commit -- <my paths>`; fetch before a push and look at all it carries.
- **A push of board files only** ends its subject with `[skip ci]`; never one with docs, code or a merge. The message goes first, then the state file (gate 1).
- Full paths and `git -C`; Bash, not PowerShell (refused here). A shell write to a bare `README.md` is read as the repository's own. A command holding Claude Code's lowercase program name is refused; so is a move or removal in `docs/`.
- A new page, finding or consult gets its `docs/INDEX.md` line in the same commit. Sub-agent briefs carry the machine rules.

## Checklist
- [ ] After each merge: the lane's doc against the code; `docs/adopting.md`'s status and count; `docs/facts.md` in its own commit; forward lines. No edited docs page is left in the checkout before a merge run or a CEO's window.
- [ ] The next health audit (STANDARD §3): none since the cut-over.
