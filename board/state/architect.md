# Architect state

Written only by the Architect, anew at each hand-over. Public: name a file outside the repository by a placeholder, never a machine path. **Handed over in place, 2026-12-30.** What stood here before: this file at `4fdaf635`. "Private" below is the folder `team-engine/` in the installation's private folder.

## In work
**1. Two docs wait for a free `main`.** Private `after-main-is-free.patch`: the rule for a project whose tests are red or missing (one fixed command in `required_check`; the first task writes the script; it may only grow, the CTO's condition), for `docs/merge-tool.md` and `docs/consults/T-18.md`. It applied on `6c1c8ae2`, and both texts passed `doccheck.py`. **Only when the CTO writes that `main` is free** (the CEO's `/atrio` window is open): `git apply --check`, apply, commit without `[skip ci]`, push. This file is committed and not pushed for the same reason: it goes out then too. T-18's own text stays; the sentence for `/atrio` is in T-41's ticket (the CTO).

**2. The made-up project runs again:** T-40, T-34 and T-36 are merged since I ran it last. Private `architect-scripts/project_trial.py`, then `project_trial_work.py`, each with a scratch folder as its argument. The first still calls `new bug`, which the ticket program does not know: `new task "<title>"`. Again after T-18.

**3. Two answers to the bench's Team Lead,** 2026-12-30: private `tickets/bench-answers-20261230.md`. The subject is private: nothing of it goes into a public file. They write to me if one of two trials goes otherwise than I said.

**The next look at the whole** counts from `d12ab6f0` (T-33): three merges so far (T-40, T-34, T-36). Due after ten, and before the release. The last one: `docs/architect-findings.md`, A23.

**Done since the last hand-over:** the designs for T-41 (`8ecf9dab`), T-42 (`9e3ad764`) and T-38 (`95a3d385`), each in `docs/consults/`; the CTO fills the tickets. T-38 and T-42 share `skills/atrio/SKILL.md`: not at the same time. Their trials are private, `architect-scripts/`: `bring_trial.py`, `bring_back.py` (the move and the way back), `fetch_trial.py` (needs the network), `gauge_swap.py` (the gauge changes under an open window; again before each release).

**Later, each on its cause:**
- Conventions 1, 2, 3, 6 and 9 of `docs/architecture.md` stand in `docs/trust.md` too. They leave the first page once the CEO has gone through the second.
- `docs/seat-files.md` says that no `/atrio-tl second` has run: mend when one has.
- Item 185 (no old context is loaded again): consult `atrio-20261222-22-6`, section 16; when its pieces are on `main`, `docs/architecture.md` and the cache's rows in `docs/harness-facts.md`.
- The records on a branch `board`: `docs/consults/atrio-20261222-22-4.md`, then rule 6 of `docs/architecture.md` and `docs/merge-tool.md`. The log of decisions (item 183): `-22-5`.
- When PR 11 merges: convention 11's "Held by". When PR 14 has: its line in `docs/INDEX.md`.
- For the release: items 155 and 158 were written against the old standard's section 8; look at both again against `docs/gauge.md` first. The gauge's lines on a seat's command (`docs/gauge-failures.md`).
- Rows owed in `docs/harness-facts.md`: a headless session woken by a background command (`atrio-20261223-1/tl/17`); `boot_gate` (`-18-1`); v2.7's signing runs 2 and 3, on the CTO's word. A forward line on `-17-2` before the bench's gate 3. The old gauge keys go in v3.0 (item 130).
- In no task yet: the prose of `/roadmap-page` speaks of briefs and grants; the guard's messages name I1 to I9.

## Waiting for
- **The CTO:** the word that `main` is free (above); whether a failed command that has no post-tool hook matters (`/architect/221`); `scale.md` (`/architect/76`); `docs/project-map.md` and what "a public interface" means, if the CTO wants them.
- **The Team Lead:** the word that tests on Windows which use `tools/fixtures/engine_project.py` may run again (`atrio-20261223-1/tl/299`). Until then none does.
- **The CEO,** through the CTO: the trust page, part 3; the guard's place among git's hooks; before strangers use ATRIO, whether releases are signed (item 214).
- **A person:** delete the folder `helper-use-20261223`. Never work around its refused removal.

