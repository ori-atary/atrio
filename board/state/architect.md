# Architect state

Written only by the Architect, anew at each hand-over. Public: name a file outside the repository by a placeholder, never a machine path. **Handed over in place, 2027-01-01.** "Private" below is the folder `team-engine/` in the installation's private folder.

## In work
**0. T-42 is merged** (`501e6701`), and what I owed after it and after T-67 is on `main` (`2f559350`): `docs/architecture.md`, `docs/trust.md`. T-50 and T-57 are in too. **The list `risky`** changes in the CEO's window: I advised to keep `tools/signing/sign_turns.py` (firm: `check_parts.py` ends programs with it) and the gauge (advice). If it changes, look whether a page names the old list.

**1. T-60 goes first** (the CTO), built by "Atrio TL 3rd"; both readers pass it. **The page for the CEO's window,** `docs/consults/T-51-T-52-words.md`, is final and pushed (`3d693709`): without T-51, with four proposals of mine on the CEO's yes, the fifth not now. Its words are changed in private `architect-scripts/words_51_52.py` (`check`, `page`, `apply`), never on the page; what stands before "### The standard, its opening" is written by hand. T-51's words and the fifth wait beside it, in the two `words_51_52_with_*` files. If a word changes, tell "Atrio TL 3rd" directly.

**2. T-66, `/atrio` by the CEO's two questions** (is ATRIO here, is it up to date): the design is agreed, `docs/consults/T-66.md`; next after T-42, with T-63 in it if T-38 is on `main` by then. **I read the finished page before the CEO is asked,** in plain words: the CEO could not explain T-41. After it, a line in `docs/consults/T-41.md`: the first three lines of `drift` are replaced.

**3. Three Team Leads work now.** Beside T-60: T-58, T-62, T-38, T-64. T-38 is the program alone, T-63 its question in `/atrio`; T-64 is the program for the plain session, out of T-51, and waits for one plain session that has really run. **T-58** mends the note in `docs/notes/project-copy.md` itself (`695afb3c`, looked at, true). The same commit changes `docs/manual.md`, which needs the CEO's go: I told "Atrio TL 2nd" to leave those lines to T-54 or have the CTO ask. Look at its merge for it. One whole run, one merge, one plain session at a time.

**4. Private tasks:** T-50 is merged (`f7cbf728`); T-62 has its design (`tickets/T-62-design.md`): **hold it against T-50 as it went in.** T-65 (find 229) has its design (`tickets/find-229-design.md`), after T-42. Nothing of their subject into a public file. The bench's ATRIO is pinned.

