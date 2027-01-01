---
date: 2027-01-01
kind: answer
brief: T-68
---
# A project's own tests run once when only the board moved

**The CEO's words** (2027-01-01, shortly before 19:08 local, in the CTO's window): "CEO-82 r1: A".

**The question** was "In your other projects, may a change go in when only the board moved meanwhile, without running the tests a second time (T-68)?", and A, the recommendation, was "Yes. The tests run once, and the message of the change says openly that tests which read the board did not run again. In ATRIO itself the condition stays as it is."

**What it changes:** decision 3 of `2026-12-12-revision-decisions-and-guard.md` lets a merge outlive a move of the board if every check that reads a `main_only` path runs again on the new base. For a project's own test command that condition no longer holds. For the built-in suite of this repository it does.
