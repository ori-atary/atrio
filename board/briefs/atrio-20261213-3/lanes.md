# Lanes of brief atrio-20261213-3 (TL)

## The one lane: the flaky UTF-16BE test at its cause
- **Challenge:** it serves the outcome directly. The test refused 2 of 4 merge runs of brief 4, so the cost repeats
  in every brief. The cause is not known yet, which is the lane's first step. The right place is the test or its
  fixture, unless the cause is in the merge tool, in which case the worker says so before changing anything. Class:
  fast, as briefed.
- **Branch:** `issue/atrio-20261213-3-flake` from `main`, worker on Sonnet. It touches `tools/test_merge.py` only, a
  file no other open lane touches.
- **Evidence given to the worker:** the two refused runs' outputs, kept in the sitting's scratch folder.
- **Built** at adb242ac. The cause is the fixture's worker clone re-reading a 7-byte UTF-8 `CLAUDE.md` under main's
  UTF-16BE attribute on a racy index stat. The fix is `info/attributes` in that clone. The worker's runs: 237 case runs
  with 0 failures, and the full suite twice (`2666 passed, 3 skipped`).
- **Review** PASS-WITH-MINORS (`board/reviews/issue-atrio-20261213-3-flake-adb242ac.md`): the race reproduced at the
  base and gone at the head, and the refusal is still tested. **Findings for the CTO to rank:** its Nice 1 and 2.
- It merges first, before lane A2/B2 of brief 4 (`-4/cto/13`).
- **Merged** at `1591403` (head adb242ac, PASS-WITH-MINORS) on the first run: `2666 passed, 3 skipped in 811.19s`. The
  next merge run (brief 4's A2/B2) passed first time, on a base with the fix.
