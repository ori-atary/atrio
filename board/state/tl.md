# TL state

Written only by the Team Lead at seat `tl`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-30, 22:50, T-18's live run 1 is good: all three roles booted; the practice Team Lead took its first task by itself. Seat generation 4.

## In work
- **The hold is lifted (the CTO, 30 December, late evening).** The CEO's window changed `STANDARD.md`, the CTO's page, `.claude/atrio.json` and `test_role_templates.py` (5a8653b3): none is T-18's, but the joined tree needs its tests. Before anyone restarts VS Code, when T-18 is in and all roles have saved: tell the CTO, who gives the moment.
- **T-18** (`board/tasks/TE-1/T-18.md`, 2 x 2, risky, design `docs/consults/T-18.md`). Worktree `.worktrees/T-18`, branch `issue/T-18` from 8cf77fbc, pushed, last head **852f6a61e0219f0127caddd305477f5979d54859**. No edit to it any more: a new head costs both readers and the whole run.
  - *Done:* built and mended (two workers, then me). One failed round, at 583dbefa. Both readers pass 852f6a61 (`a5d864e9ecea118bc` PASS, `ac0af5e99feaff462` PASS-WITH-MINORS), all recorded. Whole run at that head on Windows green: 9930 passed, 12 skipped.
  - *The live proof,* allowed by the CTO (numbers in the ticket). Everything lies in `<scratch>/t18-live`: `plugin` (built from the head, 83 files equal to the commit), the project `lantern` with a bare remote, `before.json`, the streams in `out/`. Read a stream with `<scratch>/t18_live_read.py <file>`, compare the outside with `<scratch>/t18_live_prep.py snapshot` and `compare`.
    - Run 1, seen: calls 1 to 4 good (the restart; eight questions; one page; the yes). The page named 47 files, exactly those 47 were written, no old one changed; the guard armed, the check exits 0, pushed. Outside only the gauge's copy appeared.
    - Calls 5 to 7, three boots, took no seat: Git Bash turned `/lantern-cto` into a file path. My way of starting, not the text. With `MSYS_NO_PATHCONV=1` exported, calls 8 (CTO), 9 (Architect) and 10 (Team Lead) were each refused at their test write with the path, and the gauge marked each as booted. **Run 1 is achieved.** Each `booted` was refused once first, because the roles had read two files in the shell and not with the Read tool.
    - The practice CTO then wrote ticket T-1 (`words()` refuses a negative number), a question for its CEO, committed, pushed and sent its Team Lead one line; that one took T-1 inside call 10 and builds it there (background command `bweap021u`, stop 2, session 29f2109c, stream `out/10-tl.jsonl`). So run 2 has begun by itself, after all three had booted.
    - **Next:** read how call 10 ended. Is T-1 not merged, go on in the same session, at most 3 calls and 10 altogether: in the folder `lantern`, `ATRIO_PY` unset, `MSYS_NO_PATHCONV=1`, `ROLEOPT_STATE_DIR=<scratch>/t18-live/state` and `ENABLE_CLAUDEAI_MCP_SERVERS=false` exported, the options of call 10 with `--resume <full session id>`; `out/` keeps one stream for each call. Wanted: a real reader, `record_review.py`, the merge by the project's own `merge.py`. Hold the reader's record, the merge commit and the remote against each other. A call that speaks of the plan's limit or extra usage: stop, tell the CTO.
    - Then: the outside compared again; the gauge's copy in the config folder (`atrio/gauge/`) taken away, only if nothing else is in it; one line to the CTO with the path, and one to the bench TL, who waits with a small live test.
  - *Known, not T-18's:* `merge.py` and `premerge.py` leave `.claude/atrio/tools/__pycache__/` in a project (T-49). If it gets committed and the merge refuses: say so, take the folder out of `lantern`, go on.
  - *For the result:* the 13 old tests that went, each with its reason (names: diff of the test names from 8cf77fbc); `area` widened by me with `atrio_adopt.py`, `skills/atrio/templates/`, `test_atrio_templates.py`, `docs/notes/project-copy.md`; should-fix 13 (section 8, step 3, where git ignores the record itself; for T-41) and 14 (section 6: an agent's hook lines stay); only the plugin's way in was tried, not the installer's; the first three boots failed by the way they were started; the Git Bash trap as a find; old wording in `docs/manual.md` (broken link to `charter.md`), `docs/vision.md`, a row of `docs/architecture.md` on sections 13 and 14; `docs/adopting-existing-roles.md` and `docs/releases.md` are T-41's; in a new project every merge is refused until its first tests exist.
  - *The merge:* the CEO's go for both `SKILL.md` files at the exact head, through the CTO; the joined tree needs its tests, since the CEO's window changed `STANDARD.md` and `test_role_templates.py` on `main`.
- **The CEO's orders of 30 December** (`board/decisions/2026-12-30-no-usage-credits-and-the-order-after-t-18.md`): after T-18 come T-49, T-50 (private: its text, and a habit of mine that holds until it is merged, `T-50-tl-habit.md`, lie in `<private>/team-engine/tickets/`; nothing of what it is about goes into a public line), T-41, T-42, T-38; no usage credits for any work; the second reader of risky tasks stays for good, the trial is over, so no result compares the two readers for it any more.
- **From now until T-18 is merged no project is set up from this checkout** (T-34).
- **The CTO's order, 27 December:** no merge without the CTO's word. A push of `board/` alone needs no asking: look at `git status` first, and hold it while `.claude/atrio.json`, `.claude/skills/atrio-cto/SKILL.md`, `skills/atrio/STANDARD.md` or `skills/atrio/test_role_templates.py` shows as changed (the CEO's `/atrio` window). After that window: `skills/atrio/test_words_210.py` on `main`.
- T-46 is passed over: not full, and the extension's.
- T-17 waits for the CEO's one use on the phone, at the CTO's acceptance. T-29 (8aa80402) and T-43 (f8e3adc0) are switched on since 5a8653b3 (30 December).
- NOBODY begins T-13, T-14, T-15, T-16, T-19: they left 2.10 (TE-1.md).
- Old work, not begun again without a word from the CTO; each needs a ticket first:
  - The old tests' list: name every changed old test, run none (`<private>/team-engine/larger-a-answer-2.md`, the CTO's yes `atrio-20261223-1/cto/51`).
  - Short piece 73: failed twice (6fda6445, 7e2886a9); a half-done mend lies uncommitted in `.worktrees/atrio-20261223-1-short73`. The rule that was missing: one table for all fields that the page's script reads, empty values not skipped, no browser for the altered-plan comparison.
  - PR 14's merge run; PR 11 at f0d628ba0821d570c7d432ee1c85d5b77359194e (its text must be corrected); PR 16's review (df53066f5f8c91589f523300e9b2285e11531d27); PR 13; MergeFast's page; "Left for the backlog" of brief `atrio-20261222-6`; v2.8's final spend was never told.
  - Retro 3bbb7036c0779073c25aa8f32b2b9eea02da6cc5: only with the CEO's go, after one run from an installed copy.

## Waiting for
- From the CTO: the CEO's go for both `SKILL.md` files at 852f6a61.
- From the CEO, through the CTO: the go for Retro.

## Decided, and where
- What 2.10 is and what left it: `board/decisions/2026-12-25-directive-use-2-10-first-complete-it-later.md`, `board/decisions/2026-12-25-directive-atrio-2-10.md`, `board/tasks/TE-1/TE-1.md`. ATRIO's own rules and releases need the CEO's second yes.
- T-1 to T-9, T-11, T-12, T-17, T-20 to T-22, T-24, T-25, T-27, T-29, T-31, T-32, T-33, T-34, T-36, T-37, T-39, T-40, T-43, T-44, T-45, T-48: built, heads and results in their tickets. T-9, T-21, T-31, T-36, T-37, T-39, T-44, T-45 and T-48 are accepted. T-8's live proof: `board/reviews/signing-words-2.10-linux-20261226-run2.md`; its limit is accepted, `T-8/cto/3`.
- Older lanes, contracts, minutes: `board/briefs/<brief>/lanes.md`. The ids of all messages handled before 2.10's words: this file at 339b9127.
- **Never pushed, for good:** every branch of the parked engine (There 0d3ecb9b, Never 505dc40b, Reply 44ea8c57 and 4c5d45ba, Owed 2298b6d1, Delivery 23a238a5; backup `<private>/team-engine/backup-20261224/`), request 1's older branches and records, GuardQuote28 (e68c2105), GuardGaps171 (8d5005af). No detail of a guard gap and no figure of the benchmark goes into anything pushed. Nothing starts on the engine, and none of its tests runs on Windows.
- **The bounds of the lab and the benchmark** (the CTO's and the bench TL's words): no lab run spends on the benchmark's key, only the CTO opens it, and no sign-in file is copied, moved or made. On the Linux machine only the folder of T-8's live run is ours; nobody lists, reads or starts anything else there. In the benchmark's repository I read only the one file named to me (`SIDE_C_NEEDS.md`). Nobody who builds, designs or reviews the engine sees a task or a result of the long test.
- The security program's settings are the CEO's alone: no role changes them, looks for a way round them, or asks an agent to.

## Known and written nowhere
- **How the tests run here:** with `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1` and `ATRIO_PUBLIC_CHECK=1`, in parts side by side: `-p tools.check_parts --part <i>/<n>` behind the profile's command. Twelve at once, in the background: 14 minutes, or 32 while another project's tests run (those are never ended).
- **Worktrees and branches:** 12 older copies stay, each with its reason in the lists in `board/tasks/single/T-21.md` and `T-37.md`. In three of them (`t-25`, `t2-live`, `atrio-20261216-2-spend`) the guard refuses me the open file that nobody needs any more; no other way is tried. 13 branches that are on `main` stay (`T-37.md`), and all that are not.
- `tools/atrio_tasks.py` runs from a worktree with `--project <main checkout>` behind the command, not before it.
- **Untracked files in the main checkout are not mine and are never committed as they are:** decision files (private: neither their names nor their numbers go anywhere), brief `atrio-20261222-24`, `docs/consults/atrio-20261222-20.md`, `merged.tar`, `.claude/settings.local.json.bak-*`.
- **Outside the repository, keep and never publish:** `<scratch>/step0` (UNTOUCHED), `<scratch>/atrio-t8-live-20261226` and `-run2`, `atrio-guardquote28-private/`, `gg171-*`, `gq28-*`, `atrio-linux-*`, `atrio-signing-v272-*`, `atrio-named-*`, `atrio-meeting-proof/`, `atrio-guard-live/`.
- The private-text list and the read token in the installation's folder are opened by no worker and no reader.
- Whether an agent was compacted: `tools/atrio_spend.py compacted <id>`.
- GitHub's API: only the merge tool asks it often; one call for a list of runs is fine.

## Lessons
- Commit the docs before the reading, so that both readers see the last commit (the CTO, 30 December).
- Never put a write and the step that rests on it into one batch.
- No shell command here may start or merely name the Claude program without need, nor run the interpreter with `-`: the guard refuses the whole call, and nothing in it runs (twice on 2026-12-26).
- The merge tool wants the verdict at the last commit that changes code: a docs commit may lie on top, but a verdict on its head is not read.
- A new skip in a test needs its line in `tools/test_known_skips.py`; a worker is told so.
- While a merge run puts a commit on the newest base, do not push `main`, not even the board.
- A branch that may not go to GitHub is tested on Windows alone: run it on Linux first, and tell the CTO that price.
- A private task's branch: neutral words from the first line on, in comments, test names, docs and commit messages; rewriting them later cost a round (T-39).
- Tell a reader in the brief: begin with the header itself, no code fence, no machine path; the recording program refused an answer for that (T-44).
- After a guard's refusal never the same end by another command, not even for a plain mistake.
- `[skip ci]` only on pushes that change `board/` alone. Name the head that a search or a reader read, always.
- A worker's own list of what it did not build is where the holes are: of T-29's, one was a wrong yes. Read it against the ticket before any reader starts.
- A guard on shell habits blocks a command that stages or commits and holds a search or a long text behind it: staging and committing in a command of its own, a long message from a file. What is blocked has done nothing, so nothing that rests on it goes into the same batch.
- A commit with `[skip ci]` that changes a page or a skill can turn `main` red unseen: after a window of the CEO's run `skills/atrio/test_words_210.py` on `main`.
- A value or a rule that another page defines is never described anew, only named with that page: one line in my own words on `autocompact` cost T-33 a failed round.
- Of two readers' findings on one head make one commit: each new head costs both readers and the whole run. A small should-fix after the last PASS goes into the result.
- A page that goes into a project is tried with other values than ours: another board, branch and setting. Both readers of T-40 found our own values left on one.
- Start the whole run only when no mend is due any more, and after the last edit once.
- Two readers at once share one scratch folder: each is told to use folder names of its own. In T-36 one altered the other's copy, and the runs had to be repeated.
- "The same tests are on `main`" is said only after their cases are compared, not their names (T-37).
