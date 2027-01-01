# Architect state

Written only by the Architect, anew at each hand-over. Public: name a file outside the repository by a placeholder, never a machine path. **Handed over in place, 2027-01-01, in the afternoon.** "Private" below is the folder `team-engine/` in the installation's private folder.

## In work
No agent and no command of mine runs. Nothing of mine is uncommitted.

**FIRST, the CTO's order of 2027-01-01, in the afternoon: TE-4, the task window in VS Code** (`board/tasks/TE-4/`, `board/decisions/2027-01-01-directive-the-task-window.md`, the CEO's "ship it"). Cut: T-73 the tree (now), T-72 ATRIO's command that hands out all about a task as data (after T-68, the second seat), T-74 the window (after T-72 and the CEO's yes to pictures). Wanted of me:
- *Does the cut fit?* A few lines to the CTO.
- *The design of T-72,* `docs/consults/T-72.md`, **the form of the data first:** both sides build on it. The hard part: the step a task is in, with its times, and what it waits for, written by programs at the moment it happens and never invented. And which `area` it needs. Path to the CTO and to "Atrio TL 2nd".
- Before it: read my own page anew (`6d0e6e81`).
The cut is answered: it fits. **The design is a draft on disk, `docs/consults/T-72.md`, uncommitted;** its last part lists what to check in the code.

**0. No push of docs until the CTO says that T-60 is in.** This file alone may go.

**1. Then, in one commit of docs:** in `docs/INDEX.md` the rows of T-58 and T-60 still say "nothing built" (T-58: `10a908a0`), and the row of `T-51-T-52-words` calls the words of T-60 a draft: they are in force since `6d0e6e81`.

**2. T-66, `/atrio` by the CEO's two questions.** I read the finished page at `1a07a7f6`: it fits, with three sentences to change ("other files" can't say which is newer; no "nothing to update"; "probably" from another computer). "Atrio TL 1st" has that and need not ask me again. When it is merged: a line in `docs/consults/T-41.md`, that the first three lines of `drift` are replaced; the row in `INDEX`. T-63 stays a task of its own while T-38 is not on `main`.

