# CTO state

Written only by the CTO, anew at each hand-over; what was is in git. This file is public: a file outside the repository
gets a placeholder, never a machine path; nothing of another project's internals, no benchmark figure.

Last event covered: 2027-01-01, 13:18. T-68 has its design; T-69 is dropped, T-70 in its place (the check at GitHub waits for computers), its design is asked for. All is ready for the CEO's window, not opened yet; T-58 merges.

**THE GOAL:** ATRIO gets lean in loops of hours: new words, a test against a plain session, mend, again. Then a short road to the release.

## In work
0. **The CEO's wake-up call, 1 January, about 09:30: far too slow, "We need to move fast, but also good".** They are right: T-42 was built in 73 minutes, then 7 hours of readings and mends. **Never again a date without the thing that it waits for.** A delay within the hour.
1. **Three Team Leads, a task each,** no file shared. One whole test run on this PC, one merge, one live test at a time, each after a line to the others. Ready at the same time: T-60, then T-42, then T-67.
   - **Due this evening: a page for the CEO on how three Team Leads worked and what we learn** (asked twice on 1 January). Their questions: has each enough runway; who merges; how do they work together; how heavy is the paperwork; do they race for the same board files; is it clear in git and in the records who did what. Count from git since 08:20: tasks merged, hours from `take` to `main`, idle seats, the same file wanted by two, faults after a merge, commits of paper against commits of work.
   - *Seen by 10:05:* T-67 built and read once in half an hour beside T-42; T-60 built in under 20 minutes. All 56 commits carry one author, so only the ticket's `seat:`, the branch and the subject say who it was: a seat's name in each commit is to be proposed. All windows share one checkout and its index: two pushes refused because two came at once, nothing lost; a finished page of docs waited for a merge. One line wanted by two (now T-38's). `take` and the merge each have a lock.
   - **The same page has a second, private part** (the CEO, about 10:15): private `night-brief-2027-01-01/ask.md`. Two helpers of mine read for it since 10:15 and answer in this window; their answers go into that folder first. For part one: T-67 took 1 h 51 from `take` to `main`, 15 minutes of it building.
2. **T-60, first of all,** with "Atrio TL 3rd" (this task only, then its window closes). Both readers passed it at 0a10e483, its public check is read, all tries are done. **The CEO's `/atrio` window:** private `team-engine/window-t60/page.md`, three questions; my "go" stands in the page since 12:05. **When it writes me that it has pushed: at once one line with its commits to the third Team Lead, who merges;** from then on nobody else merges until T-60 is in.
   - *Also in that window:* the list `risky` (item 236; the Architect kept the gauge and `tools/signing/sign_turns.py` on it, I agree) and the deletion of `merged.tar` (CEO-6). Item 234 needs texts first and waits for another window. T-60's six small points: item 246 (next number 249).
3. **Then T-61, the same day;** it does not need the restart (its ticket, `Today`: measured inside Linux, nothing is slower there), then the large private test, which has the CEO's yes if T-61 reaches its goal. Private `swe-marathon/plan-notes.md`, last parts: nothing bought, nothing public. **Both are ready; the bench TL waits only for my line with the commit that holds the new words,** and for a free PC (T-50's merge would take it: not both at once).
4. **T-42 is on `main`** (501e6701, 10:55) and accepted, T-41 with it. **The two questions on T-42 are asked of the CEO.** Its small points: items 242 to 245; for the CEO's hand: the folder `atrio-live` at the root of the work drive. "Atrio TL 1st" goes on with T-66 (the CEO's decision tree, takes T-63 in if T-38 is on `main`), then T-65, T-59.
5. **T-67 is on `main`** (f6986684), `built`: key result 2 was NOT true in T-50's merge (61.5 minutes, not under 40), the tests themselves right. I had four test processes of my own beside it, others tested too; "Atrio TL 2nd" looks for the cause, and the next private merge, T-62, measures it on a quiet PC. T-50 is accepted. T-57 is accepted. Now T-58 (with a plain session), then T-62, T-70 (needs the CEO's go for `.github/`), T-68, T-38, T-64. The CEO's two answers on T-67: yes and yes.
6. **Too many risky tasks?** Counted (24 of 35 finished ones): private `night-brief-2027-01-01/risky-count.md`. The list itself saves little now that the gauge stays; what saves is the second half: one reader and no design for a task of 1 x 1, unless someone calls it risky. That is asked of the CEO in the chat; on the yes `tools/final_word.py answer` and a small ticket.
7. **T-51's words wait;** its trial on T-42 is done. **The CEO tries ATRIO by themselves, nothing prepared:** T-53 first, from GitHub before the release (T-56).
8. **The week of real use runs:** after each finished task two questions, is it what you meant, and could you tell someone else what was built and why? Answers under `## Acceptance`. The CEO may end it early (CEO-74, B). The bar for speed stands in T-55.
9. **A restart of the PC is proposed to the CEO** (12:07): programs start slowly, T-50's merge took three times as long as its tests in the morning (T-67, end). When: right after T-60 is in and before T-61 starts, or after T-61; only on the CEO's yes and with every seat handed over; it ends every window, those of the other projects too. The VS Code extension 0.9.0 (T-46) goes in with it. Before and after it: `tools/test_check_parts.py` (41 s at 12:05, 10 s at 08:26).
10. **The plan's week:** 24% on 1 January, 09:43, until 6 January. Warn at 75% and 90%, and before anything large.
11. **Built, one proof missing:** T-1 (clicked choices), T-17 (an answer from the phone), T-22 (false alarms).

