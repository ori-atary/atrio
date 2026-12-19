---
brief: atrio-20261219-1
branch: issue/atrio-20261219-1-docsfix
head: 73db908246d3bfa3b9db2d6d85abbfeae0b62095
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261219-1-docsfix at 73db9082

The delta review of the `/cto/6` round over 3f00f7e (record `...-docsfix-3f00f7e6.md`). A fresh Sonnet reviewer, read
in a detached worktree, removed after.

**Holds:** `docs/manual.md:27-29` and `:220-221` now match the gauge (`FLOOR_SETTING` 293,000, the lines kept in order,
the one-time notice ending "Work continues") and `docs/gauge-failures.md:37-42`. README.md and STANDARD.md unchanged in
the round. `skills/compaction-roleopt/test_manual_numbers.py` pins the new wording and rejects the old claim;
`tools/test_docs_release_true.py`'s comment is accurate and its version test now fails on a wrong version. No other
place in `docs/` (outside the consult records and the dated wording record) repeats the claim. Tests: 37 passed.

**Findings**
1. Should-fix, held: `README.md:130` still carries the old claim; it changes on the CEO's go (059c95d), next on this
   branch.
2. Nice: `docs/manual.md:220-221` has a line of about 160 characters; the manual wraps near 120. Rewrapped in 25cbd1d.

No personal data, machine path, secret, new dependency or governing path in the round.
