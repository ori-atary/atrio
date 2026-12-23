---
brief: atrio-20261223-1
branch: issue/atrio-20261223-1-practice
head: 98038eeaa8ed767b36d4aaac904e0a230129510c
stage: 2
verdict: FAIL
must_fix: ["1: after a no, a filed part that is not done drops out of the reply"]
ceo_only: []
---

**Verdict: FAIL** (one Must fix, small). Full head read: `98038eeaa8ed767b36d4aaac904e0a230129510c`.
The branch has moved on to `29ce50e670314ffb09c37c8988e3d79d9e5ff512`. I did not read that commit.

**What this change does.** Right work is no longer thrown away over a reviewer's label, an unchanged mend that a person answered, or a third stop with room in the limit. The card's reader takes two more forms. Finished replies are shorter and ask nothing. A plain "no" from the owner builds nothing.

**Stage 1: pass.** The mends sit in the right modules, and class high is right.

## Must fix
1. **After a "no", a filed part that is not done drops out of the reply, which then reads as finished** (`tools/atrio_task.py:2113`).
   - **Mechanism:** `go_on` keeps only the finished parts. On the new "no" path no card is written and no Checker runs afterwards, so nothing brings the dropped part back.
   - **Reproduction** (`x4.py`, the task command end to end with the stand-in engine): one ask is split into Part a and Part b, and the Writer also asks a question.
     - Part a merges and Part b ends as "cannot". The first reply says "Not done: Part b, because it could not be finished".
     - The owner answers "No, don't.", marked `refused`.
     - The final reply is exit 0 with no "Not finished": `"Make a log with an export": merged / Merged: Part a / The stars were not filled in.` Part b is not mentioned.
   - **A part never started** is dropped too, and is not built. If an ask points at it, the reply says "not done" without a reason. If that ask is held by an open point, it says only "open".
   - **The head's own test accepts this:** `test_atrio_task.py:1747` checks that "new" was not started, not that it is told.
   - **Not wholly new:** at `22e13d6a` the same scenario hides Part b when the answer brings new halves. This change adds a second road to it.
   - **Smallest fix:** on a refusal, do not filter `self.parts`. I tried it: the reply then begins "Not finished" and names Part b with its reason. A part never started would then be started, so the test at line 1747 must change. If that is not wanted, keep the part and give it a `not_done` reason.
   - **Cost of skipping:** the owner reads unfinished work as finished.

## Should fix
1. **A false "Not finished" after a "no" beside merged work** (`atrio_task.py:2109-2115`). All parts are merged, and "Fill in the stars" is an ask with no card. After the "no", the reply starts "Not finished" and says `"Fill in the stars": not done`. The builder names this as open in the commit message, but I found no recorded decision that accepts it. Fix: let the Writer's refusal name the refused quotes, and mark those asks `refused`.
2. **The card's reader swallows lines it should refuse** (`atrio_engine_words.py:204`). This needs a point with an unclosed bracket or quote.
   - `1. It counts once (each day. (today)` followed by `2) It never deletes a file. (today)` becomes one point, T1, with no fault. The `)` of `2)` closes the bracket.
   - `O2 ...` without its dash is joined into O1, and replaces O1's `Who` and `Until then`.
   - `a)`, `**2.**`, `>` and `|` lines are joined too.
   - The words stay on the card, but the line loses its own number and source. Section 42's list is met to the letter. Fix: also bar `\d+\)`, `[a-z]\)`, `O\d+`, `**`, `>` and `|`.
3. **The Teller's question filter works by line** (`atrio_task.py:2288`). "It works now. Do you want a list too?" on one line loses the whole text. "Shall we add a list? Tell us." stays in the reply, against section 41's test. Fix: filter by sentence.
4. **The Checker's remarks can vanish** (`atrio_task.py:1482`). If the second Writer brings only a question, a `lost` remark reaches neither the book nor call 2, against section 43.3. The early return is old. Fix: call `side_points(points)` before it.
5. **Two guards of section 46.2 have no test** (`atrio_task.py:2109`): `refused` beside `requests`, and `refused` beside a new `question`. With either guard removed, the tests I ran (56 passed each time) stay green.

