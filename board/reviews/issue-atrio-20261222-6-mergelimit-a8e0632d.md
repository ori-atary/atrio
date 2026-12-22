---
brief: atrio-20261222-6
branch: issue/atrio-20261222-6-mergelimit
head: a8e0632deea1c9e173f5dd9cd9052ab07884da04
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261222-6-mergelimit at a8e0632d

The merge tool's limit for one run of the required check goes from 3600 to 5400 seconds. Reviewer: a fresh Opus 5.6 agent, high effort, about 61k tokens of context.

**Must fix:** none. All three uses of the constant are right with the new value; the run lock has no age rule; no other time-out rests on it; the copies are identical.

**Should fix**
- S1. `tools/merge.py:56`, "It ends a hung run": on Windows a project's own check whose child process hangs is not ended at the limit, since the tool then waits for the child's pipe (`_own_check`,
  line 1363). Seen with a 3 s limit: refused at 25.1 s, when the child ended by itself. There before this lane; the built-in suite is not affected (refused on time). For the backlog: end the whole process tree.

**Nice to have**
- N1. `docs/architect-findings.md:165` reads as a contradiction; "was an hour then (90 minutes since 2026-12-22)" is true, if the merge lands today.
- N2. `docs/merge-tool.md:587` never gives the number. N3. No test covers a time-out of the required check. N4. The commit message says "hours later" for 78 minutes.

**Ran:** `test_skill_copy.py` 6 passed; `test_docs_release_true.py` 3 passed; `test_merge_config.py -k the_projects_own_check` 3 passed; two probes of a hung run.
**Not checked:** `test_merge.py`, the full suite, a real merge run at the new limit, Linux, macOS.
