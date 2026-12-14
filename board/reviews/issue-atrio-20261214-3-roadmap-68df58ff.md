---
brief: atrio-20261214-3
branch: issue/atrio-20261214-3-roadmap
head: 68df58fff431e2f5994dd4c843b1c59bb54eab0f
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261214-3-roadmap at 68df58ff

- **Brief:** `atrio-20261214-3`, lane 3 (the `roadmap-page` skill). Class: standard.
- **Head read:** `68df58fff431e2f5994dd4c843b1c59bb54eab0f`, one commit on a27f17a.
- **Reviewer:** a fresh `atrio-reviewer` on Opus (the worker is Sonnet), 2026-12-14.
- **Verdict: PASS-WITH-MINORS.** Stage 1 passes: it serves the outcome, has the right class, adds no dependency and
  touches no governing path. `SKILL.md` keeps inside the allowed text. No Must-fix.

## Should fix (folded)
1. `scripts/fill.py:41`: only `</` is escaped. A plan text holding `<!--<script>` changes how the browser reads the
   data block: `check.py` said OK and the page showed only a parse error. Fix: escape every `<` as `<`, and have
   the check refuse `<!--` in the data block.
2. `scripts/check.py:85-87`: the network check passed an unquoted `script src=https://...`, an `img srcset`, an
   `object data` and a `meta http-equiv=refresh` with `url=`. Fix: an optional quote; `srcset`, `data`, `poster` and
   `action`; and `url=`.

## Nice to have (filed in the lane file, not folded: `-1/cto/5`)
3. `assets/roadmap.html:303-304, 376-386, 554-670`: about 130 lines of an unused editing mode.
4. `assets/roadmap.html:508`: the spend ceiling shares the amber dashed style of "Your step, any time in this
   window".
5. `check.py:141-142, 200, 120`: a non-object `today` item or lane, or a numeric title, crashes the check with a
   traceback.

## Evidence
- **The scan** for the CEO's other projects (names and domains, case-insensitive, never written in the repository):
  0 hits in the diff against a27f17a, the commit message, the branch name and the file names. No machine paths or
  personal data. The examples (a bird-count app and a fair site) read as invented.
- **The page from this repository's board:**
  - `ROADMAP CHECK: OK`; rendered in Edge headless with the network blocked, and the page made no request;
  - it shows the hours axis, the "Only you can do" lane, milestones, the "What each stop means" table, and spend in
    tokens with the granted rows apart from the striped forecast;
  - `git_hours.py` gives 45.2 h in 7 runs.
- **Negative tests:** the check fails a quoted remote font stylesheet, a protocol-relative script, a CSS remote
  `url()`, a stage past `axis.max`, an empty unit, a forecast with `spent`, and a duplicate id.
- **Tests:**
  - the skill: `62 passed`;
  - the name, real-files and governing tests: `459 passed`.

## Not checked
- The original Node scripts.
- The dark theme and narrow screens.
- The examples in a browser.