## Nice to have
- A Writer's reply that begins "Left as it is: " is dropped from the final reply after a "no" beside merged work (`atrio_task.py:2249`).

## Your questions
- **Can right work still be thrown away?** On the engine's side I found no new way. Each program rule played on a PASS ended in a merge. On the task's side, yes: Must fix 1.
- **Can refused work now merge?** I found no way. The same difference goes on only after an answer, and then through the tests and a fresh review. What a person sent back after a PASS must change.
- **Can a Decider's text raise a limit?** No. In 220 random stops with `limit:` lines in the Decider's text, no limit rose and none was written more than twice.
- **Can a reply hide what is not done?** Yes: Must fix 1.
- **Can the reader swallow a line?** Yes: Should fix 2. On 60,000 random cards, no well-formed point, report or other part was lost or changed.
- **A journal begun by the version before:** the job keeps its own old engine copy, so it stops on the same difference as before and does not get the new mend. With the copy swapped for the new one, the engine refuses to go on. An old task book is read without fault, but its old loose remarks still show as "Not settled".

## Contract
- **Ensures 1, met:** section 40 points 1 to 5, its tests (a) to (e), and section 39 point 1 are all there.
- **Ensures 2, met for sections 39 and 40:** each of their tests fails with its mend undone.
- **Later sections:**

| Section | State |
|---|---|
| 41 | met, but for Should fix 3 |
| 42 | met to the letter; see Should fix 2 |
| 43 | met, but for Should fix 4 |
| 44 (the Teller's line) | met |
| 46 | points 1, 3 and 4 met; point 2 built as written, with Must fix 1 and Should fixes 1 and 5 |

- **Invariants:**
  - Red old tests, broken rules, unmet lines and unlike failures stay as strict as they were.
  - No limit is raised by a Decider's text.
  - The head that failed is not the head that merges; the real merge tool confirmed it.
  - No new key in the engine's journal. The task's own book gets `no_ask`, `refused` and `aside`, as sections 43 and 46 name.
- **Outside "May touch":** `atrio_engine_setup.py`, its test and `fixtures/engine_project.py` changed. Commit `b5df9cfb` explains it (house naming, clean git environment).
- **The contract's text** requires only sections 39.1 and 40. Sections 41 to 46 should get a dated line there.
- No governing path, private text, new dependency or attribution line in the change or its commit messages.

## Evidence (Linux container)
- **Words:** `278 passed in 2.62s`. A first run had 7 failures because my folder was not a git repository.
- **Engine:** `261 passed in 229.54s`
- **Task command:** `126 passed, 215 subtests passed in 790.09s`
- **Setup:** `35 passed in 87.82s`
- **Whole engine:** `88 passed in 1406.58s`
- **Git environment, governing and stand-in together:** `2 failed, 503 passed in 18.38s`. Both failures are in `test_atrio_governing.py`. They list files with git, and my copy has none tracked. The guard refused `git add -A` there, so I left it and did not rerun them.
- **Mends undone, sections 39 to 46:** 46 undos, 42 made tests fail.
  - Two of the other four are Should fix 5.
  - One was a badly made undo of mine; made properly, it fails the test.
  - The last removes a check that `set_aside` repeats.
- **`Round:` line undone:** the real merge tool's test fails, as it should.


**Assumed**
- The stand-in agents and the stand-in engine behave as the real ones do at the points I played.

**Not checked**
- The kill file and the full suite, as the brief says; also the world, run, leash and guard test files.
- Any live session. Whether agents obey the new page texts (sections 40.1, 41.1b, 41.2, 43.1 and 46.1) only a live run shows.
- Windows and macOS runs.
- Several jobs at once.
