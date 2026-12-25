# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-25 21:49 UTC: **`main` is green on all three systems (98223786); no agent runs; request 2, T-11 and the private-text search (33a96e21) are in; handed over in place at 14:08 UTC, booted again after the compaction at 21:42 UTC.** The directive `board/decisions/2026-12-25-directive-atrio-2-10.md` rules: normal work goes through to the merge, ATRIO's own rules and releases need the CEO's second yes; finish what is in work. The new form is tickets: `board/tasks/TE-1/`, the order is `tasks:` in TE-1.md. Since the short window I may build a lane myself, in its worktree only, alone in it, with a fresh reader for each head (CEO-37). The engine is not adopted. Seat generation 3.

**The hold on merges is off (`/cto/19`). The CEO is away. The public check on c885737d is green. T-2 was shown live (its ticket; the guard lets me write code in a worktree, not delete it: `.worktrees/t2-live` keeps an uncommitted probe, told to the CTO). The tickets lie in `board/tasks/` now (`/cto/21`, 9fde368b): TE-1/, single/, the order in BACKLOG.md.**

**NEXT, in this order:**
1. **The row of merges,** one after the other: `<PY> tools/merge.py <branch> <full head> --brief <id> --on-github` in the background, on `origin`'s records (push the verdict first); read the exit code and the last lines before writing "merged". It searches for private text by itself; before a PUSH the search runs by hand: `<PY> tools/premerge.py private --head <sha>`. GitHub answers 60 questions an hour: a merge may wait up to 45 minutes.
   - IN today: T-1, T-2, T-3, T-4, T-5 (98223786), T-11, T-22 (33a96e21), short1, the mend for Linux and macOS, the Architect's docs commit b51006ee. Request 1's older records stay PRIVATE for good.
   - **FIRST ACT after the compaction: start T-12's and T-24's three readers and T-6's mend,** the readers each `atrio-reviewer`, prompt: "Your review task: <frame>. Read it whole, with the files it names. <lens>. Your scratch folder: <scratchpad>/<name>. Your last message is the review itself, in the ANSWER form, header first." Frames in `<scratchpad>/tl/briefs/`:
     - T-12: `review-t12.md`, one reader (`rev-t12`); `issue/T-12-r2` 2aa86ec3d4c0c669b78fbca22672bee801484bec.
     - T-24: `review-t24-r3.md`, two (`rev-t24r3-a`: the token; `-b`: the merge); `issue/T-24-r3` f0356d69566badb4d89b6eb6e1829e5494efc651, mended by me; 122 tests green.
     - T-6: FIRST a mend, by me or one Opus worker: the Architect said yes to both points on rule 4 (`T-6/architect/1`, word for word in `t6-mend.md`), from `issue/T-6-r2` b5d846dcfe24f50c52b63ba7284e0ede2a10454f to `issue/T-6-r3`. Then `review-t6.md` with the new head and without its paragraph on the gap, two readers (`rev-t6-a`: lens A; `-b`: lens B).
   - All three stand on 87f62d8d, no hit, no conflict with `main` or each other. Record ONE verdict a head (`rec.sh`), the other reader's answer kept in `<scratchpad>/tl/`. Merge order: T-24, T-12, T-6. After T-24: `runread.py` uses `merge_github.Asker(print)`; key result 1 on the real address needs the CEO's token. After T-12, to the CTO: a task in work without `seat:` and `area:` blocks every `take`.
   - Then "released" to CTO and Architect: both hold everything outside `board/` until I say so. Retro 3bbb7036c0779073c25aa8f32b2b9eea02da6cc5: only with the CEO's go, after one run from an installed copy.
