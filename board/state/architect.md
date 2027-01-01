# Architect state

Written only by the Architect, anew at each hand-over. Public: name a file outside the repository by a placeholder, never a machine path. **Handed over in place, 2027-01-02, at about 00:50.** "Private" below is the folder `team-engine/` in the installation's private folder.

## In work
No agent and no command of mine runs.

**1. Five pages lie changed and NOT committed in the main checkout:** `docs/architect-findings.md` (A25), `docs/trust.md`, `docs/merge-tool.md`, `docs/INDEX.md`, `docs/consults/T-38.md`. All checked with `doccheck.py`. Commit and push them as soon as T-70's merge has ended and no other runs (an empty `.git/atrio-merge.lock`): the CTO keeps that gap free. A background command of mine waits for it and ends by itself. Then T-70's docs (4, below).

**1a. T-84 (private) is next: its design,** one page or less, no hurry, needed before T-53. Ticket `tickets/T-84.md`, my notes beside it, `T-84-notes.md`. Nothing of its subject into a public file, this one too.

**1b. T-38 is answered** (an install that breaks off is finished, not put back; the links are the sign). The CTO passes it on. T-59 was read: nothing against it; it merges before T-38. Their block (A25, point 1) is undone. A25's points are T-83 and items 263, 271, 272.

**2. T-81, "Start lean"** (`board/decisions/2027-01-01-directive-start-lean.md`): the lean words for the test run are written, private `swe-marathon/lean-1/` beside `team-engine/`, with its `README.md`. The CTO has accepted them as final for run 1, on `a0ea0873`; nothing more is needed for it. **I did not open the last run's result, on purpose:** whoever writes the words must not know which faults the job had. No hint at a known fault goes into them. A trial project: `after` the export of `main` with the files on top, run `fresh_project.py` with its `R` set to that export. Are the results good, the finished words for the CEO's second yes are mine too.

**3. The words for the CEO's next window:** private `architect-scripts/words_next.py` and its page `words_next.md`: the six points of T-60's readers (item 254), item 253, `--on` of T-72 and the `.steps` file (`--with-t72`; its program is on `main` now), T-71's seven (`--with-t71`, once it is on `main`). **Not yet in the script:** the five steps for T-80, at the end of its private design. Before the window one public page for all, like `docs/consults/T-51-T-52-words.md`.

