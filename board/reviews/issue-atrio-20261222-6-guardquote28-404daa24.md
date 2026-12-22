---
brief: atrio-20261222-6
branch: issue/atrio-20261222-6-guardquote28
head: 404daa2492e8d579013c57cf375ce57c637c9284
stage: 2
verdict: FAIL
must_fix: [1, 2, 3, 4]
ceo_only: []
---
# Review: issue/atrio-20261222-6-guardquote28 at 404daa24

The first of two reviews: what must be refused and passes. Reviewer: a fresh Opus 5.6 agent, high effort, about 182k tokens of context.
Details are kept privately until the fix has merged (`atrio-20261222-6/cto/7` (e)); this record names no form.

**Must fix:** 1 to 4: contract ensure 3 is not met. Each item is closed for the inputs of its test and open for near ones.
**Should fix:** 5 to 12, one of them (5) a regression against `main`; four sentences of `docs/atrio-guard.md` are not fully true.
**Nice to have:** 13, 14 and one comment.
**Met:** ensures 2, 4 and 5; the two copies are identical; no input crashed the guard, and no new slow pattern.
**Ran:** 355 made-up inputs through both guards; the lane's new test file, 138 passed on the head, 83 failed on `main`'s guard.
**Not checked:** the full suite, Linux, macOS, PowerShell 7, the live hook; ordinary work wrongly refused, which is the second review's part.
