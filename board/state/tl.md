# TL state

Written only by the Team Lead at seat `tl`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-01, both readers pass T-42 at 0b7eff6e, the comparison is done, the last mends are due; T-50 waits for T-67. Seat generation 6.

## In work
- **T-42** (`board/tasks/TE-1/T-42.md`; design `docs/consults/T-42.md`, newest in the main checkout). Worktree `.worktrees/T-42`, branch `issue/T-42`, from 2197ba2d06ec4e6b2d8005a5a708c9ef729466ee, head **0b7eff6edd8d8851a4e23507bdbce0df86c9e3a2**, pushed. Its 217 tests (with `test_known_skips.py`) are green here.
  1. **Two failed rounds are behind it,** at eb0e67ea and 87f57771, both in one part: `_settle` in `atrio_bring.py`, which puts a merge right that git left half done (`board/reviews/issue-T-42-*`; the second, with the CTO's decision, in the ticket above "Proof"). Built anew in the Architect's exact form. **The CTO's limit: one more must-fix in this part, found by a reader, and the part goes:** the program then stops after a broken-off merge and says what to type; the CTO changes key result 2. A fault elsewhere goes the usual way.
  2. **Both readers pass 0b7eff6e: that is our version,** and its head stands in the ticket. The first `ac177414a4133adb2` (`round: 1`), the second `ad39656e399e178a8` (`fable`, `round: 2`). Its public check is not read to its end yet.
  3. **The one round of mends after the comparison.** Built already, not pushed: 0994d823 (the small points of both readers; a stop at a file that carries git's mark "do not look"). Still to do: six changes of words to both `SKILL.md`, ready in `docs/consults/T-42.md`, "The two finished pages" (1c34d2b5), and "never removes or rewrites a hook" in section 1 of `/atrio`, **running: worker `afaaf17089195a399`** (`<scratch>/t42-words.md`, same worktree, only the two pages); and by me, in the program: a `NOTE` under every `STOP` in the middle of a move, file errors too; the two lines that remove the copy carry `git -C "<project>"`; and the ticket's list "Mended in ours now", in `atrio_bring.py` and the guide, by me. Then the move's tests whole, `tools/premerge.py private`, push, both readers on 0b7eff6e...head; does `tools/record_review.py` refuse because one was compacted, a new one. FAIL on these mends goes to the CTO. `atrio_bring.py` onto the list `risky` is with the CTO already.
  4. The last commits of the two `SKILL.md`: f3ed24a8 (`/atrio`), 43ed607e (`/compaction-roleopt`).
  5. **The comparison is done:** ours 0 serious faults and 11 small ones, the plain one 2 and 7; `## Beside a plain session` in the ticket says what is mended now and what is left. Answer and key lie in `<private>/team-engine/plain/T-42/`.
  6. The CEO's go for both `SKILL.md`, **after** those mends (through the CTO: the branch's head and the last commit that changed each file). The live try once, capped, one line to the CTO first: a role boots in a moved made-up project, and what `/atrio` says first (closes T-41's key result 1). Merge with `--on-github`.
  - For the result: what only one reader found: the first A2, A4, A5, A6, A10, the links, the filter trials; the second B3, B5, B6, a page that `roles` writes over, and git's stale index (the second failed round). The area grew by four pages. To the CTO went: `atrio_bring.py` onto the list `risky`; to the Architect: a row in `docs/architecture.md` after the merge. Not tried: real symbolic links outside the public check, submodules in the program (the setting against them has no test), two runs of `in` at once.
- **The plain session's version** may be read now; no reader of ours hears of it while ours is open.
- **T-50 is off my seat:** its merge goes to the second Team Lead with branch and worktree, once T-67 is in; until then this note stays. Private; `<private>/team-engine/tickets/`, `T-50-result.md` with three marks `@@` to fill. **Keep:** worktree `.worktrees/T-50`, branch `issue/T-50`, **local only, never pushed**, head **cb8766588167c35f09ff0413380fb0b72395fded**, both readers' PASS (f71c94f3, 7924559c). The next merge run says that it clears a dead run's folder: that one is mine, and right.
- **My order, by name and never by `next`: T-42, then T-66, T-65, T-59, T-51.** The second Team Lead is open (the CTO, 2027-01-01; its window "/atrio-tl team lead for ATRIO", seat `tl-second`): T-67 and what follows it there are its own (`board/tasks/TE-1/TE-1.md`, ee57b85d). Its branches, worktrees and agents I leave alone. One task in work, no second worker beside it for another one.
- **One at a time on this machine:** whole test runs, merges, live tests. **One line to the second Team Lead before each,** the move's tests whole too, and one from it to me. Reading, lists and building go on beside them (the CEO, 1 January).
- **More than 15 minutes with nothing to do:** one line to the CTO, saying what I wait for.
- **The VS Code extension 0.9.0:** the restart ends this window's panel. The CTO gives the moment, only when nothing of mine runs.
- **The road to 2.10** (`board/decisions/2026-12-31-directive-the-road-to-2-10-second-version.md`): my version of T-42 and of T-38 is kept as the readers passed it, its head in the ticket, before anything is mended because of the plain one. Each result begins with what was built and why, so that the CEO could tell someone else.
- **No usage credits:** at the plan's limit stop at a commit and tell the CTO (`board/decisions/2026-12-30-no-usage-credits-and-the-order-after-t-18.md`).
- **Small things beside a PASS** go to the CTO for the list; an untrue sentence is mended before the merge. "One job stays whole" (T-60, T-61) is not in force before the CEO's `/atrio` window.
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
- The security program's settings are the CEO's alone.

## Known and written nowhere
- **How the tests run here:** with `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1` and `ATRIO_PUBLIC_CHECK=1`, in parts: `-p tools.check_parts --part <i>/12` behind the profile's command, in the background, 14 to 32 minutes. The move's tests alone: `<scratch>/t42-probe/all.sh`, about ten minutes. Another project's tests are never ended.
- 12 older worktrees and 13 branches stay, each with its reason in `board/tasks/single/T-21.md` and `T-37.md`.
- `tools/atrio_tasks.py` runs from a worktree with `--project <main checkout>` behind the command.
- **Untracked files in the main checkout are not mine and are never committed as they are:** decision files (private: neither names nor numbers go anywhere), brief `atrio-20261222-24`, `docs/consults/atrio-20261222-20.md`, `merged.tar`, `.claude/settings.local.json.bak-*`.
- **Outside the repository, keep and never publish:** `<scratch>/step0` (UNTOUCHED), `<scratch>/atrio-t8-live-20261226` and `-run2`, `atrio-guardquote28-private/`, `gg171-*`, `gq28-*`, `atrio-linux-*`, `atrio-signing-v272-*`, `atrio-named-*`, `atrio-meeting-proof/`, `atrio-guard-live/`.
- The private-text list and the read token are opened by no worker and no reader. Whether an agent was compacted: `tools/atrio_spend.py compacted <id>`.

## Lessons
- No command of a worker or reader takes longer than about four minutes. Tests in parts, at most four side by side, or I run the long one. Mends go to a fresh, narrow agent; the reader who checks its own findings is the exception.
- A reader that checks mends again and again gets compacted, and then its answer does not count (T-42).
- A flag or a case that I think of and put aside is tried first: one of them was the second failed round (T-42).
- How far a test run is, is read from the collected list; its end is its own notice, never a line that says "exited" (T-50).
- A file of the CEO's (`ceo_gated`) is written by a worker on the branch, never by me or a script of mine (T-41).
- No shell command here may start or merely name the Claude program without need, nor run the interpreter with `-`: the guard refuses the whole call. Never the same end by another command.
- Staging and committing each in a command of its own, by full path, nothing else in it; never a write and what rests on it in one batch. Leave a worktree (`cd`) before it is removed.
- While a merge runs, nobody pushes outside `board/`. `[skip ci]` only on pushes that change `board/` alone; after a window of the CEO's run `skills/atrio/test_words_210.py` on `main`.
- A private task's branch, and this file about it: neutral words from the first line on (T-39).
- A worker's own list of what it did not build is where the holes are. Of two readers' findings on one head make one commit. Start the whole run only when no mend is due any more.
- Tell a reader in the brief: begin with the header itself, no code fence, no machine path; a folder of its own.
- A value or a rule that another page defines is only named with that page (T-33). A page that goes into a project is tried with other values than ours (T-40). What a program shows of a project is names, never values (T-41).
- A new skip in a test needs its line in `tools/test_known_skips.py`. A test that commits gives git a name of its own (T-41).
- Read the public check of a head before the next step rests on it (T-41).
