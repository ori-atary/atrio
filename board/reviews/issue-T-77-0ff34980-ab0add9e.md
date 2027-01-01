---
brief: T-77
branch: issue/T-77
head: 0ff3498064e1409e428aead70b1321bb3ba9feab
round: 1
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: ab0add9ed49589c69
---

**My must-fix is gone at its root, and I found nothing that a mend broke.** I read the whole diff from 618015e3 to this head, the Architect's new rule included.

**For the measurement on this computer:** by a slip of mine, one run took in the whole of `tools/test_atrio_tasks.py` and not only my picked trials. It ran from 18:13:49 to about 18:16:08 local time, 469 tests, all green. Discount that window. About three more minutes of picked tests followed it.

## The must-fix
1. **A task that `take` counts as stopped could show `being read`: gone.** It was an old one, and is no longer there.
   - `_step` now uses `_STOPPED`, the rule of `take`, in both copies, and the copies are equal.
   - With the old line put back, all five forms in the new test turn red.

There is no new must-fix, neither broken by a mend nor there before and seen only now.

## The Architect's new rule
A reader with a record at a head that holds every commit of the branch it was told is not at work. The code does what the ticket's last paragraph says. I tried it with cases of my own:
- **Asked again after a mend:** `being read`, also when the branch was made anew in between.
- **Thanked after its second record:** `read`.
- **Work that goes on after a merge:** `being read` when its reader is asked again.
- **The limits the page now names:** I tried three, and each is as written. They are a commit of docs alone after a pass, an old head on a remote, and `since` from the first message after the record.

## Key results at this head
1. **True.** The test holds it. On the real board T-77 shows both its readers. No other task had a reader at work during my run.
2. **True now,** for stopped tasks in every form I tried. On the real board T-72 is `going in` while its merge runs and its ticket has `waits:`. T-70 and T-75 are `waiting`, and T-75's reader has its answer on record.
3. **True,** as before. The refusal of a main line under `issue/` now also has harmless neighbours that must pass.

## Should fix
**2. No test holds that the new rule looks only at the branch the reader was told.**
- *Where:* `at_work` in `tools/atrio_tasks.py`, `held = self.held(tid, branches).keys()`.
- *Seen:* I let it look at all branches of the task, and the 24 picked tests stayed green. The code itself is right.
- *What would go wrong without it:* a task with a trial branch, whose reader passed `issue/T-1` and is thanked, would show `being read` again and not `read`. I tried exactly that, with and without the line.
- *Mend:* that case as one test, at the next task in this place.

## Old tests that changed
All of them came with T-72 or this branch. None is from main before T-72.
- **`test_step_being_read`:** a reader written to again before any mend now gives `being fixed`, not `being read`. This is the Architect's rule.
- **`test_a_reader_who_was_thanked_before_the_merge_reads_no_more`:** the thanked reader now gives `read`, by the same rule. A second reader without a record was added, so the comparison with the merge is still held: taken out, the test turns red.
- **`test_another_branch_of_the_task_changes_no_reading`:** it now uses a reader without a record. What it held about a reader at work is still held.

## What I tried besides
- I broke ten places of the program, one at a time. Nine turned a test red; the tenth is finding 2.
- The diff and the commit message hold nothing personal and no machine path.
- *Load:* this project's board, one call. `data` took 0.85 seconds with no fault, and the new rule adds no git call.

## What I did not check
- The whole suite, Linux and macOS. I know of no public check for this head.
- The second reader's findings. I know of them only what the ticket, the commit message and your order say.
- `docs/consults/T-72.md`, which by the ticket gets the new rule only after T-72 and T-64 are in.