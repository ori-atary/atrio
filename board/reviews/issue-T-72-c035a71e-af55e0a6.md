---
brief: T-72
branch: issue/T-72
head: c035a71e318fea8a201a795c77e3d812108f9e51
round: 1
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: af55e0a618c30733b
---

**What the mends do.** The step of a task now holds when a reader was replaced or the task has a second branch. The end of a reading comes from its record. A ticket in doubt about its privacy gives no words of its parts. What cannot be read is named, and the rest is handed out.

I read the whole diff since the head I read before. All four must-fixes are gone at their root, and I found nothing that a mend broke.

## The must-fixes
1. **A replaced reader: gone.** I replayed the real records of the 30 merged tasks that have readings, each as it stood just before its merge. T-41 and T-42 now give `read`. In all, 25 give `read`, 3 `read once` and 2 `being fixed`:
   - T-6 had one later pass where the new rule asks for two.
   - T-11 went in on a waiver (finding 10).
2. **A second branch: gone.** T-70, with its trial branches and two made-up passes at its own head, now gives `read`. Row 4 looks at the branch the reader was told. I tried eight ways of writing that branch in the order to a reader. The plain ones all work.
3. **The end of a reading: gone.** It is read from the record and stands without any transcripts. Where it comes from a transcript, the timeline now says so.
4. **Words of a ticket in doubt: gone.** I also tried an epic in doubt, in four spellings, with and without the rule on the CEO's word, and asked through one of its tasks. No word of its parts came out.

## The should-fixes from before
- 5, 6 and 7 are done, each with a test.
- 8 waits for the Architect, as you wrote.

## Should fix, new
**9. After a rebase under the same branch name, a replaced reader's FAIL still stays for ever.**
- *Where:* `answered` in `_step`, the part `fail["head"] in held`.
- *Seen:* a made-up task that is not risky. It failed, the branch was rebased under its own name, and another reader passed the new head. The step stays `being fixed`.
- By my reading of its code, the merge tool no longer counts a FAIL at a commit that the branch does not hold.
- The page's rule says what the program does, so this is no must-fix. None of the 30 real tasks stands so because of it.
- No test I selected holds that part: I took it out and all 28 stayed green.
- *Mend:* let the Architect choose. Either a FAIL whose commit is no longer on the branch counts as answered by later passes, or the page names this as a limit. Either way, add a test.

**10. A waiver is not seen.** T-11's last must-fix was waived on record, and the replay still says `being fixed` until the merge. One line under "Known limits" in `docs/task-data.md` is enough.

## Key results at this head
1. **True** for what I tried. `data` ran on all 77 tickets without a fault. Against the head before, only the timeline's sources and what had changed on the board since were different.
2. **True** for what can be seen before the merge. `data` showed T-66 as `going in` while its merge ran, and T-72 as `being read` with both readers at work. T-72's real `take` and `wait` lines stand in its timeline. Its `built` is still to come.
3. **True.** T-68 shows that it waits for T-72, why, and since when.

## What I tried besides
- `tools/test_atrio_tasks.py` is green as a whole: 434 passed. In `tools/test_record_review.py` I ran the 14 tests on times and readings, all green. That program itself did not change.
- I broke nine places of the mends, one at a time. Seven turned a test red. One is finding 9. The last, in row 7, makes no difference to any answer.
- The copies in `skills/atrio/tools/` are equal to the programs.
- No old test was weakened. The one on private tickets became stricter.
- *Load:* this project, 77 tickets. `data` took 0.8 seconds.

## What I did not check
- `built` on the real ticket.
- Linux and macOS, and the whole suite, which run on GitHub once this head is pushed.
- `tools/test_atrio_status.py` at this head. Neither that program nor the rule on branches that it uses has changed since I ran it.