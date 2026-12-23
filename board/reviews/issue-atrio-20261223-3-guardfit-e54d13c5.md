---
brief: atrio-20261223-3
branch: issue/atrio-20261223-3-guardfit
head: e54d13c5b7d67035d3ee5d345907424f2e3c0970
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---

**Verdict: PASS-WITH-MINORS** at `e54d13c5b7d67035d3ee5d345907424f2e3c0970`, class high, no compaction. The branch is local, so this record is short: the reviewer's whole answer lies in the private folder until the lane is merged.

- **Contract:** the four Ensures lines are met. The reviewer's own replay of 42,620 past calls: none newly refused, 230 newly allowed, each by one of the two readings. The first invariant held on every real call but not to the letter (S1); the second held.
- **Should fix:** S1, one exception to that invariant, in a shape nobody has typed; S2, one example in the guard's page is no longer true.
- **Nice to have:** three small points.
- **Tests at the head:** the guard's own files 1286, 628 and 1271 passed. Not finished on the loaded machine: `test_atrio_check.py`, `test_atrio_check_board.py` and the rest of `test_merge_config.py`; they run before the merge.
