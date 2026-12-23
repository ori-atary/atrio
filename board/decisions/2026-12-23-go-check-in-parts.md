---
date: 2026-12-23
kind: go
brief: atrio-20261223-5
branch: issue/atrio-20261223-5-parts
head: 071edd0bdcb4603e868b06d4bc418be3c1297793
paths: [.github/workflows/check.yml]
---
# The CEO's go on the public check in parts, at 071edd0

**The CEO's words** (2026-12-23, shortly before 11:53 local, in the CTO's window): "CEO-2 r1: A". On his page of asks, A was "Yes, change the public check's file", under the question "May the full check run in parts on GitHub's machines?" (`2026-12-23-yes-to-seven-asks.md`).

**What he was told comes with it:** every test must also pass on Windows, Linux and macOS; the time was an estimate, to be measured first. That a merge then waits for GitHub, with today's way as the spare, belongs to the next step (lane A2) and is not in this change.

**Checked by the CTO:** the whole change of `check.yml` was read (`main...f2c062aa`): the suite runs in three, five and three parts, and a last job turns red when a test did not run, ran twice, or a part is not green. It is the only CEO-gated file the branch changes; 071edd0 is the last commit that touches it, and the branch's head f2c062aa stands on it. Review PASS-WITH-MINORS at f2c062aa, no must-fix (`board/reviews/issue-atrio-20261223-5-parts-f2c062aa.md`). Measured on GitHub: about 8 minutes in place of 32, by the Team Lead's report; not measured by the CTO.
