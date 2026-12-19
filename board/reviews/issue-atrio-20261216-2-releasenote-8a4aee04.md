---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-releasenote
head: 8a4aee0410d213d361fc6e1339ad758dce73c0f5
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261216-2-releasenote at 8a4aee04

The short delta check of the fix round over 8ab1f7d (record `...-releasenote-8ab1f7d8.md`). A fresh Sonnet reviewer
read the diff and every new word against main's docs; the TL recorded it from the reviewer's own result. The diff
touches only `skills/atrio/RELEASE.md` (+14/-7); no line is over 120 characters.

Met: the gates by place (gates 1, 3 and 6 seen in a role window; a hold by gate 2 and a refusal by gate 4 or 5 in print
mode only, as `docs/gauge-failures.md` says); the clause on 2.7's guard, each part in `docs/atrio-guard.md`; the
outsider glosses for print mode, gate 1 and the warning; the line length.

## Must fix
None.

## Should fix
1. The limits bullet glosses "the gauge's warning" but never uses the docs' name, "short-step line"; an outsider
   searching `docs/gauge-failures.md` will not find "warning" as the term. (After the tag, under the lean rule.)

## Nice to have
2. The gate 1 gloss comes in a sentence after the bullet first names gate 1.
3. The limits bullet does not repeat that gate 1's shell-commit part was not seen live in a role window (the earlier
   bullet already says the shell entry is needed).
