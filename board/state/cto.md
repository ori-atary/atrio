# CTO state

Written only by the CTO, anew at each hand-over; what was is in git. This file is public: a file outside the repository
gets a placeholder, never a machine path; nothing of another project's internals, no benchmark figure.

Last event covered: 2027-01-01, 17:30. **CEO-82 is asked** (T-68: a project's own tests do not run again when only the board moved; the condition stands in the decision of 12 December, point 3, so only the CEO changes it; on A: a record, one sentence on the page, one line to "Atrio TL 2nd"). T-66's public check was red on one word of a test; mended (2b13443d, the CEO's page unchanged, the go holds), being read, merges again until about 17:50 (the CEO knows). Another project's paid run plays until about 18:15: no restart before its CTO and T-61 are through.

**THE GOAL:** ATRIO gets lean in loops of hours: new words, a test against a plain session, mend, again. Then a short road to the release.

## In work
0. **The CEO's wake-up call, 1 January: "We need to move fast, but also good".** Never again a date without the thing that it waits for. A delay within the hour.
1. **Merges at GitHub, one after the other (`--on-github`):** T-66 ("Atrio TL 1st", 2b13443d), then T-72 ("Atrio TL 2nd", c035a71e), then T-75 ("Atrio TL 3rd", 29cf70fa). Both goes are recorded (`2027-01-01-go-t-66-*`, `-go-t-75-*`). When each is in: look at `main`, accept, tell the CEO what and why, note it under T-60's key result 2 (T-62 was the first of its three; was a reading started only for small things after a pass?). T-60 stays `built` until then.
2. **After T-66: this PC's ATRIO (item 245, the facts stand there).** I rehearse there and back in a made-up config folder, from a clone pinned to one commit, then ask for the CEO's yes as an ask file. Until then they do not type `/atrio` in other projects; they know.
3. **T-61 starts at 17:45** ("ATRIO bench team leader", pinned at 05ff0755; its gate decides; ends between 19:40 and 22:50; one line at start and end). From 17:40 until its end no whole test run and no merge on the PC (`--on-github` goes); all seats know. A light run of another project plays beside it from about 17:00, agreed; its CTO gets one line when T-61 has ended. The plain run behind it could test freely (checked). Then the large private test, which has the CEO's yes if T-61 reaches its goal: private `swe-marathon/plan-notes.md`, last parts; nothing bought, nothing public.
4. **The restart of the PC has no time:** the CEO waits with it. Proposed: after T-61, or tomorrow morning. Before it: one line to both other projects' CTOs, half an hour's notice to all, ten minutes' to "Atrio-vscode-tl team lead", who then installs 0.10.0 (not installed yet; nobody presses "Restart Extensions"). The CEO has the list of windows and lines to type (15:50). After it: accept T-73 on the real records, measure `tools/test_check_parts.py` (27 s at 15:47, 10 s in the morning).
5. **The plain sessions of T-42 and T-58 could run no test,** by our own settings: both comparisons are thrown away and repeated with T-64's program (T-55); T-38 waits for T-64. The CEO is told.
6. **The three seats.** "Atrio TL 1st": T-66, T-64 (built, two readers run), then T-65, T-59. "Atrio TL 2nd": T-72 (passed), T-77, T-68, T-38. "Atrio TL 3rd": T-70, T-75; then its window closes. **T-70:** first step alone 38 minutes, with two parts per machine 18 (longest part 14); one test was red on macOS by a race with git's own maintenance; one mend for all tests in the root `conftest.py` if it holds, else in four test files, two of them T-72's (the Architect decides; if it takes long, T-70 goes in without point 4); then three full trials, readers, and **the CEO's go for `.github/` as an ask file** ("While we work, the tests run on one system. Before anything goes onto `main`, they all run on all three, as today.").
7. **TE-4, the task window:** T-73 built and green, T-72 see 6. **T-74 is built only after the CEO's yes to the pictures (CEO-79) and after T-72 and T-77.** Private `vscode-task-window/notes.md`. Asked once, open: only look from the phone, or answer too?
8. **The next `/atrio` window** needs: T-71's words (only with its program, after T-68), T-51's, items 234, 246, 253, 254, 255. The Architect has the draft: private `team-engine/architect-scripts/words_next.md`. T-76 (private, small) comes after T-71.
9. **Due this evening: an HTML page for the CEO, private.** Part 1, three Team Leads: runway, who merges, how they work together, paperwork, races for the same files, is it clear who did what. Count from git since 08:20; 316 of 345 commits since 30 December touch no code or test. Seen: one test PC and one merge at a time are the bottleneck, not the seats (T-57 stood an hour for T-50's merge; T-60's took 49 minutes, most of it GitHub's queue); all commits carry one author. Parts 2 and 3 from private `night-brief-2027-01-01/`: `use-compared.md` (right in part), `move-tonight.md` (not tonight). Shares and times, never tokens.
10. **The week of real use runs:** tell what was built and why, with a picture from daily life, and **ask nothing** (the CEO, 14:04). At the end of the week one page with a line for each task (T-55).
11. **The plan's week:** 24% on 1 January, 09:43, until 6 January. Look again this evening. Warn at 75% and 90%.
12. **Built, one proof missing:** T-1 (clicked choices), T-17 (an answer from the phone), T-22 (false alarms). Next number on the list of finds: 257.

## Waiting for
- **The CEO:** CEO-82; CEO-79 (not urgent, they leave it open: do not repeat it); CEO-53 (private; never open the file); one setting of their account (private notes); by hand, when they like, on the work drive: `atrio-live`, `atrio-pairs`, and in `atrio-plain` the folders `try-64` and `probe-64` can go, `T-42` and `T-58` stay (not told yet, but for the first).
- **Before T-53:** T-68, item 245, item 248. Nothing is prepared in their two projects: they type `/atrio` there themselves, on a day of their own.
- **The Architect:** the next look at the whole after ten more merges (last one at e824477c; T-58, T-60, T-62 since).
- **The other project's CTO:** a line on step 1 of the two savings, a measurement after three working days.

## Decided, and where
- **Five directives of the road rule,** in `board/decisions/`: `2026-12-31-directive-the-road-to-2-10-second-version.md`, `2026-12-31-directive-one-job-stays-whole.md`, `2026-12-25-directive-use-2-10-first-complete-it-later.md`, `-directive-atrio-2-10.md`, `-directive-everything-is-a-task.md`; beside them `2027-01-01-directive-the-task-window.md`. The files of 26 and 27 December go before those of the 25th where they differ. The CEO's answers of today: `2027-01-01-*`.
- **The program holds the final word** (`tools/final_word.py`; `docs/tasks.md`). "Ship it" counts for the last whole summary shown; "do it" only as the very next one. An answer that brings new work: the question stands word for word in my last message.
- **Open decisions are files,** `board/decisions/asks/`, by `tools/atrio_asks.py`, never by hand; **a go for a file of the CEO's too, before I ask in the chat.** The status page shows only those.
- **A go's record:** its `head:` is the last commit that changed such a file. The Architect reads the finished text before I ask. Only a worker changes such a file on a branch.
- **A merge without a file of the CEO's needs no word from me.** What a reader passed is not changed any more; a mend is checked only by the one whose must-fix it is.
- **The CEO's orders of 30 December:** `2026-12-30-no-usage-credits-and-the-order-after-t-18.md`.
- **The way back:** of the final word's check, `final_word_from` out of `.claude/atrio.json` (governing); of the words of 2.10, private `team-engine/window-210/page.md`, part 7; of T-60's words, one `git revert` of 6d0e6e81.
- **Not now:** the team engine (never pushed), the long test, our own test (item 187), the public trial, T-13 to T-16, T-19, T-35. The repository stays public until public readiness. Signed releases: item 214.

## Known and written nowhere
- **How I talk with the CEO:** short and plain; no tokens; end with what waits, and only what is on the list. They want pace: look first whether a rule of mine holds something up.
- **Pages for the CEO** are private HTML, built in the scratchpad, a copy in private `pages/`; what may not be published goes as a file.
- **NEVER COMMIT:** brief `atrio-20261222-24`, consult `atrio-20261222-20`, the four untracked decisions of 2026-12-22 and 23 with `long-test` in their names.
- **Never write the names of the two other projects or of the private test jobs in this repository.**
- **Without the CEO's word:** no merge of the engine, no change of the standard or the role pages, nothing public, no benchmark data. Gaps in the guard and the merge tool stay private. The API key stays closed. No usage credits.
- **The panel's two quiet settings** (CEO-14) come out after the last timed run; then the CEO gets the line that signs out.
- `.steps` files beside tickets come from T-72's program, tried live; `check` notes them until it is in.

## Lessons
- **Every time in a record comes from `date` inside the script that writes it.**
- **Measure before I say why.** A comparison counts only when somebody saw that both sides could run a test.
- **Run `check` before the push, not beside it,** and stop on a fault.
- No heavy test of mine beside a private merge. While a window of the CEO's writes: no commit of mine in the main checkout.
- For whatever other projects get, I try the whole road, up to a merge. Before I say what a record or a program did, I open it.
- The gauge counts only the Read tool. Never `-` behind the interpreter. The guard refuses the word for the assistant's name in any shell text: use the Write tool. A scratch file gets a new name each time.
- Only `git fetch`. Commit by named paths, `[skip ci]` on board-only pushes, `premerge.py private` before each push, then look that `main` is level.
- The guard refuses any removal under `board/`. Made-up projects: begin with `cd <full scratch path> &&`, and stage nothing under `.claude`.
- Say what my own order makes wait: a date or a `needs:` that nothing real asks for cost a week (1 January).
