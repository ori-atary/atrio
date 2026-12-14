# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-14, about 21:30 UTC. Seat generation 2 (same session; one in-place re-boot during
brief `atrio-20261213-4`). Briefs `atrio-20261214-1`, `-2`, `-3`, `-5` and `-7` are merged or done. Nothing is in
flight, and no worktree remains beside the main checkout.

## Decisions and where each is recorded
- Lane plans, rulings, lane state, figures, spend: `board/briefs/<id>/lanes.md`. Branch reviews:
  `board/reviews/<branch>-<head8>.md`, **with the YAML front matter** the merge tool reads (brief, branch, head,
  stage, verdict, must_fix, ceo_only); copy it from a merged lane's record.
- Tokens: estimates and grants central and buffered; live runs reported in tokens from the JSON usage fields.
- Brief `atrio-20261213-4`: grant 78M / 118M (`-4/cto/2`). Ruling `-4/cto/3`: no `--status` flag (backlog item 60);
  no parallel test processes; part 3 stops at its measure if the calls dominate (they did: 84 %).
- The CEO's other projects are named only by placeholder in every tracked record ("the first adopting project",
  "[two other projects]"); the history keeps the two names already in it (14ffd68).
- **The CEO's rule while he is away** (`atrio-20261214-1/cto/5`, 4d7c1cc, for all three briefs):
  - keep building even past the 300M ceiling: measure, find the cause, report;
  - build only each brief's Definition of Done;
  - file findings outside a lane, never build them;
  - no polish round; fold a Nice-to-have only if almost free;
  - re-price the later parts from each merge's measure.
- Lane 1a's nine open choices (config in `.claude/atrio.json`, absent keys mean today's values, no re-merge with a
  project's own check command, records on another branch read again before the push) were accepted by the TL inside
  the rulings.
- Refusal prefix: `atrio guard: (session) ...` / `atrio guard: (role <skill>) ...`.

## Work in flight (agent task ids, brief ids)
- **None running.** No worktree beside the main checkout.
- **Briefs `atrio-20261214-1` to `-3`:** all merged; -1 and -2 accepted, -3 reported.
  - **-1:** 1a 5ee8642, 1b f5bf3ef, README text 74019dc.
  - **-2:** 8d247d8, with follow-ups 0a29c9b and 905404a.
  - **-3:** 0414898.
- **Brief `atrio-20261214-5` (standard v2.5):** the RELEASE.md fix (`-5/cto/5`) merged at 8a46457; v2.5 merged at 3ceb297 (`2965 passed, 3 skipped`); reported for acceptance.
  The CEO's site version line is the CTO's to raise.
- **Brief `atrio-20261214-7` (the before-baseline):** done and accepted. The report is private (the CTO has its path);
  the repository holds one line.
- **Spend since 00:30Z:** 175.3M against all grants together (192M). My window is at 84.1M against its 60M share
  (1.4x; the alarm is at 90M). The window is at about 51 % of its context: hand over in place at the gauge's 60 % line,
  or before the next brief.
- **The v2.5 tag:** the CTO's, on the CEO's go. Item 66 is done, `RELEASE.md` reads 2.5, and the install-steps README
  draft names v2.5 and waits for the tag.
- **Brief `atrio-20261214-8`** (the work mechanism in `/atrio`): **held** by `-8/cto/2`. The CEO widened the ask to
  the whole persistent core, and the Architect's consult `atrio-20261214-9` maps it first. Read only; no estimate and
  no plan until the CTO's next ruling. My consult `-8/tl/1` is on hold too (`-8/tl/2`); the Architect answers its five questions inside `docs/consults/atrio-20261214-9.md`, written after its own compaction (`seat/architect/8`). When the ruling comes:
  estimate by part from this small context, with no worker before the grant, and check each gated path's class in
  `.claude/atrio.json` and its `git log -1` before sending a head for a go.
- **Brief 2's lane P** (parked at 5210f91) and lane V (no plan): wait for the CTO.

## Messages received, not yet handled
- None.

