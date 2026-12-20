---
brief: atrio-20261219-1
branch: issue/atrio-20261219-1-plugin
head: a787ec9cb4b118bf1eab898244475e0f2eb364d3
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261219-1-plugin at a787ec9c

The fresh Opus review of atrio PR 6 ("Plugins for Claude Code and Codex, built at release time"; branch
`duet/plugin-prototype`, whose head opened this lane), under the CEO's PR 6 go in
`board/decisions/2026-12-21-duet-report-choices.md`. About 102k tokens.

**Verdict: PASS-WITH-MINORS. Must fix: none.** Value and placement pass: a release-time build in `tools/`, run by hand
at a tag; only the plugin sources are tracked; `install.py`, the guard and the merge tool are untouched; neither plugin
ships hooks, so nothing runs at install or session time; for an installer user the only code change, `origin()` in
`skills/atrio/atrio_adopt.py` lines 251-258, finds no plugin manifest and changes nothing.

**Should fix (taken into one fix round on this branch):**
1. `tools/build_plugin.py` lines 117-123: `build()` removes `<out>/<harness>` before copying; `--out plugins` from the
   repository root deleted the tracked plugin sources (reproduced on a scratch copy).
2. `tools/build_plugin.py` line 95 and its test require both tracked `plugin.json` files to carry `RELEASE.md`'s version,
   but `docs/releases.md` step 2 does not say to bump them: the next cut fails the suite.
3. `skills/compaction-roleopt/SKILL.md` lines 49-50 (CEO-gated) decide "plugin install" by what the folder is not,
   which also matches an installer release folder and a source checkout; use the positive form of
   `skills/atrio/SKILL.md` line 196.

**Nice to have:** 4. `atrio_adopt.py` line 258 records `git rev-parse HEAD` from the plugin cache (an unrelated repo
possible): record none (taken into the round). 5. `tools/plugin_check.py`: the scratch folder `base` is never removed,
and the docstring omits the home-folder check folder. 6. `test_roleopt_stable_copy.py` lines 37-43 show only exit 0.

**Gated files at this head:** `skills/atrio/SKILL.md` 41636d4 (+16/-5), `skills/compaction-roleopt/SKILL.md` 083689c
(+9/-2), `.github/workflows/check.yml` a787ec9 (+36/-2: macOS in the suite, a `plugins` job on three systems with
claude-code 2.1.353 and codex 0.179.0 pinned; `contents: read`, no secrets). Each is a one-file commit.

**Checks run (exported copy):** the build, adopt, stable-copy, templates, manual numbers, profile contract, name check,
install and startload tests: 371 passed, 1 skipped, 1 failed only for want of a git checkout (its code run against the
head's file list: 0 violations); `build_plugin.py --check` passes. Allowed text, hygiene and `NOTICE` hold. Not checked:
anything that starts `claude` or `codex` (the PR's green `plugins` job covers it).
