---
date: 2027-01-01
kind: go
brief: T-70
branch: issue/T-70
head: 523ee28d16e256026b17548f7d524092053330f7
paths: [.github/workflows/check.yml]
---
# The CEO's go on T-70's faster public check

**The CEO's words** (2027-01-01, shortly before 19:08 local, in the CTO's window): "CEO-83 r1: A". The question was "May the faster test run at GitHub go in (T-70)?", and A, the recommendation, was "Yes. While we work, the tests run on Linux alone, and two parts share one computer. Before a change goes in by GitHub's road, they all run on all three systems, as today."

**Checked by the CTO:** both readers passed the change (`board/reviews/issue-T-70-1616cb2e-a49c18f3.md`, `board/reviews/issue-T-70-1616cb2e-ae9e1109.md`). `check.yml` is the only file of the CEO's that the branch changes, and `head:` is the last commit that changed it. A small run names its last job differently, so it can't pass for a full one.

The CEO was told that three trials still run before the merge. If they change that file, the go is asked anew.
