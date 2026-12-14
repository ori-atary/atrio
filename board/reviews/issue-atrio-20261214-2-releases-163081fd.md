---
brief: atrio-20261214-2
branch: issue/atrio-20261214-2-releases
head: 163081fdd580889de1821acb622c14b53ef9e018
stage: 2
verdict: FAIL
must_fix: [1]
ceo_only: []
---
# Review: issue/atrio-20261214-2-releases at 163081fd

- **Brief:** `atrio-20261214-2`, lane 2 (numbered releases). Class: standard.
- **Head read:** `163081fdd580889de1821acb622c14b53ef9e018`, base a27f17a.
- **Reviewer:** a fresh `atrio-reviewer` on Opus (the worker is Sonnet), 2026-12-14.
- **Verdict: FAIL.** Stage 1 passes: the lane's own files only, no governing path, nothing private, no dependency.

## Must fix
1. `install.py:336-340`, with `:477`. In release mode the "inside this checkout, never moved" check looks inside the
   release folder, not the checkout.
   - **Reproduced:** with the config's `skills` folder linked to a clone's `skills`, the default release run with
     `--replace` moved the clone's real `skills/atrio` and `skills/compaction-roleopt` folders into the config's
     backup, then linked them to the release. `--from-checkout --replace` refuses that case.
   - **Fix:** treat a real folder inside any of `also_ours` as in-checkout, and run the existing test
     (`tools/test_install.py:234`) in release mode too.

## Nice to have
- **`docs/releases.md:93`:** the quoted `remake` text differs from the real output. Folded, since it is almost free.
- **`docs/releases.md:99-101`, the way back:** it does not say to close and reopen windows (folded). A skill in the
  release but not on `main` stays linked into the release (filed).
- **`CLAUDE.md`:** its install line becomes untrue once the link moves (filed, for the CEO's text).
- **The item-66 gate is policy only:** once `v2.3` is tagged, a plain installer run in the main checkout moves the
  link (filed, for the CTO: tag only after item 66).

## Evidence (a scratch clone; `--config-dir` always a scratch folder)
- **Default install:** release v2.3, links into the release folder, and a marker with the commit and tree.
- **The newest tag:** chosen numerically (v2.10 over v2.3), and refused when it disagrees with `RELEASE.md`.
- **Moving between modes:** to `--from-checkout` and back to `--release` both remake the links without `--replace`.
- **A moved tag on an installed config:** refused.
- **Conflicts:** reported. With `--replace`, they are backed up and relinked; a foreign target is untouched.
- **`--uninstall`:** keeps foreign folders, releases and the profile.
- **The way back:** it restores today's links.
- **Tests:**
  - `tools/test_install.py`: `90 passed`;
  - the name and governing tests: `56 passed`.

## Not checked
- Moving between two valid releases (it rests on the suite's tests).
- `install.ps1`.
- A window loading skills from a release folder.
- Linux and macOS.
