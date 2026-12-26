# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-26 05:06 UTC: booted again in place; `main` is green on all three systems at edb8b9ec (T-8's checker). The directive `board/decisions/2026-12-25-directive-atrio-2-10.md` rules: normal work goes through to the merge, ATRIO's own rules and releases need the CEO's second yes; finish what is in work. The new form is tickets: `board/tasks/TE-1/`, the order is `tasks:` in TE-1.md. Seat generation 3.

**The hold on merges is off (`/cto/19`). The CEO is away. `.worktrees/t2-live` keeps an uncommitted probe that the guard does not let me delete.**

**NEXT, in this order:**
1. **The row of merges,** one after the other: `<PY> tools/merge.py <branch> <full head> --brief <id> --on-github` in the background, on `origin`'s records (push the verdict first); read the exit code and the last lines before writing "merged". It searches for private text by itself; before a PUSH the search runs by hand: `<PY> tools/premerge.py private --head <sha>`.
   - IN: T-1 to T-7, T-11, T-12, T-20, T-22, T-24 (heads in the tickets). Request 1's older records stay PRIVATE for good.
   - **The readers,** each `atrio-reviewer`, prompt: "Your review task: <frame>. Read it whole, with the files it names. <lens>. Your scratch folder: <scratchpad>/<name>. Your last message is the review itself, in the ANSWER form, header first." Frames in `<scratchpad>/tl/briefs/`:
   - Record ONE verdict a head (`rec.sh`), the other reader's answer kept in `<scratchpad>/tl/`. T-24's key result 1 on the real address needs the CEO's token.
   - Then "released" to CTO and Architect: both hold everything outside `board/` until I say so. Retro 3bbb7036c0779073c25aa8f32b2b9eea02da6cc5: only with the CEO's go, after one run from an installed copy.
