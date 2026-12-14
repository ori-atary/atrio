---
brief: atrio-20261214-1
branch: issue/atrio-20261214-1-config
head: eba57d942510bcaa96a48f5a5174754ab5cc87d2
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261214-1-config at eba57d94

- **Brief:** `atrio-20261214-1`, lane 1a (the setup check rebuilt; the merge tool's three config keys). Class:
  high-assurance.
- **Head read:** `eba57d942510bcaa96a48f5a5174754ab5cc87d2`, two commits on a27f17a. It merges cleanly onto today's
  `main`.
- **Reviewer:** a fresh `atrio-reviewer` on Fable (the worker is Opus), 2026-12-14.
- **Verdict: PASS-WITH-MINORS.** Stage 1 passes, within `/cto/2`, with no governing path, private data or
  dependency. No Must-fix.

## Should fix (folded)
1. `tools/atrio_guard.py:1112-1115`, `:73`: a sub-agent type the config does not name can `git push` to the records
   branch (seen with the copy run as the hook). Fix: add the records branch to that type's push targets, as the
   integration branch is added, with a test.
2. `tools/merge.py:1359-1374`, `local_integration_branch`: its two refusals have no test. A mutant returning `main`
   on an unreadable config survived. Fix: two tests.
3. `tools/merge.py:1257`, `_own_check`: the project's check inherits the tool's standard input. A check that reads
   input holds the run lock, and `["{python}"]` starts a bare interpreter. Fix: `stdin=subprocess.DEVNULL`.

## Nice to have
- `tools/atrio_check.py:171`: a quoted `hooks` key in another skill or agent is not seen. Fix: allow a quote. Folded,
  since it is almost free.
- `docs/atrio-check.md:21`: "`--print-hooks` exits 0 always" is untrue on an unreadable config (exit 2). Folded.
- `tools/merge.py:1309`, `:638`: an adopter's merge commit says "Merged by tools/merge.py", and before arming every
  adopter merge is refused naming `tools/atrio_guard.py`. Filed.

## Evidence (the reviewer's own fixtures; the tool as a subprocess)
- **This repository's shape is unchanged,** the head against a27f17a:
  - the same exit codes and stderr for no verdict;
  - the same merge commit sha for a plain merge;
  - docs-only and board-only re-merge identical;
  - the guard probe's 22 calls byte-identical.
- **An adopter** (integration branch `trunk`, an orphan records branch in its own worktree, its own check):
  - **Refused (exit 2):** no verdict; a verdict on the wrong branch or folder; a check that exits 1; a verdict
    withdrawn while the check runs (the re-read catches it).
  - **Merged (exit 0):** with a `Records:` line, and with an unrelated record added while the check runs.
  - **Waivers:** a waiver lets a FAIL merge.
  - **A board move during its own check:** exit 3, then the re-run merges.
- **Bad config fails closed:** about 25 malformed `records`, `required_check` and branch cases each exit 2, and
  origin is unchanged.
- **The setup check:**
  - **The gate:** `--before-arming` opens (exit 0) only before arming.
  - **Refused (exit 1):** a one-character change of a hook, an extra hook in another skill or agent, a second
    PreToolUse entry, `disableAllHooks`, and the records branch missing from `no_push_to`.
  - **Nothing rewritten:** the project's bytes are unchanged.
- **Tests:**
  - the check, config, guard, paths and governing tests: `1889 passed`;
  - `tools/test_merge.py`: `290 passed, 3 skipped`;
  - `-m real_checkout`: `27 passed`.
- **Mutations:** 22 of 23 killed. The survivor is Should-fix 2.

## Not checked
- The full suite and any live run (the TL's).
- `/cto/3`'s one-push window.
- A network remote, and other platforms.
- What the harness does with a quoted `hooks` key.

## For the docs (the Architect's)
`docs/merge-tool.md` lines 3, 8, 98, 108-129, 136-161, 191, 211-255, 222, 236, 239, 343, 371, 439-464, 486 and
500-501, and `/cto/3`'s two limits (also in `docs/facts.md`).
