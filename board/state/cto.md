# CTO state

Written only by the CTO, anew at each hand-over; what was is in git. This file is public: a file outside the repository
gets a placeholder, never a machine path; nothing of another project's internals, no benchmark figure.

Last event covered: 2026-12-31 23:43 local. **The CEO asked for more pace; a second Team Lead is offered** (T-57, T-58, then T-62; the line `/atrio-tl second`): when it opens, one line to it with that order, and one to the first Team Lead. The Architect is asked what of T-38 and T-51 can go beside T-42. If it opens, the VS Code restart moves to the next morning. CEO-76: A, with the CEO's addition: the same kind of fault twice, and the task comes back to me (T-60's ticket); the Architect has it written and pushes it once I say that T-41 is in. T-41's first merge was refused: a go's `head:` names the LAST COMMIT THAT CHANGED A PAGE OF THE CEO'S (here 520e49f3), not the branch's head. Record corrected, the merge at c89716e3 starts again. Nobody pushes outside `board/` until it is in. T-50: its first reader said FAIL (its first; sentences of the docs), the second reads. "Restart now" for VS Code only when no merge and no reader runs; the CEO has the steps.

**THE GOAL:** the CEO works the new way in ATRIO itself; then a short road to the release.

## In work
1. **The road to the release is a directive** ("ship it", 31 December, 09:14): `board/decisions/2026-12-31-directive-the-road-to-2-10-second-version.md`; its tasks are T-51 to T-61 in TE-1.
   - *The week of real use begins on 1 January.* After each finished task I ask the CEO two things: is it what you meant, and could you tell someone else what was built and why? The answers go under its `## Acceptance`. CEO-74, B: the CEO may end the week early, also with fewer than ten tasks (T-55).
   - *The bar for speed* stands in T-55 with eleven old tasks: the new middle value at most 1 h 15, from the take to the merge. The CEO knows that risky tasks may not reach it.
   - *A plain session beside each risky task* (T-51, design agreed): first on T-42, then T-38 and T-58. Start sheets and tasks: private `team-engine/plain/<TID>/`; I held all three against my tickets. The start is untried: the Team Lead probes first. After the window it runs beside the readers (T-60).
   - *One `/atrio` window* for the words of T-51, T-52, T-59 and T-60: `docs/consults/T-51-T-52-words.md`. I read it on 31 December, with T-60's words too: sound; all four sets of words go in as one change, on T-60's branch. It comes after T-42 and T-51's program. The two sentences for the worker's page are ours, and the CEO decides on them there.
2. **T-41 has the CEO's go** and is being merged. Meanwhile the Team Lead takes T-50 (private repair, prepared). After the merge: my acceptance, and one line to the Architect (its places in the docs).
3. **After that:** T-57 and T-58 (for a second Team Lead), T-42, T-38, T-62 (private, new), T-59, T-51, T-60, T-52, T-53, T-61, T-54 to T-56. The order: `board/tasks/TE-1/TE-1.md`. No release before T-42.
4. **Private work with the bench TL:** private `swe-marathon/plan-notes.md` is the record, the newest part last. Both runs are done and count; the CEO has the page with both; the private question on it is answered (plan-notes, last part). What follows from it is a directive: `board/decisions/2026-12-31-directive-one-job-stays-whole.md`, T-60 and T-61. The harder private test waits until ATRIO is leaner (the CEO).
5. **The VS Code extension 0.9.0 (T-46)** is published. It is installed when no private run is going (ask the bench TL), between two tasks, once all roles have saved: New Window, Install from VSIX, the file in the extension's folder; "Restart Extensions" ends the Claude panels. I tell the CEO and the TLs the moment. **It comes in one message with the question for the go on T-41,** when both readers have passed it (told to the Team Lead, 16:10): the CEO is needed at the desk then anyway. The other two ATRIO windows' records are saved on disk (seen 16:05).
6. **The plan's week:** 12% on 31 December, about 14:00. The CEO wants a warning at 75% and 90%, and a word before anything large. A TL reads it for nothing: ask once a day.
7. **Find 229** (private details beside the tickets, `find-229-details.md`) becomes a task before T-53. **The CEO's two other projects (T-53)** come after the new words, the larger first (CEO-67); T-57, T-58 and T-59 before them. I ask the three questions of the private sheet again just before T-42.
8. **Built, one proof missing:** T-1 (clicked choices), T-17 (an answer from the phone on an open decision that is not private; CEO-74 and CEO-75 were answered from a page, ask whether from the phone), T-22 (false alarms, more days).
9. **Small, mine:** tell the TLs of `atrio-vscode` and `atrio-bench` which old sections of the standard their pages mean; delete `merged.tar` in the checkout's root (yes: CEO-6).