2. **Then by `/cto/20`**: T-8, T-25 (taken; report `tl/t25-report.md`; failed at 81bcc35e, f27da4d6 and ed96c4b4, all on record, the last two for false comments only; the third mend is mine (comments); head **4d47d0fa0e303926d4fa5d0065f76e1c4ad4d3e0 PASSED by both** (the ticket's result is drafted: `tl/t25-result-head.md`, `t25-old-names.md`, `t25-result-tail.md`), but the merge tool refused it: its base 6f166da2 is a merge commit that never landed. **Now issue/T-25-r2 at b8d7201a38ed4c311d6d62069725cc8dd4540c98,** the same commits on main; one fresh reader (aa4460d7bbdb488c4, `review-t25-move.md`), then the merge.), T-9 (an `/atrio` window). NOBODY begins T-13, T-14, T-15, T-16, T-19. All new ways stay switched off until the main window.
3. The hand-over's live test (T-5 and T-7 on one head, T-8): Part A, the checker, is on `main` at edb8b9ecfaade1aa616817db722b97a20657d3f7 . **PART B RAN (03:00 to 03:08 UTC, session 518b699f): 23 of 24, MARK 5 FAILED:** the line came one request late, after a call that gate 5 refused. Evidence, never published: `<scratch>/atrio-t8-live-20261226/` and `~/t8-live` on Linux. **Ruled (`T-8/architect/5`): the gauge. T-27 is built:** `.worktrees/t-27`, base 818a502d, adbad43f failed (docs; on record), mended by me; 3f0ed910 failed for one docs sentence (A, `tl/t27-r2-readerA.md`), B a1e69b1a744d1e182 still reads; the mend lies UNCOMMITTED in `.worktrees/t-27-r2` (docs/gauge-failures.md), to be committed after B's answer; moved: **issue/T-27-r2 at b02c8f743c376412ed4ea93caad6f463d8a5f9e5,** on T-25-r2 (then one fresh reader for the move and the docs, as `review-t25-move.md`); it merges after T-25 and is taken then (`T-27/cto/1`). Then the second run (`run.sh` there: `build`, `launch`, `marks`, with a new WORK folder; ask the bench TL anew). Its record, NOT SIGNED: `board/reviews/signing-words-2.10-linux-20261226-run1.md`. **If T-27 is not in by Sunday evening the CTO decides (`/cto/24`);** T-8 is put down with `wait`, T-25 taken; commands: `tl/t8a-worker.md`, `tl/t8-live-config.json` (22 items, builds). The sign-in holds until 11:00 UTC on 12-26: a run before 10:30 needs no renewal, after it the bench TL lets it renew itself (`T-8/cto/2`).
4. **Larger piece A, second half, the old tests:** name every changed old test, run none (`<private>/team-engine/larger-a-answer-2.md`, the CTO's yes `/cto/51`); a worker only after requests 1 to 5; after ten merges one line to the CTO on the search's finds and cost.
5. **Short piece 73:** two FAILs (6fda6445, 7e2886a9); a half-done mend lies uncommitted in `.worktrees/atrio-20261223-1-short73`. After the above a fresh worker: one table for all fields that the page's script reads, empty values not skipped, no browser for the altered-plan comparison; then a third reader; fails that too, it is not merged.

**The parked engine (nothing starts on it, NO branch of it is ever pushed; backup `<private>/team-engine/backup-20261224/`):** There 0d3ecb9b, Never 505dc40b, Reply 44ea8c57 and 4c5d45ba, Owed 2298b6d1 or later, Delivery 23a238a5 (full heads: git history of this file). No engine test on Windows. `<scratch>/step0` stays UNTOUCHED.

## Decisions and where each is recorded
- Lanes, contracts, minutes: `board/briefs/<brief>/lanes.md`. Workers Sonnet 5.6 medium, reviewers Opus 5.6 high; Opus for a worker after a failed round or a risky piece. Fix rounds go to fresh narrow agents.
- **Never pushed:** every engine branch, request 1's branches, GuardQuote28 (e68c2105), GuardGaps171 (8d5005af). No detail of a guard gap and no benchmark figure in anything pushed. No lab run spends on the benchmark's key.
- **One headless browser at a time,** time limit, its process tree ended and seen gone (`common.md`; its last line tells a worker to push: change it for a local branch).
- Keep the 12 local `ceo-trio` branches and `.worktrees/atrio-20261216-2-spend`.

## Work in flight (agent task ids, brief ids)
- T-8 and T-25: above.
- Later: PR 14's merge run (its verdict stands); PR 11 at f0d628ba0821d570c7d432ee1c85d5b77359194e (correct its text on the worktree removal).
- Not started, only when the CTO says so: PR 16's review (df53066f5f8c91589f523300e9b2285e11531d27); PR 13; MergeFast's page; brief 6's "Left for the backlog"; old worktrees. A signing run: `<scratchpad>/signing-prep.md`.

## Messages received, not yet handled
- None.

## Messages sent, not yet acknowledged
- `T-24/tl/2`, `T-6/tl/4` to the CTO.

## Message ids handled since the last hand-over
- `atrio-20261225-1/cto/1` to `/24` ("everything is a task": nothing for me until the Architect has designed it), `/architect/1` to `/4`; `T-11/cto/1` to `/6` (key result 3 accepted; a number counts as used from its first commit), `T-5/cto/1` (mine: `T-11/tl/1` to `/9`, `T-20/tl/1`, `T-12/tl/1`, `T-24/tl/1`, `/2`, `T-6/tl/1` to `/4`, `T-5/tl/1`, `/2`); `atrio-20261225-2/cto/1` to `/3`, `/architect/1`; `atrio-20261223-6/cto/2`; `atrio-20261223-3/cto/2`; `atrio-20261223-5/architect/3`, `/4`; `seat/architect/65` to `/74`, `/77`, `/79`, `/81`, `/82`, `/85`, `/88`; `T-25/cto/1`, `T-25/architect/1` to `/4` (mine: `T-25/tl/1` to `/6`); `T-6/architect/1`, `/2`; `T-27/cto/1`, `T-27/architect/1` to `/5` (mine: `T-27/tl/1` to `/4`); `T-8/architect/1` to `/5`, `T-8/cto/1`, `/2` (mine: `T-8/tl/1` to `/10`, `T-7/tl/1`); `seat/cto/52`, `/53`; `atrio-20261223-1/cto/26` to `/51`, `/architect/299` to `/301`.
- Mine, up to: `atrio-20261225-1/tl/26`, `atrio-20261225-2/tl/6`, `atrio-20261223-3/tl/2`, `atrio-20261223-1/tl/308`, `atrio-20261224-3/tl/21`, `seat/tl/73`, `atrio-20261223-6/tl/1`, `atrio-20261223-5/tl/12`, `atrio-20261223-4/tl/9`, `atrio-20261222-21/tl/8`, `atrio-20261222-6/tl/52`, `atrio-20261222-17/tl/6`.

## Messages drafted, not sent
- None.

## Files outside the repo
- Keep, never publish: `<scratch>/atrio-guardquote28-private/`, `gg171-*`, `gq28-*`, `atrio-linux-*`, `atrio-signing-v272-*`, `atrio-named-*`, `atrio-meeting-proof/`, `atrio-guard-live/`. `.claude/settings.local.json.bak-*` is not mine.
- `<scratchpad>`: `tl/briefs/` (the frames), `lane.py <brief> "<text>"`, `st.py "<old>" "<new>" ...` (all or nothing), `rec.sh <agent id>` (records a verdict, looks for a compaction), `last.py <agent id> <file>`, `proof/` (outputs of the live proofs). A compaction alone: `tools/atrio_spend.py compacted <id>`.

## Honest misses
- Request 1 made `main` red on Linux and macOS for an hour: I had not said that only Windows had tested it. Name the head that a search read, always.

## Lessons
- Read the branch's own public run before a reader starts: T-8's was red twice, unseen. A docs commit goes under the code, never on top of it: the merge tool wants the verdict at the last code commit. A new skip in a test needs its line in `tools/test_known_skips.py`: every worker's brief names that test.
- Never cut or join a branch by a merge commit: the merge tool wants a straight line on `main` (T-25, T-27).
- Two branches that do not conflict in git can still break each other: T-24 took a function away that T-6's tests replace. Before a row of merges, run the later branch's tests on top of the earlier one.
- While a merge run puts a commit on the newest base, do not push `main`.
- A branch that may not go to GitHub is tested on Windows alone: say that price to the CTO before the merge, and find a way to run it on Linux here first (`/cto/16`).
- `git fetch`, `git log origin/main..main`, then the push in its own call; `[skip ci]` only on board-only pushes; commit by named path.
- After a hand-over work on at once: an idle window does not compact by itself (7 hours lost, 2026-12-25). After a second FAIL on one place a stricter rule, not one more case (T-8: the session's own end on record). State file last (gate 1), stamp from `date -u`. `cd` into a worktree moves this window: go back.

## Local procedures
- Nobody but the merge tool asks GitHub's API; one call for a list of runs is fine.
- Test runs in parts under four minutes; an agent idle over five minutes above 200,000 tokens is not woken but for a small rest.
- Per piece in the lane file: minutes of talk, work, look and waiting; what the reader found, and whether it mattered.

## Checklist
- [ ] v2.8's final spend told.
