# CTO state

Written only by the CTO, anew at each hand-over; what was is in git. This file is public: a file outside the repository
gets a placeholder, never a machine path; nothing of another project's internals, no benchmark figure.

Last event covered: 2026-12-27 13:05 local: panel 0.9.0 is published; the road was shown whole at about 13:00, "ship it" is awaited; the Architect's look at the whole (A23) is taken in; CEO-73 is open.

**THE GOAL:** the CEO works the new way in ATRIO itself; then a short road to the release.

## In work
1. **T-40** is at the Team Lead. Then `next`: T-34, T-36, T-18, T-41, T-42, T-38, all full; T-37 is the regular cleanup. No release before T-42. When the Team Lead writes "keep off `main`", I push nothing until they say it is free.
2. **The CEO's second `/atrio` window** (T-29, T-43: a program asks for the CEO's own final word). The page: private `team-engine/window-final-word/page.md`, with `edits.py` (`DAY` is the day after the window; a ticket made from that day on names `from:`). I told the CEO to WAIT. Made again after T-33 and tried on a copy in the scratchpad (`w3`): parts a, b, c passed, part d (`w3-d.txt`) still ran at 12:53. **When d has passed and no merge runs:** on `main` `edits.py .` must say "fits" four times, then give the CEO the line `/atrio Follow ~/.claude/atrio/private/team-engine/window-final-word/page.md. No audit.` Afterwards: GitHub's check of that commit (it has no `[skip ci]`), `/atrio-cto` here, one real talk that ends in a task.
3. **T-10 is measured:** private page `personal/three-bugs-2-10-result.md` in the benchmark's folder. The CEO was told the result in the chat on 27 December and has the morning page (private artifact, slug ca0656cd-f0e5-4e56-a6f7-dc4f2790b8a7). When the CEO answers to it, T-10 is `achieved`. I took the result as it stands, no further run of the old ATRIO. The bench TL mends two faults of the set-up only before a next round, on my word.
4. **The summary of the road to the release** is ready, read twice for gaps: `~/atrio-meetings/atrio/papers/Executive summary The road to 2.10.md`; beside it the private sheet `Beside the road to 2.10 (private).md` (what the test means for it, three questions that get their numbers when asked, a faster way). SHOWN WHOLE on 27 December, about 13:00, with the sheet beside it, three questions and the request for "ship it". On these words: the file unchanged into `board/decisions/`, a new task for step 2 (the Architect designs first), the rest into TE-1; answers to the three questions stay private. No benchmark result in it: the text becomes public. Say in the chat: the last step of a project's move is typed in a terminal with that project's windows closed (T-42).
5. **T-17, the status command,** is switched on; the CEO read the page on the phone ("looks great"). Awaited: one answer from the phone, with the next open decision that is not private. The page is the artifact 28396d8b-16d2-4a78-859c-2c0edf9ca313. Item 213: "built" hid from the CEO that a result was there.
6. **T-46, the VS Code extension 0.9.0,** is published as a trial version on GitHub (tag v0.9.0, all seven checks). Open: the installation on the CEO's PC (New Window, Install from VSIX, the file in the extension's folder; "Restart Extensions" only when all roles have saved, since it ends the Claude panels), then key results 2 and 3, the CEO's to judge. The moment: after T-40's merge, when the Team Lead has saved; I tell the CEO and the TLs. The sentence on my page is in.
7. **The CEO's two other projects** come by T-42, each as a task in that project, the larger first (CEO-67, after T-36). The three questions for it stand on the private sheet in 4.
8. **Built, one proof missing:** T-1 (clicked choices), T-22 (false alarms, more days).
9. **Small, mine:** tell the TLs of `atrio-vscode` and `atrio-bench` which old sections of the standard their pages mean; delete `merged.tar` in the checkout's root (yes: CEO-6); three old briefs end or get a ticket before T-34 is taken: `atrio-20261224-3`, `atrio-20261225-1`, `atrio-20261225-2`.