## Waiting for
- **The CEO:** whether T-18 and T-49 are what they meant; one setting of their account (private notes); CEO-53 (private; never open the file). **Nothing is prepared in their two projects** (T-53, their words of 1 January): they go the way a stranger goes, first by typing `/atrio` in the project, and from GitHub on just before the release (T-56), on a day of their own, after T-66 and the words of T-51 and T-52 are in (T-53). The private sheet's third question falls away.
- *My helpers have all answered:* private `night-brief-2027-01-01/`, `use-compared.md`, `move-tonight.md` (not tonight), `risky-count.md`. The evening page is mine to write from them. For its first part: 316 of our 345 commits on `main` since 30 December touch no code or test. **Seen by me:** the skills link of this PC still leads to release v2.6, so `/atrio` typed in another project is the old one; it must be moved on before T-53 (`docs/releases.md`, "This machine"), it reaches every project here, and nobody has planned it: a task with the CEO's yes.
- **The Architect:** the design of T-70; the next look at the whole after ten more merges (last one at e824477c).
- **The other project's CTO:** a line on step 1 of the two savings, a measurement after three working days.

## Decided, and where
- **Five directives rule,** in `board/decisions/`: `2026-12-31-directive-the-road-to-2-10-second-version.md`, `2026-12-31-directive-one-job-stays-whole.md`, `2026-12-25-directive-use-2-10-first-complete-it-later.md`, `-directive-atrio-2-10.md`, `-directive-everything-is-a-task.md`. The files of 26 and 27 December go before those of the 25th where they differ.
- **The program holds the final word** (`tools/final_word.py`; `docs/tasks.md`). "Ship it" counts for the last whole summary shown; "do it" only as the very next one. An answer that brings new work: the question stands word for word in my last message, so repeat it when another message of mine comes between.
- **Open decisions are files,** `board/decisions/asks/`, by `tools/atrio_asks.py`, never by hand.
- **A go for a file of the CEO's:** its `head:` is the LAST COMMIT THAT CHANGED SUCH A FILE, not the branch's head. The Architect reads the finished text before I ask. Only a worker changes such a file on a branch.
- **A reader passed it with small things open:** nothing more is changed; they come to me for the list.
- **A merge without a file of the CEO's needs no word from me.**
- **CEO-23 counted again:** private `reload-count/recount-2027-01-01.md`, item 235. Agents that wait over five minutes for a command of their own cost the most.
- **The CEO's orders of 30 December:** `2026-12-30-no-usage-credits-and-the-order-after-t-18.md`.
- **The way back:** of the final word's check, `final_word_from` out of `.claude/atrio.json` (governing); of the words of 2.10, private `team-engine/window-210/page.md`, part 7.
- **T-13 to T-16 and T-19 left 2.10; T-35 too.** Nobody runs `/atrio` in another project before I write that this PC is ready.
- **Not now:** the team engine (never pushed), the long test, our own test (item 187), the public trial. The repository stays public until public readiness. Signed releases: item 214, before strangers. Item 208 is next if the speed falls short.

## Known and written nowhere
- **How I talk with the CEO:** short and plain; no tokens, no dates I cannot hold; a delay within the hour; I end with what waits. They want pace: look first whether a rule of mine holds something up.
- **Pages for the CEO** are private HTML, built in the scratchpad, a copy in private `pages/`; what may not be published goes as a file.
- **NEVER COMMIT:** brief `atrio-20261222-24`, consult `atrio-20261222-20`, the four untracked decisions of 2026-12-22 and 23 with `long-test` in their names.
- **Never write the names of the two other projects in this repository;** `premerge.py private` stops it.
- **Without the CEO's word:** no merge of the engine, no change of the standard or the role pages, nothing public, no benchmark data in public. Gaps in the guard and the merge tool stay private. The API key stays closed. No usage credits.
- **The panel's two quiet settings** (CEO-14) come out after the last timed run; then the CEO gets the line that signs out.

## Lessons
- While a window of the CEO's is due or open: no commit in the main checkout; it needs `main` level with origin.
- A page for an `/atrio` window: on a copy run `skills/atrio/test_words_210.py` and `test_role_templates.py` first; the window commits without `[skip ci]`.
- For whatever other projects get, I try the whole road, up to a merge.
- Before I say what a record, a program or a window did, I open it. Times in my records come from `date` inside the script that writes them: I guessed five on 1 January, all too late. I told the CEO "no real project is on the old ATRIO" from an old note; two were. A time in a record comes from `date`.
- A push of `docs/` while a merge runs starts it again. The board alone is taken.
- The gauge counts only the Read tool. Never `-` behind the interpreter.
- Only `git fetch`. Commit by named paths, `[skip ci]` on board-only pushes, `premerge.py private` before each push, then look that `main` is level.
- The guard refuses some shell text and any removal under `board/`: use the file tools; longer edits as a script file in the scratch folder. Made-up projects: begin with `cd <full scratch path> &&`, and stage nothing under `.claude`.
- When the same fault comes back, cut the part that causes it.
- Say what my own order makes wait: a date or a `needs:` that nothing real asks for cost a week (1 January).
- Slow commands: independent parts side by side, my own checks in about a minute, no test left out.
