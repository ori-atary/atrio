# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-25 11:41 UTC: **`main` is green on all three systems (3c2f9557); request 2's merge, two workers and T-5's two readers run; T-11 gets one docs sentence; compacted and booted again at 11:37 UTC.** The directive `board/decisions/2026-12-25-directive-atrio-2-10.md` rules: normal work goes through to the merge, ATRIO's own rules and releases need the CEO's second yes; finish what is in work. The new form is tickets: `board/briefs/tasks/TE-1/`, the order is `tasks:` in TE-1.md. Until the CEO's short window I write no code. The engine is not adopted. Seat generation 3.

**The CEO is away. The CTO tells me about 30 minutes before the CEO's short window: from then on start no new merge until it is done. Nothing is owed to the CTO.**

**NEXT, in this order:**
1. **The row of merges,** one after the other: first the private-text search over the head (`<PY> <scratchpad>/pr2/tools/premerge.py private --repo . --head <sha> --branch <name>`; exit 0), a "Merging on its verdict" lane line pushed, then `<PY> tools/merge.py <branch> <full head> --brief <id> --on-github` in the background; read the exit code and the last lines before writing "merged". GitHub answers 60 questions an hour: a merge may wait half an hour by itself. `<scratchpad>/runread.py <sha>` reads one commit's public run.
   - IN today: the meeting window and page, the log, request 1 (ee277273; its older records stay PRIVATE for good), the mend for Linux and macOS (3c2f9557).
   - short1 is IN (4b9539af). **runs now:** request 2.
   - **request 2 (T-3):** `-verdict-r2` 8690b8713e8080fa550b94108f1d17e4d02f8d42 passed, but holds one entry of this machine's list in a test sample. `issue/atrio-20261225-1-verdict-r3` d973e52ca23dc429b5082378d7a3417c6b153a45 is without it (no hit, pushed); PASS, recorded: **merge it right after short1.** Then delete `issue/atrio-20261225-1-verdict` and `-r2` on GitHub (`/cto/17`); say "out", never "undone".
   - **T-11, the ticket program:** `issue/T-11` dcdfdadea484c829845fd3142a285d0db24f0dcc (public), first review FAIL, three must-fixes (recorded). three reviews FAIL, all recorded; the third at 9e0aa7c4cb76b83bdcfe961a16e65e385106c860 on `issue/T-11-r2`, one must-fix: a sentence of docs/tasks.md on who may run `new`; all key results met. By `/cto/5` only that sentence is made true, no code: the first wording (bec6aa4d, no hit) was still wrong on `--folder`, the same worker tries it out and corrects it (`<scratchpad>/tl/briefs/t11-docs.md`), a FRESH reader looks at that difference only; a FAIL goes back to the CTO. Merge with `--brief T-11` after request 2. Add mend, reader and merge to the ticket's part "Result", state `built`. Key result 3 is accepted.
   - **the private-text search (T-22):** `issue/atrio-20261223-1-private-r2` 173f6d669f6f71ea874a09b8805087da98b8f37d (one commit and an empty one with the report), no hit. FAIL there, one must-fix (recorded). An Opus agent mends it as `-r3` (task `<scratchpad>/tl/briefs/private-r3.md`), my search over its head, a fresh short look (frame `<scratchpad>/tl/briefs/review-private.md`, new head; readers never see the list), merge.
   - then "released" to CTO and Architect: both hold everything outside `board/` until I say so. Retro 3bbb7036c0779073c25aa8f32b2b9eea02da6cc5: only with the CEO's go, after one run from an installed copy.
