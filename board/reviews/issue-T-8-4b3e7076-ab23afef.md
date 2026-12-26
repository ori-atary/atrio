---
brief: T-8
branch: issue/T-8
head: 4b3e7076e28ce80b48f02fd9f91e334ea05a42e1
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: ab23afef11504b366
---
**What I compared:** this commit is the direct parent of 4f7d8efd4cdfda3038459845ebbf507e9dd10edd, the head I read before. One file differs between the two, `docs/gauge-failures.md` (3 lines added, 2 removed). The trees of `tools/`, `skills/` and `.claude/` have the same git ids at both commits, and so has every other tracked file.

**My verdict here is the same.** My full review is `board/reviews/issue-T-8-4f7d8efd-ab23afef.md`. Its findings on the code, its scenarios and its test results hold here unchanged, since they ran on the same code. I ran no test again.

**Stage 1:** passes, as there.

**Must fix:** none.

**Should fix**
1. An error that ends the last answer can still be signed in a made-up case (finding 1 there).

**Nice to have**
2. After three failed looks by `ps`, processes already known outside the session's group are not ended (finding 2 there).

**The one thing that differs here:** at this commit `docs/gauge-failures.md` still has the old sentence, that nothing is said whenever a child of git holds its output open on Windows. That is too broad: a child that held on for 7 seconds was reported.
- It is not a must-fix of this change. The sentence stands in the base 9ea6db97dc43d37a74bef6bc1d87123fc039b335 already, and this commit does not touch it.
- 4f7d8efd4cdfda3038459845ebbf507e9dd10edd corrects it, and I found the new sentence true. So merge the branch with that commit, not this one alone.

**Assumed:** as in the full review: the made-up transcripts have the harness's shape.
**Assumed:** as in the full review: a right live session exits with 0.
**Not checked:** Linux and macOS by running.
**Not checked:** the public run of either commit.
**Not checked:** the live run (part B), and whether a model obeys the six messages.
**Not checked:** how the merge tool itself reads this verdict.