# CTO state

Written only by the CTO, anew at each hand-over; what was is in git. This file is public: a file outside the repository
gets a placeholder, never a machine path; nothing of another project's internals, no benchmark figure.

Last event covered: 2026-12-31 11:12 local. CEO-74 and CEO-75 are answered. T-49 is accepted. T-52 and T-58 have their designs too. The design of T-51 is agreed; T-57 and T-58 are made. T-41 goes before T-50 (its whole run needs the PC). T-55 names the eleven old tasks and those left out (2f6fed56). "Ship it" to the road; T-51 to T-56 are made; T-18, T-29 and T-43 are accepted. An outside consultation is assessed on a private page; CEO-74 and CEO-75 wait. The first private run is under way.

**THE GOAL:** the CEO works the new way in ATRIO itself; then a short road to the release.

## In work
1. **The road is shipped** (31 December, 09:14): `board/decisions/2026-12-31-directive-the-road-to-2-10-second-version.md`; tasks T-51 to T-56 in TE-1. The week of real use begins on 1 January: after each finished task I ask the CEO two things (what you meant? could you tell someone what and why?) and write the answers under its `## Acceptance`. The old tasks for the speed measure stand in T-55: the new middle value must be at most 1 h 15. The design of T-51 is there and agreed; T-42 is its trial (start sheet in private `team-engine/plain/T-42/`), T-38 and T-58 follow it. The other projects move after the new words (T-53). The CEO said on 31 December that the seven days need not be strict: CEO-74 is answered, B: also with fewer than ten tasks, if the measurements are good and the CEO feels good about it (T-55).
2. **T-18 is accepted** (31 December). The CEO is asked whether it is what they meant; the answer is one line under its `## Acceptance`. No release before T-42.
3. **T-49 is accepted.** T-41 is being built; its merge needs the CEO's go for `skills/atrio/SKILL.md`: the Team Lead sends the exact head after both readers, I read that page whole, then ask. T-50 (private repair; text and design in private `team-engine/tickets/`) is taken while T-41 waits for that go. Then T-42, T-38, T-58, T-57.
4. **GitHub's checks** of 5a8653b3 (the window), 4a71077e and T-18's 852f6a61 are green on all three systems (31 December, after hours of delay at GitHub). The way back of the window's change is `final_word_from` out of `.claude/atrio.json` (governing).
5. **Private work with the bench TL:** private `swe-marathon/plan-notes.md` is the record, the newest part last. A live merge was seen. The CEO's go is there (31 December). The first run is done (09:29, it counts); the second began at 09:32 and ends by 14:32. On its end: compare by the private plan's limits, then one page for the CEO. Beside a run: merges with `--on-github` and the tests of one place, yes; a whole test run on this PC, no. Nothing of it in public.
6. **The week's percentage:** the CEO wants a warning at 75% and 90%, and a word before anything large. It can be read for nothing, by a TL only (private `plan-notes.md`): ask a TL each day and before anything large. 4% on 30 December, 22:45.
7. **T-46, the VS Code extension 0.9.0:** published. T-18 is in; it is installed when no private run is going (ask the bench TL first), between two tasks, once all roles have saved: New Window, Install from VSIX, the file in the extension's folder; "Restart Extensions" ends the Claude panels. I tell the CEO and the TLs the moment.
8. **T-10 is accepted** (30 December).
9. **T-17:** awaited is one answer from the phone, on the next open decision that is not private. Item 213.
10. **The CEO's two other projects** come by T-42, the larger first (CEO-67). I ask the three questions of the private sheet again just before T-42. Items 219 and 222 before that.
11. **Built, one proof missing:** T-1 (clicked choices), T-22 (false alarms, more days).
12. **Small, mine:** tell the TLs of `atrio-vscode` and `atrio-bench` which old sections of the standard their pages mean; delete `merged.tar` in the checkout's root (yes: CEO-6).

## Waiting for
- **The CEO:** CEO-75 is answered, A, with a wish: "no organisation restrictions" is one of the answers to pick. The program wants the question once more in the chat (item 228): on the yes `<PY> -I tools/final_word.py answer "<the question>"`, then one new task before T-53, and the page "What ATRIO needs to know" into T-54; whether T-18 and T-49 are what they meant; one setting of their account (private notes); CEO-53 (private: they look on GitHub when the key was last used, then answer; never open the file).
- **The Team Lead:** T-41's head for the CEO's go. It tells me when anything holds it up for more than 15 minutes.
- **The Architect:** nothing owed on the road: T-51, T-52, T-58, the words for the window (`docs/consults/T-51-T-52-words.md`; I have not read that page yet) and three start sheets are there. The next look at the whole after ten more merges (last one at d12ab6f0).
- **The other project's CTO:** a line on step 1 of the two savings, a measurement after three working days; a hand-over question waits for the CEO in that window.
- **Acceptance I owe:** brief `atrio-20261222-14` (`/cto/44` to `/cto/47`).

