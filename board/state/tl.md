# TL state

Written only by the Team Lead at seat `tl`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-01, 18:20 by the clock. **T-66 is merged (18:03, 4fc7d23c) and `built`;** its worktree and branches go away, the lines to the others are sent. **T-64 is taken and goes in after T-72** (the CTO, 18:06: T-72, T-64, T-75, each with `--on-github`). T-72 merges since 18:09; I push nothing to main from 18:28 until the second Team Lead says it is in. T-64's own check is green (18:13). Then at once: the ticket read once more, `<PY> tools/merge.py issue/T-64 009f1c99dfaa2d708c96a21ee702124cb02f8434 --brief T-64 --on-github`, all four others asked to hold their pushes near its end, and one line to "ATRIO bench team leader" the minute it landed. Seat generation 6.

## In work
- **T-64: the mend is finished once, by the CTO's yes (the ticket's last part), pushed, head 009f1c99dfaa2d708c96a21ee702124cb02f8434** (135 tests). The limits of the stand-ins stand in the program's head only, each form from a test. The second reader `a413770a908cdfd6c` passed 8c466a8d, recorded, and is not asked again. The first, `a60f2517a77679966`, passed the head, recorded. **Nothing is changed in it any more. Then,** once T-66 is in and `built`: look at the branch's public check, `take T-64`, merge with `--on-github`, the result (its draft: `<scratch>/t64_result.md`; the first reader's 18 is in it). For the CTO's list: 16 of both readers, and a `Grep` whose `glob` climbs out (the second's 17).
  - *Seen live at 15:49 and 16:41* (logs and prompts: `<private>/team-engine/plain/T-64/`, `probe` and `probe2`): the stand-ins hold typed, in a script and by `env`, their folder is first in the path; the closed folder stays closed, also for a large answer of the session's own; `keep` and `pair` tried in the same copy.
  - *For the result:* the line for `docs/INDEX.md` and the row of `docs/architecture.md` are the Architect's, and the row on the shell snapshot in `docs/harness-facts.md` says "not yet seen live", which it now is; the list `risky` does not name the program (item 255); the CTO lets T-42's and T-58's plain sessions run again with this program when it is in, and T-38's waits for it. The private start sheets still name the old script.
- **No tests on this PC, picked ones neither, until T-61 has ended** (22:46 at the latest; the CTO, 18:14), and the same in every order to a reader or helper: tests go to GitHub by a push of the branch. Only the short own tests of a merge with `--on-github` may run here.
- **The times (the CTO):** a new time for the restart comes with half an hour's notice, not before T-61 has ended. T-62 is merged (15:47). No live test, no whole test run and no merge on the PC between 17:40 and the end of T-61. **No whole test run of mine on this PC:** single test files are fine, the whole suite runs at GitHub.
- **For the CEO to delete** (a safety check refused me): at the root of the work drive `atrio-live` and `atrio-pairs`, and in `atrio-plain` the folders `try-64`, `probe-64` and `probe-64b`. T-42 is built and accepted.
- **The order: T-64,** then T-65, T-59, T-51, by name and never by `next` (`board/tasks/TE-1/TE-1.md`, its last lines: read them first, the order moves).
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
- Before each merge: look at the branch's own public check, and run the repository-wide tests here (`tools/rename/test_name_check.py` too); T-66's check had been red for an hour (T-66).
- Before a merge at GitHub ends, ask all four others to hold their pushes to main: four pushes in a row kept a green T-66 out.
- A merge commit on a branch is refused by the merge tool: never merge `main` into it.
- A new skip in a test needs its line in `tools/test_known_skips.py`. A test that commits gives git a name of its own (T-41).
- Ask the program for the reason it has; never work the same state out a second time beside it (T-66).
- What Claude Code writes into its log is seen only live: the made-up logs knew one form of a refusal, and the real one had two (T-64). A new check on a log gets one short live run before its readers.
