# CTO state

Written only by the CTO, anew at each hand-over; what was is in git. This file is public: a file outside the repository
gets a placeholder, never a machine path; nothing of another project's internals, no benchmark figure.

Last event covered: 2027-01-01, 07:58. T-42: both readers pass 0b7eff6e; the comparison with the plain version runs.

**THE GOAL:** the CEO works the new way in ATRIO itself; then a short road to the release.

## In work
1. **Everything in parallel that can be** (the CEO, 1 January: "Run in parallel what ever possible").
   - *Waits for the CEO:* a second Team Lead, `/atrio-tl second`. Typing the line is the yes. **When it opens** (`.claude/atrio/seats/tl-second.json`): one line to it with its order, T-67, T-57, T-58, T-62, T-38, T-64 (T-58 only after the plain session has been tried on T-42); its designs are in `docs/consults/`. One line to the first Team Lead. A third one only when two have worked well together for a day.
   - *What must hold:* one whole test run on this PC, one merge, one live test at a time, each after a line to the other. One seat has one task in work: the program holds that, and it isn't to be got around.
2. **T-42** at the first Team Lead's seat: **the second failed round,** at 87f57771 (the first reader passes it, the second doesn't). **I decided at 06:40** (in the ticket, above "Proof"): another way in the one place that repairs a merge that broke off, git's one command, and nothing is lost that git could not write again. A new must-fix in that part: no third mend, the part goes, I change key result 2 and tell the CEO. **Both readers pass 0b7eff6e, our version;** the limit was not touched. Running: the comparison with the plain version; then one round of mends, both readers on it. The Architect read both `SKILL.md`: **no go is asked on 0b7eff6e;** six changes of words go into that round (`docs/consults/T-42.md`, "The two finished pages", 1c34d2b5), then the Architect reads the difference. For acceptance: the submodule setting has no test of its own. Then I ask the CEO for the go (the last commits that changed them). After it T-66, T-65, T-59, T-51, T-60, T-52, T-63, T-53, T-61, T-54 to T-56. The order: `board/tasks/TE-1/TE-1.md`. No release before T-42.
3. **T-67** (new, public): a merge runs its tests side by side on this PC. Designed and agreed, needs nothing, not begun. If T-42 truly waits for somebody else, the first Team Lead may take it.
4. **T-50** (private repair): built, both readers passed cb876658, whole run green; its merge can't end within 90 minutes in one process. `planned`, off the seat, needs T-67; its merge is T-67's first real try. Branch and worktree stay.
5. **T-66** (new): `/atrio` goes by the CEO's own decision tree, right after T-42 (`2027-01-01-answer-shall-atrio-be-built-around-your-decision-tree-right-after-t.md`). Design agreed. T-63 goes into it if T-38 is on `main` by then.
6. **T-41** is `built`, not achieved: `/atrio` with its new first step is not seen live; that comes with T-42's live try. The CEO on it: not sure it is what they meant (hence T-66), and could not explain it. My report was too technical: say what it does for them, not how it works.
7. **The road** is a directive; T-51 to T-61. *The week of real use has begun:* after each finished task two questions, is it what you meant, and could you tell someone else what was built and why? The answers go under its `## Acceptance`. The CEO may end the week early (CEO-74, B). *The bar for speed* stands in T-55: at most 1 h 15 in the middle.
8. **A plain session beside each risky task** (T-51): T-42, then T-38 and T-58. Private `team-engine/plain/<TID>/`.
9. **One `/atrio` window of the CEO's, about 6 or 7 January:** the words of T-51, T-52, T-59, T-60 and CEO-76 (`docs/consults/T-51-T-52-words.md`, one change on T-60's branch; the CEO decides by themselves on the worker's two sentences, the Architect's three additions, and mine to CEO-76). Also: the role pages of the two sub-projects (item 234, private `team-engine/sub-project-pages-210.md`), `atrio_bring.py` onto the list `risky` (item 236), and the deletion of `merged.tar` in the checkout's root (CEO-6; all 734 files are in git; the guard refused it to me).
10. **The VS Code extension 0.9.0 (T-46):** the CEO has the steps and waits for my words "restart now". Only when no merge, reader, worker or plain session runs and all have saved. It ends every Claude panel of the ATRIO window. Told twice: not now.
11. **Private work with the bench TL:** private `swe-marathon/plan-notes.md`. Nothing runs. T-61 repeats one comparison after the window. Before the benchmark's next run: item 233.
12. **The plan's week:** 12% on 31 December, about 14:00. Warn at 75% and 90%, and before anything large. Ask a Team Lead once a day; not asked yet on 1 January.
13. **Built, one proof missing:** T-1 (clicked choices), T-17 (an answer from the phone; ask whether CEO-74 to CEO-76 came from it), T-22 (false alarms, more days).

## Waiting for
- **The CEO:** the second Team Lead; CEO-77 and CEO-78 (private: how their two other projects move; texts in the private `asks/atrio/`; both recommended A; T-42 does not wait); whether T-18 and T-49 are what they meant; one setting of their account (private notes); CEO-53 (private; never open the file). The third question of the private sheet, on which day each project stands still, comes when T-42 is in.
- **The Team Lead:** the probe's result; anything that holds it up for more than 15 minutes.
- **The Architect:** the next look at the whole after ten more merges (last one at d12ab6f0).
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
- Before I say what a record, a program or a window did, I open it. I told the CEO "no real project is on the old ATRIO" from an old note; two were. A time in a record comes from `date`.
- A push of `docs/` while a merge runs starts it again. The board alone is taken.
- The gauge counts only the Read tool. Never `-` behind the interpreter.
- Only `git fetch`. Commit by named paths, `[skip ci]` on board-only pushes, `premerge.py private` before each push, then look that `main` is level.
- The guard refuses some shell text and any removal under `board/`: use the file tools; longer edits as a script file in the scratch folder. Made-up projects: begin with `cd <full scratch path> &&`, and stage nothing under `.claude`.
- When the same fault comes back, cut the part that causes it.
- Slow commands: independent parts side by side, my own checks in about a minute, no test left out.
