# TL state

Written only by the Team Lead at seat `tl`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-27, the CTO made T-48 and put it first; it is taken. Seat generation 4.

## In work
- **T-48** (`board/tasks/single/T-48.md`, a bug, 1 x 1, not risky, one short reading): first of all, since `main` is red and no merge goes through without it. The page stays, the test changes. Worktree `.worktrees/T-48`, branch `issue/T-48` from 0cd76c1b, only `skills/atrio/test_words_210.py`. Then T-43, then T-17, then T-33 (`docs/adopting.md` is free after T-17).
- **T-17** (`board/tasks/TE-1/T-17.md`): the program is on `main` at bda62271, the command since 1cdecfe4 (the CEO's window). It waits only for the CEO's one use on the phone; nobody asks the CEO for it but the CTO. To do whatever comes first, after T-43: `take T-17`, a docs-only branch that takes the sentence "is not in yet" out of `docs/status.md` and "nothing built" of T-43 out of `docs/INDEX.md`, the merge, `wait` again or `built`.
- **T-43** (`board/tasks/TE-1/T-43.md`, 1 x 1, risky, two readers; design `docs/consults/T-43.md`) is built on `issue/T-43`; its last code commit 81df2d3e passed both readers (`a40e0e02a943ecdfd`: FAIL at 515b4b22, then PASS; `a4c9fc06422ced478`: PASS-WITH-MINORS), all recorded; on top one docs commit, the branch's head on GitHub. The whole run is green (9,874 passed, 57 skipped). **The merge of 4f0971b4 was refused: `main` itself is red since 1cdecfe4** (a page of the CEO's window against `skills/atrio/test_words_210.py`; all in the ticket, "What stops the merge"). T-48 is the repair; T-43 waits for it. Then: `take T-43`, merge 4f0971b4 anew with `--brief T-43 --on-github`, the result (ready in `<scratch>/t32/res43.py`, run it after the merge; put the merge's minutes in), `built`, the worktree, one line to the CTO. Only the first found: the terminal tap without a test, an untried sentence on the panel, a conclusion beyond the count. Only the second: the facts page was silent on the time of a terminal tap (counted since: 2 taps and 116 typed prompts, none with `sentAtMs`). The result says to the CEO that the three marks count by the Architect's decision, wider than the words of CEO-68, and that the standard's "No approval by one button" still stands.
  - For the result, old tests in `tools/test_final_word.py`: *changed:* `test_each_mark_of_a_message_not_typed` (now two: the word counts and the record says so; a link is refused), `test_a_mark_that_says_typed_passes`, `test_no_refusal_of_a_private_summary_prints_a_word_of_it` (a link in place of `mayNotBeTyped`), `test_an_answer_that_was_not_typed_counts_and_says_so` and the meeting's (their setting is gone). *Out, with the setting they asked for:* `test_the_panel_without_the_setting_cannot_tell`, `test_the_terminal_names_a_suggestion_and_needs_no_setting`, `test_a_message_that_waited_in_the_terminal_cannot_tell`, `test_a_queued_message_is_typed_only_when_its_own_mark_says_so`, `test_in_the_meeting_its_own_folders_setting_counts`; in their place `test_no_setting_is_asked_for` and three more. Those for another session, an agent, no mark, a click and another author are untouched.
  - The result brings the window's lines of T-29 up to date: `final_word_from`, `tools/final_word.py` on the list `risky`, the CTO's page, the row in section 7; no `promptSuggestionEnabled`, no look at the panel. After it in the queue: T-33.
- **The timed runs are over** (END from the bench TL and the CTO, 04:50 on 27 December): suites, live tests and merges are free.  On the Linux machine the containers `task-...` and `~/trio-2-10` are the bench's.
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
- T-1 to T-9, T-11, T-12, T-20 to T-22, T-24, T-25, T-27, T-29, T-31, T-32, T-39, T-44, T-45: built, heads and results in their tickets. T-9, T-21, T-31, T-39, T-44 and T-45 are accepted. T-8's live proof: `board/reviews/signing-words-2.10-linux-20261226-run2.md`; its limit is accepted, `T-8/cto/3`.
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
- The merge tool wants the verdict at the last commit that changes code: a docs commit may lie on top, but a verdict on its head is not read.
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
- A commit with `[skip ci]` that changes a page or a skill can turn `main` red unseen: after a window of the CEO's run `skills/atrio/test_words_210.py` on `main`.
- An agent idle over five minutes with a long window is not woken for more than a small rest.
