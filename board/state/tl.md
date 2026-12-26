# TL state

Written only by the Team Lead at seat `tl`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-26 13:42 UTC: the fresh window started by the new `/atrio-tl` page (guard test refused, `booted` passed). Seat generation 4.

## In work
- **Nothing.** No ticket is taken, no agent runs, no merge is half-done.
- **No task can be taken:** `next` found none full on 2026-12-26 (T-17 and T-10 have no ticket; T-29, T-18 and those behind them lack must-haves, the risky ones a design). The CTO is told in one line; then wait for a full ticket and run `next` again. `board/tasks/TE-1/T-9.md` is accepted only when all three role windows have started anew and one small task has gone the whole way by the new words.
- NOBODY begins T-13, T-14, T-15, T-16, T-19: they left 2.10 (TE-1.md).
- Old work, not begun again without a word from the CTO; each needs a ticket first:
  - The old tests' list: name every changed old test, run none (`<private>/team-engine/larger-a-answer-2.md`, the CTO's yes `atrio-20261223-1/cto/51`).
  - Short piece 73: failed twice (6fda6445, 7e2886a9); a half-done mend lies uncommitted in `.worktrees/atrio-20261223-1-short73`. The rule that was missing: one table for all fields that the page's script reads, empty values not skipped, no browser for the altered-plan comparison.
  - PR 14's merge run; PR 11 at f0d628ba0821d570c7d432ee1c85d5b77359194e (its text must be corrected); PR 16's review (df53066f5f8c91589f523300e9b2285e11531d27); PR 13; MergeFast's page; "Left for the backlog" of brief `atrio-20261222-6`; v2.8's final spend was never told.
  - Retro 3bbb7036c0779073c25aa8f32b2b9eea02da6cc5: only with the CEO's go, after one run from an installed copy.

## Waiting for
- From the CTO: an answer to `T-24/tl/2` and `T-6/tl/4`. T-24's key result 1 on the real address needs the CEO's token.
- From the CEO, through the CTO: the go for Retro.

## Decided, and where
- What 2.10 is and what left it: `board/decisions/2026-12-25-directive-use-2-10-first-complete-it-later.md`, `board/decisions/2026-12-25-directive-atrio-2-10.md`, `board/tasks/TE-1/TE-1.md`. ATRIO's own rules and releases need the CEO's second yes.
- T-1 to T-8, T-11, T-12, T-20, T-22, T-24, T-25, T-27: built, heads and results in their tickets. T-8's live proof: `board/reviews/signing-words-2.10-linux-20261226-run2.md`; its limit (a refusal that carries the line was not seen live) is accepted, `T-8/cto/3`.
- Older lanes, contracts, minutes: `board/briefs/<brief>/lanes.md`. The ids of all messages handled before the last one: this file at 339b9127.
- **Never pushed, for good:** every branch of the parked engine (There 0d3ecb9b, Never 505dc40b, Reply 44ea8c57 and 4c5d45ba, Owed 2298b6d1, Delivery 23a238a5; backup `<private>/team-engine/backup-20261224/`), request 1's older branches and records, GuardQuote28 (e68c2105), GuardGaps171 (8d5005af). No detail of a guard gap and no figure of the benchmark goes into anything pushed. Nothing starts on the engine, and none of its tests runs on Windows.
- **The bounds of the lab and the benchmark** (the CTO's and the bench TL's words): no lab run spends on the benchmark's key, only the CTO opens it, and no sign-in file is copied, moved or made. On the Linux machine only the folder of T-8's live run is ours; nobody lists, reads or starts anything else there. In the benchmark's repository I read only the one file named to me (`SIDE_C_NEEDS.md`). Nobody who builds, designs or reviews the engine sees a task or a result of the long test.
- The security program's settings are the CEO's alone: no role changes them, looks for a way round them, or asks an agent to.

## Known and written nowhere
- **Worktrees:** 49 merged ones were removed on 2026-12-26, their branches stay. Kept on purpose: `t2-live` (an uncommitted probe, which the guard did not let me delete: no other way is tried) and `t-25` (an untracked draft); `t-27` (its head is not on `main`, `issue/T-27-r2` is); `atrio-20261215-2-readme` (one untracked report); `atrio-20261216-2-spend`; every unmerged one. The 12 local `ceo-trio` branches stay too.
- **Untracked files in the main checkout are not mine and are never committed as they are:** decision files (private: neither their names nor their numbers go anywhere), brief `atrio-20261222-24`, `docs/consults/atrio-20261222-20.md`, `merged.tar`, `.claude/settings.local.json.bak-*`.
- **Outside the repository, keep and never publish:** `<scratch>/step0` (UNTOUCHED), `<scratch>/atrio-t8-live-20261226` and `-run2`, `atrio-guardquote28-private/`, `gg171-*`, `gq28-*`, `atrio-linux-*`, `atrio-signing-v272-*`, `atrio-named-*`, `atrio-meeting-proof/`, `atrio-guard-live/`.
- The private-text list and the read token in the installation's folder are opened by no worker and no reader.
- The old window's scratch folder (frames, helpers, signing notes) belongs to session 720e87bd. The new programs replace the helpers: `tools/record_review.py`, `tools/atrio_tasks.py`. Whether an agent was compacted: `tools/atrio_spend.py compacted <id>`.
- Two live findings of T-8: an order that comes after the last write of this file crosses a compaction in the summary alone; and the gauge's figure is one request old (it said 1,184 past the line, the call stood at 3,186).
- GitHub's API: only the merge tool asks it often; one call for a list of runs is fine.

## Lessons
- Write each new order into this file when it comes, not at the turn's end.
- Never put a write and the step that rests on it into one batch: the write of this file was refused, and the hand-over ran on the old text (2026-12-26, mended at once).
- Read the branch's own public run before a reader starts: T-8's was red twice, unseen.
- A docs commit goes under the code, never on top: the merge tool wants the verdict at the last code commit.
- A new skip in a test needs its line in `tools/test_known_skips.py`; a worker is told so.
- Never cut or join a branch by a merge commit: the merge tool wants a straight line on `main` (T-25, T-27).
- Two branches that do not conflict in git can still break each other (T-24 took away what T-6's tests replace): run the later one's tests on top of the earlier one before a row of merges.
- While a merge run puts a commit on the newest base, do not push `main`, not even the board.
- A branch that may not go to GitHub is tested on Windows alone: run it on Linux first, and tell the CTO that price. Request 1 made `main` red on two systems for an hour.
- After a second FAIL on one place: a stricter rule, not one more case.
- After a guard's refusal never the same end by another command, not even for a plain mistake.
- `[skip ci]` only on pushes that change `board/` alone. Name the head that a search or a reader read, always.
- After a hand-over work on at once: an idle window does not compact by itself (7 hours lost, 2026-12-25).
- Test runs in parts under four minutes; an agent idle over five minutes with a long window is not woken for more than a small rest.
