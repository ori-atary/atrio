# Lanes of brief atrio-20261213-3 (TL)

## The one lane: the flaky UTF-16BE test at its cause
- **Challenge:** it serves the outcome directly. The test refused 2 of 4 merge runs of brief 4, so the cost repeats
  in every brief. The cause is not known yet, which is the lane's first step. The right place is the test or its
  fixture, unless the cause is in the merge tool, in which case the worker says so before changing anything. Class:
  fast, as briefed.
- **Branch:** `issue/atrio-20261213-3-flake` from `main`, worker on Sonnet. It touches `tools/test_merge.py` only, a
  file no other open lane touches.
- **Evidence given to the worker:** the two refused runs' outputs, kept in the sitting's scratch folder.
