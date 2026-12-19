---
brief: atrio-20261219-1
branch: issue/atrio-20261219-1-publiccheck
head: 75e1bb94e4bd2070c00e7db632b130bd02a69fd2
stage: 2
verdict: FAIL
must_fix: [1]
ceo_only: []
---
# Review: issue/atrio-20261219-1-publiccheck at 75e1bb94

The lane's one review. A fresh Sonnet reviewer, given the branch, the head, the lane's acceptance and rulings `/cto/1`
and `/cto/8` (c); it read the branch's own diff (`.github/workflows/check.yml`, `conftest.py`, `pytest.ini`) and the
green run 50537561626, and ran the gate-1 and git-env tests in a detached worktree, removed after.

**Must fix**
1. `conftest.py:~44-62` defines `_KNOWN_GATE1_DEFECT`, `_KNOWN_GATE1_REASON` and `pytest_collection_modifyitems` a
   second time (`# noqa: F811`); the second `def` rebinds the name, so pytest registers only it. The first hook, which
   holds the whole `needs_claude` skip (the `ATRIO_PUBLIC_CHECK` and `shutil.which` branches), is dead; the comment
   "second hook, run after the one above" is wrong. No test uses `needs_claude` today, so the run is green. Fix: delete
   the duplicate block, keep the first hook (it already calls `_mark_known_defects`), and add a test of the skip.

**Should fix**
2. Once the duplicate is gone, the skip reasons are true.

**Nice**
3. Actions pinned by major tag only; `pip install pytest` unpinned. Acceptable for a read-only job with no secrets.
4. `pull_request` from forks gets a read-only token and no secrets; no `pull_request_target`. Correct.
5. `allow-prereleases: true` on Python 3.14 is fine.

**Holds:** `permissions: contents: read`, `persist-credentials: false`, no secrets; only `matrix.os` in `${{ }}`, used
in `env:`. The annotation step escapes `%`, `\r`, `\n`; each line starts with a fixed `::error title=<os> ...::`; test
names and messages cannot start a new command; the cap is 45 with a `::notice::` total; a missing `junit.xml` gives one
annotation. The green run: Windows 5864 passed, 5 skipped, 1 xpassed; Ubuntu 5822 passed, 47 skipped, 1 xpassed (the
gate-1 test XPASSed on both, as `strict=False` allows). Locally 50 passed, 1 xpassed.

Not checked: the `needs_claude` skip at run time (dead at this head); the full suite locally.
