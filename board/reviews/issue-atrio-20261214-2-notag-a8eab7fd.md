---
brief: atrio-20261214-2
branch: issue/atrio-20261214-2-notag
head: a8eab7fd2b0207beac883c0cf809f3b4c04dcccf
stage: 2
verdict: PASS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261214-2-notag at a8eab7fd

- **Brief:** `atrio-20261214-2`, the follow-up the CTO ruled in `-2/cto/5`. Class: fast.
- **Head read:** `a8eab7fd2b0207beac883c0cf809f3b4c04dcccf`, one commit on lane 2's head `ebf8d16c`.
- **Reviewer:** a fresh `atrio-reviewer` on Opus (the worker is Sonnet), 2026-12-14.
- **Verdict: PASS.** No findings. No new option, dependency, machine path or governing path.

## What it does
- With no `vX.Y` tag, the default install prints "No release is tagged yet, so this installs from this checkout."
  and installs as `--from-checkout` does.
- `--release` with a missing tag still refuses, and a tagged repository is unchanged.

## Evidence (a scratch clone with no tags, `--config-dir` a scratch folder, the program check stubbed)
- **No tag:** the notice, links into the clone, exit 0.
- **Tagged `v2.3` in the clone:** the links are remade into the release folder, with no notice, exit 0.
- **`--release v9.9`:** refused, nothing created, exit 1.
- **Tests:** with the change undone, the no-tag test fails. `tools/test_install.py` with the name and governing tests
  gave `545 passed`.

## Not checked
- The full suite.
- Linux and macOS.
- A download without git, which still refuses as before (outside this brief).
