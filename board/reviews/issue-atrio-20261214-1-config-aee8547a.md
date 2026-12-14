---
brief: atrio-20261214-1
branch: issue/atrio-20261214-1-config
head: aee8547aa0c617b60bbb162b909694f1155b8980
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261214-1-config at aee8547a

- **Brief:** `atrio-20261214-1`, lane 1a. Class: high-assurance.
- **Head read:** `aee8547aa0c617b60bbb162b909694f1155b8980`, one fold commit on `eba57d94` (its review:
  `issue-atrio-20261214-1-config-eba57d94.md`). It merges cleanly onto today's `main`.
- **Reviewer:** a fresh `atrio-reviewer` on Fable (the worker is Opus), 2026-12-14, on the fold delta.
- **Verdict: PASS-WITH-MINORS.** No Must-fix, no Should-fix. No governing path, dependency or private data.

## The five folded items: all resolved
1. **The guard:** an unnamed sub-agent type's push to the records branch is denied at the head (allowed at the base),
   run as the hook runs it on an adopter fixture; `issue/*` stays allowed. The new test fails at the base.
2. **`local_integration_branch`:** three mutants each fail one of the three new refusal tests.
3. **The project's own check:** with standard input held open, it returned in 0.2 s at the head and timed out at
   the base.
4. **The setup check:** a quoted `hooks` key is caught in an agent file and in a skill; the controls stay ok.
5. **The docs line:** `--print-hooks` exits 2 on an unreadable config and 0 on a readable one.

## This repository is unchanged
- 228 guard calls on the real `.claude/atrio.json` (6 agent types, both entries, 19 commands, pushes to `main` and
  `issue/*`) give byte-identical exit codes and output at the base and the head.
- The setup check's output on the real checkout is identical in all three modes.

## New (filed, not folded)
- **Nice to have, `tools/atrio_guard.py:1117-1121`:** the records lookup runs for every Bash call of an unnamed type.
  On an adopter whose `records` key is malformed, a read-only `ls` is now denied (fail-closed, with a clear reason).
  This cannot happen in this repository, and no test covers it.
- **For the docs (the Architect's):** `docs/atrio-guard.md:62-63` lacks the records branch in the unnamed type's
  rules.

## Tests
- The config, check, guard, paths and governing tests: `1896 passed`.
- Mutations: 9 of 9 killed.

## Not checked
- `tools/test_merge.py` and the full suite (the merge run).
- A live run.
- The harness and a quoted `hooks` key.
- Other platforms.
