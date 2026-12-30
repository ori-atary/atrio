# TL state

Written only by the Team Lead at seat `tl`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-31, 00:30, booted after a compaction; the CTO's second wait for T-18 and the agreement with the bench TL about the PC. Seat generation 4.

## In work
- The CEO's window changed `STANDARD.md`, the CTO's page, `.claude/atrio.json` and `test_role_templates.py` (5a8653b3): none is T-18's, but the joined tree needs its tests. Before anyone restarts VS Code, when T-18 is in and all roles have saved: tell the CTO, who gives the moment.
- **T-18** (`board/tasks/TE-1/T-18.md`, 2 x 2, risky, design `docs/consults/T-18.md`). Worktree `.worktrees/T-18`, branch `issue/T-18` from 8cf77fbc, pushed, last head **852f6a61e0219f0127caddd305477f5979d54859**. No edit to it any more: a new head costs both readers and the whole run.
  - *Done:* built and mended (two workers, then me). One failed round, at 583dbefa. Both readers pass 852f6a61 (`a5d864e9ecea118bc` PASS, `ac0af5e99feaff462` PASS-WITH-MINORS), all recorded. Whole run at that head on Windows green: 9930 passed, 12 skipped.
  - *The live proof is achieved:* setup, three boots, and one task to the merge, all in `<scratch>/t18-live` (keep it until T-18 is merged and accepted; its streams lie in `out/`). The outside is as before, the gauge's copy taken away. The result stands in the ticket under `## Result`; still missing there: the merge, the minutes.
  - **Next:** wait for two things (the CTO, 31 December): the CEO's go, and the public check of 852f6a61 green (run 52823358846, queued since 30 December 19:27 UTC; GitHub Actions has delays). Do not push again to restart it, unless it is lost when GitHub is back. Then the ticket read once more, the merge tool from the main checkout (`--on-github`), the ticket's last lines, `built T-18 --went <c>x<e>`, this file, one line to the CTO. The merge may go on during a run of the bench TL's.
- **The CEO's orders of 30 December** (`board/decisions/2026-12-30-no-usage-credits-and-the-order-after-t-18.md`): after T-18 come T-49, T-50 (private: its text, and a habit of mine that holds until it is merged, `T-50-tl-habit.md`, lie in `<private>/team-engine/tickets/`; nothing of what it is about goes into a public line), T-41, T-42, T-38; no usage credits for any work; the second reader of risky tasks stays for good, the trial is over.
- **From now until T-18 is merged no project is set up from this checkout** (T-34).
- **The CTO's order, 27 December:** no merge without the CTO's word. A push of `board/` alone needs no asking: look at `git status` first, and hold it while `.claude/atrio.json`, `.claude/skills/atrio-cto/SKILL.md`, `skills/atrio/STANDARD.md` or `skills/atrio/test_role_templates.py` shows as changed (the CEO's `/atrio` window).
- T-46 is passed over: not full, and the extension's.
- T-17 waits for the CEO's one use on the phone, at the CTO's acceptance. T-29 (8aa80402) and T-43 (f8e3adc0) are switched on since 5a8653b3 (30 December).
- NOBODY begins T-13, T-14, T-15, T-16, T-19: they left 2.10 (TE-1.md).
- Old work, not begun again without a word from the CTO; each needs a ticket first:
  - The old tests' list: name every changed old test, run none (`<private>/team-engine/larger-a-answer-2.md`, the CTO's yes `atrio-20261223-1/cto/51`).
  - Short piece 73: failed twice (6fda6445, 7e2886a9); a half-done mend lies uncommitted in `.worktrees/atrio-20261223-1-short73`. The rule that was missing: one table for all fields that the page's script reads, empty values not skipped, no browser for the altered-plan comparison.
  - PR 14's merge run; PR 11 at f0d628ba0821d570c7d432ee1c85d5b77359194e (its text must be corrected); PR 16's review (df53066f5f8c91589f523300e9b2285e11531d27); PR 13; MergeFast's page; "Left for the backlog" of brief `atrio-20261222-6`; v2.8's final spend was never told.
  - Retro 3bbb7036c0779073c25aa8f32b2b9eea02da6cc5: only with the CEO's go, after one run from an installed copy.

- **The PC, agreed with the bench TL on 31 December.** Before a run of theirs they send START and wait for my "the PC is free"; at its end END. Between the two: no whole test run and no live start of mine; a merge with `--on-github` and small tests on one core for a few minutes may run, and I note when, for their report. The PC is free of me since 31 December, 00:28.
- **T-49, prepared by reading only (allowed by the CTO); it begins after T-18.** Ticket and design (`docs/consults/T-18.md`, last part) hold against T-18's head. The line goes into both copies, in `merge.py` between `import unicodedata` and the `sys.path.insert` before `import atrio_paths`, in `premerge.py` between `import warnings` and the same before `import merge`. The ticket's "not checked": `merge_github.py` has no start of its own and is not delivered, so `merge.py`'s line covers it. The test belongs in `tools/test_skill_copy.py`.

## Waiting for
- From the CTO: the CEO's go for both `SKILL.md` files at 852f6a61. From GitHub: the public check of that head.
- From the CEO, through the CTO: the go for Retro.

## Decided, and where
- What 2.10 is and what left it: `board/decisions/2026-12-25-directive-use-2-10-first-complete-it-later.md`, `board/decisions/2026-12-25-directive-atrio-2-10.md`, `board/tasks/TE-1/TE-1.md`. ATRIO's own rules and releases need the CEO's second yes.
- T-1 to T-9, T-11, T-12, T-17, T-20 to T-22, T-24, T-25, T-27, T-29, T-31, T-32, T-33, T-34, T-36, T-37, T-39, T-40, T-43, T-44, T-45, T-48: built, heads and results in their tickets. T-9, T-21, T-31, T-36, T-37, T-39, T-44, T-45 and T-48 are accepted. T-8's live proof: `board/reviews/signing-words-2.10-linux-20261226-run2.md`; its limit is accepted, `T-8/cto/3`.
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
