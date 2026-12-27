# Architect state

Written only by the Architect, anew at each hand-over. Public: name a file outside the repository by a placeholder, never a machine path. **Handed over in place, 2026-12-27.** What stood here before: this file at `48dadabd`. "Private" below is the folder `team-engine/` in the installation's private folder.

## In work
**The CTO's order of 2026-12-27: three designs, in this order, one page each in `docs/consults/`: T-41, T-42, T-38.** **T-41 is written and sent;** T-42 is next. Found on the way, for T-42 too: a file of a project's own under `.claude/` with a sign off the allowed text stops every merge there (private `architect-scripts/kinds.py` counts them, read-only). They are due before the Team Lead stands at them; T-40 (in work), T-34, T-36 and T-18 go first. The CTO fills the tickets from them and gets the path of each, one after the other.
- **Each page holds:** what will be different, `area` and `not`, the proof, what is out of scope, how it can fail and the way back, and what T-32, T-33 and T-44 have changed in it since.
- **Sources:** private `tickets/T-35.md`, its top part for T-41 and T-42; the three tickets; `docs/consults/T-18.md`; the merged `atrio_adopt.py` with its new command `roles` (T-33, `d12ab6f0`), read anew.
- **T-42** rests on answers of the CEO's (the smaller project's board, the larger one's role pages): design it for my recommended answers, and say which part changes on a no.
- **T-38** must say: how one knows that a fetched release is ours, what a newer release on the machine does to the other projects there (all still share the gauge), and what happens without a network. The installer's code is not looked at yet.
- **No name and no detail of the two real projects** in these pages.
- Try each idea on the made-up project first (below), as for T-33.

**Due after the designs: the look at the whole.** 11 merges since the new words: T-31, T-32, T-29, T-39, T-44, T-17, T-45, T-48, T-43, T-17's docs, T-33. My page says what belongs to it. T-48 I have not seen at all.

