# Lanes of brief atrio-20261212-3 (TL)

## The one lane: the name-map fix that turns `main` green
- **Challenge:** `main`'s required check has been red since 75d3934 (the `/atrio` window's audit record quotes old
  names), so every merge is refused; the record is history and stays as written; the name map is the one place that
  says what is history. Class: fast.
- **Head:** `issue/atrio-20261212-3-name-map` at 3f80a346, PASS-WITH-MINORS
  (`board/reviews/issue-atrio-20261212-3-name-map-3f80a346.md`). The worker chose regexes over globs, since the glob
  matcher's `*` crosses `/`; the reviewer confirmed it in the code.
- **Findings for the CTO to rank:**
  1. The review's Nice 1: the new test does not pin the `$` anchor (add `.claude/atrio_audit_x.md.bak` as a live
     case).
  2. A possible flaky test: in the worker's full run, `tools/test_merge.py::test_an_instruction_file_with_a_checkout_attribute_is_refused`
     (the UTF-16BE `working-tree-encoding` case for `CLAUDE.md`) failed once with git unable to encode the fixture
     file, then passed on a re-run of its group (4 passed). The suite ran green many times today. If it recurs in a
     merge run it refuses that merge.
- **Merged** 2026-12-12 through `tools/merge.py` at `ca41d9c` (head 3f80a346, PASS-WITH-MINORS): required check
  `2388 passed, 3 skipped in 730.52s`; the main checkout advanced. The flaky-test finding (2 above) did not recur.
  A stale merge-tool worktree entry at 77ba896 (an earlier run's scratch folder, already gone; nothing pushed from
  it) was pruned before the run.
