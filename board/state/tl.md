# TL state

Written only by the Team Lead at seat `tl`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-01, 02:16, the plain session's version of T-42 is done and kept; our worker still builds; T-50 waits for T-67. Seat generation 4.

## In work
- **T-42** (`board/tasks/TE-1/T-42.md`, design `docs/consults/T-42.md`), taken at 01:35. Worktree `.worktrees/T-42`, branch `issue/T-42`, from 2197ba2d06ec4e6b2d8005a5a708c9ef729466ee, not pushed yet.
  - The worker `a8b1167f0a98e98fc` builds the whole of it (brief `<scratch>/t42-worker.md`), since it is too large for my window and changes both `SKILL.md`, which are the CEO's.
  - **The plain session** (`docs/consults/T-51.md`, `<private>/team-engine/plain/T-42/start.md`) is done: 01:42 to 02:15, it counts, its change is kept (`plain.patch` there). I read nothing of it before both readers have passed ours. Then step 6: `pair`, and a fresh comparing reader.
  - **Next, when the worker reports:** hold it against the ticket and its own list of what it did not build; my own tests; `tools/premerge.py private`; push; both readers at once (the second on `fable`), the mends of both in one commit by a fresh, narrow agent. The go of the CEO for both `SKILL.md` only after the mends that the comparison brings. The live try, once, capped, one line to the CTO first.
  - In its live try `/atrio`'s new first step (T-41) is seen too; until then T-41 stays `built`. After T-42 comes T-66.
- **T-50 is off my seat** (the CTO, 01:40): `planned`, needs T-67, whose first real try its merge is. Private; `<private>/team-engine/tickets/`, `T-50-result.md` with three marks `@@` to fill. **Keep:** worktree `.worktrees/T-50`, branch `issue/T-50`, **local only, never pushed**, head **cb8766588167c35f09ff0413380fb0b72395fded**, both readers' PASS (f71c94f3, 7924559c), the whole run green there (10,019 passed, 12 skipped). Its merge took more than 90 minutes in one process; I ended it at 01:39, nothing was pushed. The next merge run says that it clears a dead run's folder: that one is mine, and right.
- **T-67** (the suite in parts) is the second Team Lead's first task. Mine only if T-42 truly waits for something not in my hands: `wait` it with that reason first. One seat has one task in work; no second worker beside it.
- **A second Team Lead, `tl-second`, may open tonight** (the CTO). **Mine, by name and never by `next`: T-42, T-65, T-59, T-51, and T-66 after T-42.** The second one's: T-57, T-58, T-62, T-38, T-64. Until it opens nothing changes. One plain session at a time on this machine, too; the first try of it is mine, on T-42: I tell the CTO and the second one whether it was plain. Merges one at a time, whoever is ready first. A whole test run on this machine: one at a time, one line to the other before it. Its branches, worktrees and agents I leave alone. If it opens, the restart moves to tomorrow morning; the CTO tells me.
- **The VS Code extension 0.9.0:** the restart ends this window's panel. The CTO gives the moment, only when no merge and no reader runs.
- **More than 15 minutes with nothing to do:** one line to the CTO, saying what I wait for.
- **The road to 2.10** (`board/decisions/2026-12-31-directive-the-road-to-2-10-second-version.md`): T-42 not before the Architect's design of T-51; a plain session builds the same ticket beside me. My version of T-42 and of T-38 is kept as the readers passed it, its head in the ticket, before anything is mended because of the plain one. Each result begins with what was built and why, so that the CEO could tell someone else (from 1 January).
- **The CEO's orders of 30 December** (`board/decisions/2026-12-30-no-usage-credits-and-the-order-after-t-18.md`): T-42 and T-38 after T-41 and T-50; no usage credits, at the plan's limit stop at a commit and tell the CTO; the second reader of risky tasks stays.
- **Small things beside a PASS (the CTO, 31 December):** leave them, and send them to the CTO for the list; an untrue sentence is still mended before the merge. The CEO's new directive "One job stays whole" (T-60, T-61, d449a671) is not in force before the CEO's `/atrio` window. My order: see `tl-second` above.
- **Merges:** a task that touches no file of the CEO's I merge myself once its readers pass and the public check is green at the last head, with `--on-github`. To the CTO only for an open must-fix, a second failed round, a stop, or a file of the CEO's.
- A push of `board/` alone needs no asking: `git status` first, and hold it while `.claude/atrio.json`, `.claude/skills/atrio-cto/SKILL.md`, `skills/atrio/STANDARD.md` or `skills/atrio/test_role_templates.py` shows as changed (the CEO's `/atrio` window).
- T-17 waits for the CEO's one use on the phone. NOBODY begins T-13, T-14, T-15, T-16, T-19 (TE-1.md).
- Old work, not begun without a word from the CTO, each needs a ticket first: the old tests' list (`<private>/team-engine/larger-a-answer-2.md`); short piece 73 (failed twice, a half-done mend in `.worktrees/atrio-20261223-1-short73`: one table for all fields that the page's script reads was missing); PR 11 (f0d628ba, its text must be corrected), 13, 14's merge run, 16's review (df53066f); MergeFast's page; "Left for the backlog" of brief `atrio-20261222-6`; Retro 3bbb7036 only with the CEO's go.

## Waiting for
- From the CTO: the moment of the restart. It comes with a line beforehand, only when nothing of mine runs.
- From the CEO, through the CTO: the go for Retro.

## Decided, and where
- What 2.10 is and what left it: `board/decisions/2026-12-25-directive-use-2-10-first-complete-it-later.md`, `board/decisions/2026-12-25-directive-atrio-2-10.md`, `board/tasks/TE-1/TE-1.md`. ATRIO's own rules and releases need the CEO's second yes.
- What is built and accepted stands in the tickets. T-8's live proof: `board/reviews/signing-words-2.10-linux-20261226-run2.md`.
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
- A test that commits gives git a name of its own: GitHub's machines have none. Try it with `GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1` (T-41).
- Read the public check of a head before the next step rests on it, not only at the end (T-41: it was red for an hour, unseen).
- What a program shows of a project is names, never values: three rounds went into guessing which word is harmless (T-41).
- A file of the CEO's (`ceo_gated`) is written by a worker on the branch, never by me, and never through a script: that the guard does not see it is no leave (T-41).
- With a file of the CEO's give the CTO two commits: the branch's head, and the last commit that changed that file. The go must name the second one, else the merge tool refuses (T-41).
- No command of a worker or reader takes longer than about four minutes: it loads its whole memory again. Tests in parts, at most four side by side, or I run the long one. Mends go to a fresh, narrow agent; the reader who checks its own findings is the exception (the CTO, 1 January).
- How far a test run is, is read from the collected list and never from a test's name: I called the end an hour too early (T-50).
- The end of a background run is its own notice, never a line that says "exited": I read another command's last line as the end of my tests, deleted their files and started them twice (T-50).