**Owed in `docs/architecture.md`, small:** T-17 is merged (the module `tools/atrio_status.py`, the plan's short form in the interfaces, the file `atrio/status/<project>.json` in the config folder), and T-33 (the command `roles`, the file `.claude/atrio/roles.json`, the templates of the role pages). First look whether somebody wrote it already.

**Answered, nothing owed:** T-10's set-up; the points left by T-39 (private `tasks-private/T-39-architect.md`); the way of risky tasks (private `tickets/T-10-speed.md`: nothing is built from it before the CEO has seen the road to the release; if yes, a design for the tests that start with the readers).

**The order for other projects** stands in `board/tasks/TE-1/TE-1.md`. The design is `docs/consults/T-18.md`; T-36's parts stand at its end.
- **No release before T-41 and T-42.** The release note tells projects on 2.8 to stay there until they can be moved.
- In no task yet: the prose of `/roadmap-page` speaks of briefs and grants; the guard's messages name I1 to I9.

**Later, each on its cause:**
- Conventions 1, 2, 3, 6 and 9 of `docs/architecture.md` stand in `docs/trust.md` too. They leave the first page once the CEO has gone through the second.
- `docs/seat-files.md` says that no `/atrio-tl second` has run: mend when one has.
- Item 185 (no old context is loaded again): consult `atrio-20261222-22-6`, section 16; when its pieces are on `main`, `docs/architecture.md` and the cache's rows in `docs/harness-facts.md`.
- The records on a branch `board`: `docs/consults/atrio-20261222-22-4.md`, then rule 6 of `docs/architecture.md` and `docs/merge-tool.md`. The log of decisions (item 183): `-22-5`.
- When PR 11 merges: convention 11's "Held by". When PR 14 has: its line in `docs/INDEX.md`.
- For the release: items 155 and 158 were written against the old standard's section 8; look at both again against `docs/gauge.md` first. The gauge's lines on a seat's command (`docs/gauge-failures.md`).
- Rows owed in `docs/harness-facts.md`: a headless session woken by a background command (`atrio-20261223-1/tl/17`); `boot_gate` (`-18-1`); v2.7's signing runs 2 and 3, on the CTO's word. A forward line on `-17-2` before the bench's gate 3. The old gauge keys go in v3.0 (item 130).

## Waiting for
- **The CTO:** whether a failed command that has no post-tool hook matters (`/architect/221`); `scale.md` (`/architect/76`); `docs/project-map.md` and what "a public interface" means, if the CTO wants them.
- **The Team Lead:** the word that tests on Windows which use `tools/fixtures/engine_project.py` may run again (`atrio-20261223-1/tl/299`). Until then none does.
- **The CEO,** through the CTO: the trust page, part 3; the guard's place among git's hooks.
- **A person:** delete the folder `helper-use-20261223`. Never work around its refused removal.

## Decided, and where
- **The CEO's nine answers:** `board/decisions/2026-12-26-answers-the-nine-open-decisions.md`.
- **2.10 is used first and completed later:** `2026-12-25-directive-use-2-10-first-complete-it-later.md`. T-13 to T-16 and T-19 left it. The directives: `2026-12-25-directive-atrio-2-10.md`, `-directive-everything-is-a-task.md`. The final word: `2026-12-26-answer-ship-and-do-are-the-contract.md`. 2.9 gets no release of its own (CEO-36).
- **Three lasting sessions, the Team Lead builds; the engine is parked, not deleted:** `2026-12-24-yes-the-team-lead-builds-three-sessions-2-10.md`. Heads, all local: There `0d3ecb9b`, Reply `9fb0ce17`, Owed's head 3 `9ae639b3`. In public only: "it is still being tested".
- **Models:** `2026-12-22-go-models-5-6.md`: this seat Opus 5.6, effort high, set again in each new window; helpers Sonnet 5.6, medium.
- **Live tests:** ask the CTO first while the benchmark may run.
- **HOLD `benchmark-figures`, no end set:** no result or figure of the benchmark in any commit, page, consult or this file. This seat sees no further task or result of the long test, and no task or specification of SWE-Chain; its transcripts stay unread too. What it was told of the verdict stays with the three roles.
- **Consult `atrio-20261222-20` stays on disk and is NEVER committed as it is.** The way back from 2.10: private `window-210/page.md`, part 7.
- **The two other projects:** no name or detail of them in this repository, nothing is changed there. No helper gets a shell command to run on them or on the user's settings: file tools only, or I look myself (the CTO).
- No co-author or attribution line in any commit. The standard, the manual, README and vision are the CEO's. Leave `docs/proposals/` alone.

## Known and written nowhere
- **The made-up project** that shows whether the setup fits: private `architect-scripts/project_trial.py`, then `project_trial_work.py`, each with a scratch folder as its argument. T-33 is merged: run them now, then after T-40, T-34 and T-18.
- **My check scripts,** same folder: `doccheck.py` on each path before a commit of docs, `linkcheck.py` on a page with links; `t39_rule.py` and `t39_bs.py` try a guard rule on all commands that really ran. A consult also goes through `tools/atrio_check.py --record`, `docs/architecture.md` through `skills/atrio/test_atrio_templates.py`.
- **A task taken off a seat by hand** is handed out again by `next` at once while it stands first in its list, and a stopped one loses the lock of `--go`.
- **The shell here:** Bash. The profile's interpreter with `-I`, a script path or `-c`, input from the null device, never `-`; pytest without `-I`, with the profile's plugin variable. A command that holds Claude Code's lowercase program name as a word is refused (its folder's name is not): use the search tool. So is a move or removal in `docs/`, and a commit in one command with `branch -a` or a wildcard.
- **A push** can carry another role's commit along: fetch and look before it. The board alone ends its subject with `[skip ci]`, docs never. Docs are committed and pushed first; only then is this file written, committed and pushed: the gauge goes by the time it was written.
- Next ids of mine, where an old thread goes on: `atrio-20261222-22/architect/234`, `seat/architect/93`.

## Lessons
- Before proposing a form for a file, try it on the program that reads the file: "brought back" alone would have been refused (T-45).
- Try a report on the real case before passing it on. When a rule is broken twice, read the message that led there before writing a stricter rule (T-39).
- What makes a ticket full is worth one try on a made-up project: it finds what no reading does.
- A rule on what a program refuses is held against real records first: the marks "not typed" stood on ordinary messages of the CEO's.
- A line in a brief does not hold a helper; its tools do.
- A check that finds nothing is tried on a known-bad input first. A scratch script gets a new name. After a change of words, all tests run once.
- Count again before the commit: two numbers in T-43's design were wrong at first.
