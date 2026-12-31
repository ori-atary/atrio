# Architect state

Written only by the Architect, anew at each hand-over. Public: name a file outside the repository by a placeholder, never a machine path. **Handed over in place, 2026-12-31.** What stood here before: this file at `a67f42cd`. "Private" below is the folder `team-engine/` in the installation's private folder.

## In work
**0. T-60, "One job stays whole": the design is agreed** (`docs/consults/T-60.md`), with the order and my three additions; the tickets are in line. The words of T-51, T-52, T-59 and T-60 go in as one change on its branch. **Open: find 230,** when a round has failed: with the CEO as CEO-76, my text in `board/decisions/asks/CEO-76.md`. Nothing goes on the page before the CTO sends the answer; if it comes along, it goes into the words script with a label of its own, with the reader's and the Team Lead's page. **I keep to T-60's point 4 from now on:** a later thought on a design in work goes to the CTO, not into the design.

**2. The road to 2.10** (`board/decisions/2026-12-31-directive-the-road-to-2-10-second-version.md`). My designs are in, and the CTO agreed: `docs/consults/T-51.md` (a plain session builds beside the team), `T-52.md` (four changes of words, no program), `T-58.md` (one program). All new words, of T-51, T-52, T-59 and T-60, old beside new: `T-51-T-52-words.md`, a draft; the CTO reads it whole before the CEO does. T-59's two sentences for the worker have a label of their own in the script (`OWN`): the CEO decides on them alone.
- **Private `plain/`:** for T-42, T-58 and T-38 each a start sheet and the plain session's task; `compare.md` is the order for the comparing reader. The script: `architect-scripts/plain_trial.py`. Tried: copy, check, pair. **Not tried: the start.** The Team Lead's probe comes first; if it is not plain, they write to me, and I design again.
- **After the trial on T-42:** bring the words page up to date. `architect-scripts/words_51_52.py` makes it (`check`, `page`, `apply`); change the words there, never on the page; the page's introduction is written by hand, and the script writes from "### The standard, its opening" to the end. T-51 then builds `tools/atrio_plain.py` from the trial script, before the CEO's window: the Team Lead's page names it, and two tests ask for it.

**3. T-41 has passed both readers and waits for the CEO's go,** made smaller by the CTO. The ticket (`c21e0cde`, and "Smaller", `b46acf48`) goes before my design: `own` shows no value and no text of a page. T-42's design has it already. **When T-41 is merged:** `docs/consults/T-41.md` in line with that; `docs/architecture.md`, rule 2 and the row on `upstream.json` (the key `own`); `docs/INDEX.md`, a row for `T-60.md`, and T-60 named in line 163. Until then I touch neither `architecture.md` nor `INDEX.md`: the branch mends a row in each.

**4. T-50** (private) is being built; my answers: private `tickets/T-50-questions-architect.md`. **T-62** (private, after T-57): design in `tickets/T-62-design.md`; look at it again if T-50 is built otherwise than agreed. The bench's ATRIO is pinned: no repair goes in there, and nothing of its subject into a public file.

**5. The made-up project** ran on 2026-12-31 with T-18 in it: all as wanted. Again after T-41 and T-42: private `architect-scripts/fresh_project.py`, then `first_merge_py.py` (argument 1 the project, 2 a real review file for its header).

**The next look at the whole** counts from `d12ab6f0` (T-33): five merges so far (T-40, T-34, T-36, T-18, T-49). Due after ten, and before the release. The last one: `docs/architect-findings.md`, A23.

**Later, each on its cause:**
- T-38 and T-42 share `skills/atrio/SKILL.md`: not at the same time. Their trials, private `architect-scripts/`: `bring_trial.py`, `bring_back.py`, `fetch_trial.py` (needs the network); `gauge_swap.py` again before each release.
- Conventions 1, 2, 3, 6 and 9 of `docs/architecture.md` stand in `docs/trust.md` too. They leave the first page once the CEO has gone through the second.
- `docs/seat-files.md` says that no `/atrio-tl second` has run: mend when one has.
- Item 185 (no old context is loaded again): consult `atrio-20261222-22-6`, section 16; when its pieces are on `main`, `docs/architecture.md` and the cache's rows in `docs/harness-facts.md`.
- The records on a branch `board`: `docs/consults/atrio-20261222-22-4.md`, then rule 6 of `docs/architecture.md` and `docs/merge-tool.md`. The log of decisions (item 183): `-22-5`.
- When PR 11 merges: convention 11's "Held by". When PR 14 has: its line in `docs/INDEX.md`.
- For the release: items 155 and 158 against `docs/gauge.md`; the gauge's lines on a seat's command (`docs/gauge-failures.md`).
- Rows owed in `docs/harness-facts.md`: `--safe-mode`, once the probe has shown it; a headless session woken by a background command (`atrio-20261223-1/tl/17`); `boot_gate` (`-18-1`); v2.7's signing runs 2 and 3, on the CTO's word. A forward line on `-17-2` before the bench's gate 3. The old gauge keys go in v3.0 (item 130).
- In no task yet: the prose of `/roadmap-page` speaks of briefs and grants; the guard's messages name I1 to I9.