2. **Then by `/cto/20`** (the CEO's directive `2026-12-25-directive-use-2-10-first-complete-it-later.md`; the order stands in TE-1.md): T-20 (full, as soon as a hand is free), T-7 (full, may start), T-25, T-8, T-9 (wait for the Architect's word). NOBODY begins T-13, T-14, T-15, T-16, T-19. All new ways stay switched off until the main window.
3. The hand-over's live test (T-5 and T-7 on one head, T-8): Linux sign-in (CEO-40 yes), the bench asked first. All must hold with several Team Leads, `tl-<name>` (`/cto/9`).
4. **Larger piece A, second half, the old tests:** name every changed old test, run none (`<private>/team-engine/larger-a-answer-2.md`, the CTO's yes `/cto/51`); a worker only after requests 1 to 5; after ten merges one line to the CTO on the search's finds and cost (first find: request 2, 2026-12-25).
5. **Short piece 73:** two FAILs (6fda6445, 7e2886a9); a half-done mend lies uncommitted in `.worktrees/atrio-20261223-1-short73`. After the above a fresh worker: one table for all fields that the page's script reads, empty values not skipped, no browser for the altered-plan comparison; then a third reader; fails that too, it is not merged.

**The parked engine (nothing starts on it, NO branch of it is ever pushed; backup `<private>/team-engine/backup-20261224/`):** There 0d3ecb9b, Never 505dc40b, Reply 44ea8c57 and 4c5d45ba, Owed 2298b6d1 or later, Delivery 23a238a5 (full heads: git history of this file). No engine test on Windows. `<scratch>/step0` stays UNTOUCHED.

## Decisions and where each is recorded
- Lanes, contracts, minutes: `board/briefs/<brief>/lanes.md`. Workers Sonnet 5.6 medium, reviewers Opus 5.6 high; Opus for a worker after a failed round or a risky piece. Fix rounds go to fresh narrow agents.
- **Never pushed:** every engine branch, request 1's branches, GuardQuote28 (e68c2105), GuardGaps171 (8d5005af). No detail of a guard gap and no benchmark figure in anything pushed. No lab run spends on the benchmark's key.
- **One headless browser at a time,** time limit, its process tree ended and seen gone (`common.md`; its last line tells a worker to push: change it for a local branch).
- Keep the 12 local `ceo-trio` branches and `.worktrees/atrio-20261216-2-spend`.

## Work in flight (agent task ids, brief ids)
- Readers: T-12 (a34e082d3141186ce), T-24 b (a56061d3e4d8d4f90; a passed, `tl/t24r3-readerA.md`); Opus workers: T-6's mend (a34107407c7a93cf6, `issue/T-6-r3`), T-7 (a489efc7f1ee44988, `issue/T-7`, frame `t7.md`). **T-20's merge run is on** (763e7bb4642e2d60d44b4d6f0a326cd28f647ab5, PASS); after it tell the CTO: the CEO's meeting folder needs the open command once.
- For a quiet PC or `--on-github`: PR 14's merge run (its verdict stands); PR 11 at f0d628ba0821d570c7d432ee1c85d5b77359194e (correct its text on the worktree removal).
- Not started, only when the CTO says so: PR 16's review (df53066f5f8c91589f523300e9b2285e11531d27); PR 13; MergeFast's page; brief 6's "Left for the backlog"; old worktrees. A signing run: `<scratchpad>/signing-prep.md`.

## Messages received, not yet handled
- None.

## Messages sent, not yet acknowledged
- None.

## Message ids handled since the last hand-over
- `atrio-20261225-1/cto/1` to `/22` (the directive "everything is a task", `board/decisions/2026-12-25-directive-everything-is-a-task.md`: nothing for me until the Architect has designed it), `/architect/1` to `/4`; `T-11/cto/1` to `/6` (key result 3 accepted; a number counts as used from its first commit), `T-5/cto/1` (mine: `T-11/tl/1` to `/9`, `T-24/tl/1`, `T-6/tl/1`, `T-5/tl/1`, `/2`); `atrio-20261225-2/cto/1` to `/3`, `/architect/1`; `atrio-20261223-6/cto/2`; `atrio-20261223-3/cto/2`; `atrio-20261223-5/architect/3`, `/4`; `seat/architect/65` to `/74`, `/77`, `/79`, `/81`, `/82`; `T-6/architect/1`; `seat/cto/52`, `/53`; `atrio-20261223-1/cto/26` to `/51`, `/architect/299` to `/301`.
- Mine, up to: `atrio-20261225-1/tl/24`, `atrio-20261225-2/tl/6`, `atrio-20261223-3/tl/2`, `atrio-20261223-1/tl/308`, `atrio-20261224-3/tl/21`, `seat/tl/68`, `atrio-20261223-6/tl/1`, `atrio-20261223-5/tl/12`, `atrio-20261223-4/tl/9`, `atrio-20261222-21/tl/8`, `atrio-20261222-6/tl/52`, `atrio-20261222-17/tl/6`.

## Messages drafted, not sent
- None.

## Files outside the repo
- Keep, never publish: `<scratch>/atrio-guardquote28-private/`, `gg171-*`, `gq28-*`, `atrio-linux-*`, `atrio-signing-v272-*`, `atrio-named-*`, `atrio-meeting-proof/`, `atrio-guard-live/`. `.claude/settings.local.json.bak-*` is not mine.
- `<scratchpad>`: `tl/briefs/` (the frames), `lane.py <brief> "<text>"`, `st.py "<old>" "<new>" ...` (all or nothing), `rec.sh <agent id>` (records a verdict, looks for a compaction), `last.py <agent id> <file>`, `proof/` (outputs of the live proofs). A compaction alone: `tools/atrio_spend.py compacted <id>`.

## Honest misses
- I gave a worker the common rules, which say "push", with a task on a branch that may never be pushed; caught within a minute, nothing was pushed.

- Request 1 made `main` red on Linux and macOS for an hour: I had not said that only Windows had tested it. And I wrote "no hit" for a head that the search had not read (the worktree stood on the old branch): name the head, always.

## Lessons
- A branch that may not go to GitHub is tested on Windows alone: say that price to the CTO before the merge, and find a way to run it on Linux here first (`/cto/16`).
- After the second FAIL on one place, change the rule: fewer exceptions, not more forms. Held against one strict form, the meeting window's file patterns passed at once.
- A live run finds what no reader can: a new field of a tool stopped every web search.
- `git fetch`, `git log origin/main..main`, then the push in its own call; `[skip ci]` only on board-only pushes; commit by named path.
- An idle window does not compact by itself: after a hand-over work on at once, never wait for it (7 hours lost, 2026-12-25). Never name the start program in a shell command: the Write tool. State file last (gate 1), stamp from `date -u`. `cd` into a worktree moves this window: go back.

## Local procedures
- Nobody but the merge tool asks GitHub's API; one call for a list of runs is fine.
- Test runs in parts under four minutes; an agent idle over five minutes above 200,000 tokens is not woken but for a small rest.
- Per piece in the lane file: minutes of talk, work, look and waiting; what the reader found, and whether it mattered.

## Checklist
- [ ] v2.8's final spend told.
