# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-13, about 04:55 local. Seat generation 2. Brief `atrio-20261212-4`: all code merged (A
6a95529, B ddb624b, S 3fd4af7, A2/B2 93e2413). Part C is committed at 1313c31, reviewed, with live tests 1 and 2
PASS; the CTO marks `atrio-window.md` READY next. Brief `atrio-20261213-3` (the flake) is merged at 1591403 and
reported. No hold is in force.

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
- None running. Worktrees of merged lanes remain under `.worktrees/` (`atrio-window-record`, `atrio-20261212-3-name-map`,
  `-4-guard-entry`, `-4-gauge-seats`, `-4-skill-resume`, `-4-minors`, `-3-flake`): remove them after the CTO's
  acceptance of briefs 4 and -3.
- Brief 2's lane P (parked at 5210f91) and lane V (no plan): wait for the CTO.

## Messages received, not yet handled
- None.

## Messages sent, not yet acknowledged
- `-4/tl/33` and `-3/tl/3` (reports; the CTO's acceptance pending).

## Message ids handled since the last hand-over
- Seats: `seat/cto/2`, `seat/architect/2`, `seat/architect/4` acked; `seat/tl/2` sent.
- `-4/cto/1` to `/13` acked; `-4/architect/1` to `/11` acked; `-4/tl/1` to `/33` sent.
- `-3/cto/1` acked; `-3/tl/1` to `/3` sent.

## Messages drafted, not sent

## Files outside the repo
- The installation profile (private): machine rules for every sub-agent brief.
- The sitting's scratch folder (placeholder `<scratch>/atrio-sit/`): B5c, the matcher probe, the live-test fixture
  `lt1/`, and four flaky merge outputs. All results are copied into the lane files.
- Part C's working folder (placeholder `<scratch>/atrio-c-20261213/`): superseded by the committed files.

## Honest misses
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
- **Merge road:** `tools/merge.py <branch> <full head> --brief <id> --repo <main checkout>`, in the background (13 to
  15 min). Verdict and any go record checked on `origin/main` first. Hold from the CTO and the Architect, both acks,
  `main` equal to `origin/main`. My board edits wait until the run ends. Give the CTO a push slot between runs. A
  refusal gets one re-run, then options. Record and rewrite this file after each merge.
- **Live runs:** the TL's own, capped, one start per command, in a scratch fixture, announced, reported in tokens.
- **Reviewers:** a model other than the worker's (an Opus worker gets a Fable reviewer). Requirements, never my
  conclusion. A part that is not a branch keeps its review records in the brief's folder.
- After two failed rounds: options to the CTO, challenged with the Architect.

## Checklist
- [ ] The CTO's READY on `atrio-window.md`, then the CEO's `/atrio` window. Answer the window's hold request (no merges
  while the patch is staged, its step 3).
- [ ] The CTO's acceptance of briefs 4 and -3; then remove the merged lanes' worktrees and branches.
- [ ] At this window's first in-place re-boot after a compaction: record the guard's refusal and the unchanged
  generation (2) in brief `ceo-trio-20261211-1`'s lanes.md.