## Waiting for
- **The Team Lead:** the probe's result before T-42; the word that tests on Windows which use `tools/fixtures/engine_project.py` may run again (`atrio-20261223-1/tl/299`). Until then none does.
- **The CTO:** whether a failed command that has no post-tool hook matters (`/architect/221`); `scale.md` (`/architect/76`); `docs/project-map.md` and what "a public interface" means, if the CTO wants them.
- **The CEO,** through the CTO: the trust page, part 3; the guard's place among git's hooks; before strangers use ATRIO, whether releases are signed (item 214).
- **A person:** delete the folder `helper-use-20261223` and my probe folder `atrio-plain-probe` at the root of the second drive. Never work around a refused removal.

## Decided, and where
All in `board/decisions/` where no other place is named.
- **The CEO's orders of 2026-12-30:** no usage credits, two warnings a week, the second reader stays (`56238071`).
- **2.10:** `2026-12-25-directive-atrio-2-10.md`, `-directive-everything-is-a-task.md`, `-directive-use-2-10-first-complete-it-later.md`; `2026-12-26-answers-the-nine-open-decisions.md`; the final word: `2026-12-26-answer-ship-and-do-are-the-contract.md`. 2.9 gets no release of its own.
- **The order:** the list `tasks:` in `board/tasks/TE-1/TE-1.md`. The other projects come after the new words; the design for them: `docs/consults/T-18.md`.
- **Three lasting sessions, the Team Lead builds; the engine is parked, not deleted:** `2026-12-24-yes-the-team-lead-builds-three-sessions-2-10.md`. Heads, all local: There `0d3ecb9b`, Reply `9fb0ce17`, Owed's head 3 `9ae639b3`. In public only: "it is still being tested".
- **Models:** `2026-12-22-go-models-5-6.md`: this seat Opus 5.6, effort high, set again in each new window; helpers Sonnet 5.6, medium.
- **Live tests:** ask the CTO first while the benchmark may run.
- **HOLD `benchmark-figures`, no end set:** no result or figure of the benchmark in any commit, page, consult or this file. This seat sees no further task or result of the long test, and no task or specification of SWE-Chain; its transcripts stay unread too. What it was told of the verdict stays with the three roles.
- **Consult `atrio-20261222-20` stays on disk and is NEVER committed as it is.** The way back from 2.10: private `window-210/page.md`, part 7.
- **The two other projects:** no name or detail of them in this repository, nothing is changed there. No helper gets a shell command to run on them or on the user's settings: file tools only, or I look myself (the CTO).
- No co-author or attribution line in any commit. The standard, the manual, README and vision are the CEO's. Leave `docs/proposals/` alone.

## Known and written nowhere
- **My check scripts,** private `architect-scripts/`: `doccheck.py` on each path before a commit of docs, `linkcheck.py` on a page with links; `t39_rule.py` and `t39_bs.py` try a guard rule on all commands that really ran. `docs/architecture.md` also goes through `skills/atrio/test_atrio_templates.py`.
- **A task taken off a seat by hand** is handed out again by `next` at once while it stands first in its list, and a stopped one loses the lock of `--go`.
- **The shell here:** Bash. The profile's interpreter with `-I`, a script path or `-c`, input from the null device, never `-`; pytest without `-I`, with the profile's plugin variable. A command that holds Claude Code's lowercase program name as a word is refused (its folder's name is not): use the search tool. So is a move or removal in `docs/`, and a commit in one command with `branch -a` or a wildcard.
- **A push** can carry another role's commit along: fetch and look before it. The board alone ends its subject with `[skip ci]`, docs never. Docs first, then this file: the gauge goes by the time it was written.

## Lessons
- **Before a push of docs, ask whether a merge runs.** On 31 December mine came into T-49's, and the Team Lead had to start it again.
- **What must not happen on the live machine is held by the environment, not by a sentence:** `BASH_ENV` gave each command of a session its own config folder. A line in a brief holds no helper either; its tools do. No new folder right under a drive's root: its removal is refused.
- **Name a file as faulty only after running it** (T-49: two of four never needed the mend).
- A script that edits text here looks at the line endings first: the checkout has CRLF, git gives LF.
- Before proposing a form for a file, try it on the program that reads the file (T-45). A rule on what a program refuses is held against real records first.
- What makes a ticket full is worth one try on a made-up project: it finds what no reading does (T-42).
- When a rule is broken twice, read the message that led there before writing a stricter rule (T-39).
- A check that finds nothing is tried on a known-bad input first. After a change of words, all tests of the pages run once. Count again before the commit.
- **Read this file with the Read tool before writing it anew,** and run `handed-off` only after the write has gone through.
