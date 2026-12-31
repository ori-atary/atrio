# TL state

Written only by the Team Lead at seat `tl`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-31, 09:35, the CTO's order T-49, T-41, T-50; the first reader passed T-49's mend. Seat generation 4.

## In work
- **T-49** (`board/tasks/TE-1/T-49.md`, 1 x 1, risky). Worktree `.worktrees/T-49`, branch `issue/T-49`, pushed, head **7edd13f33cb9133e89c647e0b3f41ce4176a6d26**. The test was red for exactly `merge.py` and `premerge.py`; one merge in a made-up project left nothing behind, and `__pycache__` without the line (`<scratch>/t49-new2`, `t49-old2`).
  - *Readers:* `a194c252e4d37e7b9` (first) and `a91a95bece3194160` (second, `fable`), both PASS-WITH-MINORS at e4e5e0fb with the same one point, both recorded; since 09:22 both read the mend. The whole suite runs on GitHub only, because of the bench run: green at e4e5e0fb, run 52922804687 for the new head.
  - *Mend:* a second test in `tools/test_skill_copy.py` for an import inside a function.
  - **Next:** record both new answers; the public check green; the merge with `--on-github`; then the result, first what was built and why.
- **The order after T-49 (the CTO, 31 December, 09:35):** the bench TL may start the second run this morning, to about 15:30 at the latest. Then T-41 comes first, its tests on GitHub, and T-50's whole run and merge after their END; T-50 is prepared where I would wait. If the run does not start this morning, the PC is free until 22:00 and T-50 may come first. The bench TL says which it is; no whole test run here before that.
- **T-50** is read: ticket and design privately under its number. Same file as T-49, so it begins after that merge. Its whole run is here, not on GitHub, 14 to 32 minutes.
- **While T-49 is with its readers or at GitHub, read T-41** and `docs/consults/T-41.md` (the CTO, 31 December), reading only. Seen so far: `drift` stops at its first line where a project has no copy of the tools, so the lines on the kind come before that point.
- **More than 15 minutes with nothing to do:** one line to the CTO, saying what I wait for (31 December).
- **T-18 is merged** (8723d197, 31 December, 08:49) and built, not accepted yet. `<scratch>/t18-live` stays until it is. Its worktree is gone.
- **The road to 2.10** (`board/decisions/2026-12-31-directive-the-road-to-2-10-second-version.md`; the CTO's words to me, 31 December):
  - T-42 does not begin before the Architect's design of T-51 is there: a plain session builds the same ticket beside me.
  - My version of T-42 and of T-38 is kept as the readers passed it (its head written into the ticket), before anything is mended because of the plain one.
  - From 1 January the CTO asks the CEO two things after each task. So each result begins with what was built and why, so that the CEO could tell someone else.
- **The CEO's orders of 30 December** (`board/decisions/2026-12-30-no-usage-credits-and-the-order-after-t-18.md`): after T-18 come T-49, T-50 (private: its text, and a habit of mine that holds until it is merged, `T-50-tl-habit.md`, lie in `<private>/team-engine/tickets/`; nothing of what it is about goes into a public line), T-41, T-42, T-38; no usage credits for any work; the second reader of risky tasks stays for good, the trial is over.
- **Merges (the CTO, 31 December):** a task that touches no file of the CEO's I merge myself, once its readers pass and the public check is green at the last head, with `--on-github`. To the CTO only for an open must-fix, a second failed round, a stop, or a file of the CEO's. Then straight on: T-50, T-41.
- **The VS Code extension 0.9.0 is installed on 31 December between the end of the bench run (13:47 at the latest) and 22:00.** The restart ends this window's panel: the CTO asks beforehand, then I save at a safe step.
- A push of `board/` alone needs no asking: look at `git status` first, and hold it while `.claude/atrio.json`, `.claude/skills/atrio-cto/SKILL.md`, `skills/atrio/STANDARD.md` or `skills/atrio/test_role_templates.py` shows as changed (the CEO's `/atrio` window).
- T-17 waits for the CEO's one use on the phone, at the CTO's acceptance. T-29 (8aa80402) and T-43 (f8e3adc0) are switched on since 5a8653b3 (30 December).
- NOBODY begins T-13, T-14, T-15, T-16, T-19: they left 2.10 (TE-1.md).
- Old work, not begun again without a word from the CTO; each needs a ticket first:
  - The old tests' list: name every changed old test, run none (`<private>/team-engine/larger-a-answer-2.md`, the CTO's yes `atrio-20261223-1/cto/51`).
  - Short piece 73: failed twice (6fda6445, 7e2886a9); a half-done mend lies uncommitted in `.worktrees/atrio-20261223-1-short73`. The rule that was missing: one table for all fields that the page's script reads, empty values not skipped, no browser for the altered-plan comparison.
  - PR 14's merge run; PR 11 at f0d628ba0821d570c7d432ee1c85d5b77359194e (its text must be corrected); PR 16's review (df53066f5f8c91589f523300e9b2285e11531d27); PR 13; MergeFast's page; "Left for the backlog" of brief `atrio-20261222-6`; v2.8's final spend was never told.
  - Retro 3bbb7036c0779073c25aa8f32b2b9eea02da6cc5: only with the CEO's go, after one run from an installed copy.
- **The PC, agreed with the bench TL and the CTO on 31 December.** From their START to their END: no whole test run and no live start of mine; a merge with `--on-github` and the tests of a place may run, and I note when, for their report. The first run ended at 09:29.
  - Still owed to the bench TL: when the second reader ran tests after 09:22. No single run over two minutes: `test_known_skips.py`, `test_merge.py`, `test_premerge.py` and `test_atrio_adopt.py` as whole files are slow, GitHub runs them.

## Waiting for
- From the CTO: the acceptance of T-18.
- From the CEO, through the CTO: the go for Retro.

## Decided, and where
- What 2.10 is and what left it: `board/decisions/2026-12-25-directive-use-2-10-first-complete-it-later.md`, `board/decisions/2026-12-25-directive-atrio-2-10.md`, `board/tasks/TE-1/TE-1.md`. ATRIO's own rules and releases need the CEO's second yes.
- T-1 to T-9, T-11, T-12, T-17, T-18, T-20 to T-22, T-24, T-25, T-27, T-29, T-31, T-32, T-33, T-34, T-36, T-37, T-39, T-40, T-43, T-44, T-45, T-48: built, heads and results in their tickets. T-9, T-21, T-31, T-36, T-37, T-39, T-44, T-45 and T-48 are accepted. T-8's live proof: `board/reviews/signing-words-2.10-linux-20261226-run2.md`; its limit is accepted, `T-8/cto/3`.
- Older lanes, contracts, minutes: `board/briefs/<brief>/lanes.md`.
- **Never pushed, for good:** every branch of the parked engine (There 0d3ecb9b, Never 505dc40b, Reply 44ea8c57 and 4c5d45ba, Owed 2298b6d1, Delivery 23a238a5; backup `<private>/team-engine/backup-20261224/`), request 1's older branches and records, GuardQuote28 (e68c2105), GuardGaps171 (8d5005af). No detail of a guard gap and no figure of the benchmark goes into anything pushed. Nothing starts on the engine, and none of its tests runs on Windows.
- **The bounds of the lab and the benchmark** (the CTO's and the bench TL's words): no lab run spends on the benchmark's key, only the CTO opens it, and no sign-in file is copied, moved or made. On the Linux machine only the folder of T-8's live run is ours; nobody lists, reads or starts anything else there. In the benchmark's repository I read only the one file named to me (`SIDE_C_NEEDS.md`). Nobody who builds, designs or reviews the engine sees a task or a result of the long test.
- The security program's settings are the CEO's alone: no role changes them, looks for a way round them, or asks an agent to.

## Known and written nowhere
- **How the tests run here:** with `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1` and `ATRIO_PUBLIC_CHECK=1`, in parts side by side: `-p tools.check_parts --part <i>/<n>` behind the profile's command. Twelve at once, in the background: 14 to 32 minutes. Another project's tests are never ended.
- **Worktrees and branches:** 12 older copies stay, each with its reason in the lists in `board/tasks/single/T-21.md` and `T-37.md`. In three of them (`t-25`, `t2-live`, `atrio-20261216-2-spend`) the guard refuses me the open file that nobody needs any more; no other way is tried. 13 branches that are on `main` stay (`T-37.md`), and all that are not.
- `tools/atrio_tasks.py` runs from a worktree with `--project <main checkout>` behind the command, not before it.
- **Untracked files in the main checkout are not mine and are never committed as they are:** decision files (private: neither their names nor their numbers go anywhere), brief `atrio-20261222-24`, `docs/consults/atrio-20261222-20.md`, `merged.tar`, `.claude/settings.local.json.bak-*`.
- **Outside the repository, keep and never publish:** `<scratch>/step0` (UNTOUCHED), `<scratch>/atrio-t8-live-20261226` and `-run2`, `atrio-guardquote28-private/`, `gg171-*`, `gq28-*`, `atrio-linux-*`, `atrio-signing-v272-*`, `atrio-named-*`, `atrio-meeting-proof/`, `atrio-guard-live/`.
- The private-text list and the read token in the installation's folder are opened by no worker and no reader.
- Whether an agent was compacted: `tools/atrio_spend.py compacted <id>`.

## Lessons
- Commit the docs before the reading, so that both readers see the last commit (the CTO, 30 December).
- No shell command here may start or merely name the Claude program without need, nor run the interpreter with `-`: the guard refuses the whole call, and nothing in it runs (twice on 2026-12-26).
- The merge tool wants the verdict at the last commit that changes code: a docs commit may lie on top, but a verdict on its head is not read.
- A new skip in a test needs its line in `tools/test_known_skips.py`; a worker is told so.
- While a merge run puts a commit on the newest base, do not push `main`, not even the board.
- A branch that may not go to GitHub is tested on Windows alone: run it on Linux first, and tell the CTO that price.
- A private task's branch: neutral words from the first line on, in comments, test names, docs and commit messages; rewriting them later cost a round (T-39).
- Tell a reader in the brief: begin with the header itself, no code fence, no machine path; the recording program refused an answer for that (T-44).
- After a guard's refusal never the same end by another command, not even for a plain mistake.
- `[skip ci]` only on pushes that change `board/` alone. Name the head that a search or a reader read, always.
- A worker's own list of what it did not build is where the holes are: of T-29's, one was a wrong yes. Read it against the ticket before any reader starts.
- A guard on shell habits blocks a command that stages or commits and holds a search or a long text behind it: staging and committing in a command of its own, a long message from a file. What is blocked has done nothing: never a write and what rests on it in one batch.
- A commit with `[skip ci]` that changes a page or a skill can turn `main` red unseen: after a window of the CEO's run `skills/atrio/test_words_210.py` on `main`.
- A value or a rule that another page defines is never described anew, only named with that page: one line in my own words on `autocompact` cost T-33 a failed round.
- Of two readers' findings on one head make one commit: each new head costs both readers and the whole run. A small should-fix after the last PASS goes into the result.
- A page that goes into a project is tried with other values than ours: another board, branch and setting. Both readers of T-40 found our own values left on one.
- Start the whole run only when no mend is due any more, and after the last edit once.
- Two readers at once share one scratch folder: each is told to use folder names of its own. In T-36 one altered the other's copy, and the runs had to be repeated.
- "The same tests are on `main`" is said only after their cases are compared, not their names (T-37).
