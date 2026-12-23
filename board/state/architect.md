# Architect state

Written only by the Architect, rewritten in place at each hand-over (STANDARD §8), at most about 150 lines and 10,000 characters. History is in
git: the longer form of this file is at `e2ce9d6`. Public: name a file outside the repository by a placeholder, never a machine path.

**Last event covered: 2026-12-23, 07:37 local (booted again in place 06:40).** The team engine's test version is not frozen yet: live runs gave eight faults, all ruled; two fresh reviewers said FAIL on `864ba0a5`, and their finds are ruled in `joined-2.md` sections 32 and 33 (`-22/architect/43`, `/44`; `-23-1/tl/66`, `tl/69`). Both lanes are joined at `2ecea8ec` and read by me: lane Finds needs two small mends (section 34, `/architect/45`), lane Kills is clear (section 35, `/architect/46`). `0fbf120f` was clear from me (section 36), but the third fresh reviewer said FAIL (`tl/80`): one Must-fix (old copies of a job that already has a book) and two smaller ones, ruled in section 37 (`/architect/48`). **The candidate `22e13d6a` holds all three and is clear from me (section 38, `/architect/49`).** The freeze waits only for a narrow fresh reviewer's cut-and-restore runs. Generation 3.
**`main` is free (`-23-1/tl/14`): PR 14's run timed out, nothing merged; it runs again after the test version.**
**HOLD `benchmark-figures`, no end set:** no result or figure of the benchmark in any commit, docs page, consult or this file
(`board/decisions/2026-12-22-no-benchmark-data-in-public-before-improving.md`).

