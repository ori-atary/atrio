# Architect state

Written only by the Architect, anew at each hand-over. Public: name a file outside the repository by a placeholder, never a machine path. **Handed over in place, 2026-12-26, late, for the third time that day.** What stood here before: this file at `d328317f`. "Private" below is the folder `team-engine/` in the installation's private folder.

## In work
**Open: a question of the bench's Team Lead** (2026-12-26, night; T-10, second line of its definition of done). Read once, in the bench repository's private folder, `personal/trio-2-10/kit/DIFFERENCES.md`, with `texts/` and `rules.py` beside it: a set-up of ATRIO 2.10 in a small public Python library, for the test on the three bugs. It is said to hold no result and no bug; if one shows, stop reading. Answer the session "ATRIO bench team leader", nothing of it into a public file:
1. Is it 2.10? If not, which line changes, to what?
2. Are the hand-written texts (profile, project file, board pages, state files, architecture page, trust page) what a project by 2.10 would have?
3. `risky` holds only `.github/**`: right for a small library with a public interface?
4. The trust page's part 3 is the CEO's and nobody asked the CEO; two of ATRIO's own lines stand there, shortened. Acceptable for a test, or empty?
5. A finding to check and pass on: in a project set up with `copy` the merge tool refuses every merge (exit 2), because the delivered `atrio_meeting.py` holds U+00B9, U+00B2 and U+00B3, which `allowed_text` does not list, and lies under `.claude/` there.

No agent is running. The CTO's last order (T-43 and T-36, 2026-12-26, night) is answered.

