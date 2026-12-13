# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-13, about 05:40 local. Seat generation 2. Brief `atrio-20261212-4` accepted and
item 33 closed; part C applied at 11704aa. Brief `atrio-20261213-3` accepted. **New brief `atrio-20261213-4`** (7ae5959;
`-4/cto/1` of the 13th, acked): faster merges that survive a board-only move. Planning only, estimate first. Handed
over in place at 59 % to plan it from a fresh context.

## Decisions and where each is recorded
- Lane plans, rulings, lane state: `board/briefs/<id>/lanes.md`. Branch reviews: `board/reviews/<branch>-<head8>.md`.
  Part C's reviews: `board/briefs/atrio-20261212-4/part-c-review-<1..4>.md` (kept out of `board/reviews/`, which the
  merge tool reads as verdicts).
- Tokens: estimates and grants central and buffered; live runs reported in tokens from the JSON usage fields.
- Brief 4: grant 77M/115M (`-4/cto/4`). Rulings `-4/cto/2` to `/13` are in the brief. Item 33 closes on live test 1b
  plus the `/atrio` window's record (`-4/cto/12`); the record never claims `(session)` was seen live in the project.
- Part C's files (extract only with `git cat-file blob 1313c31:<path>`; a checkout converts line endings):
  `part-c.patch` 26f458db..., `APPLY.md` 66713f52..., `part-c-drill.sh` 97893934....
- Refusal prefix: `atrio guard: (session) ...` / `atrio guard: (role <skill>) ...`.

## Work in flight (agent task ids, brief ids)
- None running. No worktree of a merged lane remains.
- **Brief `atrio-20261213-4`** (high-assurance; `board/briefs/atrio-20261213-4.md`, 7ae5959): the merge tool's run lock,
  the board-only re-merge with the CEO's condition, a faster suite (backlog item 22, measure first), and item 56. **First
  step:** read the brief and consult `atrio-20261212-2` §1.7 and §7 part D; ask the Architect before building; put the
  estimate in tokens by part in its lanes.md, **my window priced at its real context** (about 115k after a compaction,
  growing; measure). No worker before the CEO's grant.
- Brief 2's lane P (parked at 5210f91) and lane V (no plan): wait for the CTO.

## Messages received, not yet handled
- None.

## Messages sent, not yet acknowledged
- None.

## Message ids handled since the last hand-over
- Seats: `seat/cto/2`, `seat/architect/2`, `seat/architect/4` acked; `seat/tl/2` sent.
- `-4/cto/1` to `/13` acked; `-4/architect/1` to `/11` acked; `-4/tl/1` to `/33` sent.
- `-3/cto/1` acked; `-3/tl/1` to `/3` sent. Both briefs accepted.
- Brief `atrio-20261213-4`: `/cto/1` acked. `seat/cto/7`: the CTO hands over to a new window (the CEO's ask); send the
  estimate by the lane file, and the new CTO window checks in with me (find it with ListAgents; its name may differ). The `/atrio` window: `atrio-window/1`, `/3`, `/6`, `/7` answered.

## Messages drafted, not sent

## Files outside the repo
- The installation profile (private): machine rules for every sub-agent brief.
- The sitting's scratch folder (placeholder `<scratch>/atrio-sit/`): B5c, the matcher probe, the live-test fixture
  `lt1/`, and four flaky merge outputs. All results are copied into the lane files.
- Part C's working folder (placeholder `<scratch>/atrio-c-20261213/`): superseded by the committed files.

## Honest misses
- 2026-12-13: brief `atrio-20261212-4` used about 172M tokens against an 83M grant and a 124M ceiling (the CTO's
  measure). My window was 89M against my 30M estimate, and part C about 34M against 8M. I never measured during the
  work, so the 1.5x alarm (STANDARD §10) never sounded. From now on, I raise any part, my window included, that
  passes 1.5x of its estimate, measured with the token script at each merge, and the CTO measures at each merge too.
- 2026-12-13: my state file went stale for hours of brief 4; it is now rewritten after each merge.
- 2026-12-13: I read lane S's go record from the working tree, not `origin/main`; the CTO caught it before the run.
- 2026-12-13: part C took four reviews. A procedure's worker brief needs, per step, "can this step ever fail, and is
  its input the one it claims?", not only a drill.
- 2026-12-13: one live run was lost to Git Bash path conversion, a trap already on the facts page. Read the facts
  page's "testing on Windows" section before live runs.

## Lessons
- Shared main checkout: `git fetch -q origin && git rebase -q --autostash origin/main`, then push. Never
  `reset --hard`.
- Every brief carries the machine rules, full drive paths, the guard's git forms, and "never leave a background wait
  running". Workers still slip on `-`: check for stray processes after each worker.
- A full suite counts only if nothing was edited while it ran.
- Deep-nesting tests use 1,000,000 levels. One `claude -p` start per command; prefix a leading `/command` prompt with
  `MSYS_NO_PATHCONV=1`. Headless `/compact` does not compact.
- To commit exact bytes on this machine (`core.autocrlf=true`): `git hash-object -w --no-filters`, `update-index
  --cacheinfo`, a plain `git commit` from the index (never `commit -- <path>`, which re-reads the working tree), then
  `git checkout -- <paths>` so the working copy exists.

## Local procedures
- **Spend:** at each merge, and before each new round of a lane, measure my window's transcript and the lane's
  sub-agents (each message id once, all four usage fields). Raise to the CTO at once when any part passes 1.5x its
  estimate. A review round beyond the estimate's count is a re-estimate, not a silent cost.
- **Merge road:** `tools/merge.py <branch> <full head> --brief <id> --repo <main checkout>`, in the background (13 to
  15 min). Verdict and any go record checked on `origin/main` first. Hold from the CTO and the Architect, both acks,
  `main` equal to `origin/main`. My board edits wait until the run ends. Give the CTO a push slot between runs. A
  refusal gets one re-run, then options. Record and rewrite this file after each merge.
- **Live runs:** the TL's own, capped, one start per command, in a scratch fixture, announced, reported in tokens.
- **Reviewers:** a model other than the worker's (an Opus worker gets a Fable reviewer). Requirements, never my
  conclusion. A part that is not a branch keeps its review records in the brief's folder.
- After two failed rounds: options to the CTO, challenged with the Architect.

## Checklist
- [x] Brief 4 accepted and item 33 closed (the CTO, in the brief). Brief -3 accepted. Part C applied at 11704aa.
  The merged lanes' worktrees and local branches are removed. Their `origin` branches are kept.
- [ ] Brief `atrio-20261213-4`: estimate by part, my window included, in its lanes.md; then the Architect's advice;
  no worker before the grant; measure at each merge.
- [ ] At this window's first in-place re-boot after a compaction: record the guard's refusal and the unchanged
  generation (2) in brief `ceo-trio-20261211-1`'s lanes.md.
