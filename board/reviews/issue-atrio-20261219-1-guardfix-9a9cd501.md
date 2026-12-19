---
brief: atrio-20261219-1
branch: issue/atrio-20261219-1-guardfix
head: 9a9cd50150597d4f32dd3c1757653dcf9ae6b93b
stage: 2
verdict: FAIL
must_fix: [1]
ceo_only: []
---
# Review: issue/atrio-20261219-1-guardfix at 9a9cd501

The delta review of fix round 2 over 57aefcc (record `...-guardfix-57aefcc9.md`). A fresh Opus reviewer, read in a
detached worktree under a scratch folder, removed after. The third FAIL of the lane: under `/cto/5` the lane stops and
goes to the CTO.

**Stage 1:** value, placement and class right (code and docs, no governing path).

**Must fix**
1. Bash's unquoted backslash escapes are still read wrongly (`tools/atrio_guard.py:775`, `:913`; `_path_text` at
   `:741`). The round removes one leading `\`; Bash removes every unquoted `\` before a character (checked in Git Bash
   with `printf` and `cygpath`). Passing for the TL and a worker at the head:
   - `rm -rf \\\Users` (Bash reads `\Users`, `C:\Users`); for this repository `rm -rf \\\<top>`; `rm -rf -- \\\<top>`.
   - `rm -rf .cla\ude`, `mv .cla\ude/atrio.json x`, `echo x > .cla\ude/atrio.json`, `rm -rf \.cla\ude`: Bash reads
     `.claude`, the guard `.cla/ude`. Already open at 57aefcc and on `main`.
   - `docs/atrio-guard.md:369` and `:383` are false for unquoted Bash.
   Fix: for a name Bash gives, add a reading with Bash's quote removal (an unquoted `\X` is `X`; inside double quotes
   only `\\`, `\"`, `` \` ``, `\$`), next to the raw reading; tests for the inputs; the two doc lines.

**Should fix**
2. Should 2 still open to literal quoting forms (`:139`, `:1636`): `export "GIT"_EXTERNAL_DIFF=x; git diff`,
   `export GI''T_EXTERNAL_DIFF=x`, `export G\IT_EXTERNAL_DIFF=x`, `export 'GIT'_EXTERNAL_DIFF=x`, and PowerShell
   `Set-Item Env:/"GIT"_EXTERNAL_DIFF x` pass for a helper; the shells set the variable. Fix: match `GIT_ENV_NAME`
   over the command with `'`, `"`, `\` and `` ` `` removed.

**Nice**
3. New over-refusal for a helper (`:139`): the lookbehind skips `.` and `-` but not `/`, `\` or `:`, so
   `git log -- skills/roadmap-page/scripts/git_hours.py`, `git log -- tools/pager.py` and
   `git show HEAD:docs/git_notes.md` are refused.

**Outside this delta (on `main` and at 57aefcc; Must-level, for routing)**
4. PowerShell's backtick-escaped quote throws off the scanner's quote tracking, hiding all that follows, for every
   seat: `` Write-Output "a`"b"; Remove-Item -Recurse -Force .claude `` and the same with `\` pass.

**Holds:** every Must 1 input of the previous record is refused for the TL, a worker and a helper (`rm -rf \`, its
quoted forms, `'\<top>'`, `mv`, `cmd /c rd /s /q \` and its variants, `rmdir /s \`, `bash -c`, `--`, `cd .. &&`);
line continuation is read right; Should 3 (both readings of `/w/x` in PowerShell) is sound; Nices 4-6 are named
limits in the docs. Nothing legitimate newly refused but Nice 3.

**Evidence:** the full suite at the head 3125 passed, 1 skipped; the guard copies byte-identical; the head's tests
against the 57aefcc guard: 31 failed, as they should. Not checked: Linux and macOS on those systems; no command through
the live hook.
