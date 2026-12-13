# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-14, about 00:35 local. Seat generation 2 (same session, re-booted in place after a
compaction; guard refusal recorded in `ceo-trio-20261211-1` lanes.md under item 1b). Brief `atrio-20261213-4` is
building: lane G merged, lane M in flight, lane T after M.

## Decisions and where each is recorded
- Lane plans, rulings, lane state: `board/briefs/<id>/lanes.md`. Branch reviews: `board/reviews/<branch>-<head8>.md`.
- Tokens: estimates and grants central and buffered; live runs reported in tokens from the JSON usage fields.
- Brief `atrio-20261213-4`: grant 78M central / 118M ceiling (`-4/cto/2`, a4be1e5). Design page
  `docs/consults/atrio-20261213-4-tl-2.md` (4e5bd9c). Ruling `-4/cto/3` (d82c892): no `--status` flag (backlog
  item 60); no parallel test processes; if lane T's measurement shows the time is in the test calls, part 3 stops with
  the figures; holds stay for docs-only and local commits.
- Refusal prefix: `atrio guard: (session) ...` / `atrio guard: (role <skill>) ...`.

## Work in flight (agent task ids, brief ids)
- **Lane M** (run lock and board-only re-merge, Opus worker): agent `a29a31214f22d0311`, worktree
  `.worktrees/atrio-20261213-4-merge-road`, branch `issue/atrio-20261213-4-merge-road` from 4e5bd9c; pushed head
  7703b1b, with uncommitted test work at the last look. Told: no `--status` flag. **Next:** verify its head with git;
  a fresh **Fable** reviewer that injects a base move of each kind (board-only, code, mixed) and kills a run holding
  the lock; record; hold; merge; measure spend.
- **Lane G** merged at 0630c5f (head ef3490d9, PASS). Its worktree `.worktrees/atrio-20261213-4-governing` and local
  branch are still present: remove them at the next quiet moment (keep `origin`).
- **Lane T** (the suite) starts after M merges: first `--durations=0` per module on a quiet machine.
- Brief 2's lane P (parked at 5210f91) and lane V (no plan): wait for the CTO.
- **Queued, after brief `atrio-20261213-4` is finished:** briefs `atrio-20261214-1`, `-2` and `-3` (530f21e; reasons in
  `board/decisions/2026-12-14-plan-before-wednesday.md`). All three `/cto/1` acked. First hand over in place if this
  window is large. Then price the three from a small context, counting what the planning spends, and plan them as
  three lanes side by side from Wednesday. No worker before the CEO's grants. Brief -3's source skill location
  comes from the CTO.

## Spend (measured 2026-12-14 00:30, since the brief's start, all four usage fields, each message id once)
- My window 33.2M (estimate 30M central, alarm at 45M). Lane M so far 7.1M (build estimate 10M). Lane G's agents
  about 1.1M. Total about 41.3M against the 78M grant. The window is past its central figure with M and T to go: say
  so to the CTO at the M merge, with the re-measure.

## Messages received, not yet handled
- None.

## Messages sent, not yet acknowledged
- None. The all-clear after lane G's merge went to the CTO and the Architect.

## Message ids handled since the last hand-over
- Brief `atrio-20261213-4`: `/cto/1` to `/3` acked; `/tl/1` onward sent (the estimate, the hold, the all-clear).
- The CTO is now the window "ATRIO CTO session" (generation 3); the Architect is "ATRIO architect agent"
  (generation 2). Find both with ListAgents.

## Messages drafted, not sent

## Files outside the repo
- The installation profile (private): machine rules for every sub-agent brief.
- The sitting's scratch folder (placeholder `<scratch>/atrio-sit/`): merge outputs, including lane G's run.
- The suite measurement (placeholder `<scratch>/atrio-suite-measure/`): the `--durations=40` output.
- The token script lives in this window's scratchpad (placeholder `<scratchpad>/spend.py`): args are a UTC start
  time, then transcript files.

## Honest misses
- 2026-12-13: brief `atrio-20261212-4` used about 172M tokens against an 83M grant and a 124M ceiling. I never
  measured during the work. Now I measure at each merge and before each new round, and raise any part past 1.5x.
- 2026-12-13: my state file went stale for hours of brief 4, and again after lane G's merge here; rewritten now.
- 2026-12-13: I read lane S's go record from the working tree, not `origin/main`; the CTO caught it before the run.
- 2026-12-13: part C took four reviews. A procedure's worker brief needs, per step, "can this step ever fail, and is
  its input the one it claims?", not only a drill.
- 2026-12-13: one live run was lost to Git Bash path conversion. Read the facts page's "testing on Windows" section
  before live runs.

## Lessons
- Shared main checkout: `git fetch -q origin && git rebase -q --autostash origin/main`, then push. Never
  `reset --hard`.
- Every brief carries the machine rules, full drive paths, the guard's git forms, and "never leave a background wait
  running". Workers still slip on `-`: check for stray processes after each worker.
- A full suite counts only if nothing was edited while it ran.
- To commit exact bytes on this machine (`core.autocrlf=true`): `git hash-object -w --no-filters`, `update-index
  --cacheinfo`, a plain `git commit` from the index, then `git checkout -- <paths>`.

## Local procedures
- **Spend:** at each merge, and before each new round of a lane, measure my window's transcript and the lane's
  sub-agents. Raise to the CTO at once when any part passes 1.5x its estimate. A review round beyond the estimate's
  count is a re-estimate, not a silent cost.
- **Merge road:** `tools/merge.py <branch> <full head> --brief <id> --repo <main checkout>`, in the background (about
  15 min). Verdict checked on `origin/main` first. Hold from the CTO and the Architect, both acks, `main` equal to
  `origin/main`. My board edits wait until the run ends. A refusal gets one re-run, then options. Record and rewrite
  this file after each merge.
- **Live runs:** the TL's own, capped, one start per command, in a scratch fixture, announced, reported in tokens.
- **Reviewers:** a model other than the worker's (an Opus worker gets a Fable reviewer). Requirements, never my
  conclusion.
- After two failed rounds: options to the CTO, challenged with the Architect.

## Checklist
- [x] Brief `atrio-20261213-4`: estimate, grant, the Architect's page, lane G merged, before figures recorded.
- [x] The in-place re-boot's guard refusal and unchanged generation recorded (item 1b, `ceo-trio-20261211-1`).
- [ ] Lane M: review, merge, measure. Then lane T. Then the after figures and the report to the CTO.
