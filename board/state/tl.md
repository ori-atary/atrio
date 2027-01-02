# TL state

Written only by the Team Lead at seat `tl`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-02, 15:21 by the clock. Seat generation 6. No test of mine on this PC; two readers of mine look at T-63's mends.

## In work
- **T-63 is in work, risky** (`/atrio` asks whether to fetch the newest release). Worktree `.worktrees/T-63`, branch `issue/T-63`, pushed at 5743ecef. All is written, the Architect's points are in; both readers said FAIL at a293c33d (first a4b0ca7a57ca0f6ad; second a84ad9ab04198229b, `fable`), one round of mends. **Now:** green at 5743ecef; both look at the mends since 15:21. The first says FAIL: a mend went too far (first failed round, recorded). Root: section 1 must say what a *finished* move is (`closed`, or `in` without `room`), not list unfinished states. Wait for the second, then one mend: the phrase in `test_when_the_newest_release_is_not_offered` by me, the page by a fresh worker; push, green, both look again. A second failed round or the same kind again: to the CTO. **Then:** `wait T-63 --on cto`, `take T-52`. After the lean run the live proof (ticket, point 11, and the design's two cases more); its row in `docs/adopting.md` ("not been seen live") is then out of date: mended with T-52, not after a PASS; the CEO's go through the CTO with the sentences for the screen word for word; the merge. **For the CTO's list and the Architect:** `docs/architecture.md` line 239 and `docs/INDEX.md`, T-18 and T-38, still say that T-63 is not built; the second reader's line for `docs/trust.md`.
- **The CTO's order for me:** T-63, and beside it what is left of T-52: its words are in force, so only the proof from real tasks and stale lines (`docs/INDEX.md`, "nothing built"). `take` refuses it while T-63 is in work: take it when T-63 waits for the lean run. The proof is gathered: `<scratch>/t52-proof.md`. T-51 is blocked by T-83.
- **2 January (the CTO, 14:20):** the third lean run began at about 14:25 and lasts up to 3.5 hours: NO test, trial or live call on this PC until the CTO's line; GitHub is free. A merge now outlives up to ten pushes of the board alone (T-79). T-63's live proof and the plain sessions come after it.
- The older worktrees in `git worktree list` belong to the old work below; the 2nd's are its own. T-51 is taken by name, never by `next` (the last lines of `board/tasks/TE-1/TE-1.md` first).
- **GitHub since T-70:** a push runs on Linux alone, on all three systems only with `[all systems]` in the last commit's message.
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
- The CTO: the lean run has ended.
- From the CEO, through the CTO: the go for Retro.

## Decided, and where
- What 2.10 is and what left it: `board/decisions/2026-12-25-directive-use-2-10-first-complete-it-later.md`, `2026-12-25-directive-atrio-2-10.md` beside it, `board/tasks/TE-1/TE-1.md`.
- **Never pushed, for good:** every branch of the parked engine (backup `<private>/team-engine/backup-20261224/`), request 1's older branches and records, GuardQuote28 (e68c2105), GuardGaps171 (8d5005af). No detail of a guard gap and no figure of the benchmark is ever pushed. Nothing starts on the engine.
- **The lab and the benchmark:** no lab run spends on the benchmark's key, no sign-in file is copied, moved or made. On the Linux machine only the folder of T-8's live run is ours. In the benchmark's repository I read only `SIDE_C_NEEDS.md`. Nobody who builds, designs or reviews the engine sees a task or a result of the long test.
- The security program's settings: the CEO's alone.

## Known and written nowhere
- **How the tests run here:** with `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1` and `ATRIO_PUBLIC_CHECK=1`, in parts: `-p tools.check_parts --part <i>/12` behind the profile's command, in the background, 14 to 32 minutes.
- `tools/atrio_tasks.py` runs from a worktree with `--project <main checkout>` behind the command.
- **Untracked files in the main checkout are not mine and are never committed as they are:** decision files (private: neither names nor numbers go anywhere), brief `atrio-20261222-24`, `docs/consults/atrio-20261222-20.md`, `merged.tar`, `.claude/settings.local.json.bak-*`.
- **Outside the repository, keep and never publish:** `<scratch>/step0` (UNTOUCHED), `<scratch>/atrio-t8-live-20261226` and `-run2`, `atrio-guardquote28-private/`, `gg171-*`, `gq28-*`, `atrio-linux-*`, `atrio-signing-v272-*`, `atrio-named-*`, `atrio-meeting-proof/`, `atrio-guard-live/`.
- The private-text list and the read token are opened by no worker and no reader. Whether an agent was compacted: `tools/atrio_spend.py compacted <id>`.
- A live try: `<scratch>/t42_live_prep.py` builds made-up projects and the plugin from a head, `t18_live_read.py` reads a call's stream. The prompt comes from a file by `<`, the working folder has a short path outside the temporary folder, the cap is 1. The newest form of a call: `<work drive>/atrio-t59/out/SEEN-2.md` and this session's log of 2 January, 08:13. Each try gets a folder, a state folder and a plugin of its own.

## Lessons
- **Never `git pull` in the main checkout.** Only `git fetch origin main`, `git merge --ff-only origin/main`, and `git log -1` before a push.
- A limit of a program stands once, in its head, and each form named there has a test (T-64).
- A small finding can hide a large one. When a message sends someone somewhere, go there and try it (T-42).
- No command of a worker or reader takes longer than about four minutes. Tests in parts, at most four side by side, or I run the long one. Mends go to a fresh, narrow agent; the reader who checks its own findings is the exception, and one that checks again and again gets compacted: then its answer does not count (T-42).
- A file of the CEO's (`ceo_gated`) is written by a worker on the branch, never by me or a script of mine (T-41).
- No shell command here may start or merely name the Claude program without need, nor run the interpreter with `-`: the guard refuses the whole call, a brief in a here-document too: write a brief with the Write tool. Never the same end by another command.
- Staging and committing each in a command of its own, by full path, nothing else in it; never a write and what rests on it in one batch. **Look at `git log --stat origin/main..HEAD` first, push in the next command:** on 2 January two docs commits of the Architect's went out with mine, unchecked. Leave a worktree (`cd`) before it is removed.
- While a merge runs, nobody pushes outside `board/`. `[skip ci]` only on pushes that change `board/` alone; after a window of the CEO's run `skills/atrio/test_words_210.py` on `main`.
- A worker's own list of what it did not build is where the holes are. Of two readers' findings on one head make one commit.
- Tell a reader in the brief: begin with the header itself, no code fence, no machine path; a folder of its own.
- Before each merge: look at the branch's own public check, and run the repository-wide tests here (`tools/rename/test_name_check.py` too) (T-66).
- A merge commit on a branch is refused by the merge tool: never merge `main` into it.
- A new skip in a test needs its line in `tools/test_known_skips.py`.
- Before blaming another file for a red name check, ask its own function which line it is: it was my own test (T-63).
- Ask the program for the reason it has; never work the same state out beside it (T-66).
- "Keep the PC quiet" in a brief is not enough: say that a shell loop over a log is load too. One of a helper's ran ten minutes into the timed test (T-52; the CTO knows).
- What Claude Code writes into its log is seen only live: the made-up logs knew one form of a refusal, and the real one had two (T-64). A new check on a log gets one short live run before its readers.
- A list of cases in a text leaves one out (T-59, three times). Say the rule for all.
- An instruction to judge ("where you cannot tell") held in three sessions of four; sentences given word for word held in every one. What must hold gets fixed words (T-59).
