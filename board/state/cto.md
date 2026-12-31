# CTO state

Written only by the CTO, anew at each hand-over; what was is in git. This file is public: a file outside the repository
gets a placeholder, never a machine path; nothing of another project's internals, no benchmark figure.

Last event covered: 2026-12-31, shortly after the hand-over. The Architect's answer on what goes side by side is in the tickets: T-63 and T-64 are new, T-38 and T-51 cut.

**THE GOAL:** the CEO works the new way in ATRIO itself; then a short road to the release.

## In work
1. **More pace** (the CEO, 31 December, about 23:40: "keep the work going on in parallel but still safe and sound").
   - *Offered, waits for the CEO:* a second Team Lead, `/atrio-tl second`, for T-57, T-58, T-62, T-38, T-64, then find 229; some days. The Architect has nothing against it. The repository is set up for it (config, gauge, pages); two at once were never tried here. Typing the line is the yes. **When it opens:** one line to it with that order (T-58 only after the plain session has been tried on T-42), one to the first Team Lead, and the restart below moves to the next morning.
   - *What must hold:* one whole test run on this PC, one merge and one plain session at a time, each after a line to the other. T-62 is private: its whole run is here. The Architect cuts T-38's plain task and designs find 229.
2. **T-41 is being merged** at c89716e3, with the CEO's go. *Until it is in, nobody pushes outside `board/`.* Then: my acceptance; the CEO's two questions; one line to the Architect, who pushes two places in `docs/architecture.md`, `docs/consults/T-41.md`, `docs/INDEX.md` and the CEO-76 sentence on the page of words.
3. **T-50** (private repair): whole run green; its first reader said FAIL (its first; sentences of the docs), the second reads; one round of mends. No file of the CEO's, so the Team Lead merges it.
4. **After that:** the first Team Lead T-42 (by name), T-59, T-51, T-60, T-52, T-63, T-53, T-61, T-54 to T-56. The order: `board/tasks/TE-1/TE-1.md`. 19 of 47 tasks are open. No release before T-42. Before T-42 I ask the CEO the three questions of the private sheet; it isn't held up by them.
5. **The road** is a directive; T-51 to T-61. *The week of real use begins on 1 January:* after each finished task I ask the CEO two things, is it what you meant, and could you tell someone else what was built and why? The answers go under its `## Acceptance`. The CEO may end the week early (CEO-74, B). *The bar for speed* stands in T-55: at most 1 h 15 in the middle.
6. **A plain session beside each risky task** (T-51): first on T-42, then T-38 and T-58. Private `team-engine/plain/<TID>/`. The start is untried: the Team Lead probes first.
7. **One `/atrio` window of the CEO's, about 6 or 7 January,** for the words of T-51, T-52, T-59, T-60 and CEO-76: `docs/consults/T-51-T-52-words.md`, one change on T-60's branch. There the CEO decides by themselves on the worker's two sentences, the Architect's three additions, and mine to CEO-76.
8. **The VS Code extension 0.9.0 (T-46):** the CEO has the steps in the chat and waits for my words "restart now". Only when no merge, reader, worker or private run goes, and all have saved. It ends every Claude panel of the ATRIO window; the other projects' windows stay alone.
9. **Private work with the bench TL:** private `swe-marathon/plan-notes.md`, the newest part last. Nothing runs. T-61 repeats one comparison after the window. The harder test waits until ATRIO is leaner (the CEO).
10. **The plan's week:** 12% on 31 December, about 14:00. Warn at 75% and 90%, and before anything large. A Team Lead reads it for nothing: ask once a day.
11. **Find 229** (private, `find-229-details.md` beside the tickets) becomes a task before T-53.
12. **Built, one proof missing:** T-1 (clicked choices), T-17 (an answer from the phone; ask whether CEO-74 to CEO-76 came from it), T-22 (false alarms, more days).
13. **Small, mine:** tell the TLs of `atrio-vscode` and `atrio-bench` which old sections of the standard their pages mean; delete `merged.tar` in the checkout's root (yes: CEO-6); `atrio_log.py write`.

