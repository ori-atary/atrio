---
brief: T-72
branch: issue/T-72
head: c035a71e318fea8a201a795c77e3d812108f9e51
round: 2
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: a1eb1d001a4fb87cd
---

All three of my must-fixes are gone at their root, and I found no mend that broke anything. I read the whole diff from 86763300 to this head, ran 143 picked tests of `tools/test_atrio_tasks.py` and 14 of `tools/test_record_review.py` (all green), and ran my own trials again on a copy of this head.

## The must-fixes

1. **`ended:` from the record: gone.** With the transcripts folder removed, my trial now gives the step's `since`, `readings[].ended` and a "reading ended" row whose source is the record's file. Put back to `ended=None`, the new test turns red.
2. **A broken `integration_branch`: gone.** `5`, `"ma in"` and `["main"]` now exit 1 and name the key. `"trunk"` where no such branch exists gives data and a line in `faults`. Each of the two checks taken out turns its test red.
3. **The "not known" rule of `began_after`: gone.** Without the rule the new test in `tools/test_record_review.py` is red.

## The should-fixes

- **4 (a FAIL of a reader who is gone): gone for that case.** My trial (A fails head 1, B and C pass head 2, risky) now says `read`. One case of the same kind is left, see 11.
- **5: not changed here, as decided.** T-77 stands in the queue, and the page names the limit.
- **6, 7, 9, 10: gone.** Each mend has a test that turns red without it. On the real board T-58's five old readings now name `reader` as the source of their times.
- **8 stays open.** It lies outside the area. From a bare copy of the eleven programs `data`, `wait` and `queue` still work on this head, and the only new file is the `.steps` line that `wait` writes.

## New, all should-fix

11. **A FAIL whose head is gone stays for ever.** It is the same kind as 4 and was there before. Tried: A fails head 1, the branch is made anew from main, B and C pass the new head, risky. The step is `being fixed`, though the merge tool would merge on the two passes. The clause behind it, "a head that holds the one that failed", is also held by no test: without it 23 step tests stay green. I do not call that a must-fix, because on a branch in one line the second clause already implies it, so it decides only this case. Mend: decide the case, then one test.
12. **Two new lines are held by no test.** `late = max(passed, key=when)` matters when a FAIL that is already answered is the newest record by time. The `rstrip("./")` on a branch's name in a reader's first message is the other. Removing either leaves the tests green.
13. **A task's branch as `integration_branch` is taken as the main line.** Tried with `"issue/T-1"`: no fault is said, and a merged task shows as `read`. The merge tool refuses such a name.

## Tests and pages

The mend changed none of main's tests; it touched only this branch's own new ones. The copies under `skills/atrio/tools/` are equal to `tools/`. The commit message holds nothing personal.

The pages outside the area are as I named them before: `docs/merge-tool.md` still says "one line", and the Team Lead's page still shows `wait` without `--on`.

## Seen on the real board with this head

- `data` exits 0 with no fault, in about 2 seconds.
- T-72 shows as `being read` with two readers.
- T-66 shows as `going in`.
- T-68 waits on T-72, with its time from the steps.
- The seven private tickets hand out nothing more than before.

## Not checked

- The whole suite: this head is not pushed, so no public check has run for it.
- Linux and macOS.
- A live `record_review.py` run.
- A merge with a record that holds the new lines.
- Anything in VS Code.
- The other reader's findings. The diff shows mends that are not mine (a second branch of a task, a private ticket's words among the faults). I read those as code and removed their checks one at a time; each turned a test red.