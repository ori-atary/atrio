---
brief: atrio-20261214-2
branch: issue/atrio-20261214-2-releases
head: ebf8d16c18f142d0280ced9d1ba75635a2211132
stage: 2
verdict: PASS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261214-2-releases at ebf8d16c

- **Brief:** `atrio-20261214-2`, lane 2. Class: standard.
- **Head read:** `ebf8d16c18f142d0280ced9d1ba75635a2211132`, one fold commit on `163081fd` (its review: FAIL,
  `issue-atrio-20261214-2-releases-163081fd.md`).
- **Reviewer:** a fresh `atrio-reviewer` on Opus (the worker is Sonnet), 2026-12-14, on the fold delta.
- **Verdict: PASS.** No findings.

## Must-fix 1 of 163081fd: resolved
- **The fix** (`install.py:340-341`): a real folder inside the checkout counts as in-checkout in release mode too.
  A checkout install is unchanged.
- **The original case, reproduced** (a scratch clone tagged `v2.3`, the config's `skills` linked to the clone's
  `skills`): the release install exits 1 with two "inside this checkout ... never moved" conflicts, with and without
  `--replace`. The clone's files hash the same before and after, and no release or profile folder is made.
- **The new test catches the regression:** with the fix removed, both cases fail (`2 failed, 90 passed`).
- **A real foreign folder is unchanged:** without `--replace` it is refused; with `--replace` it is backed up intact
  and both skills are linked to the release.
- **The two docs lines:** they match the installer's text.

## Tests
- `tools/test_install.py`: `92 passed`.
- The name and governing tests: `450 passed`.

## For the record
- The reviewer's first two installer runs went through the real command line, whose prerequisite check starts the
  Claude Code program for its version only, with no session. The runs after that stubbed the check.

## Not checked
- `skills` linked into an earlier release's folder.
- `install.ps1`.
- A window loading skills from a release folder.
- Linux and macOS.
