---
brief: atrio-20261219-1
branch: issue/duet-125-git-env-scan
head: 1b63628a5151e3ffa0da1cc52eb8aef44b51d292
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/duet-125-git-env-scan at 1b63628a (PR 12, item 125)

One fresh Opus 5.6 reviewer (claude-opus-5-6, high; no compaction). One file, `tools/test_git_env.py`: the test that fails when a tool or a test starts git
outside `run_git` now follows `+=`, annotations, defaults, module-level and enclosing names, `global`, `nonlocal`, and a name built from another.

**Stage 1:** pass. It closes item 125's S1. It is longer than asked; two simpler forms were built and are weaker (7 and 12 of 53 samples failed).

**Must fix:** none.

**Should fix**
1. Lines 297-302 and 318-334: a git command the old scan caught is missed when a function writes a `nonlocal` name whose outer binding the scan does not model
   (a bare annotation, a tuple target, `:=`, `except ... as`). No code does this today. Fix: record every stored name in `_assigned`, and samples.

**Nice**
1. Line 525: the failure text does not name the `# raw git on purpose` marker, so a false alarm has no way out.
2. Lines 13-22: the limits leave out changes made in place (`extend`, `insert`, an index).
3. Line 331: one rule has no sample.

**Ran:** the head 68 passed; merged with `main` at 805f55e, 68 passed and 0 hits in the new code; eight planted faults all named; 24,876 random programs
run and compared, 0 misses and 0 regressions in the forms it models; 15 of 16 broken rules caught by a sample. **Not checked:** the PR on GitHub, the full
suite, Linux, other Python versions.

**The Team lead's decision:** all four are folded in one small round before the merge; a fresh reviewer reads that delta.
