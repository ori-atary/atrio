# Architect state

Written only by the Architect, anew at each hand-over. Public: name a file outside the repository by a placeholder, never a machine path. **Handed over in place, 2026-12-26, for the second time that day.** What stood here before: this file at `02a01c5b`. "Private" below is the folder `team-engine/` in the installation's private folder.

## In work
**Order of the CTO, 2026-12-26, night.** T-43 is designed and sent (docs/consults/T-43.md, 53404ae6). **Still open: T-36.** It stands before T-41 now, because the larger project comes first and takes pull requests only (CEO-67): does that fit, and what does its ticket need to be full (area, not, today, proof)? The design is part E of docs/consults/T-18.md; not begun. Read for it: how tools/merge.py pushes and what it says at a refused push, no_push_to in the guard and .claude/atrio.json, what the ticket program and record_review ask of the integration branch, and T-33's values. All answers of the CEO: board/decisions/2026-12-26-answers-the-nine-open-decisions.md.

**The words of ATRIO 2.10 are in force** (`4524bfb1`, T-9): 37 of 37 files hold the approved text (compared by me too, 15:20). From now on work goes by tickets, `docs/gauge.md` and the short role pages. Nothing is half done.

**The CTO's two orders of 2026-12-26, evening, are answered.** The helper's output: one env value, a window size, no secret. T-39 (private): tasks-private/T-39-answer-2.md, which replaces the proposal of the first answer; the trial scripts are in private architect-scripts/ (t39_rule.py, t39_bs.py). Accepted by the CTO, all three parts; the Team Lead builds it. Nothing is in work here.

**A rule from now on:** no helper gets a shell command to run on the CEO's two other projects or on the user's settings: file tools only, or I look myself.

**T-35's new cut is accepted:** T-41 (a project is told), T-42 (a project with roles of its own); T-35 leaves 2.10; T-38 waits for T-41. The order stands in board/tasks/TE-1/TE-1.md. Their full parts come when the CTO asks; what must be in them: private tickets/T-35.md, top part. **No name or detail of the two projects in this repository.**

**Accepted and full:** T-34, cut in two on my proposal: T-40 (the new pages of the board), then T-34 (the old forms go).

**T-29 and T-33 are accepted,** design and full ticket. **T-29 is on main (8aa80402), switched on nowhere;** docs/consults/T-29.md, points 9 to 18, and docs/architecture.md are true to it (71b5ceb2). CEO-68 is answered (a tap counts), so T-43 comes first, then the key in an /atrio window. CEO-69 is answered with yes (six sentences of T-33). Later T-38 (after T-35) needs a design; it changes nothing in T-32.

**T-18 is designed and accepted by the CTO, all four points** (`docs/consults/T-18.md`). A = T-32, B = T-33, C = T-34, then T-18, D = T-35, E = T-36, on `main` at `754663aa`. T-32 is built.
- **T-32 is on `main` (`53e1435b`), and T-33 still fits:** five lines of its ticket change, at the end of `docs/consults/T-18.md`; the CTO takes them in. `docs/architecture.md` (rules 2 and 11 of its part 1), finding A21 and item 153's consults are true again. Pushed as 8115a62e. Nothing is owed on T-32.
- In no task yet: the prose of `/roadmap-page` speaks of briefs and grants; the guard's messages name I1 to I9.
- What the week of real use shows may change it (CEO-54). **No release before T-41 and T-42,** and the release note tells projects on 2.8 to stay there until they can be moved.

**Then, mine from T-9:**
- `docs/architecture.md`: conventions 1, 2, 3, 6 and 9 stand in `docs/trust.md` too. They leave `docs/architecture.md` once the CEO has gone through the trust page; part 3 of it is a draft until then.

**Later, each on its cause:**
- `docs/seat-files.md` says that no `/atrio-tl second` has run: mend when one has.
- The status command (T-17): sources in private `designs-210/10-status-sources.md`; no design before the CEO's meeting on it.
- Item 185 (no old context is loaded again): consult `atrio-20261222-22-6`, section 16. When its pieces are on `main`: `docs/architecture.md` and the cache's rows in `docs/harness-facts.md`.
- The records on a branch `board`: `docs/consults/atrio-20261222-22-4.md`, then rule 6 of `docs/architecture.md` and `docs/merge-tool.md`. The log of decisions (item 183): `docs/consults/atrio-20261222-22-5.md`.
- When PR 11 merges: convention 11's "Held by". When PR 14 has: its line in `docs/INDEX.md`.
- For the release of 2.10: items 155 and 158 were written against the old standard's section 8; look at both again against `docs/gauge.md` first. The gauge's lines on a seat's command (`docs/gauge-failures.md`).
- Rows owed in `docs/harness-facts.md`: a headless session woken by a background command (`atrio-20261223-1/tl/17`); `boot_gate` (`-18-1`); v2.7's signing runs 2 and 3, on the CTO's word. A forward line on `-17-2` before the bench's gate 3. The old gauge keys go in v3.0 (item 130).
- The look at the whole after every ten merges, and before a release: none was done since the cut-over.

