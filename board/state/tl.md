# TL state

Written only by the Team Lead at seat `tl`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-01, 20:49 by the clock. T-66 (18:03, 4fc7d23c) and T-64 (19:19, 0510e666) are merged, `built`, cleaned up and told to everyone. Seat generation 6.

## In work
- **T-65, private, is written and NOT run:** worktree `.worktrees/T-65`, branch `issue/T-65`, **never pushed**, nothing of it in a public line. First commit the tests (060604f0), second the change, so that the tests can be seen red at the first and green at the second. Its ticket, design and details: `<private>/team-engine/tickets/` (T-65, find-229). The three pages are written too (third commit). **The order (the CTO, shortly before 19:24): nothing runs on this PC until the CTO's line that T-61 and its judging have ended.** Then the picked tests, red and green (`test_atrio_check.py`, `test_atrio_adopt.py`, whose projects may now need a page for each named agent), each check taken out once, the live try of the design's proof 3, and two readers at the same time. The private merge with the whole suite (`--local-branch`) only when the second Team Lead says that T-38's plain session has ended; after it T-42's plain session, then T-58's, with `tools/atrio_plain.py`. I said this to the CTO; no question is open.
- **T-65 stands at `wait` on T-61. Meanwhile T-59 is built by the worker `a606c593448855c02` since 20:49,** in `.worktrees/T-59`, branch `issue/T-59`, by the plan at the end of its ticket; it runs no test and pushes nothing. **When it ends:** hold its commits against the plan, `tools/premerge.py private`, push the branch after a word with who merges (the run at GitHub shows the tests), one `atrio-reviewer`, then the CEO's go for `SKILL.md` through the CTO.
- The older worktrees in `git worktree list` belong to the old work below. After T-65: T-59, T-51, by name, never by `next` (the last lines of `board/tasks/TE-1/TE-1.md` first).
- **Who merges:** T-72 is in (20:03), T-75 is in (20:47), T-77 merges next (the second). Ask it before a branch is pushed: a run at GitHub beside a merge slows it.
- **New since T-72:** `wait T-n "<what for>" --on <ceo, cto, architect, thing, a seat or T-n>`; `take`, `wait` and `built` also write the ticket's `.steps` file beside it: commit both.
- **No tests on this PC, picked ones neither, until T-61 has ended** (22:46 at the latest; the CTO, 18:14), and the same in every order to a reader or helper: tests go to GitHub by a push of the branch. Only the short own tests of a merge with `--on-github` may run here.
- **The times (the CTO):** a new time for the restart comes with half an hour's notice, not before T-61 has ended. T-62 is merged (15:47). No live test, no whole test run and no merge on the PC between 17:40 and the end of T-61. **No whole test run of mine on this PC:** single test files are fine, the whole suite runs at GitHub.
- **For the CEO to delete** (a safety check refused me): at the root of the work drive `atrio-live` and `atrio-pairs`, and in `atrio-plain` the folders `try-64`, `probe-64`, `probe-64b`, `reader-1` and `reader-2`. T-42 is built and accepted.
- **One at a time on this machine:** merges, live tests, whole runs; **one line before each to both other Team Leads.**
- **The road to 2.10** (`board/decisions/2026-12-31-directive-the-road-to-2-10-second-version.md`): my version of T-38 is kept as the readers passed it, its head in the ticket. Each result begins with what was built and why, for the CEO to retell.
- **No usage credits:** at the plan's limit stop at a commit and tell the CTO (`board/decisions/2026-12-30-no-usage-credits-and-the-order-after-t-18.md`).
- **Small things beside a PASS** go to the CTO for the list. They are not mended after a PASS.
- **Merges:** a task without a file of the CEO's I merge myself once its readers pass and the public check is green at the last head, with `--on-github`. To the CTO only for an open must-fix, a second failed round, a stop, or a file of the CEO's.
- A push of `board/` alone needs no asking: `git status` first, and hold it while `.claude/atrio.json`, `.claude/skills/atrio-cto/SKILL.md`, `skills/atrio/STANDARD.md` or `skills/atrio/test_role_templates.py` shows as changed (the CEO's `/atrio` window).
- T-17 waits for the CEO's one use on the phone. NOBODY begins T-13, T-14, T-15, T-16, T-19 (TE-1.md).
- Old work, each needs a ticket and the CTO's word first: `<private>/team-engine/larger-a-answer-2.md`; short piece 73; PR 11, 13, 14, 16; MergeFast's page; "Left for the backlog" of brief `atrio-20261222-6`; Retro 3bbb7036 only with the CEO's go.

## Waiting for
- From the CEO, through the CTO: the go for Retro.

## Decided, and where
- What 2.10 is and what left it: `board/decisions/2026-12-25-directive-use-2-10-first-complete-it-later.md`, `2026-12-25-directive-atrio-2-10.md` beside it, `board/tasks/TE-1/TE-1.md`.
- **Never pushed, for good:** every branch of the parked engine (backup `<private>/team-engine/backup-20261224/`), request 1's older branches and records, GuardQuote28 (e68c2105), GuardGaps171 (8d5005af). No detail of a guard gap and no figure of the benchmark goes into anything pushed. Nothing starts on the engine.
- **The lab and the benchmark:** no lab run spends on the benchmark's key, no sign-in file is copied, moved or made. On the Linux machine only the folder of T-8's live run is ours. In the benchmark's repository I read only `SIDE_C_NEEDS.md`. Nobody who builds, designs or reviews the engine sees a task or a result of the long test.
- The security program's settings: the CEO's alone.

## Known and written nowhere
- **How the tests run here:** with `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1` and `ATRIO_PUBLIC_CHECK=1`, in parts: `-p tools.check_parts --part <i>/12` behind the profile's command, in the background, 14 to 32 minutes. Parts of one file side by side: `<scratch>/t42-probe/all.sh` shows how. Another project's tests are never ended.
- `tools/atrio_tasks.py` runs from a worktree with `--project <main checkout>` behind the command.
- **Untracked files in the main checkout are not mine and are never committed as they are:** decision files (private: neither names nor numbers go anywhere), brief `atrio-20261222-24`, `docs/consults/atrio-20261222-20.md`, `merged.tar`, `.claude/settings.local.json.bak-*`.
- **Outside the repository, keep and never publish:** `<scratch>/step0` (UNTOUCHED), `<scratch>/atrio-t8-live-20261226` and `-run2`, `atrio-guardquote28-private/`, `gg171-*`, `gq28-*`, `atrio-linux-*`, `atrio-signing-v272-*`, `atrio-named-*`, `atrio-meeting-proof/`, `atrio-guard-live/`.
- The private-text list and the read token are opened by no worker and no reader. Whether an agent was compacted: `tools/atrio_spend.py compacted <id>`.
- A live try: `<scratch>/t42_live_prep.py` builds made-up projects and the plugin from a head, `t18_live_read.py` reads a call's stream. The prompt comes from a file by `<`, the working folder has a short path outside the temporary folder, the cap is 1. This machine's installed gauge is v2.8's and answers nothing on `booted`.

## Lessons
- **Never `git pull` in the main checkout:** a merge tool fetches in the same repository, and a pull merges what stands in the shared fetch file (T-77 came onto `main` so, 4e972fb2; the CTO decides on it: nobody builds on it or takes it back). Only `git fetch origin main`, `git merge --ff-only origin/main`, and `git log -1` before a push.
- A limit of a program stands once, in its head, and each form named there has a test. Written from what should hold, it was untrue twice (T-64).
- A reader's small finding can hide a large one: the message about a deleted branch led to a `back` that did nothing after a squashed pull request (T-42). When a message sends someone somewhere, go there and try it.
- No command of a worker or reader takes longer than about four minutes. Tests in parts, at most four side by side, or I run the long one. Mends go to a fresh, narrow agent; the reader who checks its own findings is the exception.
- A reader that checks mends again and again gets compacted, and then its answer does not count (T-42).
- A file of the CEO's (`ceo_gated`) is written by a worker on the branch, never by me or a script of mine (T-41).
- No shell command here may start or merely name the Claude program without need, nor run the interpreter with `-`: the guard refuses the whole call. Never the same end by another command.
- Staging and committing each in a command of its own, by full path, nothing else in it; never a write and what rests on it in one batch. Leave a worktree (`cd`) before it is removed.
- While a merge runs, nobody pushes outside `board/`. `[skip ci]` only on pushes that change `board/` alone; after a window of the CEO's run `skills/atrio/test_words_210.py` on `main`.
- A worker's own list of what it did not build is where the holes are. Of two readers' findings on one head make one commit. Start the whole run only when no mend is due any more.
- Tell a reader in the brief: begin with the header itself, no code fence, no machine path; a folder of its own.
- Before each merge: look at the branch's own public check, and run the repository-wide tests here (`tools/rename/test_name_check.py` too); T-66's check had been red for an hour (T-66).
- Before a merge at GitHub ends, ask all four others to hold their pushes to main: four pushes in a row kept a green T-66 out.
- A merge commit on a branch is refused by the merge tool: never merge `main` into it.
- A new skip in a test needs its line in `tools/test_known_skips.py`. A test that commits gives git a name of its own (T-41).
- Ask the program for the reason it has; never work the same state out a second time beside it (T-66).
- What Claude Code writes into its log is seen only live: the made-up logs knew one form of a refusal, and the real one had two (T-64). A new check on a log gets one short live run before its readers.
