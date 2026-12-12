---
brief: atrio-20261212-1
branch: issue/atrio-window-record
head: 3481050fbe85f7ca74f72b15f922f4b4205bc743
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review of the `/atrio` window-record rule at 3481050f: PASS-WITH-MINORS

Recorded by the TL from the reviewer's own result. Class: fast. One commit on 5c67157 adding 14 lines to
`skills/atrio/SKILL.md` (CEO-gated; the CEO's go is bound to this head).

**Stage 1 passes:** the lines match the brief's outcome point for point (what changed and where, what was left
undone, what each role does next, one line to the CTO); the standard is untouched, as the brief requires.

**Stage 2 passes:** `git merge-tree --write-tree origin/main 3481050f` is clean, and the merged file reads in order;
the record's path, `.claude/atrio_record_<date>.md`, is governing, which the window may write, and matches the audit
and backup names; no mechanism is claimed; the text rule holds; no personal data, machine path or secret; the commit
message's claim is backed by brief 4's retro and the stage 2 record.

## Must fix
None.

## Should fix
None.

## Nice to have
1. `skills/atrio/SKILL.md:157`: "commit it where `.claude/` is tracked" does not say by which road; in a project
   with a protected main and a PR-only road the push would be refused and the record stay local. Fix: "commit it by
   the road section 2 step 7 gives for tracked files".
2. `skills/atrio/SKILL.md:165`: "Where a CTO window is listed" does not say where; the pointer has no ack and the
   window closes after sending it. Fix: "where a CTO window is running; no ack is awaited; the commit is the
   fallback".

**Not checked:** the test suite and `tools/merge.py` (the merge runs them); the rule in a live `/atrio` window.