## Waiting for
- **Before each question for a go on a page of the CEO's:** the Architect has read the finished text, and the question says so (the CEO asked, T-41).
- **The CEO:** whether T-18 and T-49 are what they meant; one setting of their account (private notes); CEO-53 (private: they look on GitHub when the key was last used, then answer; never open the file).
- **The Team Lead:** T-50, being built; T-41's merge after the go. It tells me when anything holds it up for more than 15 minutes.
- **The bench TL:** nothing owed.
- **The Architect:** the designs of T-60 and T-62 are done and agreed. I tell it when T-41 is in; then: two places in `docs/architecture.md`, `docs/consults/T-41.md`, a line in `docs/INDEX.md`. The next look at the whole after ten more merges (last one at d12ab6f0).
- **The other project's CTO:** a line on step 1 of the two savings, a measurement after three working days; a hand-over question waits for the CEO in that window.
- **Acceptance I owe:** brief `atrio-20261222-14` (`/cto/44` to `/cto/47`).

## Decided, and where
- **Five directives rule,** in `board/decisions/`: the road of 31 December (above), `2026-12-31-directive-one-job-stays-whole.md`, `2026-12-25-directive-use-2-10-first-complete-it-later.md`, `-directive-atrio-2-10.md`, `-directive-everything-is-a-task.md`. The files of 26 and 27 December go before those of the 25th where they differ.
- **The program holds the final word** (`tools/final_word.py`; `docs/tasks.md`). An answer that brings new work: the question must stand word for word in my last message in the chat, else it refuses, also after an answer pasted from a page (item 228). So I ask such a question in the chat.
- **Open decisions are files,** `board/decisions/asks/`, by `tools/atrio_asks.py` (`new`, `take`, `close`, `reopen`), never by hand.
- **The CEO's orders of 30 December:** `2026-12-30-no-usage-credits-and-the-order-after-t-18.md`. T-41 stands before T-50 by my decision of the 31st.
- **A merge without a file of the CEO's needs no word from me.** The Team Lead knows.
- **The way back:** of the final word's check, `final_word_from` out of `.claude/atrio.json` (governing); of the words of 2.10, private `team-engine/window-210/page.md`, part 7.
- **The outside consultation on "four layers of truth"** is assessed (private `pages/2026-12-31-four-layers.html`): T-59 and one page in T-54 came of it, the rest is not now.
- **T-13 to T-16 and T-19 left 2.10.** Nobody runs `/atrio` in another project before I write that this PC is ready.
- **The repository stays public** until public readiness; its switch to an archive is the CEO's.
- **Not now:** the team engine (never pushed), the long test, our own test (item 187), the public trial. Signed releases: item 214, before strangers. Item 208 is the next step if the speed falls short.

## Known and written nowhere
- **How I talk with the CEO:** short and plain; no tokens, no dates I cannot hold; a delay within the hour; I end with what waits. They dictate on the phone, so names come out wrong. They want pace: look first whether a rule of mine holds something up.
- **Pages for the CEO** are private HTML, built in the scratchpad with the Write tool, a copy in private.
- **NEVER COMMIT:** brief `atrio-20261222-24`, consult `atrio-20261222-20`, the four untracked decisions of 2026-12-22 and 23 with `long-test` in their names. The long test's verdict is for the CTO, the Architect and the TL alone.
- **Never write the names of the two other projects in this repository;** `premerge.py private` stops it.
- **Without the CEO's word:** no merge of the engine, no change of the standard or the role pages, nothing public, no benchmark data in public. Gaps in the guard and the merge tool stay private. The API key stays closed. No usage credits.
- **The panel's two quiet settings** (CEO-14) come out after the last timed run; then the CEO gets the line that signs out.
- **About 31 December:** count again for the context rule (CEO-23), private `reload-count/`.
- **A probe folder of the Architect's** lies on the second drive; its removal was refused. The CEO was told; nobody tries another way.

## Lessons
- While a window of the CEO's is due or open: no commit in the main checkout, by no role; it needs `main` level with origin.
- A page for an `/atrio` window: on a copy I run `skills/atrio/test_words_210.py` and `test_role_templates.py` first; the window commits without `[skip ci]`. After each merge the page is tried again.
- For whatever other projects get, I try the whole road, up to a merge (T-44, T-49).
- Before I say what a record, a task, a program or a window did, I open it. A search hit is not a reading (T-58 named a sound program as faulty).
- A push of `docs/` while a merge runs starts it again: ask the Team Lead first. The board alone is taken.
- A "ship it" counts only for the whole text the CEO has seen. A time in a record comes from `date`.
- The gauge counts only the Read tool: at the start read this file and `LOCAL.md` with it.
- Only `git fetch`, never `pull`. Commit by named paths, `[skip ci]` on board-only pushes, `premerge.py private` before each push, then look that `main` is level. Two roles that push at once: look whether mine went up with theirs.
- The guard refuses some shell text and any removal under `board/`: use the file tools. A made-up project's files are written by their full path in the scratch folder.
- Long test runs: independent parts side by side, at most four.
