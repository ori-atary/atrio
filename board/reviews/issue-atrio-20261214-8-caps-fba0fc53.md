---
brief: atrio-20261214-8
branch: issue/atrio-20261214-8-caps
head: fba0fc53612860bd26da4fd4c3eaecb0a4522b46
stage: 2
verdict: FAIL
must_fix: [1, 2]
ceo_only: []
---
# Review: issue/atrio-20261214-8-caps at fba0fc53

- **Brief:** `atrio-20261214-8`, lane W2 (`atrio_check.py --caps`). Class: standard.
- **Head read:** `fba0fc53612860bd26da4fd4c3eaecb0a4522b46`, on 6d2c445.
- **Reviewer:** a fresh `atrio-reviewer` on Opus (the worker is Sonnet), 2026-12-14.
- **Verdict: FAIL**, on two Must-fix. Stage 1 passes.

## Must fix
1. **`tools/atrio_check.py:434`, `PAGE_NAME = "CEO.md"`:** the recorded decision
   `board/decisions/2026-12-11-board-kit-shape.md` names the CEO's page `BOARD.md`. A 70-line `board/BOARD.md` would
   never be checked. The name came from the TL's coordination message, which overrode a recorded decision. Fix:
   `BOARD.md`, in both lanes.
2. **`:474`, `os.listdir(state)` is unguarded:** a state folder that cannot be listed ends in a traceback and exit 1.
   Fix: catch `OSError`, or have `run_caps` catch any exception, print one line and return 0.

## Should fix
3. **The room for `--brief` is not there** (`:22-23`, `497`, `519`, `529`): consult -10 §4's `--brief <file>` takes
   an argument, but the table hard-codes `store_true` and `fn(project)`. Fix: each entry carries its argparse kwargs,
   and the value is passed to the function.

## Nice to have
4. **`:460`:** `splitlines()` counts `\x0c`, `\x85`, U+2028 and a lone `\r` as line breaks, and reads the whole file.
   Count `b"\n"` in chunks. Folded, since it is almost free.
5. **`:443`, `:450`:** a broken config falls back to `board` silently. A deep JSON raises `RecursionError` in every
   mode, as at the base. Filed.
6. **`:20`:** the docstring describes the boot wiring before W1 lands, and one test depends on this repository's
   board staying where it is. The docstring is folded.

## Evidence
- **The caps:** 150 and 60 only, cited to §8 and §13 rule 6.
- **Fail-safe probes:** missing, file, non-UTF-8 and folder variants, a 200 MB file, `records.path` outside, a
  junction and a dangling junction. Each gives one line and rc 0; two modes together give rc 2.
- **Existing modes:** `--print-hooks`, the no-option mode and `--before-arming` are byte-equal with the base.
- **This repository:** WARN for `board/state/architect.md`; nothing written.
- **The copy:** byte-equal.
- **Mutations:** 7 of 7 killed.

## Tests
- `test_atrio_check.py`, `test_skill_copy.py`, `test_atrio_governing.py` and the name check: `526 passed`.