**5. The road to 2.10** (`board/decisions/2026-12-31-directive-the-road-to-2-10-second-version.md`). Designs, all agreed: `docs/consults/T-51.md`, `T-52.md`, `T-58.md`, `T-60.md`, `T-42.md`. **I keep to T-60's point 4:** a later thought on a design in work goes to the CTO, not into the design. Private `plain/`: for T-42, T-58 and T-38 a start sheet and the plain session's task; `compare.md` for the comparing reader; the script `architect-scripts/plain_trial.py` (copy, check, pair and the probe tried; the real start is the Team Lead's).

**The look at the whole is done** (A24 in `docs/architect-findings.md`); the next counts from `e824477c`, and one before the release. From it: **T-68** (design accepted) and **T-70** (design with the CTO), `docs/consults/`; T-69 is dropped. When T-70 is in, I mend `docs/adopting.md`, `docs/architecture.md` (rule 12) and `docs/releases.md`. **Not committed yet,** because T-58's merge runs: A24, `INDEX`, `adopting`, `architecture`, `merge-tool`, `seat-files`, `trust`, and `consults/T-68`, `T-69`, `T-70`. Commit and push them when `.git/atrio-merge.lock` is empty.

**Later, each on its cause:**
- The made-up project again after T-42: private `architect-scripts/fresh_project.py`, then `first_merge_py.py` (argument 1 the project, 2 a real review file for its header). Only the second one's merges count.
- The trials for T-38 and T-42, private `architect-scripts/`: `bring_trial.py`, `bring_back.py`, `fetch_trial.py` (needs the network); `gauge_swap.py` again before each release.
- Conventions 1, 2, 3, 6 and 9 of `docs/architecture.md` stand in `docs/trust.md` too. They leave the first page once the CEO has gone through the second.
- `docs/seat-files.md` says that no `/atrio-tl second` has run. A second and a third one run since 2027-01-01: mend it, after a look at their seat files.
- Item 185 (no old context is loaded again): consult `atrio-20261222-22-6`, section 16; when its pieces are on `main`, `docs/architecture.md` and the cache's rows in `docs/harness-facts.md`.
- The records on a branch `board`: `docs/consults/atrio-20261222-22-4.md`, then rule 6 of `docs/architecture.md` and `docs/merge-tool.md`. The log of decisions (item 183): `-22-5`.
- When PR 11 merges: convention 11's "Held by". When PR 14 has: its line in `docs/INDEX.md`.
- For the release: items 155 and 158 against `docs/gauge.md`; the gauge's lines on a seat's command (`docs/gauge-failures.md`).
- Rows owed in `docs/harness-facts.md`: a headless session woken by a background command (`atrio-20261223-1/tl/17`); `boot_gate` (`-18-1`); v2.7's signing runs 2 and 3, on the CTO's word. A forward line on `-17-2` before the bench's gate 3. The old gauge keys go in v3.0 (item 130).
- In no task yet: `/roadmap-page` speaks of briefs and grants; the guard's messages name I1 to I9.

## Waiting for
- **The Team Lead:** the word that tests on Windows which use `tools/fixtures/engine_project.py` may run again (`atrio-20261223-1/tl/299`).
- **The CTO:** whether a failed command that has no post-tool hook matters (`/architect/221`); `scale.md` (`/architect/76`); `docs/project-map.md` and what "a public interface" means, if the CTO wants them.
- **The CEO,** through the CTO: the trust page, part 3; the guard's place among git's hooks; before strangers use ATRIO, whether releases are signed (item 214).
- **A person:** delete the folder `helper-use-20261223` and my probe folder `atrio-plain-probe` at the root of the second drive.

## Decided, and where
All in `board/decisions/` where no other place is named.
- **The CEO's orders of 2026-12-30:** no usage credits, two warnings a week, the second reader stays.
- **2.10:** `2026-12-25-directive-atrio-2-10.md`, `-directive-everything-is-a-task.md`, `-directive-use-2-10-first-complete-it-later.md`; `2026-12-26-answers-the-nine-open-decisions.md`; the final word: `2026-12-26-answer-ship-and-do-are-the-contract.md`. 2.9 gets no release of its own.
- **The order:** the list `tasks:` in `board/tasks/TE-1/TE-1.md`. The other projects come after the new words; the design for them: `docs/consults/T-18.md`.
- **Three lasting sessions, the Team Lead builds; the engine is parked, not deleted:** `2026-12-24-yes-the-team-lead-builds-three-sessions-2-10.md`. Heads, all local: There `0d3ecb9b`, Reply `9fb0ce17`, Owed's head 3 `9ae639b3`. In public only: "it is still being tested".
- **Models:** `2026-12-22-go-models-5-6.md`: this seat Opus 5.6, effort high, set again in each new window; helpers Sonnet 5.6, medium.
- **Live tests:** ask the CTO first while the benchmark may run.
- **HOLD `benchmark-figures`, no end set:** no result or figure of the benchmark in any commit, page, consult or this file. This seat sees no further task or result of the long test, and no task or specification of SWE-Chain; its transcripts stay unread too. What it was told of the verdict stays with the three roles.
- **Consult `atrio-20261222-20` stays on disk and is NEVER committed as it is.** The way back from 2.10: private `window-210/page.md`, part 7.
- **The two other projects:** no name or detail of them in this repository, nothing is changed there. No helper gets a shell command to run on them or on the user's settings: file tools only, or I look myself (the CTO).
- No attribution line in any commit. The standard, the manual, README and vision are the CEO's. Leave `docs/proposals/` alone.

## Known and written nowhere
- **My check scripts,** private `architect-scripts/`: `doccheck.py` on each path before a commit of docs, `linkcheck.py` on a page with links; `t39_rule.py` and `t39_bs.py` try a guard rule on all commands that really ran. `docs/architecture.md` also goes through `skills/atrio/test_atrio_templates.py`.
- **A task taken off a seat by hand** is handed out again by `next` at once while it stands first in its list, and a stopped one loses the lock of `--go`.
- **The shell here:** Bash. The profile's interpreter with `-I`, a script path or `-c`, input from the null device, never `-`; pytest without `-I`, with the profile's plugin variable. A command that holds Claude Code's lowercase program name as a word is refused (its folder's name is not): use the search tool. So is a move or removal in `docs/`, and a commit in one command with `branch -a` or a wildcard.
- **A push** can carry another role's commit along: fetch and look before it. The board alone ends its subject with `[skip ci]`, docs never. Docs first, then this file: the gauge goes by the time it was written.

## Lessons
- **Before a push of docs, ask whether a merge runs.** An empty `.git/atrio-merge.lock` means that none runs; one with text names a process: look whether it lives.
- **What must not happen on the live machine is held by the environment, not by a sentence:** `BASH_ENV` gave each command of a session its own config folder. A line in a brief holds no helper either; its tools do. No new folder right under a drive's root: its removal is refused.
- A form for a file is tried on the program that reads it, a rule on what a program refuses on real records, before either is proposed (T-45).
- One try in a made-up project finds what no reading does (T-42; my cases: private `try_git_one_command.py`, `try_section_9.py`). `run_git` drops `GIT_INDEX_FILE`: an index of its own needs a scratch working copy.
- A check that finds nothing is tried on a known-bad input first. After a change of words, all tests of the pages run once.
- **The first sentence a CEO reads has no inner word in it.** T-41 did all it promised, and the CEO could not say what it was (T-66).
- **Read this file with the Read tool before writing it anew,** and run `handed-off` only after the write has gone through.
