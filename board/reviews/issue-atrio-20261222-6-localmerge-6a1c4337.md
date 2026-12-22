---
brief: atrio-20261222-6
branch: issue/atrio-20261222-6-localmerge
head: 6a1c43379450a644eff499f3abed459120d7b5f1
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261222-6-localmerge at 6a1c4337

The merge tool's option `--local-branch`: it takes the head from this repository's own branch, and only when origin answers that it has no such branch.
Reviewer: a fresh Opus 5.6 agent, high effort, about 100k tokens of context, no compaction.

**Must fix:** none.
**Should fix**
- S1. `docs/merge-tool.md:147`: the records on origin before the merge say more than the branch and its head: a go lists each CEO-gated file, a waiver its finding and reason. Say so, and advise a branch name that says nothing.

**Nice to have**
- N1. `docs/merge-tool.md:139-140`: a refusal during a board-only re-merge comes after a rejected push; "refused before its push" is exact.
- N2. The page does not say that the push sends no tags along, with or without the option.
All three are docs only and are done in a docs commit on top, which keeps this verdict.

**Its answers:** no acceptance condition is weaker (a branch that moved during the run, a missing verdict, a missing go, a governing path, a held lock, a re-merge: all tried). Nothing of the branch reached origin after a refusal, a failed check, a killed run, a moved base, a refused re-merge or a host's rejection.
The refusal is right for another letter case; asking origin has no time-out, like today's fetch. Without the option the only changes are the push's `--no-follow-tags`, one more question to origin after a failed fetch and one sentence in that refusal.
Eight broken versions of the tool each fail a new test. The two copies are identical.

**Ran:** the new tests of `test_merge.py`: 21 passed; config, skill-copy and docs-release tests: 47 passed; 11 probes of its own. The builder ran `test_merge.py` whole: 305 passed, 3 skipped.
**Not checked:** the full suite, a real host, POSIX, older git versions, a separate push URL, a live role window.
