# TL state

Written only by the Team Lead at seat `tl`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-27, 11:55, both readers passed T-33 at 230fc15e. Seat generation 4.

## In work
- **T-33** (`board/tasks/TE-1/T-33.md`, 2 x 2, risky, two readers; design `docs/consults/T-18.md`, part B and "after T-32"; CEO-69 is a yes). Branch `issue/T-33`, worktree `.worktrees/T-33`, pushed at 230fc15ef338bc961613ad69d2f0f7282c853f93.
  - *Readers,* all answers recorded: the first, `a216833e9cbbfd5db`: FAIL at b5ad263b, PASS-WITH-MINORS at 18aff18e, PASS at 7a65cf3a. The second, `a782ff75bead3a304`: FAIL at 18aff18e, FAIL at 7a65cf3a: one untrue line of mine on `autocompact`. **That is the first failed round;** the rule that was wrong: a value defined on another page was described anew, now the head points there. After a second one nothing is merged and the CTO decides. Both passed 230fc15e: the first PASS, the second PASS-WITH-MINORS (left for the result: "positive" is missing where `autocompact` is refused and described).
  - *Tests:* at 18aff18e 9,971 passed, 57 skipped; the whole run at 230fc15e is on (`<scratch>/t33/r<i>.txt`), slow, since another project fills the machine.
  - *Then:* the whole run green, the merge with `--on-github` (`tools/plugin_check.py` is proven only there), the result, `built`, the worktree, one line to the CTO.
  - *Trial, only the first found:* the settings had no test against ours; settings that no longer fit the values were not named; `docs/architecture.md`. *Only the second:* five refusals without a test; model ids typed in; the board's refusal in another file's words; the ten keys described nowhere; `PROJECT.md` missing in the note.
  - *For the result:* a settings file that is there never changes (it is named); no tickets' folder and no `PROJECT.md` until T-40 and T-34, nor `docs/gauge.md` and `docs/trust.md`; `~/.claude` in a page is wrong where the config folder is elsewhere; a later line in `this_project` reaches no page that is there; `--replace` sets an agent's `autoCompactWindow` back to ours (both for T-18's text); rule 15 of `docs/architecture.md` could name the roles step (the Architect); "into the public ticket one neutral line" in the Team Lead's page is of the kind of CEO-69 and not among its six (the CTO); no live session.
- T-48 (4892c5f3), T-43 (f8e3adc0) and T-17 (its docs at d0e63b7f) are built; results in their tickets. T-17 waits for the CEO's one use on the phone, at the CTO's acceptance. T-43 is switched on nowhere; its result holds the lines for the window.
- **From the CTO, 2026-12-26, after T-29:** CEO-69 is a yes: T-33 is free up to its merge. After it what `next` gives; T-46 belongs to the extension's Team Lead.
- T-29 (8aa80402) is switched on nowhere: the key comes in an `/atrio` window; what is open stands in its ticket.
- NOBODY begins T-13, T-14, T-15, T-16, T-19: they left 2.10 (TE-1.md).
- Old work, not begun again without a word from the CTO; each needs a ticket first:
  - The old tests' list: name every changed old test, run none (`<private>/team-engine/larger-a-answer-2.md`, the CTO's yes `atrio-20261223-1/cto/51`).
  - Short piece 73: failed twice (6fda6445, 7e2886a9); a half-done mend lies uncommitted in `.worktrees/atrio-20261223-1-short73`. The rule that was missing: one table for all fields that the page's script reads, empty values not skipped, no browser for the altered-plan comparison.
  - PR 14's merge run; PR 11 at f0d628ba0821d570c7d432ee1c85d5b77359194e (its text must be corrected); PR 16's review (df53066f5f8c91589f523300e9b2285e11531d27); PR 13; MergeFast's page; "Left for the backlog" of brief `atrio-20261222-6`; v2.8's final spend was never told.
  - Retro 3bbb7036c0779073c25aa8f32b2b9eea02da6cc5: only with the CEO's go, after one run from an installed copy.

## Waiting for
- From the CEO, through the CTO: the go for Retro.

