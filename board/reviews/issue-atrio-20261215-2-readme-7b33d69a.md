---
brief: atrio-20261215-2
branch: issue/atrio-20261215-2-readme
head: 7b33d69a0fbf44893578195d49603bfc9116b048
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261215-2-readme at 7b33d69a

- **Brief:** `atrio-20261215-2`, lane R. Class: standard. The README merges only on the CEO's go (the brief, item 7),
  although the config classes it as docs.
- **Head read:** `7b33d69a0fbf44893578195d49603bfc9116b048`.
- **Reviewer:** a fresh `atrio-reviewer` on Opus (the worker is Sonnet), 2026-12-15.
- **Verdict: PASS-WITH-MINORS.** No Must-fix, no Should-fix, one Nice-to-have, and rows for the CEO.

## What this change does
- It moves the long README to `docs/vision.md`, with only the three allowed edits.
- The CEO's draft becomes `README.md`. It differs from `ceo-draft.md` in two places only: the logo path, and `tree/`
  for the `board/` folder link.
- It re-points six files that referred to the old README, and adds the lane report
  (`board/briefs/atrio-20261215-2/lane-r-report.md`, on the branch).

**Stage 1:** pass. The change is what the brief asks and nothing more. No wording correction is applied, because the
CEO chooses among the report's options.

## Rows for the CEO (wording; none is a Must-fix)
- **New, README L80-81, "Rules held by mechanisms, not only prompts":** overclaims for an adopting project. Sources:
  - `docs/facts.md` L101-104: no real project has adopted the guards yet;
  - `skills/atrio/SKILL.md` §4: a project's own hook fails the arming gate.
  Option A: "...where `/atrio` can arm them". Option B: a limitation bullet saying where the guards are armed today.
- **New, README L181, the "Details" line:** it links only `vision.md#known-limitations`. Smallest fix: one more link
  to `docs/facts.md#limitations`, the current list (no CI, no spend gate, the permission-mode rule).
- **Weight added to C5:** the README contradicts itself. L55 gives priorities to the CTO and L72 to the CEO; STANDARD
  L74 agrees with L55.
- **Disagrees with C10:** the claim is true. `LOCAL.example.md` L55-61 holds the launch line as placeholders. The
  reviewer recommends leaving it.
- **Minor, L129, the work-flow alt text:** it stops at the CTO's acceptance. The picture and STANDARD L188 add the
  CEO's at milestones. True as far as it goes.
- **Agrees** with C1 to C4, C6 to C9, C11 and C12. The badge (v2.5) matches the standard's first line on `origin/main`.

## Must fix
None.

## Should fix
None.

## Nice to have
1. `docs/INDEX.md` L50 labels `vision.md` "**The CEO's text:**" in the bold form used for a ruled no-edit rule, and no
   ruling covers `vision.md` yet (`docs/architecture.md` L61 names only `README.md` and `docs/diagrams/`). Smallest
   fix: plainer wording, or a ruling from the CTO.

## Evidence
- **`docs/vision.md`:** `git diff -M a289abd bea7cff`: 23 lines added, 21 removed. They are the note and its blank line,
  15 relative-link lines and 6 `<picture>` lines, all re-pointed. The anchors and the logo and badge block are
  unchanged, apart from the two relative badge links.
- **Pointers:** every tracked file outside `board/`, `docs/consults/` and the two READMEs was searched. Each hit is
  re-pointed or still right. `CLAUDE.md` L6 is the CTO's to raise (CEO-gated).
- **Merging onto main:** `git merge-tree` onto `origin/main` is clean. The four docs files main changed meanwhile
  read correctly merged.
- **Logo:** byte-equal to the brief's file (blob `2b154a6`), on GitHub too; no metadata chunks.
- **Pictures:** each `<picture>` has `-dark` in `srcset` and `-light` in `src` of the same diagram. All six SVGs
  return 200 as `image/svg+xml`.
- **Links:** sampled absolute links return 200. `blob/main/docs/vision.md` returns 404 until the merge, as the report
  says. The website's docs page lists repository docs by name.

## Tests
- `tools/rename`: 333 passed; `test_real_files.py`: 9 passed.
- On the merged tree, `tools/rename` plus `skills/atrio/test_atrio_templates.py`: 355 passed.
- The worker's full suite at `ef131ea`: `2987 passed, 3 skipped`.

## Not checked
- Dark mode in a real browser.
- The SVGs' own text against the claims.
- How the website's build treats `vision.md`'s relative links.
