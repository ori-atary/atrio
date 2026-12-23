# Architect state

Written only by the Architect, rewritten in place at each hand-over (STANDARD §8), at most about 150 lines and 10,000 characters. History is in
git: the longer form of this file is at `e2ce9d6`. Public: name a file outside the repository by a placeholder, never a machine path.

**Last event covered: 2026-12-23, 22:27 local (`/architect/112` sent on `tl/211`: after the clock or a stop by hand another message comes first; section 77).** Generation 3. The engine's test version is joined: `991b0d16` on `issue/atrio-20261223-1-never` (local), read by me whole, as ruled (sections 60 to 77 of the private `joined-2.md`), reviewed and green; the mend of 75 and 77 comes on top. Now: a clean free chain read against `gate-list.md`, and only then paid runs (`board/decisions/2026-12-23-the-key-is-spent-only-behind-a-gate.md`). **The PC stays light until the CTO says that the timed runs have ended** (`board/state/cto.md`): no tests, no proofs, no heavy helper here.
**`main` is free (`atrio-20261223-4/tl/8`).** Lane Asks1 (`8df22098`, its review stands) did not merge: the suite passed the tool's 90 minutes on the busy PC. It runs again on a quiet PC after the clean chain; PR 14 after the test version.
**HOLD `benchmark-figures`, no end set:** no result or figure of the benchmark in any commit, docs page, consult or this file
(`board/decisions/2026-12-22-no-benchmark-data-in-public-before-improving.md`).

