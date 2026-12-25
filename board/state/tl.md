# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-25 08:18 UTC: **booted again in place after the compaction; the log is on `main` (97fa0995) and its first page is written; request 1 PASSED again and its merge runs; no agent runs.** The directive `board/decisions/2026-12-25-directive-atrio-2-10.md` rules: normal work goes through to the merge, ATRIO's own rules and releases need the CEO's second yes; finish what is in work, start nothing new beside briefs `atrio-20261225-1` and `-2`. Until the CEO's short window I write no code. The engine is not adopted. Seat generation 3. **The CEO is away: after request 1 the row of merges goes on (`/cto/15` lifts `/cto/14`). When the CTO announces the short window, let no new merge start until it is done. The CTO waits for my line that request 1 is in, then ticket T-11 (`board/briefs/tasks/TE-1/T-11.md`, `T-11/cto/1`) goes to a Sonnet worker at once: task `<scratchpad>/tl/briefs/t11.md`, branch `issue/T-11`, one normal review, `--brief T-11`; what the ticket lacked and the minutes go into its part "Result". After it the order of `tasks:` in TE-1. Request 2 (T-3): rebase task `<scratchpad>/tl/briefs/req2-r2.md`.**

**Owed to the CTO: one line when request 1 is on `main` (then he asks the CEO for the short window). The CEO is awake since about 05:35 UTC; CEO-42 and CEO-43 are answered (`board/decisions/2026-12-25-answers-queue-and-next-task.md`): nothing in them for me yet.**

**NEXT, in this order:**
1. **Request 1 of `atrio-20261225-1`** (the guard, widened by `/cto/11`; ALL LOCAL, NEVER PUSHED before its merge, why: `<private>/team-engine/request1-gap-*.md`). PASSED as one commit at `issue/atrio-20261225-1-build-r4` b0a989a26a0a96f483ee3a2186d85352111b2172, live try 18 of 18 there. Main moved and tools/test_known_skips.py conflicts: **`-build-r5` 3682e8119f212a2fd3ad25ad917e8ca4618e64af is that commit on main as it is, the program unchanged, one test more. **The very short look PASSED** (recorded); its record names NO gap (it is pushed before the merge; all older records stay in `<private>/team-engine/` and go on the board only AFTER the merge); then, right after the log, the merge with the FULL SUITE HERE, no `--on-github`.** Then one line to the CTO (he asks the CEO for the short window). The guard's older limit beside it is told to the CTO (`-2/tl/5`).
2. **The row of merges,** one after the other: `<PY> tools/merge.py <branch> <full head> --brief <id> --on-github` in the background, a "Merging on its verdict" lane line pushed first; read the exit code and the last lines before writing "merged". GitHub answers 60 questions an hour: a merge may wait half an hour by itself. In already: short2, short150, Asks1 (b49ac73f), short186 (bc1cfbf4), GuardFit (cc706d37); the tag `before-2.10` stands on cc706d37.
   - **The meeting window is IN (e2806e54).** Its minors are in the lane file of `atrio-20261225-2`.
   - the meeting page is IN (113f25ca);
   - the log is IN (97fa0995), its page written (`board/decisions/log/2026-12.md`);
   - request 1 (1.): REFUSED at 07:15 UTC, 1 of 8,204 tests failed: `test_atrio_guard_helpers.py` copies into a worktree that is not there. MENDED as `-build-r6` 1e163257e6267d7a5424a2bbcf0eb7cbe129825c (tests only, LOCAL, task `<scratchpad>/tl/briefs/req1-r6.md`); PASSED WITH MINORS, recorded; **its merge runs now** with the full suite here;
   - **right after request 1** (its merge was stopped at 07:26 UTC, nothing merged):
     short1, `issue/atrio-20261223-1-short1` 0e2ade2135a2f9abce8f4652af4afdbcb51c9742, brief `atrio-20261223-1` (PASSED, run green);
   - request 2 (verdict by program) last, `issue/atrio-20261225-1-verdict` a8c185fee5201cff8391bc4ae21ab113b8eea29e, PASSED: it conflicts in one table cell of docs/architecture.md: rebase it ONCE at the end as `-r2` (a Sonnet worker), a fresh short look, merge.
   "Released" to CTO and Architect after the row. Retro 3bbb7036c0779073c25aa8f32b2b9eea02da6cc5: only with the CEO's go, after one run from an installed copy.
