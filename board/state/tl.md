# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-17, about 07:40 UTC (in-place re-boot after a compaction). Seat generation 3: a new window after the CEO's `/atrio` window of
2026-12-16. The old window's sub-agents died with it. v2.6 is released (tag on a5a127c). Briefs `-1` to `-3`, `-5`, `-7`,
`-8`, `-11` and `atrio-20261215-2` are merged. Open: lane G2 (v2.6.1), and the Architect's consult `atrio-20261216-1`
(item 89, P0), whose part 7 (the build cost) may come to the TL.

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
- **Standing rules:**
  - item 82: every worker brief says to commit nothing under board/ or any other main-only path on its branch;
  - from v2.6, review records hold the review form: "What this change does", "Read", "Not checked" and a closing
    verdict line (the Architect, `-11/architect/2`).
- **`atrio-20261215-1` (guard forms, P0, high-assurance; v2.6.1):** G2 at 5d3d2dad on
  `issue/atrio-20261215-1-guardforms-r2`. Last verdict: PASS-WITH-MINORS at 0edcea7d. 5d3d2da folds its minors in
  the guard, its copy and its tests (code paths), so a fresh delta review is owed. The Fable review
  `a9a5bf5c0e28bb11e` died with the old window. Ruling `/cto/3` (eb76fc7): go, the ceiling raised once to 46M; a FAIL
  stops the lane, a pass merges on my call. The fresh Fable review (`a0f07923031ad997a`, done) is **PASS-WITH-MINORS
  at 5d3d2dad**, recorded at 7a1c3ae with the minors filed in the lane file. It measured 10.9M against 5M; the lane is
  about 49M against 46M; the CTO takes the overrun to the CEO. Its minors are in item 83, now P1 (`/cto/4`). **The merge
  was refused (exit 2), 2026-12-17:** the text rule reads `README.md` and `docs/vision.md`, CEO-gated since aa5c495,
  and both hold characters outside `allowed_text`. Every merge is blocked until the CEO chooses: option A, a small
  CEO-gated branch with `&middot;` and an ASCII tree (recommended, about 3M); or B, widening `allowed_text` in his
  `/atrio` window (`tl/2`, ce79e05). Holds lifted. **The CEO chose B** (`/cto/5`, acked; decision 9d308f0): his
  `/atrio` window adds U+00B7, U+2500, U+2502, U+2514 and U+251C to `allowed_text`. It pushed 1821d1c and ended
  (9f895cd; hold ended by `/cto/7`, acked). One test still pinned the old set, so the suite went red: brief
  `atrio-20261217-1` merges first, then G2 retries at 5d3d2dad. The CEO raised G2's ceiling to 56M, which
  covers the merge, the live check and the TL window's share (`/cto/6`, acked; decision
  `2026-12-17-grant-raise-atrio-20261215-1.md`, committed in ac75b64). After the merge, per `/cto/4`: the live check of the profile line,
  then the report with spend by part. Brief `atrio-20261216-2`'s lane T waits for G2 too.
  - **Stop rule** (`/cto/3`): on PASS or PASS-WITH-MINORS, hold, merge and file the minors; on FAIL, stop, with no
    fourth round, and bring it to the CTO.
  - **Spend:** about 38M at 05:00Z; forecast about 48M against 25M central and the 57M overnight ceiling.
  - **The draft profile line** (the whole values section) is in its lanes.md, for the CEO's `/atrio` window.
- **`atrio-20261217-1` (fast fix, grant 4M / 6M; `/cto/1` acked):** the CEO's window pushed 1821d1c (eleven chars in
  `allowed_text`), but `test_allowed_text_is_the_rulings_set` pins the old six, so the suite is red and every merge
  waits. Worker (Sonnet, background) on `issue/atrio-20261217-1-allowedtext` from 1821d1c; then a fresh Opus reviewer;
  merge it first, then G2, both only after the CTO says the CEO's window has ended. Finding for the lane file:
  `merge.py`'s `ALLOWED_TEXT_DEFAULT` (both copies) still holds the old six (the config key replaces it).
