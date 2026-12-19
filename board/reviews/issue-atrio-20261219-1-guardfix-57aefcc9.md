---
brief: atrio-20261219-1
branch: issue/atrio-20261219-1-guardfix
head: 57aefcc94a3001a4f08e35bdd4b60269badbbbf2
stage: 2
verdict: FAIL
must_fix: [1]
ceo_only: []
---
# Review: issue/atrio-20261219-1-guardfix at 57aefcc9

The delta review of fix round 1 over 9a5cc2d (record `...-guardfix-9a5cc2d1.md`). A fresh Opus reviewer; the TL
recorded it from the reviewer's own result. The earlier Must 1-3 and Should 5 and 7 are met with tests that fail at
9a5cc2d; the PowerShell part of Should 6 is met for every seat, inside and outside the repository. Guard tests 3090
passed, 1 skipped; the two guard copies identical.

## Must fix
1. On Windows the drive root can still be removed through Git Bash and `cmd`, for the TL, a worker and a helper
   (`tools/atrio_guard.py:752-760`, `_drive_rooted` applies to PowerShell only; `:878`). Git Bash reads `\` as the
   current drive's root (`ls '\'` lists it; `cygpath -w '\'` gives the drive), and a `\` ending a command is a word, not
   a continuation. Passing now: `rm -rf \`, `rm -rf '\'`, `rm -rf '\Projects'`, `mv '\tmp' /c/x`, and
   `cmd /c rd /s /q \`. Also on `main`. Read a name starting with one `\` as drive-rooted for Bash and `cmd` on Windows
   (keep `/` as Git's root in Bash; keep finding 4's Linux rule); tests for these inputs; correct
   `docs/atrio-guard.md:361-362`.

## Should fix
2. The helper's environment rule is passed by literal forms that real git obeyed: `GIT_EXTERNAL_DIFF+=...`,
   `printf -v GIT_EXTERNAL_DIFF ...; export ...`, `read GIT_PAGER <<< ...`, PowerShell `Set-Item -Path
   Env:/GIT_EXTERNAL_DIFF ...`. Refuse any `GIT_[A-Z0-9_]+` or `PAGER` word in a helper's command that runs git.
3. PowerShell reads `/w/repo` as `<drive>:\w\repo`; the guard reads it as a Git Bash drive path `W:\repo`. Skip the Git
   Bash drive reading for names PowerShell gives.

## Nice to have
4. Failing closed on a mere `PAGER=` mention is acceptable (helpers only); name the rephrase in the reason.
5. Name `HOME=`, `XDG_CONFIG_HOME=`, `PATH=` before git with the planted-config limit.
6. Name PowerShell pipelines (`Get-ChildItem \ | Remove-Item -Recurse -Force`) with the `xargs` limit.
