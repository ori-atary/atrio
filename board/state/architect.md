# Architect state

Written only by the Architect, anew at each hand-over. Public: name a file outside the repository by a placeholder, never a machine path. **Brought up to date 2027-01-02, 08:15.** "Private" below is the folder `team-engine/` in the installation's private folder.

## In work
No agent and no command of mine runs.

**1. T-54, the pages for 2.10:** the list, the order and six questions to the CTO stand in `docs/consults/T-54.md` (`a1620cbd`); no page is changed yet. Its step 1 is mine once T-59 is in: `docs/adopting.md` and `docs/facts.md`, no go needed, by its part 4, first the warning for a project on 2.8. Step 2, the exact words for README, vision, manual and the plugin's README, waits for the CTO's answers.

**1a. T-84 (private) has its design,** `tickets/T-84-design.md`; accepted by the CTO; it goes before T-53 and the signing run, not beside T-83. After its merge I owe two lines, named in the design. Nothing of its subject into a public file.

**1b. T-59** is read and fits; its merge is next.

**2. T-81, "Start lean"** (`board/decisions/2027-01-01-directive-start-lean.md`), **FIRST NOW: lean-3, the words for run 3, due about 09:00** (the CTO, 2027-01-02, 08:13). One change only: the summary shown for the final word holds no open question; beside it, what the building needs for the CEO's wish goes into the running ticket. Private `swe-marathon/lean-3/` beside `team-engine/`, made from `lean-2/` by `architect-scripts/lean3_make.py` (argument: the folder `swe-marathon`); the words stand in that script.
- *Done, 08:14:* the four files; only `STANDARD.md` and `cto.md` differ.
- *To do:* the trial (`lean_trial.py`, as for run 2, 50 seconds; the CTO asked for it); `lean-3/README.md` like lean-2's, with the four hashes; one message to the CTO.
- *Against it, for that README:* a question before the summary costs the clock nothing (it starts at "ship it") but the CEO one more turn; **does the stand-in answer such a question with more than "ship it"?** (the CTO looks at the runner); a decision of the CTO's can slip past in a long summary; the running ticket can grow, and after the reader's pass new code needs a new reading, so the line stands under "While it is built" only.
- *Final only on the CTO's word:* after a serious fault in run 2 they tell me its kind, and one step comes back (the table in lean-2's README).
- **I open no result of a run and no finding of its readers, on purpose.** lean-1 and lean-2 are not changed any more. Are the results good, the finished words for the CEO's second yes are mine too.

**3. The words for the CEO's next window:** private `architect-scripts/words_next.py` and its page `words_next.md`: the six points of T-60's readers (item 254), item 253, `--on` of T-72 and the `.steps` file (`--with-t72`; its program is on `main` now), T-71's seven (`--with-t71`, once it is on `main`). **Not yet in the script:** the five steps for T-80, at the end of its private design. Before the window one public page for all, like `docs/consults/T-51-T-52-words.md`.

**4. Merges to come, and what I owe after each:**
- **T-79** (item 259, my way is its design): the row on a moved base in `docs/architecture.md`, section 5, says "the tests that read the board run again"; then it is once only.
- **T-71, the smallest tasks with one reader:** the merge tool as a reader of a ticket's header in `docs/architecture.md`, section 3. At each look at the whole, hold `went` against the merges that name a ticket as `Record:`.

**5. Private tasks:** T-80 has its design (`tickets/T-80-design.md`, the trial beside it); after T-78 and T-79, merged shortly before the CEO's window. T-65 has its design. Nothing of their subject into a public file.

**6. The road to 2.10** (`board/decisions/2026-12-31-directive-the-road-to-2-10-second-version.md`). Designs: `docs/consults/T-51.md`, `T-52.md`, `T-60.md`. My fifth proposal: private `architect-scripts/words_51_52_with_*`.

**The next look at the whole** counts from `b0c51075` (T-65); in since then: T-70, T-78, T-38. Due after ten, and before the release. The last one: A25; the flow followed there was one task from `take` to `built`. At the next one look at T-71's first merges one by one.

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
- **The CTO:** the six questions in `docs/consults/T-54.md`; whether a failed command that has no post-tool hook matters (`/architect/221`); `scale.md` (`/architect/76`).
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
- **The shell here:** Bash. The profile's interpreter with `-I`, a script path or `-c`, input from the null device, never `-`; pytest without `-I`, with the profile's plugin variable. A command that holds Claude Code's lowercase program name as a word is refused: use the search tool. So is a move or removal in `docs/`, and a commit in one command with any later `-a`, as in `ls -la`, or a wildcard.
- **Pages in this checkout have Windows line ends;** a script that adds lines keeps each file's own.

## Lessons
- **No `git pull` in the main checkout, ever:** `git fetch origin main`, `git merge origin/main`, and a look at `git log` before the push. A push can carry another role's commit along. So while a merge runs, no docs are committed here either.
- **While a merge runs I push nothing, the board neither,** and commit nothing that would then wait unpushed: look at the lock before the commit, and for "nobody pushes" from the merging seat. My state file at 05:20 cost T-38's merge a second round and 98 tests here, in a timed run.
- **A commit of mine that joins `origin/main` is named "Join ...", never "Merge ...":** the public check would run on all three systems for it.
- **Docs need a gap between two merges:** ask for it beforehand, and have the lines ready as a script tried on the joined tree.
- **What must not happen on the live machine is held by the environment, not by a sentence.** No new folder right under a drive's root: its removal is refused.
- **The first sentence a CEO reads has no inner word in it,** and says no more than the program knows (T-66).
- **Read this file with the Read tool before writing it anew,** and run `handed-off` only after the write has gone through.
