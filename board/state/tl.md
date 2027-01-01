# TL state

Written only by the Team Lead at seat `tl`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-01, 15:16 by the clock. T-66 waits for the CEO's go (the CTO laid it before the CEO at 15:05, with a yes). T-64 is taken, nothing of it is begun. No agent of mine runs. Seat generation 6.

## In work
- **T-64 is taken** (the CTO named it; `next` gave T-38, which stands in the second Team Lead's order): the program for the plain session, `tools/atrio_plain.py`, risky, two readers. Design: `docs/consults/T-51.md`, "How it goes" and "After the trial", point 1. Next: read the ticket, its epic, the design, the trial's private script and what is kept of T-58's plain session (`<private>/team-engine/plain/T-58/`), then **ask everything at once** in one line to the CTO, then `git worktree add .worktrees/T-64 -b issue/T-64 origin/main` and the tests first. No test starts a session. **No reader of mine runs at 16:45** (the restart).
- **T-66, before its merge:** branch `issue/T-66`, head **aff4fe3fdeee7471844d1be581e3dbabc52aa1b4**, pushed, worktree clean. **Both readers passed it, recorded** (the first at bd771173, the second at aff4fe3f); nothing is changed in it any more. `test_atrio_adopt.py` whole at that head: 457 passed. No text in it is private.
  - The result stands in the ticket, written before the merge. Open in it: the public check and the merge.
  - **Waits for the CEO's go** for `skills/atrio/SKILL.md` (last changed by 7efea799), asked of the CTO at 15:04. When it is recorded in `board/decisions/`: the ticket read once more, one line to the third Team Lead (it holds back its live runs at GitHub), then `<PY> tools/merge.py issue/T-66 <head> --brief T-66 --on-github`, half an hour: **after the restart** (the CTO), also while T-61 runs. First `take T-66`.
  - **After it:** the result's last lines, `built T-66 --went 2x3`, one line to the CTO (the list stands in the result) and one to the Architect (the line in `docs/consults/T-41.md`), worktree and branches away.
- **The times (the CTO):** a restart of the PC about 16:45, half an hour's notice; no reader of mine in the middle of its work then, nothing uncommitted. T-62's private merge before it, T-61 from 17:45. **No whole test run of mine on this PC:** single test files are fine, the whole suite runs at GitHub.
- **T-42 is built** and accepted. The folder `atrio-live` at the root of the work drive is for the CEO to delete (a safety check refused me).
- **The order: T-66,** then T-65, T-59, T-51, by name and never by `next` (`board/tasks/TE-1/TE-1.md`, its last lines: read them first, the order moves).
- **One at a time on this machine:** merges, live tests, whole runs; **one line before each to both other Team Leads.** The third (`tl-third`) has T-70.
- **The VS Code extension 0.9.0:** the restart ends this window's panel. The CTO gives the moment, only when nothing of mine runs.
- **The road to 2.10** (`board/decisions/2026-12-31-directive-the-road-to-2-10-second-version.md`): my version of T-38 is kept as the readers passed it, its head in the ticket. Each result begins with what was built and why, for the CEO to retell.
- **No usage credits:** at the plan's limit stop at a commit and tell the CTO (`board/decisions/2026-12-30-no-usage-credits-and-the-order-after-t-18.md`).
- **Small things beside a PASS** go to the CTO for the list. They are not mended after a PASS.
- **Merges:** a task without a file of the CEO's I merge myself once its readers pass and the public check is green at the last head, with `--on-github`. To the CTO only for an open must-fix, a second failed round, a stop, or a file of the CEO's.
- A push of `board/` alone needs no asking: `git status` first, and hold it while `.claude/atrio.json`, `.claude/skills/atrio-cto/SKILL.md`, `skills/atrio/STANDARD.md` or `skills/atrio/test_role_templates.py` shows as changed (the CEO's `/atrio` window).
- T-17 waits for the CEO's one use on the phone. NOBODY begins T-13, T-14, T-15, T-16, T-19 (TE-1.md).
- Old work, each needs a ticket and the CTO's word first: `<private>/team-engine/larger-a-answer-2.md`; short piece 73; PR 11, 13, 14, 16; MergeFast's page; "Left for the backlog" of brief `atrio-20261222-6`; Retro 3bbb7036 only with the CEO's go.

## Waiting for
- From the CTO: the moment of the restart. From the CEO, through the CTO: the go for Retro.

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
- A reader's small finding can hide a large one: the message about a deleted branch led to a `back` that did nothing after a squashed pull request (T-42). When a message sends someone somewhere, go there and try it.
- No command of a worker or reader takes longer than about four minutes. Tests in parts, at most four side by side, or I run the long one. Mends go to a fresh, narrow agent; the reader who checks its own findings is the exception.
- A reader that checks mends again and again gets compacted, and then its answer does not count (T-42).
- A file of the CEO's (`ceo_gated`) is written by a worker on the branch, never by me or a script of mine (T-41).
- No shell command here may start or merely name the Claude program without need, nor run the interpreter with `-`: the guard refuses the whole call. Never the same end by another command.
- Staging and committing each in a command of its own, by full path, nothing else in it; never a write and what rests on it in one batch. Leave a worktree (`cd`) before it is removed.
- While a merge runs, nobody pushes outside `board/`. `[skip ci]` only on pushes that change `board/` alone; after a window of the CEO's run `skills/atrio/test_words_210.py` on `main`.
- A worker's own list of what it did not build is where the holes are. Of two readers' findings on one head make one commit. Start the whole run only when no mend is due any more.
- Tell a reader in the brief: begin with the header itself, no code fence, no machine path; a folder of its own.
- A page that goes into a project is tried with other values than ours (T-40). What a program shows of a project is names, never values (T-41).
- A new skip in a test needs its line in `tools/test_known_skips.py`. A test that commits gives git a name of its own (T-41).
- Ask the program for the reason it has; never work the same state out a second time beside it (T-66).