## Decided, and where
- What 2.10 is and what left it: `board/decisions/2026-12-25-directive-use-2-10-first-complete-it-later.md`, `board/decisions/2026-12-25-directive-atrio-2-10.md`, `board/tasks/TE-1/TE-1.md`. ATRIO's own rules and releases need the CEO's second yes.
- T-1 to T-9, T-11, T-12, T-17, T-20 to T-22, T-24, T-25, T-27, T-29, T-31, T-32, T-39, T-43, T-44, T-45, T-48: built, heads and results in their tickets. T-9, T-21, T-31, T-39, T-44 and T-45 are accepted. T-8's live proof: `board/reviews/signing-words-2.10-linux-20261226-run2.md`; its limit is accepted, `T-8/cto/3`.
- Older lanes, contracts, minutes: `board/briefs/<brief>/lanes.md`. The ids of all messages handled before 2.10's words: this file at 339b9127.
- **Never pushed, for good:** every branch of the parked engine (There 0d3ecb9b, Never 505dc40b, Reply 44ea8c57 and 4c5d45ba, Owed 2298b6d1, Delivery 23a238a5; backup `<private>/team-engine/backup-20261224/`), request 1's older branches and records, GuardQuote28 (e68c2105), GuardGaps171 (8d5005af). No detail of a guard gap and no figure of the benchmark goes into anything pushed. Nothing starts on the engine, and none of its tests runs on Windows.
- **The bounds of the lab and the benchmark** (the CTO's and the bench TL's words): no lab run spends on the benchmark's key, only the CTO opens it, and no sign-in file is copied, moved or made. On the Linux machine only the folder of T-8's live run is ours; nobody lists, reads or starts anything else there. In the benchmark's repository I read only the one file named to me (`SIDE_C_NEEDS.md`). Nobody who builds, designs or reviews the engine sees a task or a result of the long test.
- The security program's settings are the CEO's alone: no role changes them, looks for a way round them, or asks an agent to.

## Known and written nowhere
- **How the tests run here:** with `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1` and `ATRIO_PUBLIC_CHECK=1`, in parts side by side: `-p tools.check_parts --part <i>/<n>` behind the profile's command. Twelve parts at once took 14 minutes on 2026-12-26 (20 cores, 9,354 passed, 57 skipped), ten took 28 while the machine was busy: twelve, in the background.
- **Worktrees:** 15 older ones stay, each with its reason in the list in `board/tasks/single/T-21.md`. `T-31` is merged; this window stood in it until 2026-12-26, so it goes with T-37, the next cleanup. No branch is deleted, the local `ceo-trio` ones neither, until the CTO says so. `t2-live`: the guard did not let me delete its probe, no other way is tried.
- `tools/atrio_tasks.py` runs from a worktree with `--project <main checkout>` behind the command, not before it.
- **Untracked files in the main checkout are not mine and are never committed as they are:** decision files (private: neither their names nor their numbers go anywhere), brief `atrio-20261222-24`, `docs/consults/atrio-20261222-20.md`, `merged.tar`, `.claude/settings.local.json.bak-*`.
- **Outside the repository, keep and never publish:** `<scratch>/step0` (UNTOUCHED), `<scratch>/atrio-t8-live-20261226` and `-run2`, `atrio-guardquote28-private/`, `gg171-*`, `gq28-*`, `atrio-linux-*`, `atrio-signing-v272-*`, `atrio-named-*`, `atrio-meeting-proof/`, `atrio-guard-live/`.
- The private-text list and the read token in the installation's folder are opened by no worker and no reader.
- Whether an agent was compacted: `tools/atrio_spend.py compacted <id>`.
- GitHub's API: only the merge tool asks it often; one call for a list of runs is fine.

## Lessons
- Write each new order into this file when it comes, not at the turn's end.
- Never put a write and the step that rests on it into one batch.
- No shell command here may start or merely name the Claude program without need, nor run the interpreter with `-`: the guard refuses the whole call, and nothing in it runs (twice on 2026-12-26).
- A search for a text inside another finds too much ("yes" in a long message): match whole texts or ids before a number is told.
- Read the branch's own public run before a reader starts: T-8's was red twice, unseen.
- The merge tool wants the verdict at the last commit that changes code: a docs commit may lie on top, but a verdict on its head is not read.
- A new skip in a test needs its line in `tools/test_known_skips.py`; a worker is told so.
- Never cut or join a branch by a merge commit: the merge tool wants a straight line on `main`.
- Two branches that do not conflict in git can still break each other: run the later one's tests on top of the earlier one before a row of merges.
- While a merge run puts a commit on the newest base, do not push `main`, not even the board.
- A branch that may not go to GitHub is tested on Windows alone: run it on Linux first, and tell the CTO that price.
- After a second FAIL on one place: a stricter rule, not one more case.
- A private task's branch: neutral words from the first line on, in comments, test names, docs and commit messages; rewriting them later cost a round (T-39).
- A page about a rule says how the program judges, never what comes of single cases: that was untrue twice (T-39).
- Tell a reader in the brief: begin with the header itself, no code fence, no machine path; the recording program refused an answer for that (T-44).
- After a guard's refusal never the same end by another command, not even for a plain mistake.
- `[skip ci]` only on pushes that change `board/` alone. Name the head that a search or a reader read, always.
- After a hand-over work on at once: an idle window does not compact by itself.
- A worker's own list of what it did not build is where the holes are: of T-29's, one was a wrong yes. Read it against the ticket before any reader starts.
- A guard on shell habits blocks a command that stages or commits and holds a search or a long text behind it: staging and committing in a command of its own, a long message from a file. What is blocked has done nothing, so nothing that rests on it goes into the same batch.
- GitHub's answer on a run is long: print its status and conclusion only.
- A commit with `[skip ci]` that changes a page or a skill can turn `main` red unseen: after a window of the CEO's run `skills/atrio/test_words_210.py` on `main`.
- An agent idle over five minutes with a long window is not woken for more than a small rest.