3. **Requests 4, 3, 5** (`<private>/team-engine/designs-210`): by me once request 1 is on `main` and the short window has opened it (CEO-37 yes); two rounds each. 4 and 5: one live hand-over test on their joined head, Linux sign-in (CEO-40 yes), the bench asked first. No second yes needed for the five (`/cto/8`). All must hold with several Team leads, `tl-<name>` (`/cto/9`).
4. **Larger piece A, cut in two.** The search for private text is MENDED at 0650048218bbbaa34513101c61cdaf7c916d6c85, `issue/atrio-20261223-1-private`; this machine's own list gives no hit on it; first reader FAIL (recorded); two short looks PASS-WITH-MINORS (recorded). Once request 1 is on `main`: a fresh Opus agent rebases it once as `-r2` with their smaller points (`<scratchpad>/tl/briefs/private-r2.md`), then one fresh look, its merge, its public run read. The old tests: name every changed old test, run none (`<private>/team-engine/larger-a-answer-2.md`, the CTO's yes `/cto/51`); a worker only after requests 1 to 5 and the log; after ten merges one line to the CTO on finds and cost. The whole as it was (0ad3cd8c) FAILED, recorded.
5. **Short piece 73:** two FAILs (6fda6445, 7e2886a9); a half-done mend lies uncommitted in `.worktrees/atrio-20261223-1-short73`. After the above a fresh worker: one table for all fields that the page's script reads, empty values not skipped, no browser for the altered-plan comparison; then a third reader; fails that too, it is not merged.

**The parked engine (nothing starts on it, NO branch of it is ever pushed; backup `<private>/team-engine/backup-20261224/`):** There 0d3ecb9b, Never 505dc40b, Reply 44ea8c57 and 4c5d45ba, Owed 2298b6d1 or later, Delivery 23a238a5 (full heads: git history of this file). No engine test on Windows. `<scratch>/step0` stays UNTOUCHED.

## Decisions and where each is recorded
- Lanes, contracts, minutes: `board/briefs/<brief>/lanes.md`. Workers Sonnet 5.6 medium, reviewers Opus 5.6 high; Opus for a worker after a failed round or a risky piece. Fix rounds go to fresh narrow agents.
- **Never pushed:** every engine branch, request 1's branches, GuardQuote28 (e68c2105), GuardGaps171 (8d5005af). No detail of a guard gap and no benchmark figure in anything pushed. No lab run spends on the benchmark's key.
- **One headless browser at a time,** time limit, its process tree ended and seen gone (`common.md`; its last line tells a worker to push: change it for a local branch).
- Keep the 12 local `ceo-trio` branches and `.worktrees/atrio-20261216-2-spend`.

## Work in flight (agent task ids, brief ids)
- b1bw82xof, the merge of request 1 `-r6` (background, started 07:27 UTC, about 50 minutes; NO push while its last lines speak of a rebuild; if no task runs, look at `git log` first).
- For a quiet PC or `--on-github`: PR 14's merge run (its verdict stands); PR 11 at f0d628ba0821d570c7d432ee1c85d5b77359194e (correct its text on the worktree removal).
- Not started, only when the CTO says so: PR 16's review (df53066f5f8c91589f523300e9b2285e11531d27); PR 13; MergeFast's page; brief 6's "Left for the backlog"; old worktrees. A signing run: `<scratchpad>/signing-prep.md`.

## Messages received, not yet handled
- None.

## Messages sent, not yet acknowledged
- None that needs an answer.

## Message ids handled since the last hand-over
- `atrio-20261225-1/cto/1` to `/15` (the directive "everything is a task", `board/decisions/2026-12-25-directive-everything-is-a-task.md`: nothing for me until the Architect has designed it), `/architect/1` to `/4`; `T-11/cto/1` (mine: `T-11/tl/1`); `atrio-20261225-2/cto/1` to `/3`, `/architect/1`; `atrio-20261223-6/cto/2`; `atrio-20261223-3/cto/2`; `atrio-20261223-5/architect/3`, `/4`; `seat/architect/65` to `/74`, `/77`; `seat/cto/52`, `/53`; `atrio-20261223-1/cto/26` to `/51`, `/architect/299` to `/301`.
- Mine, up to: `atrio-20261225-1/tl/15`, `atrio-20261225-2/tl/6`, `atrio-20261223-3/tl/2`, `atrio-20261223-1/tl/308`, `atrio-20261224-3/tl/21`, `seat/tl/61`, `atrio-20261223-6/tl/1`, `atrio-20261223-5/tl/12`, `atrio-20261223-4/tl/9`, `atrio-20261222-21/tl/8`, `atrio-20261222-6/tl/52`, `atrio-20261222-17/tl/6`.

## Messages drafted, not sent
- None.

## Files outside the repo
- Keep, never publish: `<scratch>/atrio-guardquote28-private/`, `gg171-*`, `gq28-*`, `atrio-linux-*`, `atrio-signing-v272-*`, `atrio-named-*`, `atrio-meeting-proof/`, `atrio-guard-live/`. `.claude/settings.local.json.bak-*` is not mine.
- `<scratchpad>`: `tl/briefs/` (the frames), `lane.py <brief> "<text>"`, `st.py "<old>" "<new>" ...` (all or nothing), `rec.sh <agent id>` (records a verdict, looks for a compaction), `last.py <agent id> <file>`, `proof/` (outputs of the live proofs). A compaction alone: `tools/atrio_spend.py compacted <id>`.

## Honest misses
- I gave a worker the common rules, which say "push", with a task on a branch that may never be pushed; caught within a minute, nothing was pushed.

## Lessons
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