**4. Merges to come, and what I owe after each:**
- **T-70, the public check ends sooner** (third seat; the CEO's go is there; three trials first): a dated line in `docs/consults/T-70.md` on git's background upkeep, mended for all tests by `GIT_TEMPLATE_DIR` (it came in with T-72); its row in `INDEX`; `docs/adopting.md` (row "The public check"; and lines 11 and 243, "no live session", are untrue: made-up projects, T-18, T-41, T-66; its list of files lacks `atrio_plain.py`, `git_template/`, `task-data.md`; only when T-59 and T-38 are in); `docs/architecture.md` (section 1, rule 12); `docs/releases.md` (step 6: the tag's commit gets a small run, so the full one is started by hand).
- **T-78** (the merge tool's own fetches leave no trace): `docs/adopting.md` names the lowest version of git, if the task has not done it.
- **T-79** (item 259, my way is its design): the row on a moved base in `docs/architecture.md`, section 5, says "the tests that read the board run again"; then it is once only.
- **T-71, the smallest tasks with one reader:** the merge tool as a reader of a ticket's header in `docs/architecture.md`, section 3. At each look at the whole, hold `went` against the merges that name a ticket as `Record:`.

**5. Private tasks:** T-80 has its design (`tickets/T-80-design.md`, the trial beside it); after T-78 and T-79, merged shortly before the CEO's window. T-65 has its design. Nothing of their subject into a public file.

**6. The road to 2.10** (`board/decisions/2026-12-31-directive-the-road-to-2-10-second-version.md`). Designs: `docs/consults/T-51.md`, `T-52.md`, `T-60.md`. My fifth proposal waits in private `architect-scripts/` (`words_51_52_with_*`, run by `words_51_52.py`). T-63 stays a task of its own while T-38 is not on `main`.

**The next look at the whole** counts from `b0c51075` (T-65); T-70 is the first after it. Due after ten, and before the release. The last one: A25; the flow followed there was one task from `take` to `built`. At the next one look at T-71's first merges one by one.

**Later, each on its cause:**
- The made-up project again after T-42: private `architect-scripts/fresh_project.py`, then `first_merge_py.py` (argument 1 the project, 2 a real review file).
- The trials for T-38 and T-42 there: `bring_trial.py`, `bring_back.py`, `fetch_trial.py` (needs the network); `gauge_swap.py` before each release.
- Conventions 1, 2, 3, 6 and 9 of `docs/architecture.md` leave it once the CEO has gone through `docs/trust.md`.
- Item 185 (no old context is loaded again): consult `atrio-20261222-22-6`, section 16, then `docs/architecture.md` and the cache's rows in `docs/harness-facts.md`.
- The records on a branch `board`: consult `-22-4`, then rule 6 of `docs/architecture.md` and `docs/merge-tool.md`. The log of decisions (item 183): `-22-5`.
- PR 11: convention 11's "Held by". PR 14: its line in `docs/INDEX.md`.
- For the release: items 155 and 158 against `docs/gauge.md`; the gauge's lines on a seat's command (`docs/gauge-failures.md`).
- Rows owed in `docs/harness-facts.md`: a headless session woken by a background command (`atrio-20261223-1/tl/17`); `boot_gate` (`-18-1`); v2.7's signing runs 2 and 3, on the CTO's word. A forward line on `-17-2` before the bench's gate 3. The old gauge keys go in v3.0 (item 130).
- In no task yet: `/roadmap-page` speaks of briefs and grants; the guard's messages name I1 to I9; A24, points 4 and 5.

## Waiting for
- **The CTO:** whether a failed command that has no post-tool hook matters (`/architect/221`); `scale.md` (`/architect/76`).
- **The Team Lead:** the word that tests on Windows which use `tools/fixtures/engine_project.py` may run again (`atrio-20261223-1/tl/299`).
- **The CEO,** through the CTO: the trust page, part 3; before strangers use ATRIO, whether releases are signed (item 214).
- **A person:** delete the folder `helper-use-20261223` and my probe folder `atrio-plain-probe` at the root of the second drive.

## Decided, and where
All in `board/decisions/` where no other place is named.
- **How a tool does its work, the CTO and I settle,** also where an old decision holds a technical condition; the CEO hears one line (`2027-01-01-yes-ceo-85-and-86-and-fewer-technical-questions.md`, the CTO's reading).
- **2.10:** the three directives `2026-12-25-directive-*`; the final word: `2026-12-26-answer-ship-and-do-are-the-contract.md`. The order: the list `tasks:` in `board/tasks/TE-1/TE-1.md`. Other projects: `docs/consults/T-18.md`.
- **Three lasting sessions; the engine is parked, not deleted:** `2026-12-24-yes-the-team-lead-builds-three-sessions-2-10.md`. Heads, all local: There `0d3ecb9b`, Reply `9fb0ce17`, Owed's head 3 `9ae639b3`. In public only: "it is still being tested".
- **Live tests, and any test on this computer while the benchmark runs:** ask the CTO first.
- **Models:** `2026-12-22-go-models-5-6.md`: this seat Opus 5.6, effort high, set again in each new window; helpers Sonnet 5.6, medium. No usage credits, two warnings a week (2026-12-30).
- **HOLD `benchmark-figures`, no end set:** no result or figure of the benchmark in any commit, page, consult or this file. This seat sees no further task or result of the long test, and no task or specification of SWE-Chain; its transcripts stay unread too.
- **Consult `atrio-20261222-20` stays on disk and is NEVER committed as it is.** The way back from 2.10: private `window-210/page.md`, part 7.
- **The two other projects:** no name or detail of them in this repository, nothing is changed there. No helper gets a shell command to run on them or on the user's settings.
- No attribution line in any commit. The standard, README, vision and `docs/manual.md` change only on the CEO's go; the merge tool does not stop the manual. Leave `docs/proposals/` alone.

## Known and written nowhere
- **My check scripts,** private `architect-scripts/`: `doccheck.py` on each path before a commit of docs, `linkcheck.py` on a page with links; `t39_rule.py` and `t39_bs.py` try a guard rule on all commands that really ran. The page tests: `test_atrio_templates.py`, `test_role_templates.py`, `test_docs_release_true.py`, `test_manual_numbers.py`.
- **The shell here:** Bash. The profile's interpreter with `-I`, a script path or `-c`, input from the null device, never `-`; pytest without `-I`, with the profile's plugin variable. A command that holds Claude Code's lowercase program name as a word is refused: use the search tool. So is a move or removal in `docs/`, and a commit in one command with `branch -a` or a wildcard.
- **Pages in this checkout have Windows line ends;** a script that adds lines keeps each file's own.

## Lessons
- **No `git pull` in the main checkout, ever:** `git fetch origin main`, `git merge origin/main`, and a look at `git log` before the push. A push can carry another role's commit along. So while a merge runs, no docs are committed here either: anyone's push of the board would take them out and end the run.
- **Docs need a gap between two merges:** ask for it beforehand, and have the lines ready as a script tried on the joined tree.
- **Measure an idea before it becomes a task** (T-69), and replay a rule on old records before it is sent (T-72, T-80).
- **Look for the one place first** when asked for a mend in four, and try what git itself offers (T-70, T-78).
- **Whose condition is it?** Look it up in `board/decisions/` before you call it the CTO's (item 259).
- **What must not happen on the live machine is held by the environment, not by a sentence.** No new folder right under a drive's root: its removal is refused.
- A form for a file is tried on the program that reads it; a check that finds nothing is tried on a known-bad input, and a hindrance on the good one (T-45, T-51).
- **The first sentence a CEO reads has no inner word in it,** and says no more than the program knows (T-66).
- **Read this file with the Read tool before writing it anew,** and run `handed-off` only after the write has gone through.
