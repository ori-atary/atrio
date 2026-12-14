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
- **Briefs `atrio-20261214-1` to `-3` are building** (the grant: 176M central, 300M ceiling, a27f17a; the go is now).
  Three workers, each in its own worktree from a27f17a:
  - **Lane 1a:** merged at 5ee8642 (head aee8547a; two Fable reviews), `2857 passed, 3 skipped`. Spend about 38M
    against 34M central.
  - **Lane 1b** (Opus): agent `ae847ed4e3e9ec9f8`, `.worktrees/atrio-20261214-1-arm`, branch
    `issue/atrio-20261214-1-arm` from 5ee8642. It carries the Architect's option (b): a byte-equal copy in
    `skills/atrio/tools/`, the upstream record hashed with CRLF folded to LF, and the base-directory line as a
    live-run observation. Re-priced at about 39M central. `SKILL.md` is CEO-gated. After the worker reports: my one
    capped live run in its scratch project, then a Fable review.
  - **Lane 2:** merged at 8d247d8, and its no-tag follow-up at 0a29c9b. Reported to the CTO for acceptance. The v2.3
    tag waits for item 66. Its worktrees are removed.
  - **Lane 3:** PASS at `626ccf3d`. It waits for the CEO's go naming that head (`-3/cto/5`); the CEO is back around
    19:00Z on 2026-12-14. Worker agent `a3d814e63f80846cf`.
  - Workers run targeted tests only; I run any full suite, one at a time.
- **Brief `atrio-20261213-4`:** lane G at 0630c5f, lane M at 92dc1ad (run lock, exit 5; a board-only move during a
  run is merged again). Lane T measured and stopped. All figures and spend are in its lanes.md. Report sent to the
  CTO; acceptance is the CTO's.
- **Next: briefs `atrio-20261214-1`, `-2` and `-3`** (530f21e; reasons in
  `board/decisions/2026-12-14-plan-before-wednesday.md`; -3's scope in `-3/cto/2`, 4634968). All acked. Price all
  three from this small context (about 145k after the compaction), counting what planning spends. Plan them as three
  lanes side by side from Wednesday. No worker before the CEO's grants. Brief -3's source location reaches the worker's
  brief only, from the CTO's message `-3/cto/2`: never record it in anything tracked.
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
