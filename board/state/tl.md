# TL state

Written only by the Team Lead at seat `tl`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-02, 08:51 by the clock. Seat generation 6. Nothing of mine runs on this PC, no agent either.

## In work
- **T-63 is mine and waits** (`/atrio` asks whether to fetch the newest release; risky). Read, NOT built: no worktree, no branch. Eleven questions with my proposals stand in the ticket, "Questions before building" (a086d752). **The CTO has answered all: as proposed, with additions ("Answers" in the ticket, 08:48; both further files stand in `area`).** **The Architect's design is there** (`docs/consults/T-38.md`, last part, 628a7d9c): it binds, and differs from my proposals in points 1, 2, 4 and 5; the CTO allows one exception from key result 2 for it (the end of "Answers", b6427af5). **When VS Code is restarted:** `take T-63`; a worktree; the tests first; `skills/atrio/SKILL.md` is written by a fresh `atrio-worker`, never by me; then the Architect reads the page, two readers (the second as `fable`), the CEO's go through the CTO, the live proof (point 11) after the third lean run, the merge.
- **The CTO's order for me:** T-63, then T-85, then what is left of T-52. T-51 is blocked by T-79 and T-83.
- **The day, 2 January (the CTO):** the CEO restarts VS Code between 09:00 and 09:30. Start NO agent before it; ten minutes before, a notice comes: everything committed then. From about 09:45 the third lean run: this PC is quiet for up to 3.5 hours, no test, live try or trial here; reading, writing and tests at GitHub go on. After it, only on the CTO's line, the plain sessions of T-42, then T-58.
- The older worktrees in `git worktree list` belong to the old work below; `.worktrees/T-79` and `T-83` are the 2nd's. T-51 is taken by name, never by `next` (the last lines of `board/tasks/TE-1/TE-1.md` first).
- **GitHub since T-70** (`main` f13572b9): a branch that has the new `main` runs on Linux alone at a push, all three systems only with `[all systems]` in the last commit's message; older branches run in full.
- `take`, `wait` (with `--on <who>`) and `built` also write the ticket's `.steps` file beside it: commit both.
- **The plain sessions** of T-42, then T-58: one right after the other, nothing else testing beside them, with `tools/atrio_plain.py`; its `check` says "ended" too early, so look by hand whether a command of the session still runs (item 267).
- **No whole test run of mine on this PC** but for a private merge: the whole suite runs at GitHub.
- **For the CEO to delete** (a safety check refused me): at the root of the work drive `atrio-live`, `atrio-pairs`, `atrio-t65` and `atrio-t59`, and in `atrio-plain` the folders `try-64`, `probe-64`, `probe-64b`, `reader-1` and `reader-2`.
- **One at a time on this machine:** merges, live tests, whole runs; **one line before each to both other Team Leads.**
- **The road to 2.10:** `board/decisions/2026-12-31-directive-the-road-to-2-10-second-version.md`. Each result begins with what was built and why, for the CEO to retell.
- **No usage credits:** at the plan's limit stop at a commit and tell the CTO (`board/decisions/2026-12-30-no-usage-credits-and-the-order-after-t-18.md`).
- **Small things beside a PASS** go to the CTO for the list. They are not mended after a PASS.
- **Merges:** a task without a file of the CEO's I merge myself once its readers pass and the public check is green at the last head, with `--on-github`. To the CTO only for an open must-fix, a second failed round, a stop, or a file of the CEO's.
- A push of `board/` alone needs no asking: `git status` first, and hold it while `.claude/atrio.json`, `.claude/skills/atrio-cto/SKILL.md`, `skills/atrio/STANDARD.md` or `skills/atrio/test_role_templates.py` shows as changed (the CEO's `/atrio` window).
- NOBODY begins T-13, T-14, T-15, T-16, T-19 (TE-1.md).
- Old work, each needs a ticket and the CTO's word first: `<private>/team-engine/larger-a-answer-2.md`; short piece 73; PR 11, 13, 14, 16; MergeFast's page; "Left for the backlog" of brief `atrio-20261222-6`; Retro 3bbb7036 only with the CEO's go.

## Waiting for
- The restart of VS Code, before T-63 is built.
- From the CEO, through the CTO: the go for Retro.

## Decided, and where
- What 2.10 is and what left it: `board/decisions/2026-12-25-directive-use-2-10-first-complete-it-later.md`, `2026-12-25-directive-atrio-2-10.md` beside it, `board/tasks/TE-1/TE-1.md`.
- **Never pushed, for good:** every branch of the parked engine (backup `<private>/team-engine/backup-20261224/`), request 1's older branches and records, GuardQuote28 (e68c2105), GuardGaps171 (8d5005af). No detail of a guard gap and no figure of the benchmark is ever pushed. Nothing starts on the engine.
- **The lab and the benchmark:** no lab run spends on the benchmark's key, no sign-in file is copied, moved or made. On the Linux machine only the folder of T-8's live run is ours. In the benchmark's repository I read only `SIDE_C_NEEDS.md`. Nobody who builds, designs or reviews the engine sees a task or a result of the long test.
- The security program's settings: the CEO's alone.

## Known and written nowhere
- **How the tests run here:** with `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1` and `ATRIO_PUBLIC_CHECK=1`, in parts: `-p tools.check_parts --part <i>/12` behind the profile's command, in the background, 14 to 32 minutes. Parts of one file side by side: `<scratch>/t42-probe/all.sh` shows how. Another project's tests are never ended.
- `tools/atrio_tasks.py` runs from a worktree with `--project <main checkout>` behind the command.
- **Untracked files in the main checkout are not mine and are never committed as they are:** decision files (private: neither names nor numbers go anywhere), brief `atrio-20261222-24`, `docs/consults/atrio-20261222-20.md`, `merged.tar`, `.claude/settings.local.json.bak-*`.
- **Outside the repository, keep and never publish:** `<scratch>/step0` (UNTOUCHED), `<scratch>/atrio-t8-live-20261226` and `-run2`, `atrio-guardquote28-private/`, `gg171-*`, `gq28-*`, `atrio-linux-*`, `atrio-signing-v272-*`, `atrio-named-*`, `atrio-meeting-proof/`, `atrio-guard-live/`.
- The private-text list and the read token are opened by no worker and no reader. Whether an agent was compacted: `tools/atrio_spend.py compacted <id>`.
- A live try: `<scratch>/t42_live_prep.py` builds made-up projects and the plugin from a head, `t18_live_read.py` reads a call's stream. The prompt comes from a file by `<`, the working folder has a short path outside the temporary folder, the cap is 1. The newest form of a call, with several projects side by side: `<work drive>/atrio-t59/out/SEEN-2.md` and this session's log of 2 January, 08:13. Each try gets a folder, a state folder and a plugin of its own.

## Lessons
- **Never `git pull` in the main checkout.** Only `git fetch origin main`, `git merge --ff-only origin/main`, and `git log -1` before a push.
- A limit of a program stands once, in its head, and each form named there has a test. Written from what should hold, it was untrue twice (T-64).
- A reader's small finding can hide a large one: the message about a deleted branch led to a `back` that did nothing after a squashed pull request (T-42). When a message sends someone somewhere, go there and try it.
- No command of a worker or reader takes longer than about four minutes. Tests in parts, at most four side by side, or I run the long one. Mends go to a fresh, narrow agent; the reader who checks its own findings is the exception.
- A reader that checks mends again and again gets compacted, and then its answer does not count (T-42).
- A file of the CEO's (`ceo_gated`) is written by a worker on the branch, never by me or a script of mine (T-41).
- No shell command here may start or merely name the Claude program without need, nor run the interpreter with `-`: the guard refuses the whole call. Never the same end by another command.
- Staging and committing each in a command of its own, by full path, nothing else in it; never a write and what rests on it in one batch. **Look at `git log --stat origin/main..HEAD` first, push in the next command:** on 2 January two docs commits of the Architect's went out with mine, unchecked. And say "found nothing" only after reading the check's own output. Leave a worktree (`cd`) before it is removed.
- While a merge runs, nobody pushes outside `board/`. `[skip ci]` only on pushes that change `board/` alone; after a window of the CEO's run `skills/atrio/test_words_210.py` on `main`.
- A worker's own list of what it did not build is where the holes are. Of two readers' findings on one head make one commit. Start the whole run only when no mend is due any more.
- Tell a reader in the brief: begin with the header itself, no code fence, no machine path; a folder of its own.
- Before each merge: look at the branch's own public check, and run the repository-wide tests here (`tools/rename/test_name_check.py` too); T-66's check had been red for an hour (T-66).
- Before a merge at GitHub ends, ask all four others to hold their pushes to main: four pushes in a row kept a green T-66 out.
- A merge commit on a branch is refused by the merge tool: never merge `main` into it.
- A new skip in a test needs its line in `tools/test_known_skips.py`. A test that commits gives git a name of its own (T-41).
- Ask the program for the reason it has; never work the same state out a second time beside it (T-66).
- What Claude Code writes into its log is seen only live: the made-up logs knew one form of a refusal, and the real one had two (T-64). A new check on a log gets one short live run before its readers.
- A list of places or cases in a text leaves one out: three times in T-59. Say the rule for all.
- An instruction to judge ("where you cannot tell") held in three sessions of four; sentences given word for word held in every one. What must hold gets fixed words (T-59).
