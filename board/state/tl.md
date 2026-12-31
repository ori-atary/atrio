# TL state

Written only by the Team Lead at seat `tl`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-31, T-41 at 2b1cc3a5: the first reader PASS, the fresh second one FAIL (its first, so no failed round), both recorded; the mends lie in the worktree, not committed. Seat generation 4.

## In work
- **T-41** (`board/tasks/TE-1/T-41.md`, 2 x 2, risky, design `docs/consults/T-41.md` to its last part). Worktree `.worktrees/T-41`, branch `issue/T-41`, pushed head **2b1cc3a51f3f50def33c3f35ce4ebf92881c3025** (its public check: read it before relying on it). No worker any more: I mend myself.
  - *The readings:* at a2f36d79 and at 4c8a460f both FAIL (one failed round, the first); at 2b1cc3a5 the first reader `af1c5ac15f9044a07` PASS (8defd07e), the fresh second `a1e3897be4fcd3248` FAIL with three must-fixes (6031f9e5). The one of 4c8a460f that was compacted while reading (`a12f251f7a6ccd193`) reads no more. Two places in `docs/architecture.md` are the Architect's after the merge.
  - When T-41 is merged: one line to the Architect, who then writes two more places in `docs/architecture.md`.
  - **Now, in the worktree, not committed:** the three mends, by the CTO's ruling in the ticket (c21e0cde, it goes before the design): `own` shows no value and no word of a hook's command, only names, numbers and places; the reader of a header's hooks and the search for a program's name are gone; the merge tool's reasons by key and entry; point 3 held against the setup's check by a test; `copy --replace` with a damaged record names a way that works. Files: `atrio_adopt.py`, `test_atrio_adopt.py`, `docs/adopting-existing-roles.md`; `SKILL.md` is untouched. A run takes each new check out once (`<scratch>/t41-tl/mutate2.py`): a line GREEN after number 0 needs a test, or the check goes. **Then:** the place's tests in five parts and `-m real_checkout`, commit with a neutral message, private search, push, one line to the CTO, both readers on the mends (tell both of the ruling in the ticket), record each. About agents in sub-folders nothing more is written in public (the CTO). Both passed and the public check green: the exact head to the CTO; **then the CEO's go for `skills/atrio/SKILL.md` at the exact head, through the CTO**, with `wait T-41`, and T-50 is taken; after the go the merge. Into the result: the second reader's line for `docs/trust.md` (a secret in a test has a slash, a plus, an equals sign); the test that failed once by chance, cause not proven; what each reader found that the other did not.