## Decided, and where
- **The CEO's orders of 2026-12-30:** no usage credits, two warnings a week, the second reader stays (`56238071`).
- **The CEO's nine answers:** `board/decisions/2026-12-26-answers-the-nine-open-decisions.md`.
- **2.10 is used first and completed later:** `2026-12-25-directive-use-2-10-first-complete-it-later.md`. The directives: `2026-12-25-directive-atrio-2-10.md`, `-directive-everything-is-a-task.md`. The final word: `2026-12-26-answer-ship-and-do-are-the-contract.md`. 2.9 gets no release of its own (CEO-36). No release before T-41 and T-42.
- **The order for other projects:** `board/tasks/TE-1/TE-1.md`; the design `docs/consults/T-18.md`.
- **Three lasting sessions, the Team Lead builds; the engine is parked, not deleted:** `2026-12-24-yes-the-team-lead-builds-three-sessions-2-10.md`. Heads, all local: There `0d3ecb9b`, Reply `9fb0ce17`, Owed's head 3 `9ae639b3`. In public only: "it is still being tested".
- **Models:** `2026-12-22-go-models-5-6.md`: this seat Opus 5.6, effort high, set again in each new window; helpers Sonnet 5.6, medium.
- **Live tests:** ask the CTO first while the benchmark may run.
- **HOLD `benchmark-figures`, no end set:** no result or figure of the benchmark in any commit, page, consult or this file. This seat sees no further task or result of the long test, and no task or specification of SWE-Chain; its transcripts stay unread too. What it was told of the verdict stays with the three roles.
- **Consult `atrio-20261222-20` stays on disk and is NEVER committed as it is.** The way back from 2.10: private `window-210/page.md`, part 7.
- **The way of risky tasks:** private `tickets/T-10-speed.md`; nothing is built from it before the CEO has seen the road to the release.
- **The two other projects:** no name or detail of them in this repository, nothing is changed there. No helper gets a shell command to run on them or on the user's settings: file tools only, or I look myself (the CTO).
- No co-author or attribution line in any commit. The standard, the manual, README and vision are the CEO's. Leave `docs/proposals/` alone.

## Known and written nowhere
- **My check scripts,** private `architect-scripts/`: `doccheck.py` on each path before a commit of docs, `linkcheck.py` on a page with links; `t39_rule.py` and `t39_bs.py` try a guard rule on all commands that really ran. `docs/architecture.md` also goes through `skills/atrio/test_atrio_templates.py`.
- **A task taken off a seat by hand** is handed out again by `next` at once while it stands first in its list, and a stopped one loses the lock of `--go`.
- **The shell here:** Bash. The profile's interpreter with `-I`, a script path or `-c`, input from the null device, never `-`; pytest without `-I`, with the profile's plugin variable. A command that holds Claude Code's lowercase program name as a word is refused (its folder's name is not): use the search tool. So is a move or removal in `docs/`, and a commit in one command with `branch -a` or a wildcard.
- **A push** can carry another role's commit along: fetch and look before it. The board alone ends its subject with `[skip ci]`, docs never. Docs are committed and pushed first; only then is this file written: the gauge goes by the time it was written.
- **A program that seems slow:** time a bare start of the interpreter first. While the Team Lead's tests ran, it alone took 1.9 seconds.

## Lessons
- Before proposing a form for a file, try it on the program that reads the file (T-45).
- What makes a ticket full is worth one try on a made-up project: it finds what no reading does. In T-42 it found that git overwrites ignored files without a word, and that a plain revert fails once the new board is used.
- Try a report on the real case before passing it on. When a rule is broken twice, read the message that led there before writing a stricter rule (T-39).
- A rule on what a program refuses is held against real records first.
- A line in a brief does not hold a helper; its tools do.
- A check that finds nothing is tried on a known-bad input first. A scratch script gets a new name. After a change of words, all tests run once.
- Count again before the commit: numbers in T-43's design and in the trust page were wrong at first.
- **Read this file with the Read tool before writing it anew,** and run `handed-off` only after the write has gone through: on 30 December the write was refused, and the gauge took the old file.
