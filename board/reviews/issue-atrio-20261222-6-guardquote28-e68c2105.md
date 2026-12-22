---
brief: atrio-20261222-6
branch: issue/atrio-20261222-6-guardquote28
head: e68c21050954cab9cdaa81509387d43144d3a7f5
stage: 2
verdict: FAIL
must_fix: [1]
ceo_only: []
---
# Review: issue/atrio-20261222-6-guardquote28 at e68c2105

The one fix of `atrio-20261222-6/cto/38` on top of 161a0a88. Reviewer: a fresh Opus 5.6 agent, about 111k tokens of context, no compaction; it read the difference only. The detail is kept private.

**Stage 1:** pass.
**The contract:** ensure 5 met; ensure 6 met; ensure 7 NOT met: the regression as it was reported is refused again, but its cause still lets a few less common forms pass that `main` refuses.
**Must fix:** 1. The cause named above. A fix of about 9 lines was tried; the words tests pass with it.
**Should fix:** 1. A few rare option clusters of ordinary copies are newly refused.
**Nice to have:** 3 (a test for two more programs, half a sentence on the page, a sentence in the commit message).
**Against 161a0a88:** nothing it refused passes, and no crash, in 62,792 judged inputs.

**Ran:** `test_atrio_guard_words.py` at the head: 371 passed; on 161a0a88's guard: 18 failed, 353 passed, the 18 being the new cases.
**Not checked:** the suite, the other guard test files, the replay, live hooks, PowerShell 7, Linux and macOS.
