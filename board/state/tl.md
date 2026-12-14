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
- **Briefs `atrio-20261214-1` to `-3`:** all lanes merged.
  - **Lane 1a:** 5ee8642. **Lane 1b:** f5bf3ef. **Lane 2:** 8d247d8, with its follow-ups 0a29c9b (no tag) and 905404a
    (skill list). **Lane 3:** 0414898.
  - **Acceptance:** -1 and -2 accepted; -3 reported for acceptance.
  - **Spend since 00:30Z:** 153.9M against the 176M grant, brief -5 included. My window is at 68.3M against its 60M
    share.
- **Waiting for the CEO's go** (the CTO brings both heads together on his return):
  - **The v2.5 branch, brief `atrio-20261214-5`:** `.worktrees/atrio-20261214-5-v25`, PASS at `27868225`. The go names
    head `278682254f62f67b71a1cfeda21890676e747aa0` and paths `[skills/atrio/STANDARD.md, README.md]`. Sonnet worker
    agent `af6b98a1066b76451`.
  - **The README text, brief -1:** `.worktrees/atrio-20261214-1-readme`, PASS at `0df8da93`. The go names that head
    and paths `[README.md]`.
  - **README lines 700 ("Version 2.4 ... baseline") and 540 (the Architect row):** they wait for the CEO's word. If he
    approves, they go on the v2.5 branch, then a delta review and a new head for the go.
  - **After the goes:** hold, then merge both one at a time (the go binds the last commit on a gated path; check it
    with `git log -1 -- <path>`). Then the v2.5 tag road: the tag is the CTO's on the CEO's go, after item 66 (done).
- **Brief `atrio-20261213-4`:** accepted.
- **Brief 2's lane P** (parked at 5210f91) and lane V (no plan): wait for the CTO.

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
