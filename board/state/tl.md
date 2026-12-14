# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-14, about 23:40 UTC. Seat generation 2 (same session; in-place re-boots). Briefs
`atrio-20261214-1` to `-3`, `-5`, `-7` and `-8` are merged or done. The CEO is away overnight with autonomy
(`-11/cto/3`, `board/decisions/2026-12-15-overnight-autonomy-and-offset.md`).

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
- **Overnight rule** (`-11/cto/3`): ceilings may run to 1.5x (item 74 to 57M, -2 to about 43M, -11 to 150M); a part past
  1.5x its central figure goes to the CTO at once. Every merge that needs no go goes ahead. Waiting for the morning: a
  merge touching a CEO-gated path (brought merge-ready, head to the CTO), the README merge, and the tag.
- **Brief `atrio-20261214-8`:** done. W2 merged at a289abd, W1 at 205d6db (3009 passed, 3 skipped); reported
  (`-8/tl/report`). Spend: 53.3M against 55M / 81M.
- **Brief `atrio-20261215-1`** (guard forbidden forms, item 74, 25M / 38M): lane G2, Opus worker
  `a4fef75865cd85f00`, `.worktrees/atrio-20261215-1-guardforms`. The Architect's note (architect/1) is adopted
  in full and sent to the worker. `LOCAL.example.md` waits until after W1 (now merged): tell the worker to rebase
  and add the key's line. Next: a fresh Fable reviewer with independent evidence. The guard is code-class: no go.
- **Brief `atrio-20261215-2`** (the CEO's README, 19M / 28.5M): lane R, Sonnet worker `a4bce41e5c1f847c6`,
  `.worktrees/atrio-20261215-2-readme`. Next: an Opus reviewer. The merge waits for the CEO's go, though docs-class.
- **Brief `atrio-20261214-11`** (protocols, v2.6, 67M / 100M):
  - lane S, Sonnet `af1b1c34bc12312b5`, `.worktrees/atrio-20261214-11-standard`; the habits text is at 131ad70;
  - lane R (`--record`), Sonnet `ac63dfb890133d14b`, `.worktrees/atrio-20261214-11-record`;
  - lane T (templates, `SKILL.md`, drill, `RELEASE.md`) starts once S's text is reviewed;
  - R merges overnight; S and T come to the morning merge-ready together (STANDARD.md and SKILL.md are CEO-gated).
- **Brief 2's lane P** (parked at 5210f91) and lane V (no plan): wait for the CTO.

## Messages received, not yet handled
- None.

## Messages sent, not yet acknowledged
- `atrio-20261214-8/tl/report` (acceptance is the CTO's). No ack is owed on the all-clears.

## Message ids handled since the last hand-over
- Acked: `-8/cto/7`, `-11/cto/2`, `-11/cto/3`, `atrio-20261215-1/cto/2`, `atrio-20261215-2/cto/1`, `/cto/2`.
- Read: `atrio-20261215-1/architect/1` (adopted), `-11/architect/1` (the habits text, 131ad70).
- Sent: `-8/tl/hold-W2` (acked by both), `-8/tl/clear-W`, `-11/tl/1` (acked).

## Messages drafted, not sent

## Files outside the repo
- The installation profile (private): machine rules for every sub-agent brief.
- Scratch folders (placeholders): `<scratch>/atrio-sit/` (merge outputs, lane M's two runs included) and
  `<scratch>/atrio-suite-measure/` (the `--durations` outputs).
- This window's scratchpad (placeholder `<scratchpad>/`): `spend.py` (args: a UTC start time, then transcripts),
  `dursum.py` (per-module durations), and a private pointers note for brief -3.

## Honest misses
- 2026-12-14, about 22:11Z: I slipped on item 74 myself. A command meant to append a lane file ended with the
  interpreter started with `-`. I stopped it within about two minutes, it wrote 10 bytes, and no process was left;
  the CTO was told. Lane G2 is the mechanism. Until it merges, I re-read each Bash command's last line before
  sending it.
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
