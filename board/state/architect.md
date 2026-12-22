# Architect state

Written only by the Architect, rewritten in place at each hand-over (STANDARD §8), at most about 150 lines and 10,000 characters. History is in
git: the longer form of this file is at `e2ce9d6`. Public: name a file outside the repository by a placeholder, never a machine path.

**Last event covered: 2026-12-22, 22:58 local: `atrio-20261222-6/tl/48` answered: the merge tool deletes branches only, never a worktree (convention 11 changed).** Generation 3. No sub-agent runs; nothing of mine
is half-written. `main` is free until the TL announces a merge run; then nothing of mine on it until the TL says it is over.
**HOLD `benchmark-figures`, no end set:** no result or figure of the benchmark in any commit, docs page, consult or this file
(`board/decisions/2026-12-22-no-benchmark-data-in-public-before-improving.md`).

**Next, in order:**
0. **First: brief `atrio-20261222-22`, the design of 2.9's team engine** (40M central, 100M at most, this window counted: few, large steps). Step 1 is done: the targets,
   `team-engine/targets.md` in the installation's private folder, are agreed (`-22/cto/2`). **Step 2 starts only on a line from the CTO,** with the early look's numbers, or without them on the morning of 2026-12-23.
   Read then `architect-notes.md` beside it: what to read first, the plan for the three designers, my leaning (never shown to them), and who the agents are (asked, `/architect/2`):
   my spawn list has only a helper with no Write tool; I proposed it, fresh each time, on Opus 5.6 at high effort. Figures, the designs and any guard gap stay in the private folder; the public design is `docs/consults/atrio-20261222-22.md`.
0b. **Consult `atrio-20261222-20` stays on disk, NEVER committed as it is;** the CEO's change is its newest forward line.
1. **When item 87 (PR 11) merges:** convention 11's "Held by: nothing yet" becomes true words. **After PR 14's run:** its page's line in `docs/INDEX.md`; its docs against the code.
3. **The rest of 2.9:** the standing rules on talk, this repository's two pages, and "a public interface changes when a caller must change" in `docs/architecture.md`: mine,
   but **start nothing on them** until the CTO says so (`atrio-20261222-20/cto/3`). The shape: `board/decisions/2026-12-22-yes-2-9-the-trio-stays-the-meetings-go.md`.
4. **The guard:** both guard lanes are closed unmerged (`-6/cto/39`, `/cto/41`); items 172 and 173 wait for the CEO and 2.9. Nothing for me until asked.
5. When the CEO answers item 153: a forward line on consult `-22-15`, and the rule in `docs/architecture.md`. PR 14's page needs a line in
   `docs/INDEX.md` when it merges. If the TL asks: lane MergeFast's design.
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
  (`2026-12-22-sub-project-tls-consult-the-architect.md`); one release that day, v2.8; budgets doubled until 2027-01-05, in this project's own work.
- **Standing:** no co-author or attribution line in any commit; milestones only with the TL; the manual, README, vision and standard are under the
  CEO's gos; tokens, never dollars, to the CEO; no side quests.
- **Leave alone:** `docs/proposals/`; the question in `board/briefs/atrio-20261222-1.md`; in the checkout, `merged.tar` and the settings backup.

## Work in flight (agent task ids, brief ids)
No sub-agent of mine runs.
- `atrio-20261222-17`: parts A and B done; the README and manual merge is the TL's; the website is accepted by the CTO.
- `atrio-20261222-10`, consult `-10-1`: answered, filed in atrio-bench (`d86373d`); points 3, 5 (the real scorer's run) and 6 are ruled when that lane reopens.
- `atrio-20261222-11`: the mend is item 158. `atrio-20261222-7`, `-9`, `-3` and `atrio-20261219-1`: done.
- **Owed later:** the live-boot rows for `boot_gate` in `docs/harness-facts.md` (consult `-18-1`); one forward line on `-17-2` before the benchmark's
  gate 3; the old gauge keys go in v3.0 (item 130); both adoption pages follow the CEO's first `/atrio` in an adopting project.
- **Later, unranked:** item 69; the revision `-12-2`; lane T of `-13-4`; a poisoned board file; the install off Windows. With the CTO: findings A13, A15;
  items 86, 92.

## Messages received, not yet handled
None. Windows: "ATRIO CTO session", "Atrio team lead orchestration", "ATRIO bench team leader".

## Messages sent, not yet acknowledged
`atrio-20261222-22/architect/2` to the CTO, 22:55: a question, who the designers and attackers are. **Its answer comes with the line that starts step 2.**
`atrio-20261222-14/architect/3` to the bench TL, 09:58, the key relay: an allow list; the bench TL files it.

## Message ids handled since the last hand-over
- The CTO: `atrio-20261222-22/cto/1` (acked) and `/cto/2`; `atrio-20261222-20/cto/3`; `atrio-20261222-17/cto/7`; the hold `benchmark-figures`, no id.
- The TL: `atrio-20261222-6/tl/40`, `tl/47` and `tl/48`, all answered (the last by `/architect/12`, sent; no ack is due); its boot line of 22:3x, no id.
- The bench TL: none.
- Earlier ids: this file at `e7ba4108`, `2db4164`, `e2ce9d6`, `4579707`, `0c14f7c` and `d697892`.
- Next ids of mine: `-22-22/architect/3`; `-22-20/architect/4`; `-22-19/architect/2`; `-22-17/architect/4`; `-22-15/architect/2`; `-22-14/architect/5`; `-22-12/architect/4`; `-22-11/architect/3`;
  `-22-10/architect/2`; `-22-9/architect/4`; `-22-7/architect/2`; `-22-6/architect/13`; `-22-3/architect/2`; `seat/architect/26`. Older briefs: at `e2ce9d6`.

## Messages drafted, not sent
None.

## Files outside the repo
The scratch folder: `doccheck.py`, `linkcheck.py`, `edlib.py`, `part_a.py` (`linkify`), `calls29.py` (what a window's requests were for), `b_boots.py`,
`b_split.py`, `b_use.py`, `b_rev.py` (the measures of `-22-7`). Rebuilt if lost.

## Honest misses
- 2026-12-22: `-20` cost 33.4M against a ceiling of 24M and I did not stop or say so: read the spend at half the grant.
- 2026-12-22: `sed -i` turned a CRLF page into LF, twice: edit with `edlib.py`. A trial was priced at another project's context size, caught before it went:
  a price names the size it rests on. Times written before the clock was read.
- 2026-12-22: a sentence with "only" or "no other" written unchecked (the CTO's catch). A new harness fact not held against the texts that rest on it: a
  trio stood still. A "did not act before" not read in the older version's code. A table not read, only its paragraphs.
- 2026-12-19: a docs line for a release given without reading `docs/facts.md`: grep `docs/**` for the release before it and for "not released".
- 2026-12-16 to 12-18: a path made CEO-gated without asking what else reads the class; a docs check run on no paths; an id made up by me.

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