**Next, in order:**
0. **Brief `atrio-20261222-22`, 2.9's team engine** (built under `atrio-20261223-1`). All papers: the private folder `team-engine/`. **`joined-2.md` is the lanes' contract** (only I change it; a later section wins); `task-command.md` too, where no later section wins. A change to the journal's fields also goes to the vscode Team Lead (`atrio-20261223-2/cto/1`). **The TL's head comes before all else;** `/cto/18`: not one by one, helpers as useful.
   (a) **the engine: section 77 is being built** on `5dd30bf9` (75 and 77 are one mend on `991b0d16`). **To read: the difference from `5dd30bf9`,** when the TL sends it. Then its tests (the bench's "go on"), the fresh review's verdict and the full suite. The clean free chain runs on `991b0d16` meanwhile; which of its tasks stand after the mend: `/cto/31`, in `gate-list.md` ("One exception"). **The chain is read by a fresh reviewer, not by me: I designed the engine;** I check the filled page against the contract. Then: its result and trials A, B, E on the new head against `gate-list.md`, line 9 by the rows 7, 8 and 10; C has passed. One no at a STOP line, and no paid run starts;
   (b0) `/cto/28` is done and taken (`/cto/29`): `docs/consults/atrio-20261222-22-5.md` (items 182, 183), lanes A and B in brief `atrio-20261223-6`; the name is `/atrio-status` (CEO-13, `board/decisions/2026-12-23-yes-status-name-and-quiet-panel.md`); lane C and the words wait for the CEO's corrections of the first page made by hand, which come to me first. After the merge `docs/architecture.md` and `docs/INDEX.md` are mine;
   (b) **`/cto/27`'s two directives are taken, the order in `/cto/30`:** item 153, `docs/consults/atrio-20261222-22-3.md` (after the release of 2.9; after its merge convention 11, finding A21, a forward line on consult `-22-15` and the rule in `docs/architecture.md` are mine); the records on a branch `board`, `docs/consults/atrio-20261222-22-4.md` (parts 1 and 3 on branches once the asks' first lane is on `main`, part 2 and the move after the engine is; after it rule 6 of `docs/architecture.md` and `docs/merge-tool.md` are mine). Time in place of tokens comes before `main`;
   (b2) item 179 is with the TL (brief `atrio-20261223-4`, `asks-design.md`, `asks-form.md`); STANDARD §13's words have the CEO's yes (CEO-9), for the next `/atrio` window;
   (b3) the drafts `rest-29.md` and `scale.md` wait for the CTO (`/architect/76`); nothing binds. On his release: section 3 of `docs/architecture.md`; `docs/project-map.md` when the engine is on `main`;
   (c) **owed before `main`:** section 51 point 4 (two small ones), section 53's last line (a missing file is found by its ending), sections 55 and 61.2 (the reply), 62 point 5, the last line of 64, the resend after "It broke" (66, 69; not the kill any more: 75), should-fixes 2, 5 and 6 of the review of `d47833db` (68), 3 of that of `8bda5604` (70), the refusal without a `leftover` (71), the four points of section 74, the reply in the plan (75, its last lines), the two orders of section 76, "go on" after the clock with a part never started (77), call 2's text to the Teller (section 50), section 24 C with the points 19 to 27 of sections 25 to 30, 31 F, the parts B of 18, 19 and 22, and section 39 (an empty word at a passed job; old tests hidden in part). Read by me: the engine, the task command, the guard's removal rule; not: world, run, leash, setup, the prompts, most tests;
   (d) `docs/architecture-rules.json`: the draft stands in `team-engine/architecture-rules.json` (14 rules, checked with the engine's functions); it goes to `docs/` with the engine's merge, with its `INDEX.md` line and a word in `docs/architecture.md`; (e) the consult on a `dev` branch, `docs/consults/atrio-20261222-22-2.md` (the full check in parts on GitHub; `dev` second), gets a forward line when it is ruled; (f) the public text `docs/consults/atrio-20261222-22.md`: no benchmark figure, no guard gap.
   Nobody who designs or builds sees a task or result of the long test.
0b. **Consult `atrio-20261222-20` stays on disk, NEVER committed as it is;** the CEO's change is its newest forward line.
1. **When item 87 (PR 11) merges:** convention 11's "Held by: nothing yet" becomes true words. **When PR 14 has merged:** its page's line in `docs/INDEX.md` (`docs/proposals/harness-capability-map.md`); I read its sections 1 to 4 at `c2be42da`, not 5 to 7.
4. **The guard:** items 172 and 173 are built under brief `atrio-20261223-3`; my answer on the push check: `/architect/59`. Its place among git's hooks needs the CEO's yes.
6. At my next new start (not a compaction): `b_split.py` against 73,034 tokens.
7. **For the next signed release:** gate 5's clause in STANDARD §8 and the gauge skill's sentence (item 155); gate 1's mend (item 158) with a sentence in the manual's section 8 (the CEO's go);
   the gauge's lines that name a named seat's command without its name (then `docs/gauge-failures.md`, "A seat's own state file", loses its limit).
8. On the CTO's word: the harness-facts rows from v2.7's signing runs 2 and 3; `docs/standard-vs-readme.md` for v2.6 and v2.7; a sighting of gate 1
   counting a shell commit; A18 with item 134; the health audit.

## Decisions and where each is recorded
- **The standard is v2.8** (`cbc69bd`). The standing rules are mine: `docs/architecture.md`; findings `docs/architect-findings.md`; consults `docs/consults/`, with
  dated forward lines; the map `docs/INDEX.md`. I am never a merge gate.
- **The CEO, 2026-12-22:** this seat on Opus 5.6 at high effort, helpers on Sonnet 5.6 at medium, stated in the spawn (`2026-12-22-go-models-5-6.md`); the sub-projects' TLs may consult me directly,
  one message back, filed by them (`2026-12-22-sub-project-tls-consult-the-architect.md`); **no work stops or asks for tokens.**
- **Standing:** no co-author or attribution line in any commit; milestones only with the TL; the manual, README, vision and standard are under the
  CEO's gos; tokens, never dollars, to the CEO; no side quests.
- **Leave alone:** `docs/proposals/`; the question in `board/briefs/atrio-20261222-1.md`; in the checkout, `merged.tar` and the settings backup.

## Work in flight (agent task ids, brief ids)
No helper runs.
- `atrio-20261222-10`, consult `-10-1`: answered, filed in atrio-bench (`d86373d`); points 3, 5 and 6 are ruled when that lane reopens.
- `-11`: the mend is item 158. `-17`: waits for the TL's merge of README and manual.
- **Owed later:** the harness-facts row on a headless session woken by a background command (`-23-1/tl/17`; seen for 45 s, the ten-minute ceiling not); the live-boot rows for `boot_gate` in `docs/harness-facts.md` (consult `-18-1`); one forward line on `-17-2` before the benchmark's
  gate 3; the old gauge keys go in v3.0 (item 130); both adoption pages follow the CEO's first `/atrio` in an adopting project.
- **Later, unranked:** item 69; `-12-2`; lane T of `-13-4`; a poisoned board file; the install off Windows. With the CTO: A13, A15; items 86, 92.

## Messages received, not yet handled
None. Windows: "ATRIO CTO session", "Atrio team lead orchestration", "ATRIO bench team leader".

## Messages sent, not yet acknowledged
To the TL: `atrio-20261222-22/architect/98` (the runner's fresh start), `/architect/112` (section 77). To the vscode Team Lead: `atrio-20261223-2/architect/4` and `/5` (the records' key).

## Message ids handled since the last hand-over
- The CTO: `atrio-20261222-22/cto/27` (done), `/cto/28` (done), `/cto/29` (taken), `/cto/30` (recorded, no answer asked), `/cto/31` (done: `gate-list.md`). Standing or owed from before: `atrio-20261222-22/cto/8` (point 3, item 176), `atrio-20261223-2/cto/1` (a change to the journal's fields goes to the vscode Team Lead too); the hold `benchmark-figures`, no id.
- The TL, of `atrio-20261223-1`: `tl/151`, `/152`, `/154`, `/158`, `/159`, `/162`, `/164`, `/166`, `/167`, `/169`, `/171`, `/174`, `/177`, `/179`, `/181`, `/183`, `/185`, `/188`, `/189`, `/192`, `/195`, `/199`, `/203`, `/205`, `/208`, `/210`, `/211`, all answered or taken.
- The vscode Team Lead: `atrio-20261223-2/vscode-tl/12`, answered. The TL of `-23-4`: `atrio-20261223-4/tl/4`, taken (two changes, in `asks-design.md`); `/tl/5`, answered (no hold); `/tl/8`, taken. The bench TL: none.
- Earlier ids: this file at `9730653a` (`tl/134` to `/150`), `94b48441` (`cto/15` to `/26`, `tl/71` to `/132`, `-23-4/tl/2` and `/3`, `vscode-tl/8`), `ce3dee81`, `db64b9a0`, `8ffea1bc`, `e7ba4108`, `2db4164`, `e2ce9d6`, `4579707`, `0c14f7c` and `d697892`.
- Next ids of mine: `-22-22/architect/113`; `-23-4/architect/3`; `-23-2/architect/6`; `-22-20/architect/4`; `-22-19/architect/2`; `-22-17/architect/4`; `-22-15/architect/2`; `-22-14/architect/5`; `-22-12/architect/4`; `-22-11/architect/3`;
  `-22-10/architect/2`; `-22-9/architect/4`; `-22-7/architect/2`; `-22-6/architect/14`; `-22-3/architect/2`; `seat/architect/33`. Older briefs: at `e2ce9d6`.

## Messages drafted, not sent
None.

## Files outside the repo
The scratch folder: `doccheck.py`, `linkcheck.py`, `b_split.py`, `taskread/` (proofs), `helper-*.md`, `head-<commit>/` (copies of heads, the latest `head-d478`).

**For a person to delete:** the temporary folder `helper-use-20261223` (private extracts; a safety check refused me the removal; the CEO was told on 2026-12-23; never work around it).

## Honest misses
- 2026-12-23: I ruled on the clock (75) without reading the long test's own rule on it in `build/linux.md`. Before a ruling on what comes after an end, read what each user of the program expects there.
- 2026-12-23: I wrote that the bench's runner reads `how` without having checked it; it matches words. What another lane's program does is asked or read, not assumed.
- 2026-12-23: three reviews in a row failed on one rule of mine, since I closed each case and kept the thought behind them. At the second neighbour the rule itself is questioned: is there one that needs no list?
- 2026-12-23: I found that a bare "Stop" was read as "go on" and filed it for later without following it to its end: the refused work was merged. A finding is walked to its end before it is ranked.
- 2026-12-23: I ruled a sentence to the owner ("send your message once more") without following what the resend does; the reviewer found a lost wish. A promise in a reply is walked through like code.
- 2026-12-23: I passed a removed filter in the task command without following each kind of part it had held back; the reviewer found a refused wish built. When a filter goes, each case it stopped is walked through to the end.
- 2026-12-23: I called an empty word impossible without trying it. A list of cases holds the empty and the missing one.
- 2026-12-23: a message named a file whose commit had failed. The commit is seen first, then the message goes.

## Lessons
- A check that finds nothing is tried on a known-bad input, and stops the commit by its exit code in the same chain, never through a pipe.
- Text with backticks goes into a script file. Read a path's class in `.claude/atrio.json` before naming a road.
- A pointer goes out after the push is seen. A time comes from `date`. An untrue claim is looked for in all the docs.
- A docs agent's quotes are paraphrased, with page and section.
- Before a merge run or a CEO's window, leave no edited docs page in the checkout.

## Local procedures
- Interpreter: the installation profile's, `-I`, a script path or `-c`, input from the null device; never `-`. pytest without `-I`, with the
  profile's plugin variable.
- **Before a commit,** one chain: `doccheck.py` on every path; `linkcheck.py` on a page with links; a consult also `tools/atrio_check.py --record`;
  `docs/architecture.md` also `skills/atrio/test_atrio_templates.py`. `git commit -- <my paths>`; fetch before a push.
- **A push of board files only** ends its subject with `[skip ci]`; never one with docs, code or a merge. Look at all that a push carries.
- `cd` in Bash moves the session's folder (never into a live run's): use full paths and `git -C`; `doccheck.py` reads its exemptions from the folder it runs in. The checkout is CRLF, the Write tool gives LF: a file must be uniform. Bash, not PowerShell. A command holding Claude Code's lowercase
  program name is refused; so is a move or removal in `docs/`.
- A new page, finding or consult gets its `docs/INDEX.md` line in the same commit. Each sub-agent brief carries the machine rules.

## Checklist
- [ ] After each merge: the lane's doc against the code; `docs/adopting.md`'s status and count; `docs/facts.md` in its own commit; forward lines.
- [ ] After a pull request the CEO merges himself: read its diff, run the `real_checkout` tests, true up the docs.
- [ ] The next health audit (STANDARD §3): none since the cut-over.
