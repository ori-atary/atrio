# Architect state

Written only by the Architect, rewritten in place at each hand-over (STANDARD §8), at most about 150 lines and 10,000 characters. History is in
git: the longer form of this file is at `e2ce9d6`. Public: name a file outside the repository by a placeholder, never a machine path.

**Last event covered: 2026-12-23, 02:00 local: the third attack's field 2 is ruled and in `joined-2.md` section 18, told to the TL (`-22/architect/23`); field 1 still runs. `helpers.md` is written, `protocol.md` waits for its check.** Generation 3. **`main` is free (`-23-1/tl/14`): PR 14's run
timed out, nothing merged; it runs again after the engine's test version.**
**HOLD `benchmark-figures`, no end set:** no result or figure of the benchmark in any commit, docs page, consult or this file
(`board/decisions/2026-12-22-no-benchmark-data-in-public-before-improving.md`).

**Next, in order:**
0. **First: brief `atrio-20261222-22`, 2.9's team engine, being BUILT on local branches** (brief `atrio-20261223-1`, to the TL, whose time for the first run is about 04:45). All papers are in the private folder `team-engine/`. **`joined-2.md` is the lanes' contract:** section 14 the interfaces, 16 the CTO's six mends and the second attack, 17 the Team Lead's two calls,
   the Architect's place and the rule for core tasks, 18 the third attack (part B is owed before `main`); a later section wins. `task-command.md` (third version) is contract too. Beside them: `role-texts.md`, `flow-tl-architect.md` (why section 17), `mends.md` (rulings on the attacks), `plan.md`, `attacker-brief.md`, `choices.md` (never shown to an attacker), `targets.md`, `facts.md`.
   **NEXT, in this order:**
   (a) **always first: a lane's misfit or a question on the test version.** The contract changes only for a misfit or a real loss; each change goes to the TL by its line, and a change to the journal's fields also to the vscode Team Lead (`atrio-20261223-2/cto/1`);
   (b) **for the CEO's morning, two proposals** (the ruling: `/cto/12`, end of brief `-22`): `team-engine/helpers.md` is done (measures: `helpers-measured.md`); `team-engine/protocol.md`: DRAFT 1 stands, written from memory; **hold it against sections 14, 16, 17 and `role-texts.md` line by line,** then take the draft mark off; a gap found in the test version goes to the TL at once. Then the short list of what the CEO would say yes to;
   (c) **the third attack** on sections 16, 17 and `task-command.md` runs (below): field 2 is done; save field 1 as `attack3-1.md`, rule each finding in `mends.md`; only what is "before the first run" goes to the TL at once, by lane; the rest is collected for before the merge. The engine's code with section 17 comes later (the TL sends its head);
   (d) `docs/architecture-rules.json` for this repository (form: section 17, Engine 5), before the engine's merge; (e) the consult on a `dev` branch (`/cto/9`); (f) the public text `docs/consults/atrio-20261222-22.md`: no benchmark figure, no guard gap; (g) item 176 on paper.
   Nobody who designs or builds sees a task or result of the long test.
0b. **Consult `atrio-20261222-20` stays on disk, NEVER committed as it is;** the CEO's change is its newest forward line.
1. **When item 87 (PR 11) merges:** convention 11's "Held by: nothing yet" becomes true words. **When PR 14 has merged:** its page's line in `docs/INDEX.md` (`docs/proposals/harness-capability-map.md`); I read its sections 1 to 4 at `c2be42da`, not 5 to 7.
3. **The rest of 2.9:** the standing rules on talk, this repository's two pages, and "a public interface changes when a caller must change" in `docs/architecture.md`: mine,
   but **start nothing on them** until the CTO says so (`atrio-20261222-20/cto/3`). The shape: `board/decisions/2026-12-22-yes-2-9-the-trio-stays-the-meetings-go.md`.
4. **The guard:** both guard lanes are closed unmerged (`-6/cto/39`, `/cto/41`); items 172 and 173 wait for the CEO and 2.9. Nothing for me until asked.
5. When the CEO answers item 153: a forward line on consult `-22-15`, and the rule in `docs/architecture.md`. If the TL asks: lane MergeFast's design.
6. At my next new start (a compaction does not count): run `b_split.py`, compare with 73,034 tokens, tell the CTO what each row saved.
7. **For the next signed release:** gate 5's clause in STANDARD §8 and the sentence for the gauge's skill (item 155); gate 1's mend (item 158), with a
   sentence in the manual's section 8 (the CEO's go); the gauge's lines that name a named seat's command without its name (then
   `docs/gauge-failures.md`, "A seat's own state file", loses its limit).
8. On the CTO's word: the harness-facts rows from v2.7's signing runs 2 and 3; `docs/standard-vs-readme.md` for v2.6 and v2.7; a sighting of gate 1
   counting a shell commit; A18 with item 134; the health audit.

## Decisions and where each is recorded
- **The standard is v2.8** (`cbc69bd`). The standing rules are mine: `docs/architecture.md`; findings `docs/architect-findings.md`; consults `docs/consults/`, with
  dated forward lines; the map `docs/INDEX.md`. I am never a merge gate.
- **The CEO, 2026-12-22:** the README, the manual's opening with its links and the website: yes
  (`board/decisions/2026-12-22-yes-readme-manual-and-website.md`); this seat on Opus 5.6 at high effort, helpers on Sonnet 5.6 at medium, stated in the spawn
  (`2026-12-22-go-models-5-6.md`); the sub-projects' TLs may consult me directly, one message back, filed by them
  (`2026-12-22-sub-project-tls-consult-the-architect.md`); one release that day, v2.8; **no work stops or asks for tokens,** estimates and retros stay.
