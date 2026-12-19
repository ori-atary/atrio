---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-releasenote
head: 8ab1f7d85785ee0f594c1afef1ab9536d9a7b7e4
stage: 1
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261216-2-releasenote at 8ab1f7d8

Lane ReleaseNote of v2.7 (code class, text): `skills/atrio/RELEASE.md` only, `version: 2.7` and the Release 2.7
section. A fresh Sonnet reviewer checked every claim against main; the TL recorded it from the reviewer's own result.
Base 856f0fa.

Confirmed: the signature record named and described as it says (SIGNED, one headless session, one compaction, 25 of 25
to the key, Claude Code 2.1.346); the ignored-warning leg stated as not exercised, unproven live, unit tests only; the
suite's count at the last merge (5646 passed, 4 skipped, LedgerText at 5015adc); the token lines and the old keys;
the six gates and their hook entries; the standard's sections; `/atrio`'s cases, questions and outputs; `tools/` in no
release; the upgrade path; no machine path or personal data.

## Must fix
None.

## Should fix
1. "The limits", third bullet: "the gates have been seen to act in print-mode runs and in this repository's own role
   windows" is wider than `docs/gauge-failures.md` ("Seen live in this repository's role windows": not seen in a role
   window are a hold by gate 2 and a refusal by gate 4 or 5). Say which gates were seen where.
2. The guard line understates 2.7's guard changes (a command read as its shell reads it, refused if any reading
   refuses; per-role spawn lists; helper write refusals; messages only to the parent). One clause, for an adopter
   deciding whether to refresh the guard copy.

## Nice to have
3. "a seat's gate 1" and "print-mode runs" are not defined for an outsider; "the gauge's warning" is now the short-step
   line in the docs.
4. One line in "The limits" runs past 120 characters.
5. The upgrade's `git pull --tags` works once v2.7 is tagged (fine for a note ready for the tag).
