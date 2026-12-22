---
brief: atrio-20261219-1
branch: issue/duet-125-git-env-scan
head: 4da6c7d1c3fd0774db956a2c5ad30effe4f65f01
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/duet-125-git-env-scan at 4da6c7d1 (PR 12, item 125), the delta from 1b63628a

One fresh Opus 5.6 reviewer (claude-opus-5-6, high; no compaction). One commit, one file, `tools/test_git_env.py`: the four items of the review at 1b63628a.

**Stage 1:** pass. All four items are met and nothing else changed. Samples 44 to 46 fail without the fix; sample 47 pins a rule that had none.

**Must fix:** none.

**Should fix**
1. Lines 389-390: the fix is in the wrong place. Recording every stored name also changes which names hide others, so a comprehension's variable now hides a
   module's git command, which 1b63628a reported (the scan on `main` does not). Fix: delete the two lines and give `home`, the function a `nonlocal` write
   belongs to, a fallback to the nearest outer function that does not declare the name. Tried by the reviewer: 72 passed, and every lost form is caught.
   Its cost: a name bound only by a tuple target, `:=` or a comprehension can give a false alarm, as at 1b63628a.
2. Lines 18-26: the limits leave out forms that pass silently (a nested `def` or `class` as the outer binding, a class body, a comprehension that hides an
   enclosing function's name).

**Nice**
1. Lines 544-545: the failure text does not say that a report may be a false alarm.

**Random programs, really run** (190,000, of which 8,380 started git): programs with a missed git call were 52 at 1b63628a, 109 at this head, 34 with Should fix 1.

**Ran:** merged with `main` at f267da0 and at 05028f4, 72 passed and 0 hits in 76 real source files; 33 probes over the versions; three broken-rule checks.
**Not checked:** the full suite, the PR on GitHub, Linux, other Python versions.
