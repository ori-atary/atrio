# CTO state

Written only by the CTO, anew at each hand-over; what was is in git. This file is public: a file outside the repository gets a placeholder, never a machine path; nothing of another project's internals, no benchmark figure.

Last event covered: 2027-01-01, 21:15. The CEO said A to CEO-85 and CEO-86 (T-79, T-80; `2027-01-01-yes-ceo-85-and-86-and-fewer-technical-questions.md`), leaves the PC on, and asked whether such questions are worth their time: **I ask less. How a tool does its work I settle with the Architect and tell in one line.**

**THE GOAL:** ATRIO gets lean in loops of hours: new words, a test against a plain session, mend, again. Then a short road to the release.

## In work
0. **The CEO's wake-up call, 1 January: "We need to move fast, but also good".** Never a date without the thing that it waits for. A delay within the hour.
1. **T-77 reached `main` at 20:49 by a mistake, beside the merge tool** (the head that both readers passed). It stays until its run 53183198247 has ended, about 21:20: green, "Atrio TL 2nd" ends it and I accept; red, "Atrio TL 3rd" takes it back at once. Until then no code and no docs onto `main`. **Never `git pull` in the main checkout:** `git fetch origin main`, `git merge origin/main`, a look at what goes out, then the push. Then: T-78, T-79, T-71, T-80 (private, the lasting check; designed, private `team-engine/tickets/T-80-design.md`: **read it and fill in the ticket**; it merges shortly before the `/atrio` window). Their answer: private `team-engine/tickets/item-264-architect.md`.
2. **Merges at GitHub, one after the other** (`--on-github`; beside T-61 too, unless the bench Team Lead writes "hold"; they get the minute of each landing; the merging seat says from when nobody pushes): T-68 (4d1d73f5, passed by both) after T-77's run, then T-70's three trials, one at a time, then T-70. When one is in: look at `main`, accept, tell the CEO what and why. T-77 in: one line to "Atrio-vscode-tl team lead" (`docs/task-data.md`).
3. **T-61 runs since 17:44** ("ATRIO bench team leader"; measured from 17:50; ends by about 22:46; one line then). It expects to miss the time goal: the job was cut in two after all (a guess; the CEO is told). Until it and its judging have ended, no test of ours on this PC, picked ones neither. Then the result to the CEO as an HTML page: where the minutes went (planning, building, reading, mending, merging), which findings were real faults, and a short summary for their final word: begin from a plain session with one reader and add back only what catches real faults (their question of 21:15; private `swe-marathon/plan-notes.md`, end). The large private test has the CEO's yes only if T-61 reaches its goal: private `swe-marathon/plan-notes.md`, last parts.
4. **When T-61 and its judging have ended, in this order:**
   - one line to the other project's CTO, and to the three Team Leads that the PC is free;
   - **this PC's ATRIO is renewed (item 245; the CEO said yes, CEO-84):** a clone in a lasting place, pinned to one commit of `main`, its `install.py --from-checkout`; rehearsed there and back (my scratch `rehearse245.py`); the same again when T-68 is in; tell the CEO that `/atrio` may be typed elsewhere, and both other projects' CTOs. The way back: its `install.py --release v2.6`;
   - T-65's picked tests ("Atrio TL 1st") beside T-38 with its plain session ("Atrio TL 2nd"); then T-65's private merge; then T-42's and T-58's plain sessions again with T-64's program, one at a time (T-55).
5. **The restart of the PC:** tomorrow morning suits best; the CEO waits with it. Not before T-61, the comparisons, and the word of the other project's CTO that its readers are done. Before it: half an hour's notice to all, both other CTOs too, ten minutes' to "Atrio-vscode-tl team lead", who then installs 0.10.0 (nobody presses "Restart Extensions"). After it: accept T-73 on the real records, measure `tools/test_check_parts.py` (27 s at 15:47, 10 s in the morning).
6. **The three seats.** "Atrio TL 1st": T-65 (private, written), T-59 (a worker builds it; it needs the CEO's go for `skills/atrio/SKILL.md` as an ask file). "Atrio TL 2nd": T-77, T-68, T-38. "Atrio TL 3rd": T-70, then its window closes, and we are two; tell the CEO when. **T-70:** passed by both; the go is recorded for 523ee28d, the last commit that changed `check.yml`; does a trial change that file, the go is asked anew. T-71: all its questions are answered; it comes after T-78 and T-79.
7. **TE-4, the task window:** T-73 built and green, T-72 accepted. **T-74 is built only after the CEO's yes to the pictures (CEO-79) and after T-77.** Private `vscode-task-window/notes.md`. Asked once, open: only look from the phone, or answer too?
8. **The next `/atrio` window** needs: T-71's words (only with its program), T-51's, items 234, 246, 253 to 255, 257, 263, T-80's check. Draft: private `team-engine/architect-scripts/words_next.md`. T-76 (private, small) comes after T-71.
9. **The week of real use runs:** tell what was built and why, with a picture from daily life, and **ask nothing** (the CEO, 14:04). At its end one page with a line for each task (T-55).
10. **The plan's week:** 35% on 1 January, 17:37, until 6 January, 17:00; at this pace 75% in the night to 4 January. The bench Team Lead can read it. Warn at 75% and 90%.
11. **Built, one proof missing:** T-1 (clicked choices), T-17 (an answer from the phone), T-22 (false alarms). Next number on the list of finds: 265.

## Waiting for
- **The CEO:** CEO-79 (not urgent, they leave it open: do not repeat it); CEO-53 (private; never open the file); one setting of their account (private notes); by hand, when they like, on the work drive: `atrio-live`, `atrio-pairs`, and in `atrio-plain` the folders `try-64`, `probe-64`, `probe-64b`, `reader-1`, `reader-2` (the last three not told yet); `T-42` and `T-58` stay.
- **Before T-53:** T-68, item 245, item 248. Nothing is prepared in their two projects: they type `/atrio` there themselves, on a day of their own.
- **The Architect:** the next look at the whole after ten more merges (last one at e824477c; eight since).
- **The other project's CTO:** step 1 of the two savings, a measurement after three working days.

## Decided, and where
- **Five directives of the road rule,** in `board/decisions/`: `2026-12-31-directive-the-road-to-2-10-second-version.md`, `2026-12-31-directive-one-job-stays-whole.md`, `2026-12-25-directive-use-2-10-first-complete-it-later.md`, `-directive-atrio-2-10.md`, `-directive-everything-is-a-task.md`; then `2027-01-01-directive-the-task-window.md`. Files of 26 and 27 December go before those of the 25th. The CEO's answers of today: `2027-01-01-*`.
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
- The `waits:` lines stand on the CEO's status page: I read them before I show it. A task in work without a seat stops the queue, so T-61 stays `planned`.

## Lessons
- **Every time in a record comes from `date` inside the script.** Measure before I say why.
- **Run `check` before the push, and stop on a fault.** Commit by named paths, `[skip ci]`, `premerge.py private`, then look that `main` is level.
- The gauge counts only the Read tool. The guard refuses the word for the assistant's name in shell text: use the Write tool.
- For whatever other projects get, I try the whole road, up to a merge.