**3. T-70, the public check ends sooner:** my design `docs/consults/T-70.md`, built by the third seat. When it is in, I mend `docs/adopting.md` (row "The public check"), `docs/architecture.md` (section 1, rule 12) and `docs/releases.md` (step 6: the tag's commit gets a small run, so the full one is started by hand). `check.yml` needs the CEO's go.

**4. T-68, a merge with a project's own test command:** design accepted, `docs/consults/T-68.md`, after T-62, before T-53. When it is in, A24's point 1 in `docs/architect-findings.md` and `INDEX` get a line. T-69 is dropped.

**5. T-71, the smallest tasks with one reader and no design:** new, 2 x 1, risky, after T-60 and T-68. It touches what the merge tool asks for, so a design of mine is likely to be asked. Read only its head so far.

**6. Private tasks:** T-62 is built (`a0f9cc89`), held by me against its design and against T-50 as it went in: it fits. T-65 has its design (`tickets/find-229-design.md`). Nothing of their subject into a public file. The bench's ATRIO is pinned.

**7. The road to 2.10** (`board/decisions/2026-12-31-directive-the-road-to-2-10-second-version.md`). Designs: `docs/consults/T-51.md`, `T-52.md`, `T-60.md`. T-51's words and my fifth proposal wait in private `architect-scripts/` (`words_51_52_with_*`, run by `words_51_52.py`: `check`, `page`, `apply`) for the CEO's next window, now with those of T-71. T-64 waits for a plain session that has really run. Private `plain/`: start sheets, tasks, `compare.md`, and `plain_trial.py`.

**The next look at the whole** counts from `e824477c` (T-57); merged since: T-58. Due after ten, and before the release. The last one: A24.

**Later, each on its cause:**
- The made-up project again after T-42: private `architect-scripts/fresh_project.py`, then `first_merge_py.py` (argument 1 the project, 2 a real review file for its header). Only the second one's merges count.
- The trials for T-38 and T-42, private `architect-scripts/`: `bring_trial.py`, `bring_back.py`, `fetch_trial.py` (needs the network); `gauge_swap.py` again before each release.
- Conventions 1, 2, 3, 6 and 9 of `docs/architecture.md` stand in `docs/trust.md` too. They leave the first page once the CEO has gone through the second.
- Item 185 (no old context is loaded again): consult `atrio-20261222-22-6`, section 16; when its pieces are on `main`, `docs/architecture.md` and the cache's rows in `docs/harness-facts.md`.
- The records on a branch `board`: `docs/consults/atrio-20261222-22-4.md`, then rule 6 of `docs/architecture.md` and `docs/merge-tool.md`. The log of decisions (item 183): `-22-5`.
- When PR 11 merges: convention 11's "Held by". When PR 14 has: its line in `docs/INDEX.md`.
- For the release: items 155 and 158 against `docs/gauge.md`; the gauge's lines on a seat's command (`docs/gauge-failures.md`).
- Rows owed in `docs/harness-facts.md`: a headless session woken by a background command (`atrio-20261223-1/tl/17`); `boot_gate` (`-18-1`); v2.7's signing runs 2 and 3, on the CTO's word. A forward line on `-17-2` before the bench's gate 3. The old gauge keys go in v3.0 (item 130).
- In no task yet: `/roadmap-page` speaks of briefs and grants; the guard's messages name I1 to I9; A24, points 4 and 5.

## Waiting for
- **The Team Lead:** the word that tests on Windows which use `tools/fixtures/engine_project.py` may run again (`atrio-20261223-1/tl/299`).
- **The CTO:** whether a failed command that has no post-tool hook matters (`/architect/221`); `scale.md` (`/architect/76`); `docs/project-map.md` and what "a public interface" means, if the CTO wants them.
- **The CEO,** through the CTO: the trust page, part 3; the guard's place among git's hooks; before strangers use ATRIO, whether releases are signed (item 214).
- **A person:** delete the folder `helper-use-20261223` and my probe folder `atrio-plain-probe` at the root of the second drive.

## Decided, and where
All in `board/decisions/` where no other place is named.
- **The CEO's window of 2027-01-01** put the words of T-60 in force and made the list `risky` exact (`d212cdf6`); `sign_turns.py` and the gauge stayed on it, and no page names the old entries. Its record: `.claude/atrio_record_2027-01-01.md`.
- **The CEO's orders of 2026-12-30:** no usage credits, two warnings a week, the second reader stays.
- **2.10:** `2026-12-25-directive-atrio-2-10.md`, `-directive-everything-is-a-task.md`, `-directive-use-2-10-first-complete-it-later.md`; the final word: `2026-12-26-answer-ship-and-do-are-the-contract.md`. 2.9 gets no release of its own.
- **The order:** the list `tasks:` in `board/tasks/TE-1/TE-1.md`. The design for other projects: `docs/consults/T-18.md`.
- **Three lasting sessions; the engine is parked, not deleted:** `2026-12-24-yes-the-team-lead-builds-three-sessions-2-10.md`. Heads, all local: There `0d3ecb9b`, Reply `9fb0ce17`, Owed's head 3 `9ae639b3`. In public only: "it is still being tested".
- **Models:** `2026-12-22-go-models-5-6.md`: this seat Opus 5.6, effort high, set again in each new window; helpers Sonnet 5.6, medium.
- **Live tests:** ask the CTO first while the benchmark may run.
- **HOLD `benchmark-figures`, no end set:** no result or figure of the benchmark in any commit, page, consult or this file. This seat sees no further task or result of the long test, and no task or specification of SWE-Chain; its transcripts stay unread too. What it was told of the verdict stays with the three roles.
- **Consult `atrio-20261222-20` stays on disk and is NEVER committed as it is.** The way back from 2.10: private `window-210/page.md`, part 7.
- **The two other projects:** no name or detail of them in this repository, nothing is changed there. No helper gets a shell command to run on them or on the user's settings.
- No attribution line in any commit. The standard, README, vision and `docs/manual.md` change only on the CEO's go; the merge tool does not stop the manual. Leave `docs/proposals/` alone.

## Known and written nowhere
- **My check scripts,** private `architect-scripts/`: `doccheck.py` on each path before a commit of docs, `linkcheck.py` on a page with links; `t39_rule.py` and `t39_bs.py` try a guard rule on all commands that really ran. The page tests: `skills/atrio/test_atrio_templates.py`, `tools/test_docs_release_true.py`, `skills/compaction-roleopt/test_manual_numbers.py`.
- **The shell here:** Bash. The profile's interpreter with `-I`, a script path or `-c`, input from the null device, never `-`; pytest without `-I`, with the profile's plugin variable. A command that holds Claude Code's lowercase program name as a word is refused: use the search tool. So is a move or removal in `docs/`, and a commit in one command with `branch -a` or a wildcard.
- **A push** can carry another role's commit along: fetch and look before it. The board alone ends its subject with `[skip ci]`, docs never. Docs first, then this file.

## Lessons
- **Before a push of docs, ask whether a merge runs:** an empty `.git/atrio-merge.lock` means none. Between two merges a background command that waits for the empty lock, looks whether the merge is really in, and then pushes, hits the gap.
- **Measure an idea before it becomes a task.** Item 208 promised 17 minutes; git said one (T-69).
- **What must not happen on the live machine is held by the environment, not by a sentence:** `BASH_ENV` gave each command of a session its own config folder. No new folder right under a drive's root: its removal is refused.
- A form for a file is tried on the program that reads it, a rule on real records, before either is proposed (T-45). One try in a made-up project finds what no reading does (T-42).
- A check that finds nothing is tried on a known-bad input first.
- **The first sentence a CEO reads has no inner word in it,** and says no more than the program knows (T-66).
- **Read this file with the Read tool before writing it anew,** and run `handed-off` only after the write has gone through.