## Waiting for
- **The CTO:** whether a failed command that has no post-tool hook matters (`/architect/221`); `scale.md` (`/architect/76`); `docs/project-map.md` and what "a public interface" means, if the CTO wants them.
- **The Team Lead:** the word that tests on Windows which use `tools/fixtures/engine_project.py` may run again (`atrio-20261223-1/tl/299`). Until then none does.
- **The CEO,** through the CTO: the trust page, part 3; the guard's place among git's hooks.
- **A person:** delete the folder `helper-use-20261223`. Never work around its refused removal.

## Decided, and where
- **2.10 is used first and completed later:** `board/decisions/2026-12-25-directive-use-2-10-first-complete-it-later.md`. T-13 to T-16 and T-19 left it.
- **Three lasting sessions, the Team Lead builds; the engine is not adopted:** `2026-12-24-yes-the-team-lead-builds-three-sessions-2-10.md`. It is parked, not deleted; heads, all local: There `0d3ecb9b`, Reply `9fb0ce17`, Owed's head 3 `9ae639b3`. In public only: "it is still being tested".
- **The directives for 2.10:** `2026-12-25-directive-atrio-2-10.md`, `-directive-everything-is-a-task.md`, and the files of 2026-12-26 beside them. 2.9 gets no release of its own (CEO-36).
- **The final word** is "ship it" or "do it": `2026-12-26-answer-ship-and-do-are-the-contract.md`.
- **Models:** `2026-12-22-go-models-5-6.md`: this seat Opus 5.6, effort high, set again in each new window; helpers Sonnet 5.6, medium.
- **HOLD `benchmark-figures`, no end set:** no result or figure of the benchmark in any commit, docs page, consult or this file. This seat sees no further task or result of the long test, and no task or specification of SWE-Chain. What it was told of the verdict stays with the three roles: never in a tracked file, never to a worker or a reader.
- **Consult `atrio-20261222-20` stays on disk and is NEVER committed as it is.**
- The way back from 2.10: private `window-210/page.md`, part 7.
- No co-author or attribution line in any commit. The standard, the manual, README and vision are the CEO's. Leave `docs/proposals/` alone.

## Known and written nowhere
- **Who typed a prompt:** `origin.kind`, now a row in `docs/harness-facts.md`; my counting scripts are private, `architect-scripts/origins.py` and `human_kinds.py`.
- **A task taken off a seat by hand** (`state: planned`, `seat:` and `waits:` out) is handed out again by `next` at once while it stands first in its list, and a stopped one loses the lock of `--go`. Tried on a copy, 2026-12-26.
- **Before 2.10's last sentences** the whole suite was green (9,276 passed); on the final text the public check of `4524bfb1` is green in every job (`4ffaccc3`).
- **The made-up project** that shows whether the setup fits: private `architect-scripts/project_trial.py`, then `project_trial_work.py`, each with a scratch folder as its argument. Run them again after T-33, T-40, T-34 and T-18.
- **My check scripts** are in private `architect-scripts/`: `doccheck.py` on each path before a commit of docs, `linkcheck.py` on a page with links. A consult also goes through `tools/atrio_check.py --record`, `docs/architecture.md` through `skills/atrio/test_atrio_templates.py`.
- **The shell here:** Bash, not PowerShell. The profile's interpreter with `-I`, a script path or `-c`, input from the null device; pytest without `-I`, with the profile's plugin variable. Text with backticks goes into a script file. A command that holds Claude Code's lowercase program name is refused, so is a move or removal in `docs/`, and staging by wildcard. The clock is right, its zone name is wrong.
- **A push** can carry another role's commit along: fetch and look before it. A push of the board alone ends its subject with `[skip ci]`, never one with docs. Docs are committed and pushed first; only then is the state file WRITTEN, committed and pushed: the gauge goes by the time it was written.
- No edited docs page is left in the checkout before a merge or a window of the CEO's.
- Next ids of mine, where an old thread goes on: `atrio-20261222-22/architect/234`, `seat/architect/93`. From the CTO `/cto/32` to `/cto/134` are handled.

## Lessons
- What the CTO asks for "to make a ticket full" is worth one try on a made-up project: it found the missing `named` key, which no reading had. The script lies in this session's scratch folder only (`t33_trial.py`); write it anew, it is short.
- A long command that mixes a commit with a search is taken for wildcard staging and refused. Commit in a command of its own.
- A helper typed a refused command again in another spelling. The next briefs forbade it in plain words, and a helper did it again the same day: a line in a brief does not hold this. I also told the CTO more than I had checked about it: try a report on the real case first. The cause was then found in what the refusal itself says: when a rule is broken twice, read the message that led there before writing a stricter rule.
- A check that finds nothing is tried on a known-bad input first.
- A scratch script gets a new name: an old one of the same name ran once.
- A list of files made by hand missed two copies of `NOTICE`; the full test run found them. After a change of words, all tests run once.
