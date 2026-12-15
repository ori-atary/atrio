---
brief: atrio-20261214-11
branch: issue/atrio-20261214-11-templates
head: 7d7d6a10d15b5d190ee915038fc99d89e9ca38ba
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261214-11-templates at 7d7d6a10

- **Brief:** `atrio-20261214-11`, lane T. Class: standard. `SKILL.md` is CEO-gated; it last changed at 0168c392.
- **Head read:** `7d7d6a10d15b5d190ee915038fc99d89e9ca38ba`. A delta from 22393242
  (`issue-atrio-20261214-11-templates-22393242.md`) in two commits: 0168c39 and 7d7d6a1.
- **Reviewer:** a fresh `atrio-reviewer` on Opus, 2026-12-15.
- **Verdict: PASS-WITH-MINORS.**

## What this change does
In mode A:
- the profile is written before the steps that draft from it;
- missing role skills, and the worker and reviewer definitions, are written;
- the brief, lane-file and consult rows list what `--record` needs to recognise each form.
In the forms and the tool:
- every placeholder in the forms is two words or more;
- the seats check matches git;
- `RELEASE.md` says what happens to `.gitignore`.

## The folds
All six are done (`SKILL.md:107-149`, `RELEASE.md:67-70`, `atrio_adopt.py:308`). No stale `7.x` reference remains.

## Must fix
None.

## Should fix
1. **`SKILL.md:115`:** the brief row leaves out the budget, so a brief built from the row alone fails `--record`.
   **Folded.**
2. **`docs/adopting-existing-roles.md:87-101`:** still lists the old step order. For the Architect, as a doc this
   merge makes untrue.

## Nice to have
- **`atrio_adopt.py:308`:** its comment says the opposite of what git does with a leading space. **Folded.**
- **`atrio_adopt.py:308`:** `rstrip()` also strips a trailing tab, and git does not. **Folded** (`rstrip(" ")`).
- **`SKILL.md:114-125`:** the parts added to a legacy record must stand above its first `##` heading. **Folded**, in a
  sentence.

## Evidence
- **N3 probes,** with the record lane's check at 2eaf133c: a legacy brief, lane plan and consult, built only from the
  rows, are each recognised and hold. Removing any one listed item fails each time: 15, 3 and 8 cases.
- **Placeholders:** 89 left in, one at a time across the four forms. All fail, except the code-span `<the id>`, a
  known limit of the check.
- **The adopt mutations are caught.**

## Tests
The five named files, with the overlay (S at e73d585, the record lane at 2eaf133c): `626 passed`, none skipped.

## Not checked
- The full suite.
- A live run.
- A real symlink.
