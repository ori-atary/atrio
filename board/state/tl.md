# TL state

Written only by the Team Lead at seat `tl`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-27, 04:50, T-45's second reader said FAIL, its findings are mended and not yet committed. Seat generation 4.

## In work
- **T-17** (`board/tasks/TE-1/T-17.md`, 2 x 2, not risky, one full reading; design `docs/consults/T-17.md`) is built on `issue/T-17` at 0163d685, pushed, worktree `.worktrees/T-17`; the public check is green for it. The one reader: FAIL at a6f62c15, mended, PASS-WITH-MINORS at 0163d685, both recorded; no agent runs on it. Proof 1 is done by a helper at 6084b276: every number, name and decision is that of the records. **It waits (`wait`) for the "end"; `take T-17` then. Left:** (3) after the bench TL's "end" the whole test run here and the merge with `--on-github`; (4) the result, then `wait` for the CEO's `/atrio` window with the command's text, and the phone (proof 6).
  - For the result: old tests changed: the list of examples, one hash more, the clipboard assertion longer. `shown` takes `--link` only where a page was published (the design's draft always gives it). A dropped task stands under "Finished" as "dropped". "For exactly" of a decision is shown behind its reason. Seen at phone width in a headless browser, not on a phone. The command's text and the sentence for the CTO's page are in the design. For the list of finds: `atrio_tasks.py` calls `release:` an unknown field. For T-45: `_in_full` of the status is a near copy of the loop in `Ask._judge_full`; one function in `atrio_asks.py` for both. For the CTO, from the helper: records that are behind make the page say less: T-10 runs and its ticket says planned; T-46 too; the hold on the release stands in `BOARD.md` only, so the page says just that no date is given; my waiting for the timed runs stands in no ticket.
- **T-45** (`board/tasks/TE-1/T-45.md`, 1 x 1, risky, two readers; design: "The task beside it" in `docs/consults/T-17.md`), branch `issue/T-45`, worktree `.worktrees/T-45`, pushed at eec58415. First reader `a12f09d57bbd72848`: FAIL at 57d5d47c, PASS-WITH-MINORS at 57d461df, PASS at eec58415. Second reader `a5e29e3ea9d7d6369` (`fable`): FAIL at eec58415, one must-fix; its first FAIL, no failed round. All four are recorded.
  - **Now:** its five findings are mended in the worktree, NOT committed; 719 tests of the place pass; a background run breaks the mends in ten ways (`<scratch>/t32/mut45c.py`; do not edit the worktree while it runs). Then: wrap the lines over 120 characters (`BACK`, `_KEPT`, two in the tests), copy `atrio_asks.py` to `skills/atrio/tools/`, tests again, commit with `<scratch>/t32/45msg3.txt`, the private search, push, BOTH readers on the new head (the merge wants both there), record each. After the "end": the whole test run and the merge.
  - For the result: the area is wider by `atrio_log.py`, its test and its copy (the log lost a standing answer when its ask came back; `Ask.decided()`); one old test changed (the list of commands, now six); new tests seen red. **Only the first reader found:** the lost line in the log, the private write before the check for a change, the long answer that hid the end. **Only the second:** the refusals without a test, `closed` without a time, the template check opened too wide, the message that led around the fixed words, the sentence missing after a withdrawal. Not built: the shared function for `_judge_full` and the status page; a change by hand that is committed is seen by nobody (in the docs). For the Architect: the second reader proposes a line for `docs/trust.md`, part 1 (in its record).
- **From the CTO, 2026-12-27, for tonight (T-10):** the benchmark's Team Lead tells me "start" and "end" of timed runs. At "start" answer them as soon as no suite and no live test of mine runs. Between the two: build, read, run the tests of the place; no full suite, no live test, no merge. Standing still for long: tell the CTO. **START came at about 03:05 on 27 December and was answered: until the bench TL's "end" (1.5 to 3 hours) no full suite, no live test, no merge.** On the Linux machine the containers `task-...` and `~/trio-2-10` are theirs.
- **From the CTO, 2026-12-26, after T-29:** CEO-68 is answered (a suggested word that was taken over counts), so nobody needs to look at the panel's setting any more; T-43 changes `tools/final_word.py` once the Architect's design is in. CEO-69 is a yes: T-33 is free up to its merge. Order, newest word (the CTO, 2026-12-26, late), after T-44: **T-17, then T-45,** then what `next` gives; T-46 belongs to the extension's Team Lead.
- T-29 (8aa80402) is switched on nowhere: the key comes after T-43; what is open stands in its ticket.
- NOBODY begins T-13, T-14, T-15, T-16, T-19: they left 2.10 (TE-1.md).
- Old work, not begun again without a word from the CTO; each needs a ticket first:
  - The old tests' list: name every changed old test, run none (`<private>/team-engine/larger-a-answer-2.md`, the CTO's yes `atrio-20261223-1/cto/51`).
  - Short piece 73: failed twice (6fda6445, 7e2886a9); a half-done mend lies uncommitted in `.worktrees/atrio-20261223-1-short73`. The rule that was missing: one table for all fields that the page's script reads, empty values not skipped, no browser for the altered-plan comparison.
  - PR 14's merge run; PR 11 at f0d628ba0821d570c7d432ee1c85d5b77359194e (its text must be corrected); PR 16's review (df53066f5f8c91589f523300e9b2285e11531d27); PR 13; MergeFast's page; "Left for the backlog" of brief `atrio-20261222-6`; v2.8's final spend was never told.
  - Retro 3bbb7036c0779073c25aa8f32b2b9eea02da6cc5: only with the CEO's go, after one run from an installed copy.

## Waiting for
- From the CEO, through the CTO: the go for Retro.

