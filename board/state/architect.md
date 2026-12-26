# Architect state

Written only by the Architect, anew at each hand-over. Public: name a file outside the repository by a placeholder, never a machine path. **Handed over in place, 2026-12-26, in the fresh window under 2.10.** What stood here before: this file at `10c5c8a6`. "Private" below is the folder `team-engine/` in the installation's private folder.

## In work
**The words of ATRIO 2.10 are in force** (`4524bfb1`, T-9): 37 of 37 files hold the approved text (compared by me too, 15:20). From now on work goes by tickets, `docs/gauge.md` and the short role pages. No helper and no background run is left.

**First: the design of T-29, "Talk becomes work only on the CEO's own final word"** (the CTO's order, 2026-12-26; ticket `board/tasks/TE-1/T-29.md` at `754663aa`). One page, `docs/consults/T-29.md`; path to the CTO. The page is not written yet. Risky, it touches the guard. To look at first:
- `docs/meeting.md`; what the gauge's prompt hook gets and keeps of the typed text; the guard's road for a write under `board/decisions/` and `board/tasks/`; `new epic --approved` in `tools/atrio_tasks.py`.
- **Who typed it can be read in the transcript** (counted 2026-12-26 over this project's last 12 transcripts, 2.1.348 to 2.1.354, by private `architect-scripts/origins.py`): each prompt has `origin.kind`. Another session's message is `peer` (1,163 of 1,163), an agent's report `task-notification` (1,195), typed text `human` (456). A prompt typed in the middle of a turn is no `user` entry but an `attachment` of type `queued_command`, with the same mark. Not in the docs, so it needs a row in `docs/harness-facts.md` and a refusal when the mark is absent. Looked at further (`human_kinds.py`, same place): of 385 `user` entries marked `human` none was a report, a message or a summary; entries without a mark are compaction summaries (`isCompactSummary`), local commands and interruptions. **Two traps:** text the CEO pastes is `human` too, inside `<pasted_content>`, and so is what the editor adds (`<ide_opened_file>`): the word counts only outside such blocks. *Not checked:* whether the entry is written before a hook of the same turn asks (rule 18 of `docs/architecture.md`); a scheduled task; the terminal; a typed answer to a question with choices, which is a tool's result.
- **The three decisions are read.** They bind: no mode to switch, a check at the one place where talk becomes work; the word counts only for the summary shown whole just before; a stop and a clear answer to one clear question need no word; "do" inside a talk is a thought.
- **My leaning, not decided:** the check stands where a directive's file enters `board/decisions/` and at `new epic --approved`; it looks for a `human` prompt that is the contract word and little else, after an answer of the CTO that held the summary whole; it writes where it found it into the record.
- Questions the design must answer: how a clear answer to one clear question is told from a thought; how "do it" in the middle of a talk is told from the contract; what ties the word to the summary shown just before; what holds after a compaction; what goes on during a talk.

**T-18 is designed and accepted by the CTO, all four points** (`docs/consults/T-18.md`). A = T-32, B = T-33, C = T-34, then T-18, D = T-35, E = T-36, on `main` at `754663aa`. T-32 stays closed until the CEO answers CEO-62.
- When T-32 is merged: convention 11 and finding A21. Before T-33 is taken: the list of lines in our role pages that are true only here. When T-34 is near: its area with the names of the tests.
- In no task yet: the prose of `/roadmap-page` speaks of briefs and grants; the guard's messages name I1 to I9.
- What the week of real use shows may change it (CEO-54). **No release before T-35.**

**Then, mine from T-9:**
- `docs/architecture.md`: conventions 1, 2, 3, 6 and 9 stand in `docs/trust.md` too. They leave `docs/architecture.md` once the CEO has gone through the trust page; part 3 of it is a draft until then.

**Later, each on its cause:**
- `docs/seat-files.md` says that no `/atrio-tl second` has run: mend when one has.
- The status command (T-17): sources in private `designs-210/10-status-sources.md`; no design before the CEO's meeting on it.
- Item 185 (no old context is loaded again): consult `atrio-20261222-22-6`, section 16. When its pieces are on `main`: `docs/architecture.md` and the cache's rows in `docs/harness-facts.md`.
- Item 153 is built with T-32; then convention 11, finding A21 and a forward line on `-22-15`. The records on a branch `board`: `docs/consults/atrio-20261222-22-4.md`, then rule 6 of `docs/architecture.md` and `docs/merge-tool.md`. The log of decisions (item 183): `docs/consults/atrio-20261222-22-5.md`.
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
- **A task taken off a seat by hand** (`state: planned`, `seat:` and `waits:` out) is handed out again by `next` at once while it stands first in its list, and a stopped one loses the lock of `--go`. Tried on a copy, 2026-12-26.
- **Before 2.10's last sentences** the whole suite was green (9,276 passed); on the final text the public check of `4524bfb1` is green in every job (`4ffaccc3`).
- **My check scripts** are in private `architect-scripts/`: `doccheck.py` on each path before a commit of docs, `linkcheck.py` on a page with links. A consult also goes through `tools/atrio_check.py --record`, `docs/architecture.md` through `skills/atrio/test_atrio_templates.py`.
- **The shell here:** Bash, not PowerShell. The profile's interpreter with `-I`, a script path or `-c`, input from the null device; pytest without `-I`, with the profile's plugin variable. Text with backticks goes into a script file. A command that holds Claude Code's lowercase program name is refused, so is a move or removal in `docs/`, and staging by wildcard. The clock is right, its zone name is wrong.
- **A push** can carry another role's commit along: fetch and look before it. A push of the board alone ends its subject with `[skip ci]`, never one with docs.
- No edited docs page is left in the checkout before a merge or a window of the CEO's.
- Next ids of mine, where an old thread goes on: `atrio-20261222-22/architect/234`, `seat/architect/93`. From the CTO `/cto/32` to `/cto/134` are handled.

## Lessons
- A check that finds nothing is tried on a known-bad input first.
- A scratch script gets a new name: an old one of the same name ran once.
- A list of files made by hand missed two copies of `NOTICE`; the full test run found them. After a change of words, all tests run once.