- **`atrio-20261216-2` (v2.7, the charter and its intake, P0, full form):** brief acked 2026-12-16 (`/cto/1`); grant
  90M / 135M. Planned in its lanes.md: T first (opens only when G2 merges or stops: both touch
  `LOCAL.example.md`), then S and K side by side, then drills 1 and 4 on the assembled tree, then the CEO's gos.
  Drill 4's fixture is not in the repository: the drill agent rebuilds it from `-11`'s lane file.
- **`atrio-20261214-11` (v2.6): merged.** The record lane at f67dd8c, S at 31e8a07, T at a5a127c, all reported
  (`-11/tl/report`). The tag is the CTO's, on a5a127c; the CEO runs `/atrio` himself (the live run is dropped).
  About 113M against 67M. **Lesson:** a verdict must name the last commit on a non-docs path, not a docs-only tip.
- **Old (kept for the record):**
  - **the record lane:** merged at f67dd8c (3076 passed, 3 skipped);
  - **S:** merge-ready on `issue/atrio-20261214-11-standard-r2` at 14cb7740 (PASS, 891072c). `STANDARD.md` last
    changed at 708b138c, `README.md` (the badge only) at 14cb7740;
  - **T:** merge-ready at 7c80a88f (PASS, df48f9b); `SKILL.md` last changed there;
  - **the morning:** the CEO's go on S and T, then S merged, then T, then the tag (the CTO's), then a live `/atrio`
    run from the real install (at most 2M tokens, $1);
  - **two drills done** (sub-agent, on assembled trees): the second confirmed mode A end to end, and closes -8's
    drill item;
  - **spend:** about 86M at 04:00Z; forecast about 106M against 67M central (1.6x), under the 120M line.
- **`atrio-20261215-2` (README):** merged at 2ebd654 and reported.
- **Brief 2's lane P** (parked at 5210f91) and lane V (no plan): wait for the CTO.

## Messages received, not yet handled
- None.

## Messages sent, not yet acknowledged
- `atrio-20261215-1/tl/2` (blocked, with options) to the CTO; `atrio-20261216-2/tl/1` to the CTO. The holds are acked
  and lifted (`tl/clear-hold`).
- `atrio-20261214-8/tl/report` (acceptance is the CTO's). No ack is owed on the all-clears.

## Message ids handled since the last hand-over
- 2026-12-16, generation 3: acked `atrio-20261215-1/cto/3`, `seat/cto/10`, `atrio-20261216-1/architect/4`,
  `atrio-20261216-2/cto/1`, `atrio-20261215-1/cto/4`, `atrio-20261215-1/cto/5` to `/cto/7`, `atrio-20261217-1/cto/1` (2026-12-17, after an
  in-place re-boot). Read: `seat/architect/11`.
  Read: `seat/architect/10`. Sent `atrio-20261216-1/tl/1`: part 7 (89M / 133.5M) in
  `board/briefs/atrio-20261216-1/lanes.md` (8fca458), acked and adopted by the Architect (e48129b). The consult is
  with the CTO. When a v2.7 brief comes, its lane plan starts from that file.
- Acked: `-8/cto/7`, `-11/cto/2`, `-11/cto/3`, `atrio-20261215-1/cto/2`, `atrio-20261215-2/cto/1`, `/cto/2`.
- Read: `atrio-20261215-1/architect/1` (adopted), `-11/architect/1` (the habits text, 131ad70).
- Sent: `-8/tl/hold-W2` (acked by both), `-8/tl/clear-W`, `-11/tl/1` (acked).

## Messages drafted, not sent

## Files outside the repo
- The installation profile (private): machine rules for every sub-agent brief.
- Scratch folders (placeholders): `<scratch>/atrio-sit/` (merge outputs, lane M's two runs included) and
  `<scratch>/atrio-suite-measure/` (the `--durations` outputs).
- This window's scratchpad (placeholder `<scratchpad>/`): `spend.py` (rewritten 2026-12-17 for generation 3:
  `[--since ISO] FILE...`; a sub-agent's transcript is under the session's folder, `subagents/agent-<id>.jsonl`, not
  the task's output file), `g2-review/` (the reviewer's harness). The old window's scripts:
  `dursum.py` (per-module durations), and a private pointers note for brief -3.

## Honest misses
- 2026-12-16: I pointed the Architect to my part 7 file before it passed `--record`; it matched no form. It was
  corrected forward into the lane-file form. Run `--record` on every record before it is pointed to.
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
