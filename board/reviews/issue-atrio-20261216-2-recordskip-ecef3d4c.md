---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-recordskip
head: ecef3d4c3ee2c9b482d5e745a0a0b0858c374531
stage: 2
verdict: PASS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261216-2-recordskip at ecef3d4c

Lane RecordSkip of v2.7, fast class, one test file (`tools/test_atrio_governing.py`), ruling `/cto/77` with the
Architect's conditions (`atrio-20261217-8/architect/7`: skipping is sound, since a dated record is corrected
forward, never rewritten; exact names; the six instruction files still asserted). A fresh Opus reviewer; the TL
recorded it from the reviewer's own result. Base `783b1bf`; main's later commits touch neither `.claude/` nor the file.

## What it does
The pytest-command check is split: `_pytest_commands_found(files)` checks a map of paths under `.claude/` to text,
and `_is_dated_record(rel)` skips a path only when the whole path from `.claude/` matches
`atrio_record_\d{4}-\d{2}-\d{2}(-\d+)?\.md`, so only a file directly under `.claude/`. The real test still reads every
tracked `.md` and `.json` there and still asserts the six instruction files are found. A new test pins the rule: two
record names skipped; the same quoted command still fails in 11 other paths (skill, agent and profile files,
near-miss names, records in subfolders, a `.json` record, the audit file); a correct command in the profile counts.

## Can the skip hide an instruction file?
No. Skills, agents and the profile live in subfolders, so their paths hold a `/` and never match; nothing tells a role
to run commands from a record (`.claude/atrio/PROFILE.md:28` cites one as a source; `skills/atrio/SKILL.md:444`
defines the record as history).

## Must fix
None.

## Should fix
None.

## Nice to have
1. `tools/test_atrio_governing.py:290`: `\d` also matches non-ASCII digits (`atrio_record_` with Arabic-Indic digits
   is skipped); such a file would still sit at the top of `.claude/` with the record prefix, so it hides nothing.
   `[0-9]` or `re.ASCII` closes it.

## Not checked
The full suite; any live check; the forward fix itself (retro row 15).

## Evidence
- A detached worktree at the head outside the repository: `tools/test_atrio_governing.py` 398 passed, none skipped;
  the two `test_c_` tests pass.
- `.claude/atrio_record_2026-12-19.md:85-91` holds the two targeted commands the ruling names.
- Twelve variants of `_is_dated_record` swapped in by a scratch script: the pin test fails on every one (removed,
  every top `.md`, prefix only, any folder, no end anchor, search anywhere, any `-\w+` suffix, any extension,
  `atrio_record_.*\.md`, skip everything, the `-<n>` form dropped, any `atrio_*_<date>`); the real test alone misses
  nine of them.
- No machine path, personal data, secret, dependency or governing path in the diff or the message.

**Verdict:** PASS, at `ecef3d4c3ee2c9b482d5e745a0a0b0858c374531`.
