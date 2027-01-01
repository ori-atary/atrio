---
brief: T-77
branch: issue/T-77
head: 618015e387e0fe43edb61d8af145c52f2757d6a7
round: 1
stage: 2
verdict: FAIL
must_fix: [1]
ceo_only: []
reader: ab0add9ed49589c69
---

**What the change does.** The step of a task now follows what a program sees happening (a merge, then a reader at work) before the line `waits:`, and four small points from T-72 are mended. The change belongs here and is no larger than asked. One condition is wrong, and its mend is one line.

## Key results
1. **True.**
   - On the real board at this head, T-64 and T-70 have a line `waits:` and show `being read`, with what they wait for beside it. T-77 shows both its readers.
   - With the old program put back, the new test turns red.
2. **Not true for every stopped task:** see must-fix 1. The rest holds:
   - T-68, T-72 and T-75 show `waiting`.
   - T-66 shows `going in` while its merge runs.
   - A waiting or a stopped task whose merge runs is `going in` in the tests.
3. **True, all four points.**
   - **FAIL after a rebase:** I read `later_fails`, `placed` and `second_reader` in `tools/merge.py`. They count only verdicts at commits the branch still holds, so the new rule agrees with them.
   - **Waiver:** the limit stands on the page.
   - **`integration_branch`:** a name that begins with `issue/` is refused, by the same test as in the merge tool.
   - **The two lines without a test:** each now has one that turns red without it.

## Must fix
**1. A task that `take` counts as stopped can show `being read`.**
- *Where:* `_step` in `tools/atrio_tasks.py`, line 1601, and its copy under `skills/atrio/tools/`: `re.match(r"stopped\b", waits, re.I)`.
- *Mechanism:* the file already has this rule. `_STOPPED` (line 112, used by `take`) also lets quote marks, blanks and other signs stand before the word. The new line is a second, narrower copy.
- *Input:* a reader at work and one of these headers, with no time recorded for the `waits` line:
  - `waits: 'Stopped: by hand'`
  - `waits: " stopped"`
  - `waits: "**stopped** by the CEO"`
- *What goes wrong:* all three gave `being read`. The first two are forms that `test_a_stopped_task_needs_a_go` already holds as stopped. So `take` asks for a go, while the view shows a reader at work. Without a recorded time nothing else catches it, and a reader who was sent home seems to read until the next commit, merge or record. The ticket's second key result and "Each thing has one home" in `docs/trust.md` are not met.
- *Mend:* `if _STOPPED.match(waits):` in both copies, and one of these forms added to `test_a_stopped_task_waits_also_with_a_reader_at_work`. I tried the line on a copy: my five forms and the 23 picked tests are green.

## Should fix
None.

## Old tests that changed
Only `test_step_waiting_comes_before_all_others`, now `test_step_waiting_comes_before_what_the_records_say`. The ticket asks for it, and the test came with T-72, so it is not on main yet. Nothing it held is lost:
- `waiting` before a recorded pass, its time and source, and the sentence written by hand are still held there.
- Its running merge moved to `test_a_waiting_task_whose_merge_runs_is_going_in`, with the new answer.

`test_a_broken_name_of_the_main_line_is_no_data` only gained two cases.

## What I tried besides
- I took out or narrowed ten conditions, one at a time. Each time a test turned red.
- **Private task** with a reader at work: nothing is handed out.
- **Commit amended after a FAIL,** with an older pass still on the branch: `changed after reading`, which is right.
- **Branch rebased here while the remote still holds the old one:** it stays `being fixed` until the push. The merge tool could not merge it before then either.
- The two copies of the program are equal. The diff and the commit message hold nothing personal and no machine path.
- *Load:* I judged by this project's board, one call at a time. The change adds no git call and no query for each task.

## What I did not check
- The whole test file and the whole suite, as you asked. This head is not pushed, so no public check has run for it.
- Linux and macOS.
- Whether the Team Lead of the VS Code extension knows the new order. T-74 names T-77 under `needs`, and I saw no more than that.