**Done on 2026-12-26, nothing owed:**
- **T-43** (a tapped "ship it" counts, CEO-68) is designed and sent: `docs/consults/T-43.md`, `53404ae6`.
- **T-36** (a branch that takes pull requests only): the parts for its ticket stand at the end of `docs/consults/T-18.md`, `9b49b0e7`. The CTO agreed: it is full and stands before T-18. No task for joining the two branches is needed before the larger project (looked up by the CTO: merge commits, one person's work).
- **T-29** is on `main` (`8aa80402`), switched on nowhere. After T-43 the key comes in an `/atrio` window.
- **T-32** is on `main` (`53e1435b`). **T-33** fits; its ticket is up to date, and CEO-69 is a yes.
- **T-39** (private) is accepted, all three parts, and goes to the Team Lead: private `tasks-private/T-39-answer-2.md`.
- T-34 is cut in two: T-40 (the new pages), then T-34 (the old forms go). Both are full.

**The order for other projects** stands in `board/tasks/TE-1/TE-1.md`: T-33, T-40, T-34, T-18, T-41, T-42, T-38, with T-36 after T-33 and before T-18. The design is `docs/consults/T-18.md`.
- T-41 and T-42 are not full yet: their parts come when the CTO asks, from private `tickets/T-35.md`, top part. T-38 needs a design after T-41.
- **No release before T-41 and T-42.** The release note tells projects on 2.8 to stay there until they can be moved.
- In no task yet: the prose of `/roadmap-page` speaks of briefs and grants; the guard's messages name I1 to I9.

**Later, each on its cause:**
- When T-43 is merged: `docs/architecture.md` needs nothing, `docs/consults/T-29.md` points to it already.
- Conventions 1, 2, 3, 6 and 9 of `docs/architecture.md` stand in `docs/trust.md` too. They leave the first page once the CEO has gone through the second.
- The status command (T-17): sources in private `designs-210/10-status-sources.md`. CEO-65 is answered: three lines on 2.10, then the work of today, then what needs the CEO. No design before the CTO asks.
- `docs/seat-files.md` says that no `/atrio-tl second` has run: mend when one has.
- Item 185 (no old context is loaded again): consult `atrio-20261222-22-6`, section 16; when its pieces are on `main`, `docs/architecture.md` and the cache's rows in `docs/harness-facts.md`.
- The records on a branch `board`: `docs/consults/atrio-20261222-22-4.md`, then rule 6 of `docs/architecture.md` and `docs/merge-tool.md`. The log of decisions (item 183): `-22-5`.
- When PR 11 merges: convention 11's "Held by". When PR 14 has: its line in `docs/INDEX.md`.
- For the release: items 155 and 158 were written against the old standard's section 8; look at both again against `docs/gauge.md` first. The gauge's lines on a seat's command (`docs/gauge-failures.md`).
- Rows owed in `docs/harness-facts.md`: a headless session woken by a background command (`atrio-20261223-1/tl/17`); `boot_gate` (`-18-1`); v2.7's signing runs 2 and 3, on the CTO's word. A forward line on `-17-2` before the bench's gate 3. The old gauge keys go in v3.0 (item 130).
- The look at the whole after every ten merges, and before a release: 3 merges since the new words (T-31, T-32, T-29).

## Waiting for
- **The Team Lead: the word that T-39 is merged.** Until then its whole suite runs on this machine, so this seat starts no live test, and no long test run or heavy script of its own either.
- **The CTO:** whether a failed command that has no post-tool hook matters (`/architect/221`); `scale.md` (`/architect/76`); `docs/project-map.md` and what "a public interface" means, if the CTO wants them.
- **The Team Lead:** the word that tests on Windows which use `tools/fixtures/engine_project.py` may run again (`atrio-20261223-1/tl/299`). Until then none does.
- **The CEO,** through the CTO: the trust page, part 3; the guard's place among git's hooks.
- **A person:** delete the folder `helper-use-20261223`. Never work around its refused removal.

## Decided, and where
- **The CEO's nine answers:** `board/decisions/2026-12-26-answers-the-nine-open-decisions.md`.
- **2.10 is used first and completed later:** `2026-12-25-directive-use-2-10-first-complete-it-later.md`. T-13 to T-16 and T-19 left it. The directives: `2026-12-25-directive-atrio-2-10.md`, `-directive-everything-is-a-task.md`. The final word: `2026-12-26-answer-ship-and-do-are-the-contract.md`. 2.9 gets no release of its own (CEO-36).
- **Three lasting sessions, the Team Lead builds; the engine is parked, not deleted:** `2026-12-24-yes-the-team-lead-builds-three-sessions-2-10.md`. Heads, all local: There `0d3ecb9b`, Reply `9fb0ce17`, Owed's head 3 `9ae639b3`. In public only: "it is still being tested".
- **Models:** `2026-12-22-go-models-5-6.md`: this seat Opus 5.6, effort high, set again in each new window; helpers Sonnet 5.6, medium.
- **HOLD `benchmark-figures`, no end set:** no result or figure of the benchmark in any commit, page, consult or this file. This seat sees no further task or result of the long test, and no task or specification of SWE-Chain; its transcripts stay unread too. What it was told of the verdict stays with the three roles.
- **Consult `atrio-20261222-20` stays on disk and is NEVER committed as it is.** The way back from 2.10: private `window-210/page.md`, part 7.
- **The two other projects:** no name or detail of them in this repository, nothing is changed there. No helper gets a shell command to run on them or on the user's settings: file tools only, or I look myself (the CTO).
- No co-author or attribution line in any commit. The standard, the manual, README and vision are the CEO's. Leave `docs/proposals/` alone.

## Known and written nowhere
- **The made-up project** that shows whether the setup fits: private `architect-scripts/project_trial.py`, then `project_trial_work.py`, each with a scratch folder as its argument. Run them again after T-33, T-40, T-34 and T-18.
- **My check scripts,** same folder: `doccheck.py` on each path before a commit of docs, `linkcheck.py` on a page with links; `t39_rule.py` and `t39_bs.py` try a guard rule on all commands that really ran. A consult also goes through `tools/atrio_check.py --record`, `docs/architecture.md` through `skills/atrio/test_atrio_templates.py`.
- **A task taken off a seat by hand** is handed out again by `next` at once while it stands first in its list, and a stopped one loses the lock of `--go`.
- **The shell here:** Bash. The profile's interpreter with `-I`, a script path or `-c`, input from the null device, never `-`; pytest without `-I`, with the profile's plugin variable. A command that holds Claude Code's lowercase program name as a word is refused (its folder's name is not): use the search tool. So is a move or removal in `docs/`, and a commit in one command with `branch -a` or a wildcard.
- **A push** can carry another role's commit along: fetch and look before it. The board alone ends its subject with `[skip ci]`, docs never. Docs are committed and pushed first; only then is this file written, committed and pushed: the gauge goes by the time it was written.
- Next ids of mine, where an old thread goes on: `atrio-20261222-22/architect/234`, `seat/architect/93`.

## Lessons
- Try a report on the real case before passing it on. When a rule is broken twice, read the message that led there before writing a stricter rule (T-39).
- What makes a ticket full is worth one try on a made-up project: it finds what no reading does.
- A rule on what a program refuses is held against real records first: the marks "not typed" stood on ordinary messages of the CEO's.
- A line in a brief does not hold a helper; its tools do.
- A check that finds nothing is tried on a known-bad input first. A scratch script gets a new name. After a change of words, all tests run once.
- Count again before the commit: two numbers in T-43's design were wrong at first.