## Waiting for
- **The CEO:** the second Team Lead; whether T-18 and T-49 are what they meant; one setting of their account (private notes); CEO-53 (private: they look on GitHub when the key was last used, then answer; never open the file).
- **The Team Lead:** T-41 in; T-50's readers done. It tells me when anything holds it up for more than 15 minutes.
- **The Architect:** find 229's design; T-38's plain task, cut. The next look at the whole after ten more merges (last one at d12ab6f0).
- **The other project's CTO:** a line on step 1 of the two savings, a measurement after three working days.
- **Acceptance I owe:** brief `atrio-20261222-14` (`/cto/44` to `/cto/47`).

## Decided, and where
- **Five directives rule,** in `board/decisions/`: `2026-12-31-directive-the-road-to-2-10-second-version.md`, `2026-12-31-directive-one-job-stays-whole.md`, `2026-12-25-directive-use-2-10-first-complete-it-later.md`, `-directive-atrio-2-10.md`, `-directive-everything-is-a-task.md`. The files of 26 and 27 December go before those of the 25th where they differ.
- **The program holds the final word** (`tools/final_word.py`; `docs/tasks.md`). "Ship it" counts for the last whole summary shown, also after short messages of mine; "do it" only as the very next one. An answer that brings new work: the question stands word for word in my last message (item 228).
- **Open decisions are files,** `board/decisions/asks/`, by `tools/atrio_asks.py` (`new`, `take`, `close`, `reopen`), never by hand.
- **A go for a file of the CEO's:** its `head:` is the LAST COMMIT THAT CHANGED SUCH A FILE, not the branch's head (T-41's merge was refused for it). The Architect reads the finished text before I ask, and the question says so. Only a worker changes such a file on a branch.
- **A reader passed it with small things open:** nothing more is changed; they come to me for the list (told to the Team Lead, 31 December).
- **The CEO's orders of 30 December:** `2026-12-30-no-usage-credits-and-the-order-after-t-18.md`.
- **A merge without a file of the CEO's needs no word from me.**
- **The way back:** of the final word's check, `final_word_from` out of `.claude/atrio.json` (governing); of the words of 2.10, private `team-engine/window-210/page.md`, part 7.
- **T-13 to T-16 and T-19 left 2.10.** Nobody runs `/atrio` in another project before I write that this PC is ready.
- **Not now:** the team engine (never pushed), the long test, our own test (item 187), the public trial. The repository stays public until public readiness. Signed releases: item 214, before strangers. Item 208 is next if the speed falls short.

## Known and written nowhere
- **How I talk with the CEO:** short and plain; no tokens, no dates I cannot hold; a delay within the hour; I end with what waits. They want pace: look first whether a rule of mine holds something up.
- **Pages for the CEO** are private HTML, built in the scratchpad, a copy in private `pages/`; what may not be published goes as a file.
- **NEVER COMMIT:** brief `atrio-20261222-24`, consult `atrio-20261222-20`, the four untracked decisions of 2026-12-22 and 23 with `long-test` in their names.
- **Never write the names of the two other projects in this repository;** `premerge.py private` stops it.
- **Without the CEO's word:** no merge of the engine, no change of the standard or the role pages, nothing public, no benchmark data in public. Gaps in the guard and the merge tool stay private. The API key stays closed. No usage credits.
- **The panel's two quiet settings** (CEO-14) come out after the last timed run; then the CEO gets the line that signs out.
- **About 31 December:** count again for the context rule (CEO-23), private `reload-count/`.

## Lessons
- While a window of the CEO's is due or open: no commit in the main checkout; it needs `main` level with origin.
- A page for an `/atrio` window: on a copy run `skills/atrio/test_words_210.py` and `test_role_templates.py` first; the window commits without `[skip ci]`.
- For whatever other projects get, I try the whole road, up to a merge.
- Before I say what a record, a program or a window did, I open it. A time in a record comes from `date`.
- A push of `docs/` while a merge runs starts it again. The board alone is taken.
- The gauge counts only the Read tool. Never `-` behind the interpreter, not even in a throw-away line.
- Only `git fetch`. Commit by named paths, `[skip ci]` on board-only pushes, `premerge.py private` before each push, then look that `main` is level.
- The guard refuses some shell text and any removal under `board/`: use the file tools; longer edits as a script file in the scratch folder.
- When the same fault comes back, cut the part that causes it. Long test runs: independent parts side by side, at most four.