## Waiting for
- **The CEO:** CEO-53, the old key file (private: they look on GitHub's page for classic keys when it was last used; nothing in either of the two projects uses it); the second window, once I say so; the road; CEO-73, the second reader stays (it is also the answer to try from the phone, T-17).
- **The Architect:** nothing owed. The next look at the whole after ten more merges (last one at d12ab6f0).
- **The other project's CTO:** a line on step 1 of the two savings, a measurement after three working days; a hand-over question waits for the CEO in that window.
- **Acceptance I owe:** brief `atrio-20261222-14` (`/cto/44` to `/cto/47`); request 1 of brief `atrio-20261225-1`.

## Decided, and where
- **Three directives rule,** in `board/decisions/`: `2026-12-25-directive-use-2-10-first-complete-it-later.md`, `-directive-atrio-2-10.md`, `-directive-everything-is-a-task.md`. The files of 26 and 27 December go before them where they differ.
- **Open decisions are files,** `board/decisions/asks/`, by `tools/atrio_asks.py` (`new`, `take`, `close`, `reopen`), never by hand. I go through them at each acceptance and each answer.
- **The order:** `board/tasks/BACKLOG.md`, `board/tasks/TE-1/TE-1.md`. T-13 to T-16 and T-19 left 2.10: nobody begins them.
- **Speed of risky work:** private `team-engine/tickets/T-10-speed.md`; ways 1 to 3 in the road, way 4 is item 208.
- **The way back from the words of 2.10:** private `team-engine/window-210/page.md`, part 7.
- **Other projects adopt** when the week of real use is good (CEO-54); the road proposes during it. Nobody runs `/atrio` there before I write that this PC is ready.
- **The repository stays public** until public readiness; its switch to an archive is the CEO's.
- **Not now:** the team engine (never pushed), the long test, our own test (item 187), the public trial. Signed releases: item 214, before strangers.

## Known and written nowhere
- **How I talk with the CEO:** short and plain; no tokens, no dates I cannot hold; a delay within the hour; I end with what waits. They dictate on the phone, so names come out wrong.
- **Pages for the CEO** are private HTML, built in the scratchpad with the Write tool, a copy in private.
- **NEVER COMMIT:** brief `atrio-20261222-24`, consult `atrio-20261222-20`, the four untracked decisions of 2026-12-22 and 23 with `long-test` in their names. The long test's verdict is for the CTO, the Architect and the TL alone.
- **Never write the names of the two other projects in this repository;** `premerge.py private` stops it.
- **Without the CEO's word:** no merge of the engine, no change of the standard or the role pages, nothing public, no benchmark data in public. Gaps in the guard stay private. The API key stays closed. The plan's extra usage may be used (CEO-11): one line when a run first passes the limit.
- **The panel's two quiet settings** (CEO-14) come out after the last timed run; then the CEO gets the line that signs out.
- **About 31 December:** count again for the context rule (CEO-23), private `reload-count/`.
- **For the release:** items 153, 155, 158, 180, 200 (README, vision and manual tell the old way); the site (brief `-18`); the performance page. To weigh: items 194, 196 to 199, 201; the retro's ten findings (private `retro/`).

## Lessons
- A page for an `/atrio` window: on a copy I run `skills/atrio/test_words_210.py` and `test_role_templates.py` first; a changed role page or `atrio.json` changes its template or that test's list with it. The window commits without `[skip ci]`. After each merge the page is tried again (T-48, T-33; item 211).
- For whatever other projects get, I try the whole road, up to a merge (T-44).
- Before a question goes to the CEO: is it theirs, and not answered already? A private ask can't be answered on the status page.
- Before I say what a record, a task or a window did, I open it.
- A "ship it" counts only for the whole text the CEO has seen. A time in a record comes from `date`.
- The gauge counts only the Read tool: at the start read this file and `LOCAL.md` with it.
- Only `git fetch`, never `pull`. Commit by named paths, `[skip ci]` on board-only pushes, `premerge.py private` before each push, then look that `main` is level with origin.
- The guard refuses some shell text and any removal under `board/`: use the file tools. `atrio_check.py --record` on every new decision.
- A key result's part in a ticket holds numbered lines only; "(mine)" goes behind each.
- Long test runs: independent parts side by side, at most four.
