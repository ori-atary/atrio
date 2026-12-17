# Lanes of brief atrio-20261217-1

**Challenge.** One lane, fast class: a worker (Sonnet) changes the one test that pins the old allowed text
(`tools/test_atrio_governing.py`), and a fresh reviewer (Opus) reviews the head. It merges before G2's retry.

## Lane states
- 2026-12-17: built at `630fd7de` on `issue/atrio-20261217-1-allowedtext`. The worker's suites: before the fix,
  `1 failed, 3101 passed, 3 skipped` (the one test); on the head, `3102 passed, 3 skipped`. The review is
  PASS-WITH-MINORS at the head (`board/reviews/issue-atrio-20261217-1-allowedtext-630fd7de.md`), with no Must-fix.
  Merging next.
- 2026-12-17: **merged at f975684** by the merge tool, whose required check gave `3102 passed, 3 skipped in 1533.59s`.
  It made no doc untrue: the merge-tool page was already brought up to date at cadb55a, below. Spend: the worker
  1.28M and the reviewer 0.39M, so about 1.7M without the TL window's share, against 4M central.

## Findings outside the lane
- **The docs:** already fixed on main by the Architect at cadb55a, before this file was written. The page now lists
  the five characters and says the built-in default (`ALLOWED_TEXT_DEFAULT`, `tools/merge.py:91`, and its copy)
  still holds only the old six. Corrected forward here. Whether the default should
  follow the ruling is the CTO's call: the default applies only when a project's config has no `allowed_text` key.
- **The test (Nice to have, from the review):** the neighbour asserts check the set the test builds itself, not the
  merge tool's own `disallowed_characters`, so they cannot fail once the exact-list assert passes. A one-line
  strengthening is in the review record.
