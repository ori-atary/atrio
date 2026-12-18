---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-harness
head: 287c2a7dbf9891f7b9dea953e74e91b42fa7a3b0
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261216-2-harness at 287c2a7d

Lane Harness of v2.7 (item 115), high-assurance: the delta review of the fix round 4fe4548f..287c2a7d (e041924,
287c2a7), one fresh Opus reviewer (`/cto/65`: a fix round gets a delta review of its own diff). Recorded by the TL
from the reviewer's own result. The previous record is `issue-atrio-20261216-2-harness-4fe4548f.md`.

**Verdict: PASS-WITH-MINORS.** All four must-fixes, should-fix 1 to 6 and the three nices of the previous review are
fixed; one new should-fix and four nices.

**The previous findings, each probed on an export of the new head**
- M1 fixed: with the step limit's constant deleted and a 60k step, mark 3 FAILs ("not known"); a warning reading
  given as a string FAILs.
- M2 fixed: the hook's kind idle with the record at the line FAILs ("they disagree"); a missing kind FAILs.
- M3 fixed as proposed: the head cut after 8 lines while the event logs the whole file FAILs; with no sizes logged
  FAILs; the event logging 20 lines while the text gives 8 FAILs.
- M4 fixed: from a detached worktree, a folder in the main checkout, under its `.worktrees`, a sibling project and
  the worktree's parent are refused; the old head allowed the main-checkout folder.
- SF1 fixed (the line must reach the very next request, told apart by message id; modelled same-id splits as in
  real transcripts still PASS). SF2 fixed (13,948 local `queued_command` attachments profiled by field names, all read
  rightly). SF3 fixed. SF4 fixed (Gates' `refused` form with an integer `detail.gate` for gates 3 and 6; gates 1, 2,
  4 and 5 marked assumed in the one table). SF5 fixed (a config setting unlike the log's fails marks 2, 5, 6, 7, 8).
  SF6 fixed (a write at the end not committed counts as current). The three nices fixed.

**Should fix**
1. Mark 9 accepts any cut the hook logs, even for a file far under its budget (`tools/signing/sign_marks.py:711`): a
   hook with wrong room arithmetic that cuts a 17-line, 289-character state file after line 8 and logs it passes.
   Fix: when the logged cut is short of the whole file, fail unless the next line would have gone over the gauge's
   budget (`TEXT_MAX - LOG_ROOM`). One way the mechanism can break still passes the acceptance mark.

**Nice**
1. A read across a compaction is judged as "fit" (`:839-844`): a negative size hides a leg FAIL; reachable only when
   gate 2 or the hand-over also failed.
2. The window command's mark 8 notes a kind disagreement but does not flag it (`check_window`, about `:914`).
3. `main_checkout` falls back silently when git fails (`tools/signing/sign_fixture.py:86`): refuse when
   `<project>/.git` is a file and git fails.
4. Mark 9 compares against the last committed state file while the hook reads the file on disk: a written but
   uncommitted file between the hand-over and the compaction would fail mark 9 falsely.

**Evidence the reviewer ran:** `tools/signing` on an export of the head: 115 passed; a mutation and probe script with
the results above; the runner probe from a detached worktree, removed afterwards. The new tests fail against the old
head's code in bulk (the scenario now writes Gates' event form), not shown test by test. Not checked: the full suite,
anything live.
