# TL state

Written only by the Team Lead at seat `tl`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-01, 22:57 by the clock. Seat generation 6. **The PC restarts at about 23:30 (the CTO):** from 23:25 nothing of mine runs; afterwards tests, readers and merges until 01:30.

## In work
- **T-65, private, in work:** worktree `.worktrees/T-65`, branch `issue/T-65`, head dfe7284e (base c97b51f4), **never pushed**, nothing of it in a public line. Ticket, design, what was seen and the mends: `<private>/team-engine/tickets/` (T-65, find-229, the two readings). Both readers said FAIL at fb7269c8 (recorded); all is mended in one round, 114 picked tests green. **Next, in this order:**
  1. **The CTO said A, one rule at the root, with a condition: the last part of the private ticket.** Both readers said FAIL at dfe7284e for one and the same fault that my mend broke: the first failed round. Both are recorded; Now: mend in `.worktrees/T-65-red` (mine, throwaway), tests red and green, two commits on the branch, and both readers check again by SendMessage (the first a9dc145634c36e68e, the second a42fe3a8744de7128; neither runs now), each with its own findings only. A second failed round: nothing is merged, the CTO decides.
  2. Both passed (the PC is free since 22:48), and it can end before 01:30 (start by 00:45): a line to the second and third, then the private merge with the whole suite (`--local-branch`). Else after 05:00.
- **T-59 is built and at `wait`:** `.worktrees/T-59`, branch `issue/T-59`, head b5fbabf8, private check clean, NOT pushed, no test run yet. **Next:** GitHub is taken by T-70's trials, so ask the third when its two runs fit in; push 37cce201 (the tests alone, must be red at GitHub), then the head (must be green); the live proof on this PC (`<scratch>/t59-live/RUN.md`), after T-65; one `atrio-reviewer`; the fixed head to the CTO, who prepares the CEO's go for `SKILL.md`.
- The older worktrees in `git worktree list` belong to the old work below. After T-65: T-59, T-51, by name, never by `next` (the last lines of `board/tasks/TE-1/TE-1.md` first).
- **Who merges:** T-68 is in (22:37, 525b0f0c), pushes are free. T-70's second trial runs at GitHub since 22:39, a third follows, then its merge (the third). T-65's merge falls together with none of them: a line before it, not before 23:15.
- `take`, `wait` (with `--on <who>`) and `built` also write the ticket's `.steps` file beside it: commit both.
- **This PC is quiet from 01:35 to about 05:00 on 2 January (T-81; the CTO):** no test, build or merge on it; reading, writing and GitHub go on. Until 01:30 it belongs to tests, readers and merges. **After 05:00 the plain sessions of T-42, then T-58,** one right after the other, nothing else testing beside them, with `tools/atrio_plain.py`; its `check` says "ended" too early, so look by hand whether a command of the session still runs (item 267). They come before the PC's restart.
- **No whole test run of mine on this PC** but for a private merge: the whole suite runs at GitHub.
- **For the CEO to delete** (a safety check refused me): at the root of the work drive `atrio-live`, `atrio-pairs` and, after T-65, `atrio-t65`, and in `atrio-plain` the folders `try-64`, `probe-64`, `probe-64b`, `reader-1` and `reader-2`.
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
- **Never `git pull` in the main checkout.** Only `git fetch origin main`, `git merge --ff-only origin/main`, and `git log -1` before a push.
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
