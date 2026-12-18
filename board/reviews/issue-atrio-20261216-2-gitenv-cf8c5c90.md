---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-gitenv
head: cf8c5c9070047a11d5f96d7150fd740a445c1bcb
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261216-2-gitenv at cf8c5c90

Lane GitEnv of v2.7 (backlog item 120, scope `/cto/57` point 1), high-assurance on safety: one fresh Opus reviewer,
base e41ec8e. Recorded by the TL from the reviewer's own result.

**Verdict: PASS-WITH-MINORS.** No must-fix, one should-fix, one nice.

**What the change does.** `tools/atrio_paths.py` gets one shared way to run git (`GIT_DROPPED_ENV`, `git_env`,
`run_git`). Every existing git call in `tools/`, `skills/`, `install.py` and their tests goes through it. The merge
tool's `_DROPPED_ENV` is gone; it builds on the shared list. `install.py` and the roadmap page's `git_hours.py` run
on their own and each hold a copy, held equal to the home by `tools/test_git_env.py` (compared as parsed code).
`atrio_startload` used to drop every `GIT_*` variable and now drops only the shared list.

**Stage 1, value and placement: pass.**
- One rule is kept; `skills/atrio/tools/` stays byte-equal to `tools/`.
- Install and adoption: nothing breaks; the adopted unit stays four files.
- The guard imports `atrio_paths` on every tool call: the cost is one tuple and two function definitions;
  `subprocess` is imported inside `run_git`, so nothing new happens at import time.
- No governing path, no new dependency, no personal data or machine path.
- The dropped list is the 15 variables of `git rev-parse --local-env-vars` on git 2.51.1 plus `GIT_NAMESPACE`, in
  any letter case; nothing a caller sets on purpose is dropped (identity, `GIT_CONFIG_GLOBAL`,
  `GIT_CONFIG_NOSYSTEM`, `GIT_TERMINAL_PROMPT`, `GIT_SSH*`, `GIT_ASKPASS` and `GIT_CEILING_DIRECTORIES` stay).

**Should fix**
1. `tools/test_git_env.py:276`: the source scan reads only plain `=` assignments in a function, though its docstring
   (line 14) says it sees a command assigned in the same function. `cmd += ["git", ...]`, an annotated assignment
   and a module-level constant pass it. Failure: a later raw git call in one of these forms passes the scan, and an
   inherited `GIT_DIR` can again reach a fixture's `git init`. Fix: read `ast.AugAssign` and `ast.AnnAssign`, fall
   back to module-level assignments, add three samples. No current code uses these forms.

**Nice**
1. `skills/compaction-roleopt/test_roleopt_differential.py:21-25` imports `atrio_paths` from `../atrio/tools` at
   load; where `skills/atrio` is absent, collection stops with an `ImportError`. Fix: a guarded import that skips.

**Evidence the reviewer ran**
- Targeted at head (`test_git_env.py`, `test_atrio_paths.py`, `test_roadmap_page.py`): 301 passed.
- Injected fault: `git_env` made to keep every variable in all three copies: 9 failed, 20 passed in
  `test_git_env.py`; the decoy and contract tests fail as they should.
- An audit hook on `subprocess.Popen` with a marker `GIT_PREFIX` over 13 test targets: at head 1955 passed,
  4 skipped; 7,992 git starts seen, 1 leak (the test's own marked control). At base e41ec8e on two targets:
  728 starts, 728 leaks, so the method catches leaks.
- The scan probe: the three forms above return no hit; a tuple command, a shell string, an f-string and a fake
  `run_git` outside the helper are caught.

**Not checked:** the full suite (another run held the slot; the worker's full run gave 5226 passed, 4 skipped); git
started inside child Python processes; the rehearsal's WSL path; other git versions or platforms; a live hook run
(the TL ran the branch's guard on the real config by hand: 14 of 14 as expected).
