# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-14, about 03:40 local. Seat generation 2 (same session, re-booted in place once more
during brief `atrio-20261213-4`). Brief `atrio-20261213-4` is built and reported: G and M merged, T stopped at its
measure. Next: price briefs `atrio-20261214-1` to `-3`.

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
- **Briefs `atrio-20261214-1` to `-3`** (the grant: 176M central, 300M ceiling, a27f17a). No agent is running now.
  - **Lane 1a:** merged at 5ee8642 (head aee8547a), `2857 passed, 3 skipped`. About 38M against 34M central.
  - **Lane 1b:** merged at f5bf3ef. Brief -1's code is complete; the README text comes next (see below).
  - **Lane 2:** merged at 8d247d8, with its no-tag follow-up at 0a29c9b. Brief -2 is accepted (`-2/cto/6`). The v2.3
    tag waits for item 66 and the CEO's go.
  - **Lane 3** (Sonnet worker `a3d814e63f80846cf`, `.worktrees/atrio-20261214-3-roadmap`): PASS at `626ccf3d`. It
    waits for the CEO's go (`-3/cto/5`); he is back around 19:00Z on 2026-12-14.
  - **On hold:** the CEO's `/atrio` window stopped every merge run (`atrio-window-20261214/1`; I replied "held") while it
    commits items 65 and 66 and `CLAUDE.md`'s install line. After its release:
    1. lane 3's merge (its go names 68df58ff, where its `SKILL.md` last changed);
    2. a docs-only branch on current `main` putting the approved "Establish your first Trio" text into `README.md`;
       its head goes to the CTO for a go;
    3. `RELEASE.md` gains the roadmap-page line, and the v2.4 install-steps draft (`-2/cto/7`).
- **Brief `atrio-20261213-4`:** accepted (`-4/cto/4`).
- Brief 2's lane P (parked at 5210f91) and lane V (no plan): wait for the CTO.

## Messages received, not yet handled
- None.

## Messages sent, not yet acknowledged
- None (the report on `atrio-20261213-4` owes no ack).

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
