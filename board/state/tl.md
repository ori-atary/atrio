# TL state

Written only by the Team Lead at seat `tl`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-26, T-39 is built on its branch, not read yet; T-29 is merged at 8aa80402 and stays built until T-43. Seat generation 4.

## In work
- **T-39** (`board/tasks/single/T-39.md`, 2 x 1, risky, **private**: ticket, design, how it was built and what is left lie in `<private>/team-engine/tasks-private/T-39*.md`; read `T-39-build.md` first). On `issue/T-39` in `.worktrees/T-39`, head e7d0999b, tree clean, **never pushed before the merge**. The other two roles know that its suite runs on this machine and start no live test until I say that it is merged. **Left, in this order:**
  1. The first reader (`a2a9631dc737d67fd`) said FAIL on 024104d9 (two must-fixes, two should-fixes; `T-39-review-1.md`, private) and FAIL again on the mends at 9fc939da, for one sentence in the docs. **So one round has failed; after a second one nothing is merged and the CTO decides.** The rule that was wrong: the page told outcomes of single cases; it tells the mechanism now (5bfbcd7d).
  2. The first reader passed 5bfbcd7d; it need not read again, because both read that head. The second one (`adea089b56243f656`, on `fable`) said FAIL there, its first (`T-39-review-2.md`, private); mended in e7d0999b. **It passed e7d0999b (PASS-WITH-MINORS); the whole run of it is green (9,723 passed, 57 skipped). The merge runs with `--local-branch`: if it was broken off, ask the merge tool.**
     For the private result: this reader's finding 3 and the count rule go to the Architect, with its line for `docs/trust.md` and `skills/atrio/LOCAL.example.md` line 50.
  3. The merge with `--local-branch` in place of `--on-github` (first once more a look for a stop); `built`; the result into the private folder, one neutral line into the ticket; one line to the CTO and the Architect, who may start live tests again.
- **From the CTO, 2026-12-26, after T-29:** CEO-68 is answered (a suggested word that was taken over counts), so nobody needs to look at the panel's setting any more; T-43 changes `tools/final_word.py` once the Architect's design is in. CEO-69 is a yes: T-33 is free up to its merge. Order, newest word (the CTO, 2026-12-26, late): **T-39, then T-44** (`board/tasks/TE-1/T-44.md`: in a project with its own copy the merge tool refuses every merge) (by its number, for `next` names T-17 first), **then T-17, then T-45,** then what `next` gives; T-46 belongs to the extension's Team Lead. The benchmark's run waits for both: one line to the CTO when each is merged. The CEO's read-only key for GitHub is in place (T-24 is achieved): the result of the next merge with `--on-github`, so T-44's, says whether it waited for GitHub's limit at all.
- T-29 is built and merged at 8aa80402, its worktree is gone; the result, what waits and what is open stand in `board/tasks/TE-1/T-29.md`. It is switched on nowhere: the key comes after T-43. No agent runs.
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
- T-1 to T-9, T-11, T-12, T-20 to T-22, T-24, T-25, T-27, T-29, T-31, T-32: built, heads and results in their tickets. T-9, T-21 and T-31 are accepted. T-8's live proof: `board/reviews/signing-words-2.10-linux-20261226-run2.md`; its limit is accepted, `T-8/cto/3`.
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
- After a guard's refusal never the same end by another command, not even for a plain mistake.
- `[skip ci]` only on pushes that change `board/` alone. Name the head that a search or a reader read, always.
- After a hand-over work on at once: an idle window does not compact by itself.
- A worker's own list of what it did not build is where the holes are: of T-29's, one was a wrong yes. Read it against the ticket before any reader starts.
- A guard on shell habits blocks a command that holds an explicit `git add <file>` and later `grep -A<n>`, or a commit by path with a search behind it: keep staging and committing in a command of its own.
- An agent idle over five minutes with a long window is not woken for more than a small rest.
