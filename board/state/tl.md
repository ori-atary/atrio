# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-15, about 03:30 UTC. Seat generation 2 (same session). Briefs `-1` to `-3`, `-5`, `-7`,
`-8` and `atrio-20261215-2` are merged. The CEO is away overnight with autonomy (`-11/cto/3`).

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
- **The overnight rule** (`-11/cto/3`):
  - ceilings to 1.5x;
  - a part past 1.5x its central figure goes to the CTO at once;
  - merges that need no go go ahead.
  The morning holds the CEO-gated merges (S and T), the tag and the live run.
- **Standing rule (item 82):** every worker brief says: commit nothing under board/ or any other main-only path on
  your branch. The merge tool checks every commit's diff.
- **`atrio-20261215-2` (README):** merged at 2ebd654 on the go at db5ae3d9 (branch `-r2`, rebuilt without its board
  file). Reported. Spend about 20.5M against 19M.
- **`atrio-20261215-1` (guard forms, high-assurance):**
  - G2's worker `a4fef75865cd85f00`, branch `issue/atrio-20261215-1-guardforms-r2`;
  - Fable review PASS-WITH-MINORS at 3962242d; three should-fix items folded at 0edcea7, full suite running;
  - next: a Fable delta review, then the merge (no go needed: no CEO-gated path);
  - the draft profile line (whole values section) is in its lanes.md.
- **`atrio-20261214-11` (v2.6), all three lanes built:**
  - **S** at e73d58500c33b5b3d4585036c1dd13af64171039: PASS, merge-ready; the go names `STANDARD.md` there;
  - **the record lane** at c2b022cc: three folds; delta review `a42b487e888a1ce2c` running; it merges overnight,
    first of -11's lanes;
  - **T** at 22393242 (`SKILL.md` last changed there): the drill's F1, F2, F4 and F6 folded; delta review
    `a93dba3f77018e216` running;
  - **the second drill** `a752c1f8657fd767e`, on the scratch tree `tree2` (main + the record lane + S + T), mode A's
    full apply step. It closes -8's drill item too.
  - **The morning:** the CEO's go on S and T together, S then T merged after the record lane, then the tag, then a
    live `/atrio` run from the real install (at most 2M tokens, $1).
  - **Spend:** about 57M at 03:00Z; forecast about 85M against 67M central and 100M ceiling.
- **`atrio-20261214-8`:** merged; the drill item closes with -11's second drill.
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
- 2026-12-15: the README worker's brief told it to commit its report on its branch, under board/ (main-only). The
  Architect caught the refusal before the run. The branch was rebuilt, and the CTO rebound the go. Item 82's rule is
  now in every brief.
- 2026-12-14: I reported brief -8 done while its live drill had not run. The Architect caught it. Check every DoD
  item against a record before reporting.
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
