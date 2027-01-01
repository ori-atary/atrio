# TL state

Written only by the Team Lead at seat `tl`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-01, T-42 is built and on `main` (501e6701), its result is in the ticket, the CTO knows. T-66 is taken, no agent runs. Seat generation 6.

## In work
- **T-66 is taken:** worktree `.worktrees/T-66`, branch `issue/T-66`, nothing built yet. Ticket and design (`docs/consults/T-66.md`) hold against the code. T-38 is not on `main`: the answer says "as new as the one on this machine", and T-63 stays. In `atrio_adopt.py`: `TOLD`, `project_kind`, `where_it_stands`, `drift`, `own`; `project_kind` says "a mix" for a missing or damaged piece too, the design wants that apart ("in part").
  - **How I build it,** in `atrio_adopt.py`, tests first: (1) the first answer comes from one table in the place of `TOLD`, a row for each branch of the design's tree; `where_it_stands` prints it, a blank line, then today's lines "this project" and "this machine" (about 20 old tests read those by their place: `first_lines` in `test_atrio_adopt.py`, changed because the ticket asks for it). (2) "As new" means: the record's `version` is the machine's, and each program and the standard have the fingerprint of `parts(skill)`; for a standard of the project's own its `release` counts (`own_standard`, `_own_words`). Older or newer by the number, and the same number with another file is older. (3) "In part" is split from "a mix" where this command's marks are there (`roles.json`, the standard, `"words": "2.10"`) and a piece is missing or damaged; `project_kind` itself stays, `atrio_bring.py` asks it. (4) `own` lists ways of working: skills that are no role pages, instruction files, `.github/workflows/`, names only. (5) A test: no inner word in any row.
  - Then a worker writes section 1 of the page (the CEO's file) and the sentence from T-42 in section 9, step 1, and in the guide. What is new in a release, the window reads in `skills/atrio/RELEASE.md`: to be tried. Putting back a missing piece (`copy`, `roles`, `board`) is tried for each piece before the page offers it.
- **T-42 is built:** result in `board/tasks/TE-1/T-42.md`, worktree and local branch gone, the branch stays on GitHub. Its two readers (`ac177414a4133adb2`, `ad39656e399e178a8`) are not used again. The logs of the live try lie in `<private>/team-engine/live/T-42/`; the folder `atrio-live` at the root of the work drive stays until the CEO deletes it (a safety check refused me).
- **The order: T-66,** then T-65, T-59, T-51, by name and never by `next` (T-51 after T-60 and T-61: the CTO, 2027-01-01, `board/tasks/TE-1/TE-1.md`, its last lines; read them first, the order moves). T-66 is risky and wants the Architect's design first (`docs/consults/T-66.md` is there, bf5fd987): it changes `skills/atrio/SKILL.md`, a file of the CEO's, so a worker writes the page and the CEO's go is needed for the last head. Its area touches neither T-60 nor T-57. Is T-38 on `main` when the building begins, T-63 goes into it (the ticket, "Design").
- **T-50 is off my seat,** with the second Team Lead: worktree `.worktrees/T-50`, branch `issue/T-50`, **local only, never pushed**, head cb8766588167c35f09ff0413380fb0b72395fded; its merge is held at the moment. Private.
- **One at a time on this machine:** whole test runs, merges, live tests. **One line before each to both other Team Leads,** the move's tests whole too. The third ("Atrio TL 3rd", seat `tl-third`) has T-60 only. Are two ready to merge at once, T-60 goes first (the CTO). Reading and building go on beside them.
- **The VS Code extension 0.9.0:** the restart ends this window's panel. The CTO gives the moment, only when nothing of mine runs.
- **The road to 2.10** (`board/decisions/2026-12-31-directive-the-road-to-2-10-second-version.md`): my version of T-38 is kept as the readers passed it, its head in the ticket, before anything is mended because of the plain one. Each result begins with what was built and why, so that the CEO could tell someone else.
- **No usage credits:** at the plan's limit stop at a commit and tell the CTO (`board/decisions/2026-12-30-no-usage-credits-and-the-order-after-t-18.md`).
- **Small things beside a PASS** go to the CTO for the list. "One job stays whole" (T-60, T-61) is not in force before the CEO's `/atrio` window.
- **Merges:** a task without a file of the CEO's I merge myself once its readers pass and the public check is green at the last head, with `--on-github`. To the CTO only for an open must-fix, a second failed round, a stop, or a file of the CEO's.
- A push of `board/` alone needs no asking: `git status` first, and hold it while `.claude/atrio.json`, `.claude/skills/atrio-cto/SKILL.md`, `skills/atrio/STANDARD.md` or `skills/atrio/test_role_templates.py` shows as changed (the CEO's `/atrio` window).
- T-17 waits for the CEO's one use on the phone. NOBODY begins T-13, T-14, T-15, T-16, T-19 (TE-1.md).
- Old work, each needs a ticket and the CTO's word first: the old tests' list (`<private>/team-engine/larger-a-answer-2.md`); short piece 73 (`.worktrees/atrio-20261223-1-short73`); PR 11, 13, 14, 16; MergeFast's page; "Left for the backlog" of brief `atrio-20261222-6`; Retro 3bbb7036 only with the CEO's go.

## Waiting for
- From the CTO: the moment of the restart. From the CEO, through the CTO: the go for Retro.

## Decided, and where
- What 2.10 is and what left it: `board/decisions/2026-12-25-directive-use-2-10-first-complete-it-later.md`, `2026-12-25-directive-atrio-2-10.md` beside it, `board/tasks/TE-1/TE-1.md`.
- **Never pushed, for good:** every branch of the parked engine (backup `<private>/team-engine/backup-20261224/`), request 1's older branches and records, GuardQuote28 (e68c2105), GuardGaps171 (8d5005af). No detail of a guard gap and no figure of the benchmark goes into anything pushed. Nothing starts on the engine.
- **The lab and the benchmark:** no lab run spends on the benchmark's key, no sign-in file is copied, moved or made. On the Linux machine only the folder of T-8's live run is ours. In the benchmark's repository I read only `SIDE_C_NEEDS.md`. Nobody who builds, designs or reviews the engine sees a task or a result of the long test.
- The security program's settings: the CEO's alone.

## Known and written nowhere
- **How the tests run here:** with `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1` and `ATRIO_PUBLIC_CHECK=1`, in parts: `-p tools.check_parts --part <i>/12` behind the profile's command, in the background, 14 to 32 minutes. Parts of one file side by side: `<scratch>/t42-probe/all.sh` shows how. Another project's tests are never ended.
- Older worktrees and branches stay (`board/tasks/single/T-21.md`, `T-37.md`).
- `tools/atrio_tasks.py` runs from a worktree with `--project <main checkout>` behind the command.
- **Untracked files in the main checkout are not mine and are never committed as they are:** decision files (private: neither names nor numbers go anywhere), brief `atrio-20261222-24`, `docs/consults/atrio-20261222-20.md`, `merged.tar`, `.claude/settings.local.json.bak-*`.
- **Outside the repository, keep and never publish:** `<scratch>/step0` (UNTOUCHED), `<scratch>/atrio-t8-live-20261226` and `-run2`, `atrio-guardquote28-private/`, `gg171-*`, `gq28-*`, `atrio-linux-*`, `atrio-signing-v272-*`, `atrio-named-*`, `atrio-meeting-proof/`, `atrio-guard-live/`.
- The private-text list and the read token are opened by no worker and no reader. Whether an agent was compacted: `tools/atrio_spend.py compacted <id>`.
- A live try: `<scratch>/t42_live_prep.py` builds made-up projects and the plugin from a head, `t18_live_read.py` reads a call's stream. The prompt comes from a file by `<`, the working folder has a short path outside the temporary folder, the cap is 1. This machine's installed gauge is v2.8's and answers nothing on `booted`.

## Lessons
- A reader's small finding can hide a large one: the message about a deleted branch led to a `back` that did nothing after a squashed pull request (T-42). When a message sends someone somewhere, go there and try it.
- No command of a worker or reader takes longer than about four minutes. Tests in parts, at most four side by side, or I run the long one. Mends go to a fresh, narrow agent; the reader who checks its own findings is the exception.
- A reader that checks mends again and again gets compacted, and then its answer does not count (T-42).
- A case that I think of and put aside is tried first (T-42).
- A program's record says "done" only after the last thing that can fail (T-42).
- How far a test run is, is read from the collected list; its end is its own notice, never a line that says "exited" (T-50).
- A file of the CEO's (`ceo_gated`) is written by a worker on the branch, never by me or a script of mine (T-41).
- No shell command here may start or merely name the Claude program without need, nor run the interpreter with `-`: the guard refuses the whole call. Never the same end by another command.
- Staging and committing each in a command of its own, by full path, nothing else in it; never a write and what rests on it in one batch. Leave a worktree (`cd`) before it is removed.
- While a merge runs, nobody pushes outside `board/`. `[skip ci]` only on pushes that change `board/` alone; after a window of the CEO's run `skills/atrio/test_words_210.py` on `main`.
- A private task's branch, and this file about it: neutral words from the first line on (T-39).
- A worker's own list of what it did not build is where the holes are. Of two readers' findings on one head make one commit. Start the whole run only when no mend is due any more.
- Tell a reader in the brief: begin with the header itself, no code fence, no machine path; a folder of its own.
- A page that goes into a project is tried with other values than ours (T-40). What a program shows of a project is names, never values (T-41).
- `pytest -k` matches the file's and the folder's name too (T-42).
- A new skip in a test needs its line in `tools/test_known_skips.py`. A test that commits gives git a name of its own (T-41).
- Read the public check of a head before the next step rests on it (T-41).
