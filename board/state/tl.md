# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-13, about 03:15 local. Seat generation 2 (this window since 2026-12-12 21:19). Brief
`atrio-20261212-4`: lanes A, B and S merged (6a95529, ddb624b, 3fd4af7). Part C parked after three reviews; its
options are with the CTO for the CEO (`-4/tl/21`).

## Decisions and where each is recorded
- Every brief's lane plan, rulings and lane state: `board/briefs/<id>/lanes.md`. Branch reviews:
  `board/reviews/<branch with / as ->-<head8>.md`. Part C's reviews are in the brief's folder
  (`part-c-review-<n>.md`), because the merge tool reads `board/reviews/` as verdicts.
- Estimates and grants are in tokens, central and buffered. Live runs are reported in tokens from the JSON usage
  fields (the CEO's rule, `board/decisions/2026-12-13-tokens-in-every-project.md`); the dollar cap is only the harness
  flag.
- Briefs `atrio-20261212-1` and `-3`: merged (90c4042, ca41d9c) and accepted by the CTO.
- Brief `atrio-20261212-4` (high-assurance, the role guard in the settings file): grant 77M central / 115M buffered
  for the TL's build (`-4/cto/4`). The rulings are in the brief: `-4/cto/2` (B5c), `/3` (lane S), `/5` (S and C in
  parallel), `/6` (S's line 56), `/7` (S's step 4.2), `/8` and `/9` (C's undo road; stop rule: no round 4 without
  the CEO).
- The refusal prefix is `atrio guard: (session) ...` / `atrio guard: (role <skill>) ...` (the TL's ruling, lanes.md).

## Work in flight (agent task ids, brief ids)
- `-4` lane A2/B2 (fast; the reviews' minors of lanes A and B): starting now, from `main`.
- `-4` live tests 1 and 2 (the TL's own, capped, announced): against part C's patch at sha256 `26f458db...`, in a
  scratch fixture with lanes A, B and S merged.
- `-4` part C: parked. Its files are in the scratch folder (placeholder `<scratch>/atrio-c-20261213/`). The worker
  agent `abbd6f1c` stays warm for a round 4 on the CEO's word.
- Brief 2's lane P (parked at 5210f91) and lane V (no plan): wait for the CTO.

## Messages received, not yet handled
- None.

## Messages sent, not yet acknowledged
- `-4/tl/21` (part C's options for the CEO): waits for the CTO's ruling.

## Message ids handled since the last hand-over
- Seats: `seat/cto/2`, `seat/architect/2` acked; `seat/tl/2` sent.
- `-3/tl/1` and `/2` (hold), acked. `-4/cto/1` to `/9` acked. `-4/architect/1` to `/6` acked. `-4/tl/1` to `/21` sent.

## Messages drafted, not sent

## Files outside the repo
- The installation profile (private): the machine rules carried into every sub-agent brief.
- The sitting's scratch folder (placeholder `<scratch>/atrio-sit/`): the B5c fixture, the matcher probe, and the two
  flaky merge outputs (`flake-lane-a-merge-run1-*`, `flake-lane-s-merge-run1-*`) for backlog item 36.
- Part C's files and rounds (placeholder `<scratch>/atrio-c-20261213/`): `part-c.patch`, `APPLY.md`,
  `part-c-drill.sh`, and `r1/` for round 1.

## Honest misses
- 2026-12-12: the previous window's state file was not rewritten after the reviews of briefs -1 and -3. Rewrite the
  state file after each recorded verdict, not only at hand-over.
- 2026-12-13: this window's state file went stale for about three hours of brief 4. Same lesson; it now has a slot in
  the procedure (after every merge).
- 2026-12-13: I read lane S's go record from the shared working tree, not from `origin/main`. The CTO caught it before
  the merge run. A record the merge tool reads is checked on `origin/main`.
- 2026-12-13: part C was reviewed three times. Round 1 found the order; round 2 found the undo; round 3 found a
  pre-check that cannot fail. A worker brief for a procedure needs a requirement-derived "would this step ever fail?"
  check per step, not only a drill.

## Lessons
- The main checkout is shared. Sync with `git fetch -q origin && git rebase -q --autostash origin/main`, then push.
  Never `reset --hard` there.
- Every brief: `timeout`, stdin from `/dev/null`, `&&` after every `cd`, a unique scratch folder, the guard's allowed
  git forms, full drive paths for file tools. Workers still slip on `-` and relative paths: say both plainly.
- Verify a worker's head, merge-commit count and paths with git before the review.
- A full suite is valid only if nothing was edited while it ran; ask for a clean re-run otherwise.
- A test that builds a deeply nested file uses a depth no stack takes (1,000,000), not 20,000.
- A Claude start is one per command for the guard (`claude -p ... --max-budget-usd`); several starts in one command
  are refused.
- Headless `/compact` does not compact; a compaction in a live test comes from `--autocompact` and large reads.
- Two features of one contract built in parallel share one table of cases, copied verbatim.

## Local procedures
- **Merge road:** `tools/merge.py <branch> <full head> --brief <id> --repo <main checkout>`, in the background (12 to
  17 minutes). Push the verdict, and check any go record, on `origin/main` first. Ask the CTO and the Architect to hold
  pushes and commits, wait for both acks, and check that `main` equals `origin/main`. My own board edits wait in the
  working tree until the run ends. Give the CTO a push slot between runs when it needs one. A refusal from the
  UTF-16BE flake (backlog item 36) gets one re-run, then options. After each merge, record it and rewrite this file.
- **Live runs:** the TL's own. One capped `claude -p` per command, in a scratch fixture outside the project, each
  announced to the CTO, with its use reported in tokens.
- **Every brief carries:** the machine rules (never `py`, `python` or `python3`; the full interpreter path; never `-`;
  `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1`), the public-repository rule, and "do not change origin".
- **Reviewers:** a model other than the worker's (an Opus worker gets a Fable reviewer). Give them requirements, never
  my conclusion.
- After two failed rounds on a lane, bring the CTO options challenged with the Architect.
- `board/**` is main-only; commit only my own paths.

## Checklist
- [ ] Lane A2/B2: build, review, merge.
- [ ] Live tests 1 and 2 against part C's patch (26f458db), recorded in lanes.md with their use in tokens.
- [ ] Part C: the CEO's word on `-4/tl/21`.
- [ ] Report brief 4 to the CTO when its Definition of Done is met (A and B merged, the live results recorded, C
  ready, the Architect told which docs are untrue).
- [ ] At this window's first in-place re-boot after a compaction: record the guard's refusal and the unchanged
  generation (2) in brief `ceo-trio-20261211-1`'s lanes.md.
