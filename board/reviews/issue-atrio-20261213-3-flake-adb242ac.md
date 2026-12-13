---
brief: atrio-20261213-3
branch: issue/atrio-20261213-3-flake
head: adb242ac12cc4eea4c70ce830fb540c537c3109b
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review of the flaky-test fix at adb242ac: PASS-WITH-MINORS

Recorded by the TL from the reviewer's own result. Class: fast. One commit on 5c24ec6: 8 lines in `Fixture.__init__`
(`tools/test_merge.py:93-100`). The fixture's worker clone gets `.git/info/attributes` with
`* -working-tree-encoding -filter`.

**Stage 1 passes:** the fix is at the fault, in the shared fixture, and the merge tool is untouched.

**The cause holds.** `attributes_on_main` (`:818`) commits a UTF-16BE attribute for `CLAUDE.md` while the stored file
stays 7 bytes of UTF-8. The worker clone keeps those bytes. A racy index timestamp makes `git add -A -f` re-read them
under the attribute, which fails with the fatal error seen in all three refused runs.

**The switch-off hides nothing.** The tool's check runs `git check-attr --cached` in a scratch worktree of `fx.main`
(`tools/merge.py:225`, `:1091`), and a clone or push never copies the worker's `info/`. Every attribute test puts the
attribute on main and builds a branch that only adds `docs/new.md`.

## Must fix
None.

## Should fix
None.

## Nice to have
1. `tools/test_merge.py:93-97`: the comment says both attributes would fail. With no filter driver configured, only
   the encoding attribute can. Say `-filter` is defensive.
2. `attributes_on_main` (`:818-827`): main's `CLAUDE.md` keeps UTF-8 bytes under the UTF-16BE attribute. A future
   test that calls `fx.records(...)` after it could meet the same race. One docstring sentence warning against it.
Both are filed for the CTO's backlog.

## Independent evidence (the reviewer's own, outside the repository)
- The race reproduced. A probe forced git to re-read the worker clone's `CLAUDE.md` between the checkout and
  `git add`, both by an equal index timestamp and by a newer file time. At the base: 2 failed (both encoding cases,
  with the same fatal message), 6 passed. At the head: 8 passed, and the branch carries main's exact blob.
- The refusal is still tested. With `check_instruction_attributes` removed from the tool, all three cases of the
  test, the subfolder-attribute test and the six probe cases fail: the tool merged instead of refusing.
- Eight targeted runs at the head were the same every time. The one failure each run is a test that needs a git
  checkout (an archive is not one), and it fails the same way on the unmodified head.

**Not checked:** the full suite (the worker reports `2666 passed, 3 skipped` twice); the race caught naturally.
