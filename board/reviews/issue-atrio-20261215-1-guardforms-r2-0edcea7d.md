---
brief: atrio-20261215-1
branch: issue/atrio-20261215-1-guardforms-r2
head: 0edcea7d57a753fcf9601f22c6e23d2cdcab6db5
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261215-1-guardforms-r2 at 0edcea7d

- **Brief:** `atrio-20261215-1`, lane G2. Class: high-assurance.
- **Head read:** `0edcea7d57a753fcf9601f22c6e23d2cdcab6db5`, one commit after 3962242d
  (`issue-atrio-20261215-1-guardforms-r2-3962242d.md`).
- **Reviewer:** a fresh `atrio-reviewer` on Fable, 2026-12-15, with independent evidence.
- **Verdict: PASS-WITH-MINORS.**

## What this change does
It folds the first review's three points, with tests:
- the interpreter given no program is refused;
- PowerShell here-string bodies are dropped before parsing;
- PowerShell launchers are read after `$name =` and after `{`.
The example profile gains one sentence.

**Stage 1:** pass.

## The folds
- **No program:** 43 Bash and 22 PowerShell forms refused, all of which passed at the base. 46 runs with a program
  or `-V`/`-h`/`--version` pass.
- **Here-strings:** 17 here-string messages pass. 13 launchers after or between here-strings are refused.
- **Assignments and blocks:** 27 forms refused. Of 25 value forms, 24 pass; the one refused is refused at the base too.

## Must fix
None.

## Should fix
1. **`tools/atrio_guard.py:1194`, a slip that passes:** `try { & "<i>" } catch { }` and its kin, because `}` is read
   as the script word. **Folded.**
2. **`:1105`-`:1112`, a regression:** a `$( python ... )` inside an `@"` here-string runs. The base refused it; the
   head passes it. **Folded.**
3. **`:1194` with `:1153`, false refusals in PowerShell:** the four named variables or the interpreter path standing
   alone, e.g. a bare `$env:PY`, `("<interp>")`, `Write-Host { python x.py }`. They are rare here, and no small fix
   keeps `Get-Content f | & $env:PY` refused. **For the backlog:** in PowerShell, a quoted word or a variable is a
   program word only after `&`.
4. **`tools/test_atrio_guard_forms.py:429`-`:456`:** eight untested branches. **Folded** (the reviewer's killing
   lines).

## Nice to have
1. **`:1105`:** an empty here-string hides a launcher until the next closer, a regression. **Folded.**
2. **`:1141`-`:1153`:** `{python x.py}`, `$r += ...`, `[string]$r = ...` and `${r} = ...` are not read, as at the base.
3. **Outside the diff:** the draft profile line must name every variable this machine's own rules use for the
   interpreter. **Corrected in the lane file.**

## Evidence
- **False refusals, planted:**
  - PowerShell: 74, of which 11 are refused (8 new at the head, 3 refused at the base too);
  - Bash: 79, of which 2 are refused (1 new: `"$PY" </dev/null`, which is the no-program form).
  - Every command line this repository's docs and skills give passes.
- **Regression:**
  - 64 forbidden forms are still refused; no near-miss of 85 is refused by this rule;
  - over 91,776 decisions, with no profile, head, base and main are identical;
  - with the profile, two change from refused to passing (Should-fix 2, and Nice-to-have 1).
- **Fuzz:** 20,000 texts, 0 crashes.
- **Mutations:** 27, of which 17 are killed; the survivors are Should-fix 4.
- **The rest:**
  - the copies are the same blob;
  - the allowed-text rule holds;
  - the example holds placeholders only;
  - no board or governing path, and nothing private.

## Tests
- Seven files: 2201 passed.
- Full suite at the head: `3508 passed, 3 skipped`.

## Not checked
- A live hook.
- Real PowerShell run against these forms (judged by its grammar).
- The branch on the current main.
- Non-Windows systems.
