---
brief: atrio-20261219-1
branch: issue/atrio-20261219-1-pathsfix
head: 72f230e6d6e362545f02b32374b81ac6ae89fc6e
stage: 2
verdict: FAIL
must_fix: [1, 2]
ceo_only: []
---
# Review: issue/atrio-20261219-1-pathsfix at 72f230e6

One fresh Opus reviewer, given the branch, the head and the brief's findings 12, 13, 14, 20 and the Windows runner's
`test_merge` failure. It read the head and the merge base (3ca3358) from `git archive` exports under a scratch folder,
removed after.

**Stage 1:** the five fixes belong where they are, except finding 14's mapping (Must 1).

**Must fix**
1. The `/tmp` mapping makes the guard judge a different file from the one a file tool writes. `tools/atrio_paths.py:291-295`
   (and the copy in `skills/atrio/tools/`) maps `\tmp\...` to the system temp folder; Claude Code's file tools resolve
   it against the current drive (`path.resolve('/tmp/x')` from `D:\...` is `D:\tmp\x`). Input: a main checkout at
   `D:\tmp\<x>\proj`; `to_repo_relative(r'\tmp\<x>\proj\.claude\settings.json', 'D:/tmp/<x>/proj')` returns None
   ("outside") at the head, so the write of a governing file is allowed (`atrio_guard.py:1920`, `:2050`); at the base it
   raised `PathError`. `tools/test_atrio_paths.py:240-252` asserts the mapping. Fix: drop the mapping, keep the clearer
   refusal text (it names `d:/folder/file`), test the `PathError`.
2. The merge-test change does not fix the Windows failure. The cause is `_plain` in `tools/merge.py:1237-1239` (and
   its copy): its allowed set has no `~`, so an 8.3 path (`RUNNER~1`) is printed through `ascii()` with doubled
   backslashes. Reproduced with `TEMP`/`TMP` on a real 8.3 folder: the test fails at the head and the base. Fix: add `~`
   to `_plain`'s set in both copies; revert the test to `label["scratch"] in proc.stderr`.

**Should fix**
3. Two comments still say the root must hold a `.git` directory: `tools/atrio_paths.py:72-74` and
   `tools/atrio_guard.py:2155` (and their copies).
4. The relative `gitdir:` a real submodule writes has no passing test (`tools/test_atrio_paths.py:460-495` uses
   `--separate-git-dir`, an absolute pointer); the code accepts a real submodule. Add a `git submodule add` test.

**Nice**
5. The `gitdir:` target is checked only as a folder (`tools/atrio_paths.py:333`); also require `HEAD` in it, as git
   does. It cannot move the root, which comes from `CLAUDE_PROJECT_DIR`.
6. `memory_folder`'s docstring at `skills/atrio/atrio_startload.py:290` still names the home folder only.

**Answers:** finding 12 widens nothing (the root comes from `CLAUDE_PROJECT_DIR`; a linked worktree is still refused);
finding 13 is correct and tested both ways; finding 20 skips nothing that ran before; the copies are byte-identical; no
personal data, machine path, secret, new dependency or governing path.

**Evidence:** the brief's suite at the head 1641 passed, 2 skipped (the base 1631, the same 2 skips). Not checked: the
full suite, the signing conftest on Linux, a real windows-latest run.
