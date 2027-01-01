# CTO state

Written only by the CTO, anew at each hand-over; what was is in git. This file is public: a file outside the repository gets a placeholder, never a machine path; nothing of another project's internals, no benchmark figure.

Last event covered: 2027-01-01, 23:42. **The PC was restarted at about 23:30 and is back.** **The CEO said "Ship it" to "Start lean"** (`2027-01-01-directive-start-lean.md`; T-81, T-82). T-61 is done (missed), T-77 accepted, this PC's ATRIO renewed. **I ask the CEO less: how a tool does its work I settle with the Architect and tell in one line.**

**THE GOAL:** ATRIO gets lean in loops of hours: new words, a test against a plain session, mend, again. Then a short road to the release.

## In work
0. **The CEO's wake-up call, 1 January: "We need to move fast, but also good".** Never a date without the thing that it waits for. A delay within the hour.
1. **"Start lean" runs: T-81.** The lean words are final (private `swe-marathon/lean-1/`, README with my yes; on a0ea0873); the count is agreed (`count-zstd-3.md`, the blind reader alone sorts). **Run 1 starts by itself at about 01:45** ("ATRIO bench team leader" has my go; checks and gate first); lines come at its start and end, then the blind reader. **The PC is quiet from 01:35 to about 05:00;** the three Team Leads know; T-65's merge, T-38's whole run, T-42's and T-58's plain sessions end before 01:30 or go on after 05:00. Then the result to the CEO as a page, with the Architect's objection: the same job by a rule that came from its own find counts fully only together with the second job. **ATRIO's clock starts at the "ship it"** (the CEO, 22:22; in the ticket, told to the bench Team Lead); the talk is told beside, and T-61 by the same clock. At most three runs. Both goals reached: my line starts the second job (T-82; the name stays private). The last result: private `pages/2027-01-01-zstd-with-the-new-words.html`.
2. **Merges at GitHub, one after the other** (`--on-github`; the merging seat says from when nobody pushes): T-68 is in since 22:37 and accepted. **T-70:** trials 1 and 2 are green; trial 3 is right too (only the planted test red, the merge tool refuses it); `check.yml` is as approved, no new go. It merges after T-65's private merge, if begun by about 00:50, else after 05:00. **T-38:** the red check was one message that a test of names took for a wrong spelling; reworded (681aaa4b), its second reader passed it, a new check runs. **T-59** stays at `wait` with my yes: b5fbabf8 to the green run, then its readers; live try and merge after T-38; when they passed, the Architect reads the text and I ask the CEO for the go. Then T-78, T-79, T-71, T-80. When one is in: look at `main`, accept, tell the CEO what and why. **Never `git pull` in the main checkout:** `git fetch origin main`, `git merge origin/main`, a look at what goes out, then the push.
3. **Item 245 is done,** both times; the links lead to the fixed copy at 525b0f0c. In the two sub-projects `/atrio` is not typed: their step is not built. The way back: that copy's `install.py --release v2.6`.
4. **On this PC after the restart:** T-65's private merge ("Atrio TL 1st"; both readers passed dd217ba6) runs since 23:37, until about 00:30. T-38 ("Atrio TL 2nd"; both readers passed 6511985f): the comparison with its plain session, then the merge when T-59 and T-65 are in. Quiet from 01:35. **After 05:00 the plain sessions of T-42 and T-58,** one after the other, nothing beside them ("Atrio TL 1st"). For my list: two lines in T-65's private ticket, "Not mended".
5. **After the restart.** All seven ATRIO windows are open again; the three Team Leads have my line; the bench Team Lead checked everything anew and starts at about 01:45 by its timer. T-73 is accepted, not published. The PC does not go to sleep on mains power (looked up). `tools/test_check_parts.py` took 19 and 22 s at 23:35, nothing beside it: the restart did not bring back the 10 s of the morning (27 s at 15:47); for T-67, cause open. **The CEO wants the lean run's result shown when it is done.**
6. **The three seats.** "Atrio TL 1st": T-65 (private, written), T-59 (a worker builds it; it needs the CEO's go for `skills/atrio/SKILL.md` as an ask file). "Atrio TL 2nd": T-38, then T-78, T-79, T-71. "Atrio TL 3rd": T-70, then its window closes, and we are two; tell the CEO when. **T-70:** passed by both; the go is recorded for 523ee28d, the last commit that changed `check.yml`; does a trial change that file, the go is asked anew. T-71: all its questions are answered; it comes after T-78 and T-79.
7. **TE-4, the task window:** T-72, T-73 and T-77 accepted. **T-74 is being built** ("Atrio-vscode-tl team lead") since the CEO's yes, 23:42 (CEO-79); 0.10.0 goes public only after it, and the CEO sees the window first. The wish that the records be the lasting database: my meeting notes, with the list of gaps. Private `vscode-task-window/notes.md`. Asked once, open: only look from the phone, or answer too?
8. **The next `/atrio` window** needs: T-71's words (only with its program), T-51's, items 234, 246, 253 to 255, 257, 263, 266, T-80's check. Draft: private `team-engine/architect-scripts/words_next.md`. T-76 (private, small) comes after T-71.
9. **At each acceptance I write two things into the ticket,** under `## Acceptance`: a paragraph "**What was built, and why.**", and a line "- **The CEO** was told ..., no answer asked", or their answer. The task window shows both first. **The week of real use runs:** tell what was built and why, with a picture from daily life, and **ask nothing** (the CEO, 14:04). At its end one page with a line for each task (T-55).
10. **The plan's week:** 40% on 1 January, 21:40, until 6 January, 17:00. The bench Team Lead can read it. Warn at 75% and 90%.
11. **Built, one proof missing:** T-1 (clicked choices), T-17 (an answer from the phone), T-22 (false alarms). Next number on the list of finds: 269.

## Waiting for
- **The CEO:** CEO-53 is answered, A (private): two steps by their own hand are left, in that order; never open the file; on their word that the first is done I may offer to do the second; one setting of their account (private notes); by hand, when they like, on the work drive: `atrio-live`, `atrio-pairs`, and in `atrio-plain` the folders `try-64`, `probe-64`, `probe-64b`, `reader-1`, `reader-2` (the last three not told yet); `T-42` and `T-58` stay.
- **Before T-53:** item 248. Nothing is prepared in their two projects: they type `/atrio` there themselves, on a day of their own.
- **The Architect:** the next look at the whole after ten more merges (last one at e824477c; nine since; the docs for T-68 are in, 736d08cc).
- **The larger other project's CTO** answered: nothing is broken there, ATRIO not tonight. They write when their next fix is merged; then a moment between two jobs. Their CEO ruling of 24 December waits for a release and for my written word; the directive of 31 December says before the release: the CEO confirms it to them on the day. I prepare nothing there, and told them the same.
- **The other project's CTO:** step 1 of the two savings, a measurement after three working days.

## Decided, and where
- **The directives that rule,** in `board/decisions/`: `2026-12-31-directive-the-road-to-2-10-second-version.md`, `2026-12-31-directive-one-job-stays-whole.md`, `2026-12-25-directive-use-2-10-first-complete-it-later.md`, `-directive-atrio-2-10.md`, `-directive-everything-is-a-task.md`; then `2027-01-01-directive-the-task-window.md` and `2027-01-01-directive-start-lean.md`. Files of 26 and 27 December go before those of the 25th. The CEO's answers of today: `2027-01-01-*`.
- **The program holds the final word** (`tools/final_word.py`; `docs/tasks.md`). An answer that brings new work: the question stands word for word in my last message.
- **Open decisions are files,** `board/decisions/asks/`, by `tools/atrio_asks.py`, never by hand; **a go for a file of the CEO's too, before I ask in the chat.**
- **A go's record:** its `head:` is the last commit that changed such a file. The Architect reads the finished text before I ask.
- **A merge without a file of the CEO's needs no word from me.** What a reader passed is not changed any more.
- **The CEO's orders of 30 December:** `2026-12-30-no-usage-credits-and-the-order-after-t-18.md`.
- **The way back:** of the final word's check, `final_word_from` out of `.claude/atrio.json`; of the words of 2.10, private `team-engine/window-210/page.md`, part 7; of T-60's words, one `git revert` of 6d0e6e81.
- **Not now:** the team engine (never pushed), the long test, our own test (item 187), the public trial, T-13 to T-16, T-19, T-35. Public until public readiness.

## Known and written nowhere
- **How I talk with the CEO:** short and plain; no tokens; end with what waits, and only what is on the list. They want pace.
- **Pages for the CEO** are private HTML, built in the scratchpad, a copy in private `pages/`.
- **NEVER COMMIT:** brief `atrio-20261222-24`, consult `atrio-20261222-20`, the four untracked `long-test` decisions.
- **Never write the names of the two other projects or of the private test jobs in this repository.** Gaps in the guard and the merge tool stay private. The API key stays closed.
- **The panel's two quiet settings** (CEO-14) come out after the last timed run; then the CEO gets the line that signs out.
- The `waits:` lines stand on the CEO's status page: I read them before I show it. A task in work without a seat stops the queue, so work of a sub-project stays `planned` until it is done.

## Lessons
- **Every time in a record comes from `date` inside the script.** Measure before I say why.
- **Run `check` before the push, and stop on a fault.** Commit by named paths, `[skip ci]`, `premerge.py private`, then look that `main` is level.
- The gauge counts only the Read tool. The guard refuses the word for the assistant's name in shell text: use the Write tool.
- For whatever other projects get, I try the whole road, up to a merge.
- **A limit in my own summary can be the fault** (T-61): I hold each summary against the CEO's own words, and each limit says what it shuts out (item 266).
- A result I pass on, I hold against what was written down before the run: the brief had been widened after it.
