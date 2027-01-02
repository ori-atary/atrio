# ATRIO: the project file

As of 2027-01-02, 14:38, after T-79. The meeting starts from this page. What is decided in it changes only by a directive or a clear answer of the CEO; the CTO keeps the rest up to date. What waits for the CEO stands on `BOARD.md`, not here.

## Background
ATRIO is a way for one person to lead software work done by AI, and the small programs that hold that way in place. It is public and free to use. The newest release is 2.8; the next is 2.10. Version 2.9 gets no release of its own: its finished work goes into 2.10.

## Assumptions and principles
**Assumptions**
- The model builds well alone.
- It can't see its own blind spots, remember beyond one session, or say that the wrong thing is being built.

**Principles**
- The person holds the wheel.
- Nothing new starts before the final word. "Stop" always counts.
- Nobody approves their own code.
- What the model does well alone needs no rule.

## What
**The people.** The CEO thinks and decides with the CTO. The Team Lead gets the work built. The Architect designs what is risky or hard. A fresh reader reads each code change.

**The words.** The standard (`skills/atrio/STANDARD.md`) and one page for each role.

**The programs.** The guard refuses what a role may not do. The merge tool lets a code change into `main` only with its review and its tests. The gauge hands a window's work over before its memory is full.

**The board** (`board/`). Directives, tickets, reviews and each role's state. It outlives every session.

**The sister projects.** The VS Code panel, which shows the CEO what waits for him; and the benchmark, which measures whether ATRIO helps.

## So what
**For the CEO.** He thinks freely, decides with understanding, and gets what he meant.

**For the work.** What was decided, and why, outlives every session. A mistake meets a second pair of eyes before it reaches `main`.

**What would prove us wrong.** He gets something other than he meant, corrects it often, or can't say what was built and why.

## Now what
**Decided**
- The directive for 2.10 rules: a meeting, one final word, then the work (`decisions/2026-12-25-directive-atrio-2-10.md`).
- Everything is a task: epics and tasks with tickets, one queue, one flow (`decisions/2026-12-25-directive-everything-is-a-task.md`). ATRIO 2.10 is the first epic, TE-1; VS Code follows as TE-2.
- The new, shorter words for all roles are in force since 2026-12-26 (4524bfb1), on the CEO's final word.
- The CTO always listens; only "ship it" or "do it", said to a whole summary, starts work. The CTO may stop work too.
- The bar for the release: as correct as a single session, clearly faster than the old ATRIO, 9 of 10 finished tasks as the CEO meant them (CEO-66).
- The larger of the CEO's two other projects gets 2.10 first (CEO-67).
- **The road to the release, in eight steps** (`decisions/2026-12-31-directive-the-road-to-2-10-second-version.md`, T-51 to T-56): the approved tasks to the end; a plain session beside the team on risky work; four changes for speed; a week of real use from 1 January; both other projects on 2.10; the bar measured on real work; docs and website; the release.
- **A job that one session can build stays whole** (`decisions/2026-12-31-directive-one-job-stays-whole.md`, T-60 and T-61): cut only for a reason, one full reading at the end, nothing changed after a reader has passed it, questions before the building. In force since 2027-01-01, 14:35 (T-60, achieved), with the CEO's yes to the finished words; T-61 compared it on 1 January and missed its key results; the record is private, and the CEO chooses how it goes on. A program now makes the plain session's copy and says whether it really was plain (T-64).
- **ATRIO starts lean** (`decisions/2027-01-01-directive-start-lean.md`, T-81 and T-82): one session builds the whole job, one fresh reader at the end, and a left-out step comes back only when it catches a fault that matters. First in at most three test runs and on a second job; for real work only after the CEO's second yes, and 2.10 doesn't wait for it. Risky work in real projects keeps its design and its two readers.
- The release of 2.10 is on hold (`decisions/2026-12-26-hold-on-the-release-of-2-10.md`). The repository stays public until public readiness.
- 2.10 is used first and completed later (`decisions/2026-12-25-directive-use-2-10-first-complete-it-later.md`): five more tasks, then the CEO works the new way; five tasks leave 2.10.
- Information is written once, where the work happens, by the program that does the work. Everyone reads from there, the status command and the panel too.
- A task carries a size, no estimate.
- Three roles stay, and the Team Lead may build, in a working copy only.
- `/atrio-status` and the CEO page in VS Code stay. The command is in since 2026-12-27.
- **The task window in VS Code** (`decisions/2027-01-01-directive-the-task-window.md`, TE-4, T-72 to T-74): every Team Lead with task, step and what it waits for; one window for a task from every place; ATRIO hands out the facts, VS Code only reads. A part of the extension comes before the release by it. The command that hands out the facts is in since 1 January, 20:03 (T-72), and since 20:49 it also shows a task as being read while that task waits for something (T-77). The tree in VS Code shows every Team Lead with their tasks since 23:30 on the same day (T-73).
- ATRIO's own rules and every release need the CEO's second yes.
- Version 3 only after much benchmarking. No benchmark data in public before ATRIO has improved.

