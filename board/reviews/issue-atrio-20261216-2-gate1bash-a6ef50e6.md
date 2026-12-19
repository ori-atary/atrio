---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-gate1bash
head: a6ef50e6bc378846eaca96ba546e756d20ba8f83
stage: 2
verdict: PASS
must_fix: []
ceo_only: ["skills/compaction-roleopt/SKILL.md needs the CEO's go at this head (CEO-gated): lines 46, 57-58 and 107, eight hook entries and the Bash|PowerShell entry (/cto/85)"]
---
# Review: issue/atrio-20261216-2-gate1bash at a6ef50e6

Lane Gate1Bash of v2.7, gate logic: the delta review of fix round 1 on 78d66d1 (record `...-gate1bash-78d66d1a.md`,
FAIL on M1), with the SKILL.md change `/cto/85` put on this branch. A fresh Opus reviewer read `git diff 78d66d1
a6ef50e` and the code around it.

**Stage 1: pass.** Each fix is the one the previous review asked for, in the gate that owns it; no governing path; the
commit messages hold nothing personal and no machine path.

## Previous findings
- **M1, resolved:** `if srel in lines[1:]: return None` (`skills/compaction-roleopt/roleopt_gauge.py:1296`), before
  the window check and after `--no-merges`; tests at `test_roleopt_gate1_shell.py:214` (joint commit) and `:235` (a
  decision after a state-only commit). A record already kept stays: a decision written with the Write tool is still
  guarded by the state file's write time.
- **S1, resolved:** `SHELL_KEEP_N = 32` (`:281`), pruned after the age filter (`:1222-1223`); tested (`:249`).
- **S2, resolved:** `docs/gauge-failures.md:193` and `:202-204` match `HOOK_ENTRIES` (`roleopt_gauge.py:2580-2583`).
- **S3, resolved, the text true:** SKILL.md lines 46 ("Add eight hook entries"), 57 (the Read entry ends with ";"),
  58 (the `Bash|PowerShell` entry, "These tools only, never `*`."), 107 ("it lists the eight entries"). These match
  the eight entries in `HOOK_ENTRIES`; the test requires exactly 8 (`test_roleopt_gates_phase2.py:679`, `:725-727`);
  nothing else in `skills/` or `docs/` still says seven entries or two PreToolUse entries.
- **N1-N3, done** (`roleopt_gauge.py:40-42`, `:1186`, `:1182-1184`).

## No regression
Commits only; never the call's command or response; attribution by HEAD range, non-merge, committer time in the
window, this seat's write list (any path with no guard config); a state-only commit never counts; faults fail open;
a shell call is never refused; no git work for a role without a state file or outside a repository.

## Evidence
- Targeted run on the head: 677 passed, 20 skipped.
- The reviewer's five own tests (not in the repository): 5 passed at a6ef50e; against 78d66d1, 2 failed (the joint
  commit cases), 3 passed.
- Not checked: live behaviour (PostToolUse on a failing shell call; `tool_use_id` in PowerShell's hooks; a project set
  up from the new text running `hooks`): the TL's signing run.

Must fix: none. Should fix: none. Nice: none.