- **T-18 and T-49** are achieved (`## Acceptance` in each ticket). `<scratch>/t18-live/lantern`, a real 2.10 setup, stays until T-41 is merged: `drift` and `own` were tried on it at 2b1cc3a5 (kind and words right, nothing in the way, no file changed; run from an unpacked copy, so "(unknown)" and other gauge paths show) and are tried again at the last head. Then all of `t18-live` goes.
- **The order (the CTO, 31 December):** the bench TL's run ended at 13:55, so T-50's whole run may go here as soon as T-50 is taken.
- **T-50** is read: ticket and design privately under its number. Its whole run is here, not on GitHub, 14 to 32 minutes. The program lets a seat have one task in work, so it is taken when T-41 is built or has a line `waits:` (for the CEO's go); until then it is only prepared (`T-50-prep.md` beside its ticket).
- **More than 15 minutes with nothing to do:** one line to the CTO, saying what I wait for (31 December).
- **The road to 2.10** (`board/decisions/2026-12-31-directive-the-road-to-2-10-second-version.md`; the CTO's words to me, 31 December):
  - T-42 does not begin before the Architect's design of T-51 is there: a plain session builds the same ticket beside me.
  - My version of T-42 and of T-38 is kept as the readers passed it (its head written into the ticket), before anything is mended because of the plain one.
  - Each result begins with what was built and why, so that the CEO could tell someone else: from 1 January the CTO asks for that after each task.
- **The CEO's orders of 30 December** (`board/decisions/2026-12-30-no-usage-credits-and-the-order-after-t-18.md`): T-42 and T-38 come after T-41 and T-50; no usage credits for any work, at the plan's limit stop at a commit and tell the CTO; the second reader of risky tasks stays for good. T-50 is private: its text, and a habit of mine that holds until it is merged (`T-50-tl-habit.md`), lie in `<private>/team-engine/tickets/`; nothing of what it is about goes into a public line.
- **Merges (the CTO, 31 December):** a task that touches no file of the CEO's I merge myself, once its readers pass and the public check is green at the last head, with `--on-github`. To the CTO only for an open must-fix, a second failed round, a stop, or a file of the CEO's.
- **The VS Code extension 0.9.0 is installed on 31 December before 22:00.** The restart ends this window's panel. It comes when both readers have passed T-41 and the public check is green: I send the CTO the exact head, who asks the CEO for the go and names the moment. A FAIL: one line to the CTO, and the restart waits for the next safe step. Until it is over T-50 may be taken, with each step committed and no worker or reader for it.
- A push of `board/` alone needs no asking: look at `git status` first, and hold it while `.claude/atrio.json`, `.claude/skills/atrio-cto/SKILL.md`, `skills/atrio/STANDARD.md` or `skills/atrio/test_role_templates.py` shows as changed (the CEO's `/atrio` window).
- T-17 waits for the CEO's one use on the phone, at the CTO's acceptance.
- NOBODY begins T-13, T-14, T-15, T-16, T-19: they left 2.10 (TE-1.md).
- Old work, not begun again without a word from the CTO; each needs a ticket first:
  - The old tests' list: name every changed old test, run none (`<private>/team-engine/larger-a-answer-2.md`, the CTO's yes `atrio-20261223-1/cto/51`).
  - Short piece 73: failed twice (6fda6445, 7e2886a9); a half-done mend lies uncommitted in `.worktrees/atrio-20261223-1-short73`. What was missing: one table for all fields that the page's script reads, empty values not skipped.
  - PR 14's merge run; PR 11 at f0d628ba0821d570c7d432ee1c85d5b77359194e (its text must be corrected); PR 16's review (df53066f5f8c91589f523300e9b2285e11531d27); PR 13; MergeFast's page; "Left for the backlog" of brief `atrio-20261222-6`; v2.8's final spend was never told.
  - Retro 3bbb7036c0779073c25aa8f32b2b9eea02da6cc5: only with the CEO's go, after one run from an installed copy.
- **The PC is free since 13:55 on 31 December** (the bench TL's END): whole test runs and live starts may go again, live ones announced to the CTO as always. The worker knows it.
  - The list of test times is with the bench TL (`<scratch>/bench-times-run2-0932-1355.txt`). `<scratch>/one-test/run.sh` is not needed any more, and the readers' text says so.

## Waiting for
- From the CEO, through the CTO: the go for Retro.

## Decided, and where
- What 2.10 is and what left it: `board/decisions/2026-12-25-directive-use-2-10-first-complete-it-later.md`, `board/decisions/2026-12-25-directive-atrio-2-10.md`, `board/tasks/TE-1/TE-1.md`. ATRIO's own rules and releases need the CEO's second yes.
- T-1 to T-9, T-11, T-12, T-17, T-18, T-20 to T-22, T-24, T-25, T-27, T-29, T-31, T-32, T-33, T-34, T-36, T-37, T-39, T-40, T-43, T-44, T-45, T-48, T-49: built, heads and results in their tickets. T-9, T-18, T-21, T-31, T-36, T-37, T-39, T-44, T-45, T-48 and T-49 are accepted. T-8's live proof: `board/reviews/signing-words-2.10-linux-20261226-run2.md`; its limit is accepted, `T-8/cto/3`.
- **Never pushed, for good:** every branch of the parked engine (There 0d3ecb9b, Never 505dc40b, Reply 44ea8c57 and 4c5d45ba, Owed 2298b6d1, Delivery 23a238a5; backup `<private>/team-engine/backup-20261224/`), request 1's older branches and records, GuardQuote28 (e68c2105), GuardGaps171 (8d5005af). No detail of a guard gap and no figure of the benchmark goes into anything pushed. Nothing starts on the engine.
- **The bounds of the lab and the benchmark** (the CTO's and the bench TL's words): no lab run spends on the benchmark's key, only the CTO opens it, and no sign-in file is copied, moved or made. On the Linux machine only the folder of T-8's live run is ours; nobody lists, reads or starts anything else there. In the benchmark's repository I read only the one file named to me (`SIDE_C_NEEDS.md`). Nobody who builds, designs or reviews the engine sees a task or a result of the long test.
- The security program's settings are the CEO's alone: no role changes them.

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
- Leave a worktree (`cd`) before it is removed: the next call is refused otherwise, and nothing in it runs.
- GitHub's list of one run can be some minutes old: before a merge ask for its jobs.
- A new skip in a test needs its line in `tools/test_known_skips.py`; a worker is told so.
- While a merge runs, nobody pushes `main`: a board push costs a minute, a push outside `board/` the whole run. The Architect asks first since 31 December; tell the CTO when a merge starts.
- A branch that may not go to GitHub is tested on Windows alone: run it on Linux first, and tell the CTO that price.
- A private task's branch: neutral words from the first line on, in comments, test names, docs and commit messages; rewriting them later cost a round (T-39).
- Tell a reader in the brief: begin with the header itself, no code fence, no machine path; the recording program refused an answer for that (T-44).
- After a guard's refusal never the same end by another command.
- `[skip ci]` only on pushes that change `board/` alone. Name the head that a search or a reader read, always.
- A worker's own list of what it did not build is where the holes are: of T-29's, one was a wrong yes. Read it against the ticket before any reader starts.
- A guard on shell habits blocks a command that stages or commits and holds a search or a long text behind it: staging and committing in a command of its own, a long message from a file. What is blocked has done nothing: never a write and what rests on it in one batch.
- A commit with `[skip ci]` that changes a page or a skill can turn `main` red unseen: after a window of the CEO's run `skills/atrio/test_words_210.py` on `main`.
- A value or a rule that another page defines is never described anew, only named with that page (T-33).
- Of two readers' findings on one head make one commit: each new head costs both readers and the whole run. A small should-fix after the last PASS goes into the result.
- A page that goes into a project is tried with other values than ours: another board, branch and setting (T-40).
- Start the whole run only when no mend is due any more, and after the last edit once.
- Two readers at once share one scratch folder: each is told to use folder names of its own (T-36).
- "The same tests are on `main`" is said only after their cases are compared, not their names (T-37).
