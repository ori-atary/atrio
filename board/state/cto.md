# CTO state

Written only by the CTO, anew at each hand-over; what was is in git. This file is public: a file outside the repository gets a placeholder, never a machine path; nothing of another project's internals, no benchmark figure.

Last event covered: 2027-01-02, 01:07. **The CEO said "Ship it" to "Start lean"** (`2027-01-01-directive-start-lean.md`; T-81, T-82). **I ask the CEO less: how a tool does its work I settle with the Architect and tell in one line.** No decision waits.

**THE GOAL:** ATRIO gets lean in loops of hours: new words, a test against a plain session, mend, again. Then a short road to the release.

## In work
0. **The CEO's wake-up call, 1 January: "We need to move fast, but also good".** Never a date without the thing that it waits for. A delay within the hour.
1. **"Start lean" runs: T-81.** Words and count are final (private `swe-marathon/lean-1/`, `count-zstd-3.md`; the blind reader alone sorts). **Run 1 starts by itself at about 01:45** ("ATRIO bench team leader" has my go; checks and gate first); lines come at its start and end, then the blind reader. **The PC is quiet from 01:35 to about 05:00;** everybody knows; what else needs the PC ends before 01:30 or goes on after 05:00. Then the result to the CEO as a page, with the Architect's objection: the same job by a rule that came from its own find counts fully only together with the second job. **ATRIO's clock starts at the "ship it"** (the CEO, 22:22; in the ticket, told to the bench Team Lead); the talk is told beside, and T-61 by the same clock. At most three runs. Both goals reached: my line starts the second job (T-82; the name stays private). The last result: private `pages/2027-01-01-zstd-with-the-new-words.html`.
2. **Merges, one after the other** (the merging seat says from when nobody pushes). When one is in: look at `main`, accept, tell the CEO what and why. **Never `git pull` in the main checkout:** `git fetch origin main`, `git merge origin/main`, a look at what goes out, then the push.
   - **T-70** stays `built` until three merges by GitHub's road have shown its key result 1 (18 minutes; the first took 25): I look at each (item 271). Its window may close, told at 00:50.
   - **T-59** ("Atrio TL 1st"): refined by the CEO (CEO-87), risky, two readers. The first passed 2e3cd767; the second said FAIL, and its points are answered in the ticket (last line): one more small mend after that window's new start, then both check what came after 2e3cd767. A FAIL then is the first failed round and comes to me. Left besides: the green run, the live try after 05:00. Then I record the go for `SKILL.md` at 02ebbe5c from CEO-87 and ask nothing more, unless it goes beyond.
   - **T-38** ("Atrio TL 2nd"): a blind comparison found six serious faults in ours, one in the plain version. All eight mends hold; one of them made a new, narrow fault, so f9058b81 was the second failed round. Another way since 01:08: the program takes the installer's rule for its links, held by a test. **The last round:** a must-fix after it, and points 1 and 2 leave the task, or it is not merged; I decide. `docs/adopting.md` is out of its `area` on purpose, and its branch writes it all the same.
   - **Of T-38 and T-59 the one that is ready first goes in first;** the other takes its state. **T-78** is written (0c84916b), then its readers. After them T-79, T-83, T-84 (private, design accepted, before T-53 and the signing run), T-71, T-80.
3. **Item 245 is done,** both times; the links lead to the fixed copy at 525b0f0c. In the two sub-projects `/atrio` is not typed: their step is not built. The way back: that copy's `install.py --release v2.6`.
4. **On this PC:** T-65 is in and accepted, green on all three systems (00:38). Quiet from 01:35. **After 05:00:** T-59's live try; the plain sessions of T-42 and T-58, one after the other, nothing beside them ("Atrio TL 1st").
5. **For T-67, cause open:** `tools/test_check_parts.py` took 19 and 22 s at 23:35 after the restart, nothing beside it; 10 s on the morning of 1 January. **The CEO wants the lean run's result shown when it is done.**
6. **The seats:** point 2. T-71: all its questions are answered. No third Team Lead until three merges after T-70 are measured (the Architect, A25).
7. **TE-4, the task window:** T-74 is built and being mended ("Atrio-vscode-tl team lead"), with the CEO's wish that the Team Leads stand side by side; version 0.11.0, one line to me after 05:00, then the PC and the CEO's look; public only after that, on the CEO's word. Their wish that the records be the lasting database: my meeting notes, with the list of gaps; one proposal after T-74. Asked once, open: only look from the phone, or answer too?
8. **The next `/atrio` window** needs: T-71's words (only with its program), T-51's, items 234, 246, 253 to 255, 257, 263, 266, T-80's check. Draft: private `team-engine/architect-scripts/words_next.md`. T-76 (private, small) comes after T-71.
9. **At each acceptance I write two things into the ticket,** under `## Acceptance`: a paragraph "**What was built, and why.**", and a line "- **The CEO** was told ..., no answer asked", or their answer. The task window shows both first. **The week of real use runs:** tell what was built and why, with a picture from daily life, and **ask nothing** (the CEO, 14:04). At its end one page with a line for each task (T-55).
10. **The plan's week:** 40% on 1 January, 21:40, until 6 January, 17:00. The bench Team Lead can read it. Warn at 75% and 90%.
11. **Built, one proof missing:** T-1 (clicked choices), T-17 (an answer from the phone), T-22 (false alarms). Next number on the list of finds: 281.

## Waiting for
- **The CEO:** CEO-53 is answered, A (private): two steps by their own hand are left, in that order; never open the file; on their word that the first is done I may offer to do the second; one setting of their account (private notes); by hand, when they like, on the work drive: `atrio-live`, `atrio-pairs`, and in `atrio-plain` the folders `try-64`, `probe-64`, `probe-64b`, `reader-1`, `reader-2` (the last three not told yet), and `atrio-t65` at its root; `T-42` and `T-58` stay.
- **Before T-53:** item 248. Nothing is prepared in their two projects: they type `/atrio` there themselves, on a day of their own.
- **The Architect:** the look at the whole is done (A25: nothing speaks against the release; its points are T-83 and items 263, 271, 272). Their four pages of docs go out between T-70's merge and T-38's. The next look after ten more merges from b0c51075.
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