## Decided, and where
- What 2.10 is and what left it: `board/decisions/2026-12-25-directive-use-2-10-first-complete-it-later.md`, `board/decisions/2026-12-25-directive-atrio-2-10.md`, `board/tasks/TE-1/TE-1.md`. ATRIO's own rules and releases need the CEO's second yes.
- T-1 to T-9, T-11, T-12, T-20 to T-22, T-24, T-25, T-27, T-29, T-31, T-32, T-39, T-44: built, heads and results in their tickets. T-9, T-21, T-31, T-39 and T-44 are accepted. T-8's live proof: `board/reviews/signing-words-2.10-linux-20261226-run2.md`; its limit is accepted, `T-8/cto/3`.
- Older lanes, contracts, minutes: `board/briefs/<brief>/lanes.md`. The ids of all messages handled before 2.10's words: this file at 339b9127.
- **Never pushed, for good:** every branch of the parked engine (There 0d3ecb9b, Never 505dc40b, Reply 44ea8c57 and 4c5d45ba, Owed 2298b6d1, Delivery 23a238a5; backup `<private>/team-engine/backup-20261224/`), request 1's older branches and records, GuardQuote28 (e68c2105), GuardGaps171 (8d5005af). No detail of a guard gap and no figure of the benchmark goes into anything pushed. Nothing starts on the engine, and none of its tests runs on Windows.
- **The bounds of the lab and the benchmark** (the CTO's and the bench TL's words): no lab run spends on the benchmark's key, only the CTO opens it, and no sign-in file is copied, moved or made. On the Linux machine only the folder of T-8's live run is ours; nobody lists, reads or starts anything else there. In the benchmark's repository I read only the one file named to me (`SIDE_C_NEEDS.md`). Nobody who builds, designs or reviews the engine sees a task or a result of the long test.
- The security program's settings are the CEO's alone: no role changes them, looks for a way round them, or asks an agent to.

## Known and written nowhere
- **How the tests run here:** with `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1` and `ATRIO_PUBLIC_CHECK=1`, in parts side by side: `-p tools.check_parts --part <i>/<n>` behind the profile's command. Twelve parts at once took 14 minutes on 2026-12-26 (20 cores, 9,354 passed, 57 skipped), ten took 28 while the machine was busy: twelve, in the background.
- **Worktrees:** 15 older ones stay, each with its reason in the list in `board/tasks/single/T-21.md`. `T-31` is merged; this window stood in it until 2026-12-26, so it goes with T-37, the next cleanup. No branch is deleted, the local `ceo-trio` ones neither, until the CTO says so. `t2-live`: the guard did not let me delete its probe, no other way is tried.
- `tools/atrio_tasks.py` runs from a worktree with `--project <main checkout>` behind the command, not before it.
- **Untracked files in the main checkout are not mine and are never committed as they are:** decision files (private: neither their names nor their numbers go anywhere), brief `atrio-20261222-24`, `docs/consults/atrio-20261222-20.md`, `merged.tar`, `.claude/settings.local.json.bak-*`.
- **Outside the repository, keep and never publish:** `<scratch>/step0` (UNTOUCHED), `<scratch>/atrio-t8-live-20261226` and `-run2`, `atrio-guardquote28-private/`, `gg171-*`, `gq28-*`, `atrio-linux-*`, `atrio-signing-v272-*`, `atrio-named-*`, `atrio-meeting-proof/`, `atrio-guard-live/`.
- The private-text list and the read token in the installation's folder are opened by no worker and no reader.
- Whether an agent was compacted: `tools/atrio_spend.py compacted <id>`.
- GitHub's API: only the merge tool asks it often; one call for a list of runs is fine.

## Lessons
- Write each new order into this file when it comes, not at the turn's end.
- Never put a write and the step that rests on it into one batch.
- No shell command here may start or merely name the Claude program without need, nor run the interpreter with `-`: the guard refuses the whole call, and nothing in it runs (twice on 2026-12-26).
- A search for a text inside another finds too much ("yes" in a long message): match whole texts or ids before a number is told.
- Read the branch's own public run before a reader starts: T-8's was red twice, unseen.
- A docs commit goes under the code, never on top: the merge tool wants the verdict at the last code commit.
- A new skip in a test needs its line in `tools/test_known_skips.py`; a worker is told so.
- Never cut or join a branch by a merge commit: the merge tool wants a straight line on `main`.
- Two branches that do not conflict in git can still break each other: run the later one's tests on top of the earlier one before a row of merges.
- While a merge run puts a commit on the newest base, do not push `main`, not even the board.
- A branch that may not go to GitHub is tested on Windows alone: run it on Linux first, and tell the CTO that price.
- After a second FAIL on one place: a stricter rule, not one more case.
- A private task's branch: neutral words from the first line on, in comments, test names, docs and commit messages; rewriting them later cost a round (T-39).
- A page about a rule says how the program judges, never what comes of single cases: that was untrue twice (T-39).
- Tell a reader in the brief: begin with the header itself, no code fence, no machine path; the recording program refused an answer for that (T-44).
- After a guard's refusal never the same end by another command, not even for a plain mistake.
- `[skip ci]` only on pushes that change `board/` alone. Name the head that a search or a reader read, always.
- After a hand-over work on at once: an idle window does not compact by itself.
- A worker's own list of what it did not build is where the holes are: of T-29's, one was a wrong yes. Read it against the ticket before any reader starts.
- A guard on shell habits blocks a command that holds an explicit `git add <file>` and later `grep -A<n>`, or a commit by path with a search behind it: keep staging and committing in a command of its own.
- GitHub's answer on a run is long: print its status and conclusion only.
- A command that the habit guard blocks has done nothing at all, its files are not written either: write anew before the next step.
- An agent idle over five minutes with a long window is not woken for more than a small rest.
