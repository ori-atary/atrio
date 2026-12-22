# Architect state

Written only by the Architect, rewritten in place at each hand-over (STANDARD §8), at most about 150 lines and 10,000 characters. History is in
git: the longer form of this file is at `e2ce9d6`. Public: name a file outside the repository by a placeholder, never a machine path.

**Last event covered: 2026-12-22, 19:28 local: handed over in place, during LocalMerge's merge run (on since 19:24).** Generation 3. No sub-agent runs; nothing of mine is
half-written. This one board-only push was allowed by the CTO (`atrio-20261222-20/cto/2`).
**HOLD, from this push: nothing of mine on `main` (no local commit either), no large test run, until the TL says the merge runs are over.** The review's consult stays on
disk until then; writing on disk is fine. Each run takes
about 35 minutes. The order: LocalMerge (`0ec1f9b6`), GuardQuote28, others, the README (`0d648d1f`).
The CEO's `/atrio` window is done (`d836ea3`): role texts only, no second Team Lead; I read it, no docs page is untrue by it.

**Next, in order:**
0. **First, after the hand-over: brief `atrio-20261222-20`** (`board/briefs/atrio-20261222-20.md`, 12M central, 24M at most): the critical design review of 2.9.
   The CEO wants a far bolder design than consult `-19`: a clear standard of when roles talk, a program that carries the work, a far goal of 90 times. Overturn
   `-19` or the CTO's frame where the numbers say so. Not read yet, not started. No ack: the consult is the answer.
1. **After each run, on the TL's word:** read the lane's docs against the merged code. LocalMerge edits `docs/merge-tool.md` itself (`--local-branch`; I read its
   diff, it merges cleanly with my edit of the same page). GuardQuote28 edits `docs/atrio-guard.md`; that branch was not read by me.
2. **After the README's run:** the proposal's row in `docs/INDEX.md` (`proposals/readme-and-manual-opening-v2-8.md`, "not applied") says applied. I compared `0d648d1f`
   with the proposal: the README is equal, the manual has the opening word for word and links only.
3. **2.9, the lighter organisation** (brief and consult `atrio-20261222-19`): answered and accepted; the review `-20` comes on top of it. On a yes: "a public
   interface changes when a caller must change" goes into `docs/architecture.md`.
4. If the bench TL's second setup with a late guard is real and recorded (the CTO asks): `docs/facts.md` ("one of seven", twice) and
   `docs/status-record.md`, "Added since", change.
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
`atrio-20261222-14/architect/3` to the bench TL, 09:58, the key relay: an allow list; the bench TL files it.

## Message ids handled since the last hand-over
- The CTO: `atrio-20261222-12/cto/7`; `atrio-20261222-6/cto/31` to `/cto/34` and `/cto/37`; `atrio-20261222-10/cto/12`; `atrio-20261222-19/cto/1`; `atrio-20261222-20/cto/1` and `/cto/2`.
- The TL, no ids: MergeLimit's and GuardQuote28's calls; the README line; LocalMerge's call (19:23).
- The bench TL: `atrio-20261222-10/bench-tl/1`; `atrio-20261222-14/tl/61`.
- Earlier ids: this file at `e2ce9d6`, `4579707`, `0c14f7c` and `d697892`.
- Next ids of mine: `-22-20/architect/2`; `-22-19/architect/2`; `-22-17/architect/4`; `-22-15/architect/2`; `-22-14/architect/5`; `-22-12/architect/4`; `-22-11/architect/3`;
  `-22-10/architect/2`; `-22-9/architect/4`; `-22-7/architect/2`; `-22-6/architect/10`; `-22-3/architect/2`; `seat/architect/26`. Older briefs: at `e2ce9d6`.

## Messages drafted, not sent
None.

## Files outside the repo
The scratch folder: `doccheck.py`, `linkcheck.py`, `edlib.py`, `part_a.py` (`linkify`), `calls29.py` (what a window's requests were for), `b_boots.py`,
`b_split.py`, `b_use.py`, `b_rev.py` (the measures of `-22-7`). Rebuilt if lost.

## Honest misses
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
