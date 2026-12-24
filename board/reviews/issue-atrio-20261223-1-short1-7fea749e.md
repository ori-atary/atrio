---
brief: atrio-20261223-1
branch: issue/atrio-20261223-1-short1
head: 7fea749ecabe2ce3774115037bbf749b19b5a4a2
stage: 2
verdict: FAIL
must_fix: [1]
ceo_only: []
---
**Verdict: FAIL** (1 must-fix, opened by the mend; the fix is small). Head read: `7fea749ecabe2ce3774115037bbf749b19b5a4a2`, also the head of the pushed branch.

**What this change does:** `spend` says in text and `--json` what its total leaves out. `--also-config-dir DIR` adds a whole other config folder and `--also-folder DIR` adds one project's transcript folder, each as a line "also N" and in the total.

**Stage 1:** passes: wanted, in the right place, no bigger than asked, class right.

**Must fix**
1. **`--also-folder` accepts a session's `subagents` folder and counts its messages twice** (`tools/atrio_spend.py:784`, with `:190` and `:236`).
   - Reproduction, `<scratchpad>/rshort1b/dbl.py`: the true total is 50.0M. With `--also-folder <project folder>/<session>/subagents` it prints 90.0M, exit 0. A run's folder plus its own `subagents` gives 73.0M instead of 64.0M, in either order.
   - Cause: `:236` compares folders, not files. The same file is then read twice under one path string, so `:190` takes the second read for the owner's. With forward slashes on Windows the total is right, so the result depends on how the path is typed.
   - It breaks "a message counts once, over all folders read" and the docstring at `:39`. The input is a mistake, but every other wrong folder I tried is refused; this one gives an untrue total silently.
   - Smallest fix: skip a file already read (by real path) in `_scan_into`, or refuse a folder named `subagents`; add a test.

**The earlier findings**
- **1, untrue statement: mended at the root.** Text, JSON and docstring now put signing runs under "another directory", which matches `sign_fixture.py` (`plan()` sets no config folder). The first commit's message still has the old claim; the second corrects it.
- **2, a signing run could not be counted: mended.** It now counts from the user's own config folder. The mend opened must-fix 1.
- **Its three nice-to-haves: mended.** The words change with the option, a linked `projects` is refused, and the state-file filter has a test.

**Nice to have**
- `:775`: with `--config-dir X` while `CLAUDE_CONFIG_DIR` is Y, `--also-config-dir Y` is accepted and adds every project under Y. Guard the variable's folder too.
- `:379`: no test covers the line that explains "also N"; removing it leaves all 47 tests green.

**The request, line by line**
- Output says plainly what is missing, with and without the option: **met**.
- Both kinds of folder can be named, each with its own line and in the total: **met** (two signing runs and a container-style folder together; a worktree's folder).
- Numbers without the option unchanged: **met**. Base and head match on `spend`, `agents` and `measures`, plus 150 random projects.
- A message counts once over all folders: **not met** (must-fix 1). It holds for proper transcript folders: 120 orders of five options gave one total, and 150 random cases matched a separate count.
- One odd record never stops a run: **met**. No session id, prompt or path in the text view: **met**. Standard library only: **met**.
- No private text or governing path in the diff. No docs page that names the tool is made untrue.

**The corrected request's premises:** the signing part is true by the code. The container part is supported only by a lane note (`board/briefs/atrio-20261222-6/lanes.md:373`).

**Tests**
- `test_atrio_spend.py` 47 passed; `test_git_env.py` 74 passed; `test_docs_release_true.py` 3 passed.
- Change undone in a copy: 11 failed, 36 passed. Of 12 single faults, 9 were caught. Of the 3 missed, one is the "also N" line above; the other two change no total.

**Assumed:** the lab runs' config folder is as the lane note says.

**Not checked:** the full suite; Linux and macOS; the options on real transcripts; whether the 498.6M against 537M gap now closes.
