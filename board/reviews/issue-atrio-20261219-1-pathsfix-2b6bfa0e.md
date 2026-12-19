---
brief: atrio-20261219-1
branch: issue/atrio-20261219-1-pathsfix
head: 2b6bfa0e58439cedbb1c7cca8c9404e6511d2cfb
stage: 2
verdict: FAIL
must_fix: [1]
ceo_only: []
---
# Review: issue/atrio-20261219-1-pathsfix at 2b6bfa0e

The delta review of fix round 1 over 72f230e (record `...-pathsfix-72f230e6.md`). A fresh Opus reviewer, read from an
export under a scratch folder, removed after. All six earlier findings are resolved; the round's new test breaks the
repository's git-safety test.

**Must fix**
1. `tools/test_atrio_paths.py:385-388`: `test_a_real_submodule_is_accepted_as_root` starts git with
   `subprocess.run(["git", ...])`, not `tp.run_git`. `tools/test_git_env.py::test_no_git_call_bypasses_run_git` fails at
   the head (passes at 72f230e). An inherited `GIT_DIR` would point the test's `init`, `commit` and `submodule add` at
   another repository. Fix: `tp.run_git(["-c", "protocol.file.allow=always", ...], cwd=cwd, check=True,
   capture_output=True, timeout=120)`.

**Nice**
2. `tools/atrio_guard.py:2155` (and its copy): the new comment is 173 characters; wrap it like `tools/atrio_paths.py:73-75`.
3. Outside this delta, for the backlog: `_join` (`tools/atrio_guard.py:708-711`) reads a drive-less `/tmp/x` in a Bash
   command as outside the repository, while Git Bash's `/tmp` is the user temp folder, so a root inside it is not
   checked; and `from_git_bash` reads `/x/...` as drive X for file tools, unconfirmed against how Claude Code's file
   tools resolve it.

**Resolved, each checked against 72f230e:** Must 1 (every drive-less form raises `PathError` naming `d:/folder/file`;
full drive paths and `/d/...` still read right; the new test fails 3 of 3 on the old code); Must 2 (with `TEMP`/`TMP`
on a real 8.3 folder the killed-holder test passes at the head and fails at 72f230e); Shoulds 3-4; Nice 5 (a real main
checkout, a fresh repository, a `--separate-git-dir` one accepted; a linked worktree refused); Nice 6. Copies
byte-identical. No personal data, machine path, secret, dependency or governing path.

**Evidence:** the brief's suite 256 passed, 2 skipped; `test_merge.py -k "killed or plain"` 6 passed;
`tools/test_git_env.py` 1 failed, 29 passed. Not checked: the full suite (timed out), a windows-latest run, a live check
of how file tools resolve `/d/...` and `/tmp/...`.
