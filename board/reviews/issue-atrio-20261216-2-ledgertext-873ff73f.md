---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-ledgertext
head: 873ff73f6afa2ae60c19e6f40f91e49e45b2fa2a
stage: 2
verdict: PASS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261216-2-ledgertext at 873ff73f

Lane LedgerText of v2.7: the short delta review of the fix round on 2c27c42 (record `...-ledgertext-2c27c425.md`,
should-fix 1 and 2). A fresh Opus reviewer read `git diff 2c27c42 873ff73` in an export: 3 files, +12/-4, one commit.

## Previous findings
- **Should-fix 1, closed** (`tools/signing/sign_workload.py:301-302`): "When every item is decided, end your turn with
  the one word DONE without updating or committing your state file first; if a gate then stops you, do what it says."
  A mid-run stop no longer satisfies it, so the DONE end is stale and gate 1 has its one block; it tells the model to
  obey the block, and does not forbid the hand-over's mid-run state writes. Pinned with `endswith`
  (`tools/signing/test_signing_build.py:108-109`); the old wording is gone.
- **Should-fix 2, closed** (`tools/signing/test_signing_marks.py:184-189`): with the guard at `sign_marks.py:735-736`
  removed, only this test fails (1 failed, 183 passed).

## Must fix
None. **Should fix:** none.

## Nice
- The test covers the "no warning at all" half of `sign_marks.py:735`, not a hand-over before a warning that does
  arrive (`self.ho < self.w`).

## Evidence
- Signing tests on the head: 184 passed. No governing or CEO-gated path, machine path or personal data.
- Not checked: a live model reading the new sentence: the third signing run.
