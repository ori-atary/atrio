---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-harness
head: b63058c0681030a31fe49cdfd9c7c8176cd26b61
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261216-2-harness at b63058c0

Lane Harness of v2.7 (item 115): the delta review of b72539c..b63058c0, one fresh Opus reviewer. Recorded by the TL from
the reviewer's own result. The merge tool refused 287c2a7d (Lane GitEnv's raw-git scan found two calls); the TL
merged origin/main into the branch (b72539c, clean: it adds only `tools/signing/`, unchanged since 287c2a7d) and a
worker moved the two calls onto `tools/atrio_paths.py`'s `run_git`.

**Verdict: PASS-WITH-MINORS.** No must-fix, no should-fix.

- `git()` in `tools/signing/sign_fixture.py:64-70` behaves as before (same cwd, capture, text, the `Refused` raise,
  `GIT_TERMINAL_PROMPT=0`); the dropped variables are now the shared 16, a superset of the old 8.
- `_git()` in `tools/signing/test_signing_marks.py:204-208` behaves as before.
- The runner's safety check still refuses the main checkout and its parent from a worktree (its test passes).
- Only those two files changed; no raw git call is left in `tools/signing`; the scan passes. No machine path,
  personal data, new dependency or governing path.

**Nice:** `sign_fixture.py:49` builds `tools/` the long way (`HERE.parent` is the usual form);
`test_signing_marks.py:18` imports `atrio_paths` only because `sign_fixture` put `tools/` on the path first;
`sign_fixture.py:64`'s unused `extra` parameter would now be filtered by the shared list.

**Evidence:** `tools/test_git_env.py tools/signing` at the head in a detached worktree: 144 passed. Not checked: the
full suite.
