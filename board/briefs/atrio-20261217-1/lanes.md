# Lanes of brief atrio-20261217-1

**Challenge.** One lane, fast class: a worker (Sonnet) changes the one test that pins the old allowed text
(`tools/test_atrio_governing.py`), and a fresh reviewer (Opus) reviews the head. It merges before G2's retry.

## Lane states
- 2026-12-17: built at `630fd7de` on `issue/atrio-20261217-1-allowedtext`. The worker's suites: before the fix,
  `1 failed, 3101 passed, 3 skipped` (the one test); on the head, `3102 passed, 3 skipped`. The review is
  PASS-WITH-MINORS at the head (`board/reviews/issue-atrio-20261217-1-allowedtext-630fd7de.md`), with no Must-fix.
  Merging next.

## Findings outside the lane
- **The docs, for the Architect:** `docs/merge-tool.md:332-339` still gives the config as the six old characters,
  and says the built-in default is that same set. Since 1821d1c the config holds eleven, so the default
  (`ALLOWED_TEXT_DEFAULT`, `tools/merge.py:91`, and its copy) no longer equals the config. Whether the default should
  follow the ruling is the CTO's call: the default applies only when a project's config has no `allowed_text` key.
- **The test (Nice to have, from the review):** the neighbour asserts check the set the test builds itself, not the
  merge tool's own `disallowed_characters`, so they cannot fail once the exact-list assert passes. A one-line
  strengthening is in the review record.
