---
brief: atrio-20261219-1
branch: issue/duet-125-git-env-scan
head: 99cb172df02cccbc01840c184bd9a3da29346f8b
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/duet-125-git-env-scan at 99cb172d (PR 12, item 125), the delta from 4da6c7d1

One fresh Opus 5.6 reviewer (claude-opus-5-6, high; no compaction). One commit, one file, `tools/test_git_env.py`: the better fix the review at 4da6c7d1 asked for.

**Stage 1:** pass. The findings of the last review are met, but for the class body (Nice 1). Both new samples fail at 4da6c7d1.

**Must fix:** none.

**Should fix** (for the backlog; the reviewer advises no further round)
1. Lines 300-302: a `nonlocal` write is missed when the outer function binds the name only by a bare annotation, `:=`, a tuple target, `except ... as`, an
   import, a nested `def` or `class`, or a `match` capture, another function sits between, and the run is in the outer function. The annotation, `:=` and tuple
   forms were caught at 4da6c7d1. No real source has the shape. A fix of about four lines was tried: 74 passed.
2. Lines 14-24: the limits do not state that miss.

**Nice**
1. Lines 14-24: a class body that builds on an outer name is silent and not named in the limits.
2. Line 23: "a module name" should say "an outer name".
3. Line 299: the comment does not mention the fallback.

**Random programs, really run** (54,481, of which 28,487 ran git): programs with a missed git call were 19,418 with the scan on `main`, 1,400 at 1b63628a,
1,626 at 4da6c7d1, 160 at this head. False alarms in the same programs, which are built to provoke them: 4,442 on `main`, 17,668 here; none in real source.

**Ran:** merged with `main` at fd698a3 and at 37ad027, 74 passed and 0 hits in 76 real source files. **Not checked:** the full suite, the PR on GitHub,
Linux, other Python versions, live runs.
