---
brief: atrio-20261222-6
branch: issue/atrio-20261222-6-publiccheck154
head: 3eeca7d291c967782ade19bc022e71fed310f4f6
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261222-6-publiccheck154 at 3eeca7d2

Item 154: when the public check starts. Reviewer: a fresh Opus 5.6 agent, high effort, about 69k tokens of context, no compaction.

**The contract.** Ensures 1, 2, 3 and 5 are met, 1 and 2 by GitHub's docs and not seen live. Ensures 4: the test half is met (seven
undone rules each failed the test); the reviewer was not given the worker's citations and did not verify them.

**Must fix:** none.

**Should fix**
- S1. `docs/releases.md`, step 6, "The workflow runs for the last commit of a push": no longer always true. A release merge pushed
  together with a board commit marked to skip leaves the merge commit with no run. Say so, and say to push a release's merge commit alone.
- S2. `.github/workflows/check.yml:20`: the expression has never run on GitHub. Push the branch before the merge and see a run start,
  then see a second push end the first run. A mistake would otherwise first show on `main`, as no public check at all.

**Nice to have**
- N1. `check.yml:17`: a re-run of an older run of an issue branch joins that branch's group, so it ends the newer one. Say so in the comment.
- N2. `docs/adopting.md:231` and `:235` still say that the check runs "at each push".
- N3. `docs/adopting.md`, the `tools/` tree has no row for `test_public_check_triggers.py`; the list is already incomplete.

**Ran:** the lane's test (3 passed); the same test on 13 changed copies of the workflow (10 failed as they should, 3 harmless ones passed);
merges tried on paper: with eff3746 `docs/facts.md` conflicts in the "The standard" lines, and `main` against eff3746 gives the same conflict.
**Not checked:** any live run on GitHub; the full suite; the CEO's go.