- **Standing:** no co-author or attribution line in any commit; milestones only with the TL; the manual, README, vision and standard are under the
  CEO's gos; tokens, never dollars, to the CEO; no side quests.
- **Leave alone:** `docs/proposals/`; the question in `board/briefs/atrio-20261222-1.md`; in the checkout, `merged.tar` and the settings backup.

## Work in flight (agent task ids, brief ids)
**The third attack:** field 1 `a0b13a33d5974d45a` (01:51); field 2 ended. Earlier attackers and designers ended, texts saved.
- `atrio-20261222-10`, consult `-10-1`: answered, filed in atrio-bench (`d86373d`); points 3, 5 and 6 are ruled when that lane reopens.
- `atrio-20261222-11`: the mend is item 158. `-17`: done but for the TL's merge of the README and manual.
- **Owed later:** the harness-facts row on a headless session woken by a background command (`-23-1/tl/17`; seen for 45 s, the ten-minute ceiling not); the live-boot rows for `boot_gate` in `docs/harness-facts.md` (consult `-18-1`); one forward line on `-17-2` before the benchmark's
  gate 3; the old gauge keys go in v3.0 (item 130); both adoption pages follow the CEO's first `/atrio` in an adopting project.
- **Later, unranked:** item 69; the revision `-12-2`; lane T of `-13-4`; a poisoned board file; the install off Windows. With the CTO: findings A13, A15;
  items 86, 92.

## Messages received, not yet handled
None. Windows: "ATRIO CTO session", "Atrio team lead orchestration", "ATRIO bench team leader".

## Messages sent, not yet acknowledged
None that waits for an answer.
`atrio-20261222-14/architect/3` to the bench TL, 09:58, the key relay: an allow list; the bench TL files it.

## Message ids handled since the last hand-over
- The CTO: `atrio-20261222-22/cto/8` (its point 3, item 176, owed), `/cto/9` (the `dev` consult owed), `/cto/10`, `/cto/11`, `/cto/12` (in work); `atrio-20261223-1/cto/7`; `atrio-20261223-2/cto/1` (standing, see (a)); the hold `benchmark-figures`, no id.
- The TL: `atrio-20261223-1/tl/5`, `tl/8`, `tl/10`, `tl/11`, `tl/14`, `tl/17`, `tl/20`, `tl/23`, `tl/25`, all answered or taken.
- The bench TL: none.
- Earlier ids: this file at `8ffea1bc`, `e7ba4108`, `2db4164`, `e2ce9d6`, `4579707`, `0c14f7c` and `d697892`.
- Next ids of mine: `-22-22/architect/24`; `-22-20/architect/4`; `-22-19/architect/2`; `-22-17/architect/4`; `-22-15/architect/2`; `-22-14/architect/5`; `-22-12/architect/4`; `-22-11/architect/3`;
  `-22-10/architect/2`; `-22-9/architect/4`; `-22-7/architect/2`; `-22-6/architect/14`; `-22-3/architect/2`; `seat/architect/27`. Older briefs: at `e2ce9d6`.

## Messages drafted, not sent
None.

## Files outside the repo
The scratch folder: `doccheck.py`, `linkcheck.py`, `edlib.py`, `part_a.py` (`linkify`), `calls29.py` (what a window's requests were for), `b_boots.py`,
`b_split.py`, `b_use.py`, `b_rev.py` (the measures of `-22-7`). Rebuilt if lost.

**For a person to delete:** the temporary folder `helper-use-20261223` (my helper's extracts of transcripts, private; the removal was refused to me by a safety check: tell the CEO in the morning, never work around it).

## Honest misses
- 2026-12-22: `-20` cost 33.4M against 24M and I did not say so: read the spend at half the estimate.
- 2026-12-22: `sed -i` turned a CRLF page into LF, three times: edit with `edlib.py`. A trial was priced at another project's context size, caught before it went:
  a price names the size it rests on.

## Lessons
- A check that finds nothing is tried on a known-bad input, and stops the commit by its exit code in the same chain, never through a pipe.
- Text with backticks goes into a script file. Read a path's class in `.claude/atrio.json` before naming a road.
- A pointer goes out after the push is seen. A time comes from `date`. An untrue claim is looked for in all the docs.
- A docs agent's quotes are paraphrased, with page and section. A guard's refusal is not worked around.
- Before a merge run or a CEO's window, leave no edited docs page in the checkout.

## Local procedures
- Interpreter: the installation profile's, `-I`, a script path or `-c`, input from the null device; never `-`. pytest without `-I`, with the
  profile's plugin variable.
- **Before a commit,** one chain: `doccheck.py` on every path; `linkcheck.py` on a page with links; a consult also `tools/atrio_check.py --record`;
  `docs/architecture.md` also `skills/atrio/test_atrio_templates.py`. `git commit -- <my paths>`; fetch before a push.
- **A push of board files only** ends its subject with `[skip ci]`; never one with docs, code or a merge. Look at all that a push carries.
- The checkout is CRLF, the Write tool gives LF: a file must be uniform. Bash, not PowerShell. A command holding Claude Code's lowercase
  program name is refused; so is a move or removal in `docs/`.
- A new page, finding or consult gets its `docs/INDEX.md` line in the same commit. Each sub-agent brief carries the machine rules.

## Checklist
- [ ] After each merge: the lane's doc against the code; `docs/adopting.md`'s status and count; `docs/facts.md` in its own commit; forward lines.
- [ ] After a pull request the CEO merges himself: read its diff, run the `real_checkout` tests, true up the docs.
- [ ] The live-test rows of `docs/harness-facts.md` from 2.1.340 to 2.1.345: re-run when a lane's live tests can carry it.
- [ ] The next health audit (STANDARD §3): none since the cut-over.
