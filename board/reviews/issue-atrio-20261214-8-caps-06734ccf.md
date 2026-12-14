---
brief: atrio-20261214-8
branch: issue/atrio-20261214-8-caps
head: 06734ccfe74e1c0e5f10eee502ce96d6c3d7a5fb
stage: 2
verdict: FAIL
must_fix: [1]
ceo_only: []
---
# Review: issue/atrio-20261214-8-caps at 06734ccf

- **Brief:** `atrio-20261214-8`, lane W2. Class: standard. **The lane's second failed round** (STANDARD §6).
- **Head read:** `06734ccfe74e1c0e5f10eee502ce96d6c3d7a5fb`, one fold commit on `fba0fc53` (its review:
  `issue-atrio-20261214-8-caps-fba0fc53.md`).
- **Reviewer:** a fresh `atrio-reviewer` on Opus (the worker is Sonnet), 2026-12-14.
- **Verdict: FAIL**, on one Must-fix.

## The folded items
1. **`BOARD.md`:** resolved.
2. **The listing:** resolved (a real `icacls` deny gives one line and rc 0; it gave a traceback at fba0fc53). But
   "`run_caps` never raises" is not yet true; see Must-fix 1.
3. **Argument-taking sibling modes:** resolved. A `--record FILE` entry added in a scratch copy took 7 lines and
   nothing else.
4. **Line counting:** resolved.
5. **The docstring:** resolved.

## Must fix
1. **`tools/atrio_check.py:504-506`:** the print loop sits outside the `try`. A state file named with characters the
   console's code page cannot show, with stdout piped (as the Bash tool pipes it), raises `UnicodeEncodeError`:
   traceback, exit 1. That would crash every role's boot in such a project. Fix:
   `sys.stdout.reconfigure(errors="replace")` in `run_caps`, or the print loop inside the `try`, with a test faking a
   cp1252 stdout.

## Nice to have
- The test's `value not in (None, False)` against `if value:` differs only for `--record ""`.

## Evidence
- **The other modes:** byte-equal at 06734cc, fba0fc53 and 6d2c445.
- **The copy:** byte-equal.
- **Mutations:** 9 of 9 killed.
- **The reviewer's slip:** it once passed `-` to the interpreter (the machine rule); it stopped the stray process.

## Tests
- `test_atrio_check.py`, `test_skill_copy.py`, `test_atrio_governing.py` and the name check: `531 passed`.