## Messages sent, not yet acknowledged
- `atrio-20261214-5/tl/report` (acceptance is the CTO's). No ack is owed on the all-clears.

## Message ids handled since the last hand-over
- `atrio-20261213-4`: `/cto/1` to `/3` acked; `/architect/4`, `/5` read; `tl/hold-M` acked by both; `tl/clear-M` sent.
- `atrio-20261214-1/cto/1`, `-2/cto/1`, `-3/cto/1`, `-3/cto/2` acked. `seat/tl/3` sent; `seat/architect/7` read.

## Messages drafted, not sent

## Files outside the repo
- The installation profile (private): machine rules for every sub-agent brief.
- Scratch folders (placeholders): `<scratch>/atrio-sit/` (merge outputs, lane M's two runs included) and
  `<scratch>/atrio-suite-measure/` (the `--durations` outputs).
- This window's scratchpad (placeholder `<scratchpad>/`): `spend.py` (args: a UTC start time, then transcripts),
  `dursum.py` (per-module durations), and a private pointers note for brief -3.

## Honest misses
- 2026-12-13: brief `atrio-20261212-4` used about 172M against an 83M grant. Now I measure at each merge and before
  each new round, and raise any part past 1.5x.
- 2026-12-14: my two review records of lane M lacked the verdict front matter. The merge tool refused the first run
  (exit 2), and one run of about 17 min was lost before it read the records. Copy a merged record's header.
- 2026-12-14: the first measurement run passed `-I` to `python -m pytest`, which hides pytest. Run pytest without
  `-I`; keep `-I` for my own scripts.
- 2026-12-14: I sent the CTO branch heads for the CEO's go, but the merge tool binds a go to the last commit on
  the gated path. One run was refused, and the CTO re-recorded the goes. Check `git log -1 -- <gated path>` first.
- 2026-12-14: two roles rebased in the shared main checkout at once (mine failed harmlessly; the push had
  already gone). After an all-clear, expect the others to pull at once.
- 2026-12-13: the state file went stale after merges twice; it is now rewritten after each merge.
- 2026-12-13: part C took four reviews. A procedure's worker brief needs, per step, "can this step ever fail, and is
  its input the one it claims?", not only a drill.

## Lessons
- Shared main checkout: `git fetch -q origin && git rebase -q --autostash origin/main`, then push. Never
  `reset --hard`. A new file needs `git add -- <path>` before `git commit -- <path>`.
- Every brief carries the machine rules, full drive paths, the guard's git forms, and "never leave a background wait
  running". The guard refuses `git push -q -u`; plain `git push -u` passes.
- A full suite counts only if nothing was edited while it ran; board edits wait for it too (marked tests read the
  board).
- To commit exact bytes on this machine (`core.autocrlf=true`): `git hash-object -w --no-filters`, `update-index
  --cacheinfo`, a plain `git commit` from the index, then `git checkout -- <paths>`.

## Local procedures
- **Spend:** at each merge and before each new round, measure my window and the lane's sub-agents. Raise to the CTO
  at once when any part passes 1.5x. A review round beyond the estimate's count is a re-estimate.
- **Merge road:** `tools/merge.py <branch> <full head> --brief <id> --repo <main checkout>`, in the background (about
  17 min). Verdict with front matter on `origin/main` first. Hold from the CTO and the Architect, both acks, `main`
  equal to `origin/main`. Board-only pushes during a run are now merged over, but the holds stay (`-4/cto/3`): docs
  and code pushes still cost the run (exit 3). A second run gets exit 5. A refusal gets one re-run, then options.
- **Live runs:** the TL's own, capped, one start per command, in a scratch fixture, announced, reported in tokens.
- **Reviewers:** a model other than the worker's. Requirements, never my conclusion.
- After two failed rounds: options to the CTO, challenged with the Architect.

## Checklist
- [x] Brief `atrio-20261213-4`: G and M merged, T measured and stopped, figures and spend recorded, report sent.
- [x] Briefs `atrio-20261214-1` to `-3` priced (082f415): 168M central, 250M buffered, planning included. The CTO
  brings the CEO 176M / 262M with the Architect's advice. The joint plan is in `-1`'s lanes.md. Rulings
  `-1/cto/2`, `/3`, `-2/cto/2`, `/3` and `-3/cto/3` are acked and applied (no lane 1c; the version file goes in `skills/atrio/`).
- [ ] Wait for the CEO's grants. Then, from Wednesday, spawn lanes 1a, 2 and 3 (1b after 1a merges). Lane 3's
  worker brief gets the source location from the private pointers note, never a tracked file. The first adopter's
  shape (from the CTO by message) shapes 1a's tests but is never recorded.