## Decided, and where
- **Three directives rule,** in `board/decisions/`: `2026-12-25-directive-use-2-10-first-complete-it-later.md`, `-directive-atrio-2-10.md`, `-directive-everything-is-a-task.md`. The files of 26 and 27 December go before them where they differ.
- **Since 31 December the program holds the final word** (`tools/final_word.py`; `docs/tasks.md`): a directive or an answer that brings new work is written by it, never by hand. Repairs still enter without it.
- **Open decisions are files,** `board/decisions/asks/`, by `tools/atrio_asks.py` (`new`, `take`, `close`, `reopen`), never by hand. I go through them at each acceptance and each answer.
- **The CEO's orders of 30 December:** `2026-12-30-no-usage-credits-and-the-order-after-t-18.md`.
- **The order:** `board/tasks/BACKLOG.md`, `board/tasks/TE-1/TE-1.md`. T-13 to T-16 and T-19 left 2.10: nobody begins them.
- **Speed of risky work:** private `team-engine/tickets/T-10-speed.md`; ways 1 to 3 in the road, way 4 is item 208; item 223 comes with T-50.
- **The way back from the words of 2.10:** private `team-engine/window-210/page.md`, part 7.
- **Other projects adopt** when the week of real use is good (CEO-54); the road proposes during it. Nobody runs `/atrio` there before I write that this PC is ready.
- **The repository stays public** until public readiness; its switch to an archive is the CEO's.
- **Not now:** the team engine (never pushed), the long test, our own test (item 187), the public trial. Signed releases: item 214, before strangers.

## Known and written nowhere
- **How I talk with the CEO:** short and plain; no tokens, no dates I cannot hold; a delay within the hour; I end with what waits. They dictate on the phone, so names come out wrong.
- **Pages for the CEO** are private HTML, built in the scratchpad with the Write tool, a copy in private.
- **NEVER COMMIT:** brief `atrio-20261222-24`, consult `atrio-20261222-20`, the four untracked decisions of 2026-12-22 and 23 with `long-test` in their names. The long test's verdict is for the CTO, the Architect and the TL alone.
- **Never write the names of the two other projects in this repository;** `premerge.py private` stops it.
- **Without the CEO's word:** no merge of the engine, no change of the standard or the role pages, nothing public, no benchmark data in public. Gaps in the guard and the merge tool stay private. The API key stays closed. No usage credits (30 December, replaces CEO-11).
- **The panel's two quiet settings** (CEO-14) come out after the last timed run; then the CEO gets the line that signs out.
- **About 31 December:** count again for the context rule (CEO-23), private `reload-count/`.
- **For the release:** items 153, 155, 158, 180, 200 (README, vision and manual tell the old way); the site (brief `-18`); the performance page. To weigh: items 194, 196 to 199, 201; the retro's ten findings (private `retro/`).

## Lessons
- While a window of the CEO's is due or open: no commit in the main checkout, by no role; it needs `main` level with origin. A role that must hand over pushes at once and tells me.
- A page for an `/atrio` window: on a copy I run `skills/atrio/test_words_210.py` and `test_role_templates.py` first; a changed role page or `atrio.json` changes its template or that test's list with it. The window commits without `[skip ci]`. After each merge the page is tried again (T-48, T-33; item 211).
- For whatever other projects get, I try the whole road, up to a merge (T-44, T-49).
- Before a question goes to the CEO: is it theirs, and not answered already? A private ask can't be answered on the status page.
- Before I say what a record, a task or a window did, I open it.
- A "ship it" counts only for the whole text the CEO has seen. A time in a record comes from `date`.
- The gauge counts only the Read tool: at the start read this file and `LOCAL.md` with it.
- Only `git fetch`, never `pull`. Commit by named paths, `[skip ci]` on board-only pushes, `premerge.py private` before each push, then look that `main` is level with origin.
- The guard refuses some shell text and any removal under `board/`: use the file tools. `atrio_check.py --record` on every new decision.
- A key result's part in a ticket holds numbered lines only; "(mine)" goes behind each.
- Long test runs: independent parts side by side, at most four.
