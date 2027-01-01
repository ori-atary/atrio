# TL state

Written only by the Team Lead at seat `tl`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-01, T-42's repair is built anew by the CTO's decision, its last test run is under way; T-50 waits for T-67. Seat generation 5.

## In work
- **T-42** (`board/tasks/TE-1/T-42.md`; design `docs/consults/T-42.md`, with the Architect's three answers of 1 January above "The two answers of the CEO"). Worktree `.worktrees/T-42`, branch `issue/T-42`, from 2197ba2d06ec4e6b2d8005a5a708c9ef729466ee, head **87f577716e4a89ae6ac7612954173952d2316b7b**, pushed, nothing uncommitted. I have read the program, the words and the docs; they follow the design.
  1. At 877f3519 both readers said FAIL, each for the first time, so no failed round: `board/reviews/issue-T-42-877f3519-ac177414.md` and `-a7e53f80.md`. All of it is mended, with three points of the Architect (`<scratch>/t42-mend2.md`), and I added that `back` gives each file its mode again. The tests of the move are green here (134).
  2. **The first failed round, at eb0e67ea:** both readers FAIL at one root (`board/reviews/issue-T-42-eb0e67ea-*.md`): the program worked out for itself how git holds a file's line ends. **Mended,** with the Architect's two rules: git judges, from a scratch worktree (never `GIT_INDEX_FILE`: `run_git` drops it), and the repair runs before a merge only where a step was broken off. I added: a file is also as a commit has it where its bytes are those that git writes for it (CRLF under a plain `text` attribute made `back` never end), and a stop in the middle of a move says so. The file's tests here: 177 passed. Known limit, in the code: a merge broken off in such a file wants a commit first, then `back` finishes.
     **The second failed round, at 87f57771** (ticket, above "Proof"). The CTO decided: another way in that one place, git's one command, with one condition (what git could not write again is kept first) and **a limit: one more must-fix in this part, found by a reader, and the part goes.** The Architect gave the exact form (`docs/consults/T-42.md`). Built by me in the worktree, each check seen red when taken out; not yet committed when this was written: `git status` there. Then: commit, `tools/premerge.py private`, push, the first reader `ac177414a4133adb2` on 87f57771...head (`round: 1`), and a **new** second reader on the whole change (`atrio-reviewer`, model `fable`, `round: 2`; told only that it is the second). A first FAIL of the new one is no failed round. The old second reader `a7e53f803cccf6009` is done: compacted once, its answers no longer count.
  3. The last commits of the two `SKILL.md`: f3ed24a8 (`/atrio`), 43ed607e (`/compaction-roleopt`).
  4. Both passed: that head is our version; write it into the ticket. Then `<private>/team-engine/plain/T-42/start.md`, step 6: `pair`, and a fresh comparing reader. What comes of it goes under `## Beside a plain session` in the ticket; the same two readers check the mends.
  5. The CEO's go for both `SKILL.md` (through the CTO: the branch's head and the last commit that changed each file), **after** those mends. The live try once, capped, one line to the CTO first: a role boots in a moved made-up project, and what `/atrio` says first (closes T-41's key result 1). Merge with `--on-github`.
  - For the result, what only one reader found: the first A2, A4, A5, A6, A10; the second B3, B5, B6, and a page that `roles` writes over. The area grew by four pages. To the CTO went: `atrio_bring.py` onto the list `risky`; to the Architect: a row for it in `docs/architecture.md` after the merge. The worker took 40 of the program's refusals out one at a time, each turned a test red; not done for the stops on git's own failures, the saving of files that git would overwrite, and the handler that hides error text. Not tried: Linux, macOS, a machine that dies while git merges.
- **The plain session** built the same ticket, 01:42 to 02:15; the run counts, its change is kept (`plain.patch` beside `start.md`). **I read nothing of it before both readers have passed ours,** and no reader of ours hears of it.
- **T-50 is off my seat** (the CTO, 01:40): `planned`, needs T-67, whose first real try its merge is. Private; `<private>/team-engine/tickets/`, `T-50-result.md` with three marks `@@` to fill. **Keep:** worktree `.worktrees/T-50`, branch `issue/T-50`, **local only, never pushed**, head **cb8766588167c35f09ff0413380fb0b72395fded**, both readers' PASS (f71c94f3, 7924559c), the whole run green there. Its merge took more than 90 minutes in one process; I ended it at 01:39, nothing was pushed. The next merge run says that it clears a dead run's folder: that one is mine, and right.
- **My order, by name and never by `next`: T-42, then T-66, T-65, T-59, T-51.** The second Team Lead's, when that window opens: T-67 first, then T-57, T-58, T-62, T-38, T-64. T-67 is mine only if T-42 truly waits for something not in my hands: `wait` it with that reason first. One seat has one task in work, no second worker beside it for another one.
- **One at a time on this machine:** whole test runs, merges, live tests; one line to a second Team Lead before each. Its branches, worktrees and agents I leave alone.
- **"Run in parallel what ever possible"** (the CEO, 1 January): reading, lists and building go on beside a merge or a run; helpers several at once.
- **More than 15 minutes with nothing to do:** one line to the CTO, saying what I wait for.
- **The VS Code extension 0.9.0:** the restart ends this window's panel. The CTO gives the moment, only when nothing of mine runs.
- **The road to 2.10** (`board/decisions/2026-12-31-directive-the-road-to-2-10-second-version.md`): my version of T-42 and of T-38 is kept as the readers passed it, its head in the ticket, before anything is mended because of the plain one. Each result begins with what was built and why, so that the CEO could tell someone else.
- **The CEO's orders of 30 December** (`board/decisions/2026-12-30-no-usage-credits-and-the-order-after-t-18.md`): no usage credits, at the plan's limit stop at a commit and tell the CTO; the second reader of risky tasks stays.
- **Small things beside a PASS:** leave them, and send them to the CTO for the list; an untrue sentence is still mended before the merge. "One job stays whole" (T-60, T-61) is not in force before the CEO's `/atrio` window.
- **Merges:** a task that touches no file of the CEO's I merge myself once its readers pass and the public check is green at the last head, with `--on-github`. To the CTO only for an open must-fix, a second failed round, a stop, or a file of the CEO's.
- A push of `board/` alone needs no asking: `git status` first, and hold it while `.claude/atrio.json`, `.claude/skills/atrio-cto/SKILL.md`, `skills/atrio/STANDARD.md` or `skills/atrio/test_role_templates.py` shows as changed (the CEO's `/atrio` window).
- T-17 waits for the CEO's one use on the phone. NOBODY begins T-13, T-14, T-15, T-16, T-19 (TE-1.md).
- Old work, each needs a ticket and the CTO's word first: the old tests' list (`<private>/team-engine/larger-a-answer-2.md`); short piece 73 (`.worktrees/atrio-20261223-1-short73`); PR 11, 13, 14, 16; MergeFast's page; "Left for the backlog" of brief `atrio-20261222-6`; Retro 3bbb7036 only with the CEO's go.

## Waiting for
- From the CTO: the moment of the restart, with a line beforehand. From the CEO, through the CTO: the go for Retro.

## Decided, and where
- What 2.10 is and what left it: `board/decisions/2026-12-25-directive-use-2-10-first-complete-it-later.md`, `board/decisions/2026-12-25-directive-atrio-2-10.md`, `board/tasks/TE-1/TE-1.md`. What is built and accepted stands in the tickets.
- **Never pushed, for good:** every branch of the parked engine (backup `<private>/team-engine/backup-20261224/`), request 1's older branches and records, GuardQuote28 (e68c2105), GuardGaps171 (8d5005af). No detail of a guard gap and no figure of the benchmark goes into anything pushed. Nothing starts on the engine.
- **The bounds of the lab and the benchmark:** no lab run spends on the benchmark's key, no sign-in file is copied, moved or made. On the Linux machine only the folder of T-8's live run is ours. In the benchmark's repository I read only `SIDE_C_NEEDS.md`. Nobody who builds, designs or reviews the engine sees a task or a result of the long test.
- The security program's settings are the CEO's alone.

## Known and written nowhere
- **How the tests run here:** with `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1` and `ATRIO_PUBLIC_CHECK=1`, in parts side by side: `-p tools.check_parts --part <i>/12` behind the profile's command, in the background, 14 to 32 minutes. Another project's tests are never ended.
- 12 older worktrees and 13 branches stay, each with its reason in `board/tasks/single/T-21.md` and `T-37.md`.
- `tools/atrio_tasks.py` runs from a worktree with `--project <main checkout>` behind the command.
- **Untracked files in the main checkout are not mine and are never committed as they are:** decision files (private: neither names nor numbers go anywhere), brief `atrio-20261222-24`, `docs/consults/atrio-20261222-20.md`, `merged.tar`, `.claude/settings.local.json.bak-*`.
- **Outside the repository, keep and never publish:** `<scratch>/step0` (UNTOUCHED), `<scratch>/atrio-t8-live-20261226` and `-run2`, `atrio-guardquote28-private/`, `gg171-*`, `gq28-*`, `atrio-linux-*`, `atrio-signing-v272-*`, `atrio-named-*`, `atrio-meeting-proof/`, `atrio-guard-live/`.
- The private-text list and the read token are opened by no worker and no reader. Whether an agent was compacted: `tools/atrio_spend.py compacted <id>`.

## Lessons
- No command of a worker or reader takes longer than about four minutes: it loads its whole memory again. Tests in parts, at most four side by side, or I run the long one. Mends go to a fresh, narrow agent; the reader who checks its own findings is the exception (the CTO, 1 January).
- How far a test run is, is read from the collected list, never from a test's name; its end is its own notice, never a line that says "exited" (T-50).
- A file of the CEO's (`ceo_gated`) is written by a worker on the branch, never by me or a script of mine. With it give the CTO two commits: the branch's head, and the last commit that changed that file (T-41).
- No shell command here may start or merely name the Claude program without need, nor run the interpreter with `-`: the guard refuses the whole call. A file outside this repository is moved by its full path. Never the same end by another command.
- Staging and committing in a command of its own, a long message from a file; never a write and what rests on it in one batch. Leave a worktree (`cd`) before it is removed.
- While a merge runs, nobody pushes outside `board/`. `[skip ci]` only on pushes that change `board/` alone; after a window of the CEO's run `skills/atrio/test_words_210.py` on `main`.
- A private task's branch, and this file about it: neutral words from the first line on (T-39).
- A worker's own list of what it did not build is where the holes are. Of two readers' findings on one head make one commit. Start the whole run only when no mend is due any more.
- Tell a reader in the brief: begin with the header itself, no code fence, no machine path; folder names of its own.
- A value or a rule that another page defines is only named with that page (T-33). A page that goes into a project is tried with other values than ours (T-40). What a program shows of a project is names, never values (T-41).
- A new skip in a test needs its line in `tools/test_known_skips.py`. A test that commits gives git a name of its own (T-41).
- Read the public check of a head before the next step rests on it (T-41).