2. **T-12, then T-5, then T-6** (`T-5/cto/1`; full tickets in `board/briefs/tasks/TE-1/`, all they need stands in them), by workers until the short window lets me build; T-12 after T-11, T-6 after request 2. **T-5 is built:** `issue/T-5` 7c0d1976904d564be225170463f271ee54f9d41a (public, no hit; its public run is read in the background, b9huahjlj); two readers, frame `<scratchpad>/tl/briefs/review-t5.md`; record both, merge only when both pass. All stay switched off until the main window. The macOS follow-up is on the CTO's list (told in `T-5/tl/1`).
3. **Requests 4, 3, 5** (`<private>/team-engine/designs-210`): by me once request 1 is on `main` and the short window has opened it (CEO-37 yes); two rounds each. 4 and 5: one live hand-over test on their joined head, Linux sign-in (CEO-40 yes), the bench asked first. No second yes needed for the five (`/cto/8`). All must hold with several Team leads, `tl-<name>` (`/cto/9`).
4. **Larger piece A, second half, the old tests:** name every changed old test, run none (`<private>/team-engine/larger-a-answer-2.md`, the CTO's yes `/cto/51`); a worker only after requests 1 to 5; after ten merges one line to the CTO on the search's finds and cost (first find: request 2, 2026-12-25).
5. **Short piece 73:** two FAILs (6fda6445, 7e2886a9); a half-done mend lies uncommitted in `.worktrees/atrio-20261223-1-short73`. After the above a fresh worker: one table for all fields that the page's script reads, empty values not skipped, no browser for the altered-plan comparison; then a third reader; fails that too, it is not merged.

**The parked engine (nothing starts on it, NO branch of it is ever pushed; backup `<private>/team-engine/backup-20261224/`):** There 0d3ecb9b, Never 505dc40b, Reply 44ea8c57 and 4c5d45ba, Owed 2298b6d1 or later, Delivery 23a238a5 (full heads: git history of this file). No engine test on Windows. `<scratch>/step0` stays UNTOUCHED.

## Decisions and where each is recorded
- Lanes, contracts, minutes: `board/briefs/<brief>/lanes.md`. Workers Sonnet 5.6 medium, reviewers Opus 5.6 high; Opus for a worker after a failed round or a risky piece. Fix rounds go to fresh narrow agents.
- **Never pushed:** every engine branch, request 1's branches, GuardQuote28 (e68c2105), GuardGaps171 (8d5005af). No detail of a guard gap and no benchmark figure in anything pushed. No lab run spends on the benchmark's key.
- **One headless browser at a time,** time limit, its process tree ended and seen gone (`common.md`; its last line tells a worker to push: change it for a local branch).
- Keep the 12 local `ceo-trio` branches and `.worktrees/atrio-20261216-2-spend`.

## Work in flight (agent task ids, brief ids)
- bh6u0eavl, the merge of request 2 (background; if no task runs, look at `git log` first). Agents: a44881fbb5d05053b (T-11's docs sentence, Sonnet), a1525b7f7ca9e35de (the mend of the private-text search, `-r3`), ae52b7cdf77ed21f7 (T-5's reader, lens A), ae18b1b595293e6ee (T-5's reader, lens B).
- For a quiet PC or `--on-github`: PR 14's merge run (its verdict stands); PR 11 at f0d628ba0821d570c7d432ee1c85d5b77359194e (correct its text on the worktree removal).
- Not started, only when the CTO says so: PR 16's review (df53066f5f8c91589f523300e9b2285e11531d27); PR 13; MergeFast's page; brief 6's "Left for the backlog"; old worktrees. A signing run: `<scratchpad>/signing-prep.md`.

## Messages received, not yet handled
- None.

## Messages sent, not yet acknowledged
- None that needs an answer.

## Message ids handled since the last hand-over
- `atrio-20261225-1/cto/1` to `/17` (the directive "everything is a task", `board/decisions/2026-12-25-directive-everything-is-a-task.md`: nothing for me until the Architect has designed it), `/architect/1` to `/4`; `T-11/cto/1` to `/5` (key result 3 accepted; a number counts as used from its first commit), `T-5/cto/1` (mine: `T-11/tl/1` to `/6`, `T-5/tl/1`); `atrio-20261225-2/cto/1` to `/3`, `/architect/1`; `atrio-20261223-6/cto/2`; `atrio-20261223-3/cto/2`; `atrio-20261223-5/architect/3`, `/4`; `seat/architect/65` to `/74`, `/77`, `/79`; `seat/cto/52`, `/53`; `atrio-20261223-1/cto/26` to `/51`, `/architect/299` to `/301`.
- Mine, up to: `atrio-20261225-1/tl/19`, `atrio-20261225-2/tl/6`, `atrio-20261223-3/tl/2`, `atrio-20261223-1/tl/308`, `atrio-20261224-3/tl/21`, `seat/tl/64`, `atrio-20261223-6/tl/1`, `atrio-20261223-5/tl/12`, `atrio-20261223-4/tl/9`, `atrio-20261222-21/tl/8`, `atrio-20261222-6/tl/52`, `atrio-20261222-17/tl/6`.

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
- Never name the start program in a shell command: the Write tool. State file last (gate 1), stamp from `date -u`. `cd` into a worktree moves this window: go back.

## Local procedures
- Nobody but the merge tool asks GitHub's API; one call for a list of runs is fine.
- Test runs in parts under four minutes; an agent idle over five minutes above 200,000 tokens is not woken but for a small rest.
- Per piece in the lane file: minutes of talk, work, look and waiting; what the reader found, and whether it mattered.

## Checklist
- [ ] v2.8's final spend told.
