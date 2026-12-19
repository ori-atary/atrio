---
brief: atrio-20261219-1
branch: issue/atrio-20261219-1-guardfix
head: 9a5cc2d1b1115d6ecd6f78b0034a42347accd115
stage: 2
verdict: FAIL
must_fix: [1, 2, 3]
ceo_only: []
---
# Review: issue/atrio-20261219-1-guardfix at 9a5cc2d1

Lane GuardFix (findings 10, 11, 19, 4), high-assurance. A fresh Opus reviewer; the TL recorded it from the reviewer's
own result. Stage 1 (value and placement) passes; finding 11's, 19's and 4's acceptances hold (the Linux reasoning for
4 is sound by the code); guard tests 2988 passed, 1 skipped at the head; the two guard copies identical.

## Must fix
1. `git grep`'s pager option gets past the helper's allow list in abbreviated or clustered form
   (`tools/atrio_guard.py:129`): `git grep --open=rm hi`, `--open-files=rm`, `-nOrm`, `git -C x grep --ope=rm` are
   allowed; real git 2.51.1 ran `--open=rm` and deleted the matching file. Refuse every `--op...` prefix of
   `--open-files-in-pager` and any short cluster holding `O`; refuse `--output`'s prefixes too.
2. `git branch --abbrev <name>` creates a branch (`:133`, `_branch_lists` `:1438`): `--abbrev` takes its value only
   with `=`. Move it to the flags.
3. Only the first `git` after `find -exec` or `xargs` is read (`:1557`): `find . -exec git status {} + -exec git add
   {} +` is allowed. Read every `git` word.

## Should fix
4. Environment assignments reach the programs `-c` is refused for: `GIT_PAGER='rm -rf docs' git -p log` is allowed for
   a helper. Refuse a helper's git with a `GIT_*` or `PAGER` assignment (and `$env:GIT_*`); name `-C` into a planted
   config as a limit.
5. `_read_as` (`:796`, called `:851`, `:858`) names the wrong folder in "read as" after a `cd`: pass it the base that
   gave `.`.
6. On Windows, removing the current drive's root passes for every seat (also on `main`): PowerShell
   `Remove-Item -Recurse -Force \` is allowed; a lone `\` becomes `/` and `_join` (`:749`) returns None. Read a lone
   `\` (and `/` in PowerShell) as the base folder's drive root, or name it as a limit.
7. A shell started by `xargs` is not parsed (`echo a | xargs sh -c 'git add x'`), also on `main`: read a shell after
   a wrapper, or name it as a limit.

## Nice to have
8. `git tag --list`, `git config --get`, `git ls-remote` are now refused for a helper (fails closed).
9. The near-miss key rule also matches keys that contain the exact key (`forbidden_commands_v2`).
10. Case-folding `sub_agents` departs from the exact-case rule for lists that grant something.
