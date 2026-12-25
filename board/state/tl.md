# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-25 13:47 UTC: **`main` is green on all three systems (3c2f9557); one worker and two readers run; request 2 (15659c8a) and T-11 (26cc5f26) are in; booted on the short window's lines at 13:17 UTC.** The directive `board/decisions/2026-12-25-directive-atrio-2-10.md` rules: normal work goes through to the merge, ATRIO's own rules and releases need the CEO's second yes; finish what is in work. The new form is tickets: `board/briefs/tasks/TE-1/`, the order is `tasks:` in TE-1.md. Since the short window I may build a lane myself, in its worktree only, alone in it, with a fresh reader for each head (CEO-37). The engine is not adopted. Seat generation 3.

**The hold on merges is off (`/cto/19`). The CEO is away. The public check on c885737d (run 51790508216): one line to the CTO only if a part is red, then merges stop again. T-2 was shown live (its ticket; the guard lets me write code in a worktree, not delete it: `.worktrees/t2-live` keeps an uncommitted probe, told to the CTO). Owed to the CTO: the moment when nobody reads `board/briefs/tasks/` any more: when T-6's builder has ended (readers get copies, `<scratchpad>/tl/tickets/`).**

**NEXT, in this order:**
1. **The row of merges,** one after the other: first the private-text search over the head (`<PY> <scratchpad>/pr2/tools/premerge.py private --repo . --head <sha> --branch <name>`; exit 0), a "Merging on its verdict" lane line pushed, then `<PY> tools/merge.py <branch> <full head> --brief <id> --on-github` in the background; read the exit code and the last lines before writing "merged". GitHub answers 60 questions an hour: a merge may wait half an hour by itself. `<scratchpad>/runread.py <sha>` reads one commit's public run.
   - IN today: the meeting window and page, the log, request 1 (T-2, ee277273; its older records stay PRIVATE for good), the mend for Linux and macOS (3c2f9557).
   - short1 (4b9539af), request 2 (T-3, 15659c8a) and T-11 (26cc5f26) are IN.
   - **the private-text search (T-22):** `issue/atrio-20261223-1-private-r6` 87f62d8dd9ffe1d6f17d7ed76ebb4f694986af78 (words made true after `-r5`'s FAIL; no hit; merges cleanly); passed, recorded: **merging since 13:18 UTC in the background (GitHub's limit holds it to about 13:55),** `--brief atrio-20261223-1 --on-github`,. T-6 and T-24 put themselves on it as `issue/T-6-r2` (or `-r3`) and `issue/T-24-r2`.
   - In the gap after this merge: "released" to the Architect for one docs commit (`seat/architect/81`), then the next merge. At the end "released" to CTO and Architect: both hold everything outside `board/` until I say so. Retro 3bbb7036c0779073c25aa8f32b2b9eea02da6cc5: only with the CEO's go, after one run from an installed copy.
2. **T-24 is built:** `issue/T-24-r2` ecb8745332c5a0bf09e971dccf5d72ece63aada5 on the private-text search's head (no hit, merges cleanly; `board/briefs/tasks/single/T-24.md`); two readers (frame `<scratchpad>/tl/briefs/review-t24.md`); after its merge `runread.py` uses `merge_github.Asker(print)`; key result 1 on the real address needs the CEO's token. **T-12, then T-5, then T-6** (`T-5/cto/1`; full tickets in `board/briefs/tasks/TE-1/`, all they need stands in them), by workers or by me; **T-12 is built:** `issue/T-12-r2` 2aa86ec3d4c0c669b78fbca22672bee801484bec on the private-text search's head (no hit; one docs row solved by me); its ONE reader is not started: first act after the compaction, frame `<scratchpad>/tl/briefs/review-t12.md`, scratch folder `rev-t12`; tell the CTO after the pass: a task in work without `seat:` and `area:` (today T-22) blocks every `take`; **T-6 is being built** (`issue/T-6`, task `<scratchpad>/tl/briefs/t6.md`, on the private-text search's a3b8d473, so its worker puts it on `-r6` as `issue/T-6-r2`; it merges after that; two readers after it). **T-5 passed:** `issue/T-5` c1b0d8f1d455c506014ac8ee3c489974f128c4df (no hit; four readers in two rounds, recorded; open points in its "Result"): merge after the private-text search, `--brief T-5 --on-github`. All stay switched off until the main window. The macOS follow-up is on the CTO's list (told in `T-5/tl/1`).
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
- Agents: a643b77add8af431c (T-6's builder, Opus), aa94e3897c5a88b14 and a8e73fc38033ca589 (T-24's readers, lens A and B). Warned at 13:47 UTC (281k): the builder has the drain line; the two readers got none, a message would void their verdicts. 
- For a quiet PC or `--on-github`: PR 14's merge run (its verdict stands); PR 11 at f0d628ba0821d570c7d432ee1c85d5b77359194e (correct its text on the worktree removal).
- Not started, only when the CTO says so: PR 16's review (df53066f5f8c91589f523300e9b2285e11531d27); PR 13; MergeFast's page; brief 6's "Left for the backlog"; old worktrees. A signing run: `<scratchpad>/signing-prep.md`.

## Messages received, not yet handled
- None.

## Messages sent, not yet acknowledged
- None that needs an answer.

## Message ids handled since the last hand-over
- `atrio-20261225-1/cto/1` to `/19` (the directive "everything is a task", `board/decisions/2026-12-25-directive-everything-is-a-task.md`: nothing for me until the Architect has designed it), `/architect/1` to `/4`; `T-11/cto/1` to `/6` (key result 3 accepted; a number counts as used from its first commit), `T-5/cto/1` (mine: `T-11/tl/1` to `/9`, `T-24/tl/1`, `T-5/tl/1`); `atrio-20261225-2/cto/1` to `/3`, `/architect/1`; `atrio-20261223-6/cto/2`; `atrio-20261223-3/cto/2`; `atrio-20261223-5/architect/3`, `/4`; `seat/architect/65` to `/74`, `/77`, `/79`, `/81`; `seat/cto/52`, `/53`; `atrio-20261223-1/cto/26` to `/51`, `/architect/299` to `/301`.
- Mine, up to: `atrio-20261225-1/tl/21`, `atrio-20261225-2/tl/6`, `atrio-20261223-3/tl/2`, `atrio-20261223-1/tl/308`, `atrio-20261224-3/tl/21`, `seat/tl/66`, `atrio-20261223-6/tl/1`, `atrio-20261223-5/tl/12`, `atrio-20261223-4/tl/9`, `atrio-20261222-21/tl/8`, `atrio-20261222-6/tl/52`, `atrio-20261222-17/tl/6`.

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