**Next, in order:**
0. **First: brief `atrio-20261222-22`, 2.9's team engine, being BUILT on local branches** (brief `atrio-20261223-1`, to the TL; the joined head is on `issue/atrio-20261223-1-joined`). All papers are in the private folder `team-engine/`. **`joined-2.md` is the lanes' contract** (only I change it; a later section wins): 14 the interfaces, 16 the CTO's mends, 17 the Team Lead's calls and the Architect's place, 18 and 19 the third attack, 20 and 21 undecided points and the owner, 22 the engine read, 23 a wrong class,
   24 and 25 the task command read, 26 and 27 a contradiction on the card, 28 a job's total, 29 and 30 a run's own files, 31 a change of tests alone and a card's form, 32 and 33 the reviewers' finds, 34 to 36 the joined heads read, 37 the third review's finds, 38 the candidate read. `task-command.md` (third version) is contract too. Beside them: `role-texts.md`, `mends.md`; `choices.md` is never shown to an attacker.
   **NEXT, in this order:**
   (a) **always first: the TL's next head, or a question on the test version. Read the difference at once and answer before the freeze:** since `22e13d6a`: the narrow reviewer's finds, if any. The contract changes only for a misfit or a real loss; a change to the journal's fields also goes to the vscode Team Lead (`atrio-20261223-2/cto/1`);
   (b) the CEO's words on `helpers.md` and `protocol.md`, when the CTO brings them;
   (c) **owed before `main`:** section 24 C with the points 19 to 27 of sections 25 to 30, 31 F, the parts B of 18, 19 and 22, and section 35's limits (old tests hidden in part). Read by me: the engine, the task command, the guard's removal rule; not: world, run, leash, setup, the prompts, most tests;
   (d) `docs/architecture-rules.json`: the draft stands in `team-engine/architecture-rules.json` (14 rules, checked with the engine's functions); it goes to `docs/` with the engine's merge, with its `INDEX.md` line and a word in `docs/architecture.md`; (e) after the test version, the consult on a `dev` branch (`/cto/9`); (f) the public text `docs/consults/atrio-20261222-22.md`: no benchmark figure, no guard gap; (g) item 176 on paper.
   Nobody who designs or builds sees a task or result of the long test.
0b. **Consult `atrio-20261222-20` stays on disk, NEVER committed as it is;** the CEO's change is its newest forward line.
1. **When item 87 (PR 11) merges:** convention 11's "Held by: nothing yet" becomes true words. **When PR 14 has merged:** its page's line in `docs/INDEX.md` (`docs/proposals/harness-capability-map.md`); I read its sections 1 to 4 at `c2be42da`, not 5 to 7.
3. **The rest of 2.9:** the standing rules on talk, this repository's two pages, and "a public interface changes when a caller must change" in `docs/architecture.md`: mine,
   but **start nothing on them** until the CTO says so (`atrio-20261222-20/cto/3`). The shape: `board/decisions/2026-12-22-yes-2-9-the-trio-stays-the-meetings-go.md`.
4. **The guard:** both guard lanes are closed unmerged (`-6/cto/39`, `/cto/41`); items 172 and 173 wait for the CEO and 2.9. Nothing for me until asked.
5. When the CEO answers item 153: a forward line on consult `-22-15`, and the rule in `docs/architecture.md`. If the TL asks: lane MergeFast's design.
6. At my next new start (not a compaction): `b_split.py` against 73,034 tokens; the CTO hears what each row saved.
7. **For the next signed release:** gate 5's clause in STANDARD §8 and the gauge skill's sentence (item 155); gate 1's mend (item 158) with a sentence in the manual's section 8 (the CEO's go);
   the gauge's lines that name a named seat's command without its name (then `docs/gauge-failures.md`, "A seat's own state file", loses its limit).
8. On the CTO's word: the harness-facts rows from v2.7's signing runs 2 and 3; `docs/standard-vs-readme.md` for v2.6 and v2.7; a sighting of gate 1
   counting a shell commit; A18 with item 134; the health audit.

## Decisions and where each is recorded
- **The standard is v2.8** (`cbc69bd`). The standing rules are mine: `docs/architecture.md`; findings `docs/architect-findings.md`; consults `docs/consults/`, with
  dated forward lines; the map `docs/INDEX.md`. I am never a merge gate.
- **The CEO, 2026-12-22:** README, manual's opening and website: yes (`board/decisions/2026-12-22-yes-readme-manual-and-website.md`); this seat on Opus 5.6 at high effort, helpers on Sonnet 5.6 at medium,
  stated in the spawn (`2026-12-22-go-models-5-6.md`); the sub-projects' TLs may consult me directly, one message back, filed by them (`2026-12-22-sub-project-tls-consult-the-architect.md`); **no work stops or asks for tokens.**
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
`atrio-20261222-22/architect/49` to the TL.

## Message ids handled since the last hand-over
- The CTO: none new. Standing or owed from before: `atrio-20261222-22/cto/8` (point 3, item 176), `/cto/9` (the `dev` consult), `atrio-20261223-2/cto/1` (see (a)); the hold `benchmark-figures`, no id.
- The TL, of `atrio-20261223-1`: `tl/44`, `/45`, `/47`, `/49`, `/51`, `/53` to `/55`, `/57`, `/58`, `/60` to `/62`, `/65`, `/66`, `/68`, `/69`, `/71` to `/73`, `/75` to `/80`, `/82`, `/83`, all answered or taken (`/74` went to the CTO only; no `/81` seen).
- The bench TL: none.
- Earlier ids: this file at `db64b9a0`, `8ffea1bc`, `e7ba4108`, `2db4164`, `e2ce9d6`, `4579707`, `0c14f7c` and `d697892`.
- Next ids of mine: `-22-22/architect/50`; `-23-2/architect/3` (to the vscode Team Lead: the journal's new fields); `-22-20/architect/4`; `-22-19/architect/2`; `-22-17/architect/4`; `-22-15/architect/2`; `-22-14/architect/5`; `-22-12/architect/4`; `-22-11/architect/3`;
  `-22-10/architect/2`; `-22-9/architect/4`; `-22-7/architect/2`; `-22-6/architect/14`; `-22-3/architect/2`; `seat/architect/27`. Older briefs: at `e2ce9d6`.

## Messages drafted, not sent
None.

## Files outside the repo
The scratch folder: `doccheck.py`, `linkcheck.py`, `edlib.py`, `part_a.py`, `calls29.py`, `b_*.py` (the measures of `-22-7`); `taskread/prove.py`, `prove2.py`, `prove4.py` to `prove6.py`, `ot.py`, `o.py` (proofs for the engine), `head-<commit>/` (copies of heads).

**For a person to delete:** the temporary folder `helper-use-20261223` (my helper's extracts of transcripts, private; the removal was refused to me by a safety check: tell the CEO in the morning, never work around it).

## Honest misses
- 2026-12-22: `sed -i` turned a CRLF page into LF, three times: edit with `edlib.py`, or `sed -i -b`.
- 2026-12-23: a command of mine held the forbidden `-` form; the guard refused it. Text goes into a script file.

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
