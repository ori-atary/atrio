---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-gate1bash
head: 78d66d1ae28b0f68e5ba7e3db1d6a76e3185c0bb
stage: 2
verdict: FAIL
must_fix: ["M1: a shell commit that carries the state file together with a decision still blocks the turn (shell_record, roleopt_gauge.py:1277-1279)"]
---
# Review: issue/atrio-20261216-2-gate1bash at 78d66d1a

Lane Gate1Bash of v2.7 (`/cto/82` i, `/cto/83`, `/cto/84`), gate logic: gate 1 counts a decision committed in a Bash
or PowerShell call. A fresh Opus reviewer read the head in an export (base f074468).

**Stage 1 (value and placement): pass.** The design the rulings and the consult's forward line ask for, in the gate
that owns it. Requirements 2, 3, 5 and 6 hold as built: nothing reads the call's input or response; every git call
goes through the gauge's helper with a 3 s timeout; every git fault gives no record and no raise; a shell call is
never refused; a role without a state file gets no git work; no governing or CEO-gated path changes.

## Must fix
- **M1** (`skills/compaction-roleopt/roleopt_gauge.py:1277-1279`, `shell_record`): the role writes a decision, then its
  state file, then commits both in one shell call. The commit is newer than the state file's write, the state file is
  dropped from the commit's paths, the decision path matches, and the turn is blocked. Reproduced at this head. The
  gate's own advice leads into it. Fix: walk the commits newest first and stop with no record at the first commit
  whose paths include the state file. Tests: decision and state committed together, no block; a decision committed
  after a state-only commit still counts.

## Should fix
- **S1** (`roleopt_gauge.py:1196-1207`, `shell_start`): the snapshot store is bounded by age (6 h), not by count: 300
  snapshots with no post-tool hook kept all 300 (26 KB, rewritten on every hook). Keep the newest N.
- **S2** (`docs/gauge-failures.md:193`, `:202`): gate 1's row omits a shell commit; "the hook entries" says two
  PreToolUse entries. Docs-class: fix in the lane, saying a project keeps today's gate 1 until it has the shell entry.
- **S3** (`skills/compaction-roleopt/SKILL.md:106` against `roleopt_gauge.py:2557`): the skill's text says `hooks`
  lists seven entries and exits 0; a project set up from it now gets exit 1, "1 entry to fix", machine-wide through
  the link to the main checkout. A known transition: the CEO's change must land before the next setup or the tag, or
  the expected failure is recorded.

## Nice
- N1 (`roleopt_gauge.py:40-41`): the module docstring's gate 1 list omits a shell commit.
- N2 (`roleopt_gauge.py:1211`): outside a git repository each shell call still runs one failing `rev-parse`; a cheap
  `.git` check upward from the root avoids it.
- N3: misses beyond the named limit and known gaps (never another role's commit counted): a commit in a background
  shell call, in another worktree or by `git -C`, a commit followed by a branch switch back in the same call, a
  snapshot lost when the state lock is busy. One line in the named-limit comment covers them. The overlap here is
  wide (all three seats share `docs/**`; the CTO and the TL share `board/briefs/**`): within `/cto/83`'s cost, worth
  watching in the event logs.
- A rebase or `pull --rebase` of committed work does not block (the rebase rewrites the state file).

## Evidence
- Targeted run at the head: 673 passed, 20 skipped.
- The reviewer's own tests: the joint commit blocks (M1); 300 snapshots kept (S1); a rebase of own work passes.
- Not checked: live behaviour (PostToolUse on a failing shell call; `tool_use_id` in PowerShell's hooks): the TL's run.
