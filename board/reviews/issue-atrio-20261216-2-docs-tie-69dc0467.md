---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-docs-tie
head: 69dc0467aab7a33755cf1a6552b08e44ac3dce59
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261216-2-docs-tie at 69dc0467

Lane Docs-Text of v2.7, its code branch, standard class: the manual's tie test (scope `/cto/74` item 2), and should-fix
1 and nice 2 of record `issue-atrio-20261216-2-docs-88a5c6ef`. A fresh Opus reviewer; the TL recorded it from the
reviewer's own result. Merge base `6f734a4`.

## Stage 1: value and placement
Pass. Three items and nothing else, in the right class. One placement point (nice 1).

## Must fix
None.

## Should fix
1. **Seven numbers and one version in the manual stay untied** although the standard states each: `docs/manual.md:4`
   "It describes v2.7" (STANDARD:1); `:28` "1,000,000-token window" (STANDARD:449); `:28` "200,000-token window cannot
   hold a role" (to assert below `gauge.FLOOR_SETTING`); `:169` "1.5 times" (STANDARD:600); `:170` "by at most half"
   (STANDARD:603); `:175` "about 60 lines" (STANDARD:667); `:206` "55 minutes" (STANDARD:539). Each mutated in its
   source, all 22 tests still pass. Smallest fix: one parametrized test of (pattern read from STANDARD, phrase in the
   manual) pairs, plus the assert on 200,000; about 20 lines.

## Nice to have
1. `skills/compaction-roleopt/test_manual_numbers.py:21-24,45-49` imports `install` and reads `docs/` at load, but a
   release installs `skills/` only (`install.py:594`): in an installed copy the test errors at collection (the same
   pattern exists at `skills/atrio/test_atrio_templates.py:701-703`). Skip when `ROOT/install.py` is absent, as
   `test_atrio_templates.py:181` does, or move it to `tools/`.
2. Zone spellings still silent: `(local, UTC)`, `(local UTC)`, `local , UTC`, `local - UTC`; `local, CET` (no CET, EET
   or WET in `ZONE_WORD`, `tools/atrio_check.py:1222`, older than this change). Rare.
3. `tools/atrio_check.py:37` (and its copy): past the docstring's wrap width; "(a WARN line, ..., never a failure)" now
   follows the exception and reads as describing it; "other text after the date ... is a STALE line" is not quite
   true (`08:30 local, after review` is accepted). Reorder and wrap.

## Not checked
The full suite; the `--autocompact` flag against an installed Claude Code (a live start); numbers in `docs/facts.md`
with no source in code.

## Evidence
- Targeted at the head, in an export: `test_manual_numbers.py` and `test_atrio_check_board.py` 166 passed;
  `tools/test_atrio_check.py` and `tools/test_skill_copy.py` 169 passed. The two `atrio_check.py` copies byte-identical.
- Mutations: GAP_DEFAULT, M_TOKENS, RESERVE_TOKENS, S_TOKENS 9 failed each; BOOT_TOKENS 5; each line of `place_lines`
  3; STANDARD's 400,000 6; MIN_CLAUDE 4; MIN_PYTHON 2; each SKILL budget 1; the launch line 1; the manual's stated
  figures 1 each; facts' boot 123,000 1; the seven of should-fix 1: 22 passed each.
- The zone fix: without the `time` skip, the two `local time UTC` cases fail (2 failed, 32 passed).
- Code class only; no governing or CEO-gated path; ASCII; no machine path, personal data or secret; no new dependency.

**Verdict:** PASS-WITH-MINORS, at `69dc0467aab7a33755cf1a6552b08e44ac3dce59`.
