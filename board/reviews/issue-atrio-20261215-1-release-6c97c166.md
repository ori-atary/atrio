---
brief: atrio-20261215-1
branch: issue/atrio-20261215-1-release
head: 6c97c166c076215ef6083429fe70d59c6432667d
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261215-1-release at 6c97c166

Scope `atrio-20261215-1/cto/9`, the cut of release 2.6.1. This is the delta review of round 3, by a fresh reviewer on
the most capable tier but one; the worker ran on the middle tier. The TL recorded it from the reviewer's result. The
prior review is `issue-atrio-20261215-1-release-2a06cafd.md` (PASS-WITH-MINORS).

**What this change does.** One commit (6c97c16) on top of 2a06caf changes only `skills/atrio/RELEASE.md`, 9 lines
added and 8 removed. It rewords three sentences of the "Release 2.6.1" section to fold the last review's findings:
- lines 23-24: "(no script, no `-c`, `-m`, `-V` or `-h`)";
- lines 38-42: "as it is typed (case, `.exe` and slash direction aside)", and "a different name or path";
- lines 43-45: the PowerShell brace hole now reads "may not be seen, so some such forms pass".

**Read.**
- `git diff 2a06caf 6c97c16` and its commit message.
- The prior review and the CEO's go.
- `RELEASE.md` lines 1-70 at the head.
- In `tools/atrio_guard.py`: `_form_word`, `_forms_of`, `machine_forms`, `PY_INFO_OPTIONS`, `_script_word` and
  `refuse_machine_forms`.
- STANDARD §5 and §6 on verdicts.

**Stage 1 (value and placement).** PASS. The delta only makes the G2 sentences exact and adds no claim beyond G2, so
the CEO's condition still holds. It is code class, and no governing path is touched.

**Stage 2 (the code and text).** Each changed sentence is true against the guard at the head, probed directly.

| Prior finding | Status |
|---|---|
| Should fix 1 (the brace sentence too wide) | Resolved. Both examples pass; both with spaced braces are refused; `if ($a) { python x.py}` is refused, which "may" now allows |
| Nice to have 1 (`-V`, `-h`) | Resolved |
| Nice to have 2 (the match less literal than "as typed") | Resolved. Case and `.exe` variants and a listed path's backslash and lower-case forms are refused; `/usr/bin/python`, `./python` and `python3.14` pass |

## Must fix
None.

## Should fix
None.

## Nice to have
1. **`RELEASE.md:38`: "(case, `.exe` and slash direction aside)" leaves out other folds.** `_form_word` also folds
   the Git Bash drive form, repeated slashes, and `${PY}` as `$PY`. This errs safe: the guard refuses more than the
   note promises. Possible fix: "(case, `.exe` and how the path is written aside)".
2. **`RELEASE.md:23-24` omits `-?` and the long forms.** `--version`, `--help` and `-?` pass as well
   (`PY_INFO_OPTIONS`). They print and exit and read no standard input. `LOCAL.example.md` holds the full rules.

## Evidence
- **The head:** `git rev-parse issue/atrio-20261215-1-release` gives 6c97c166. `git diff --stat 2a06caf 6c97c16`
  shows one file, 17 lines.
- **The export:** the head was exported with `git archive`. Its two guard copies are byte-equal.
- **The probe:** `refuse_machine_forms` on `_forms_of` of `[{"program":["py","python","python3"]}` and the
  interpreter, `$PY` and `$env:PY` with `"script":"-"`.

  | Shell | Pass | Refused |
  |---|---|---|
  | PowerShell | `if ($a) {python x.py}`, `if ($a) {python x.py }`, `try { & "<i>"} catch {}`, `{& "<i>"}`, `& {python x.py}`, `& $env:PY -m pytest -q` | `if ($a) { python x.py}`, `if ($a) { python x.py }`, `try { & "<i>" } catch {}`, `{ & "<i>" -}`, `{& "<i>" -}`, `& { python x.py }`, `& $env:PY -`, `& $ENV:py -`, `$env:PY` |
  | Bash | `"<i>" -V`, `--version`, `-h`, `--help`, `-?`, `-c`, `-m pytest -q`, `"<i>" x.py`, `/usr/bin/python x.py`, `./python x.py`, `python3.14 x.py`, `$OTHER -` | `"<i>"` bare, `-i`, `-I`, `-X utf8` (each "reads stdin as with -"); `PYTHON.EXE x.py`, `Python x.py`, `python3.EXE x.py`; the backslash, lower-case, drive and doubled-slash forms of `<i>` with `-`; `$PY -`, `${PY} -`, `$py -` |
- **Text:** the committed blob has no CR and no disallowed character. No line has trailing spaces, and the longest
  is 118. The CRs seen in a `git archive` export came from the machine's `core.autocrlf`.
- **Privacy:** no machine path, personal name or secret in the diff.
- **Tests:** none run. The delta is text only, and the guard was probed directly.

**Not checked.**
- No pytest was run.
- No live hook was run in a real session; that is the TL's.
- No end-to-end `install.py --release v2.6.1`: the tag does not exist yet.

**Verdict:** PASS-WITH-MINORS, at `6c97c166c076215ef6083429fe70d59c6432667d`.