**Done for 2.10**
- Since December on `main`: the merge tool can use a read-only key (T-24), the queue with its switch (T-12), the two readers of risky work in the merge tool (T-6, achieved: the first risky merge had both). The shorter hand-over (T-7) is on `main` too. All are switched on with the new words. The live test of the hand-over (T-8) ran once: 23 of 24 checks, one late line; T-27 has mended it, and the second run passed all 24. On `main`: the tests that know both texts (T-25).
- The meeting window is on `main`, and its hands were tied when it was opened live for the first time.
- A program records each review (T-3). A program reads the tickets and checks them (T-11). A program looks for private text before each merge (T-22). A turn ends without needless paper (T-5).
- The Team Lead may build, the CTO may keep the CEO's page and this file, and further Team Leads can be opened: all three were seen live; two further Team Leads work since 1 January.

**In work**
- What is in work this hour stands in the tickets: `tools/atrio_tasks.py queue`.
- **ATRIO starts lean** (T-81): two of at most three runs are done, both on 2 January; both were as good as a plain session and too slow; the third runs since 14:20; the results are private. Then a second job (T-82).
- **The program that fetches the newest release** is in since 2 January, 05:37 (T-38), tried against the real GitHub; the question in `/atrio` that uses it is T-63. Since 05:19 the merge tool's own fetches leave no trace for other windows (T-78).
- **The question on the organisation** (T-59) is in since 2 January, 08:43, as the CEO refined it (`decisions/asks/CEO-87.md`): every setup asks what the organisation demands and what it offers, and writes an unknown down as unknown. Seen live in made-up projects; no real one yet.
- **The faster check at GitHub** (T-70) is achieved: a merge takes about 17 minutes in place of about half an hour, and about ten more when another whole check runs beside it.
- **The task window in VS Code** (T-74) is built and on the CEO's PC since 2 January, 14:17; a reader still compares ten tasks with their files. It is public only after the CEO's yes (CEO-89).
- **A merge outlives many pushes of the board** (T-79) since 2 January, 14:36: the tests that read the board run once more, and while only the board moves the change goes in, up to ten tries.
- Built, and one proof missing: the meeting window (T-1), the status command from the phone (T-17), the false alarms of the search for private text (T-22).

**Next**
- The status command is in (T-17), and a closed decision can be brought back (T-45). The check that only the CEO's own final word turns talk into work is switched on since 2026-12-30 (T-29, T-43); a tapped word counts. The first real talk showed it on 2026-12-31.
- For other projects: programs, standard and role pages and the board's pages go into a project (T-32, T-33, T-40), tried in made-up ones. The old forms are gone (T-34), and ATRIO works beside a branch that takes pull requests only (T-36), tried on a made-up server. `/atrio` itself is in since 2026-12-31 (T-18): one run brings a new project the roles, the board, the tickets and the programs of 2.10, seen live in a made-up project up to a merge. ATRIO's programs leave no compiled files in a project any more (T-49). `/atrio` now begins by saying which kind a project is and what in it is its own, and writes nothing for it (T-41); seen live on 1 January. A project with roles of its own comes to 2.10 by one move, built and checked beside it, and one command gives the old state back (T-42, on `main` since 1 January); no real project has gone that way yet. `/atrio` now goes by the CEO's two questions, is ATRIO here and is it as new as the one on this machine, and offers one next step (T-66, on `main` since 1 January, 18:03). This computer's installed ATRIO is renewed since 1 January, 21:44, and a second time at 22:39 with T-68 (item 245, CEO-84): in a project with its own tests a merge no longer begins anew when only the board moved.
- The benchmark's three bugs were run with 2.10 (T-10); the result is private. The week of real use begins on 1 January.

**Open**
- The date of the release: between 11 and 16 January, a guess.
- Do the new, much shorter words work? One small task has gone the whole way by them (T-31, 2026-12-26); larger ones are still to come.
- Does ATRIO help, and on which work?
- When may a stranger try it first?

**Dropped**
- ChatGPT as the fixed place to think: it doesn't know the code. It stays as an outside opinion.
- Building everything into the VS Code panel first.

**Not now**
- GitHub issues or Jira as the home of the tickets.
- The team engine, a program that ran the whole team by itself. It is not part of 2.10.
- The long test, a new test of our own, the clean repository, the public trial.

## What the code does not show
*(At most 60 lines. A Team Lead reads it first. Whoever finds a line untrue tells the CTO.)*
- **The main checkout is live.** Its guard, gauge and merge tool run in this repository's own windows the moment a merge lands. A fault there stops all three roles at once. So: build in a worktree, never switch the main checkout to a branch.
- **The gauge runs in every project on the machine,** through the installed skill. A change to it needs the signing run before a release.
- **The guard reads paths, not meaning.** It judges file tools exactly and shell commands as well as it can. It stops slips.
- **The merge tool trusts the record, not the person:** the reader's answer with the exact head. One more commit of code on the branch, and the reading counts no longer.
- **Several windows write in the same main checkout.** Another role's open file there is not yours: commit by path, never everything.
- **A change to `board/` alone goes straight to `main`,** with `[skip ci]` in the subject. A change with code never does.
- **The full test run takes long, and it is slower on Windows.** Run the tests of the place while you build, the whole once at the end.
- **Tests that start or end processes have hurt the CEO's machine before.** They run in a container or on the public check.
- **How Claude Code itself behaves changes from version to version.** What we rely on stands in `docs/harness-facts.md` with its version; anything else is a guess.
- **Everything here is public,** commit messages and tickets too.

## Where to look
`docs/vision.md` for the why, `docs/architecture.md` for the rules of the build, `board/BOARD.md` for what waits and what runs, `board/tasks/` for the tickets, with their order in `BACKLOG.md`, `board/decisions/` for the rest.
