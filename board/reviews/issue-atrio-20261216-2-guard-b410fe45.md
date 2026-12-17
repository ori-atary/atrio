---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-guard
head: b410fe4555108d8df89024b05897ae1f9b4beda4
stage: 2
verdict: FAIL
must_fix: [1]
ceo_only: []
---
# Review: issue/atrio-20261216-2-guard at b410fe45

The guard lane of v2.7, round 4, high-assurance: a top-tier delta review after round 3's PASS-WITH-MINORS. Round 4
folded round 3's should-fixes and, by the CTO's ruling `/cto/22`, the line-continuation fix. A fresh Fable reviewer
read the head from exports, probed it through `main()` and against real Bash and PowerShell; it wrote nothing in the
repository. The worker ran on Opus. Recorded by the TL from the reviewer's report. This is the lane's third FAIL
(after 42e39521 and 4a2c5538): under `/cto/19` it goes to the CTO, and to the CEO before another round.

**What this change does.** It treats any sub-agent entry with a `tools` list as carrying `no_commit_or_push` and
`no_merge`. It adds `_join_continuations`, called from `_command()` for the role and the sub-agent rules, so a
backslash-newline (Bash) or backtick-newline (PowerShell) outside quotes, comments and here-document bodies is read as
one command. It rewords a helper's refusal for a folder that holds the repository, trues up the docstring, and adds
tests. Three files: both guard copies (byte-equal) and `tools/test_atrio_guard_helpers.py`.

**Read.** The diff `2ed63ee4..b410fe45` and the lane against main; the guard around the join, the scanners it feeds and
both entries; the round-3 record; `/cto/22` and `/cto/23`; STANDARD §5, §6, I3, I4 and I9 on main and at ef9a3bc5;
`docs/atrio-guard.md` and `.claude/atrio.json` on main.

**Stage 1 (value and placement).** Pass. It is what the record and `/cto/22` ask, in the named file, at the right
class, joined where a command enters. No governing path, dependency, machine path or personal data; no change outside
the listed items.

**Round-3 items.** Should-fixes 1, 2 and 3 resolved (round 3's two surviving mutants caught; a tools-only entry refused
22 git and merge forms in both shells and entries, citing I9). Nice-to-haves 4 and 6 resolved. Nothing regressed on
plain forms. The continuation is resolved for a command's own lines: all 2,149 continued variants of 57 refused
one-line commands, for 11 callers, get the one-line decision (1,754 were wrong on round 3).

## Must fix
1. **The join merges lines the shell does not merge, so a second command is hidden that round 3 and main refuse**
   (`tools/atrio_guard.py:390-399`, `:364-378`, `:408`). Each form is refused on main and round 3, allowed here, and the
   real shell runs the hidden line:
   - a backtick glued to a parameter (PowerShell): `` Get-ChildItem -Recurse`⏎Remove-Item -Recurse .claude `` passes
     for the TL, a worker, a reviewer, a helper and an unnamed type; `` Write-Output -a`⏎git merge x `` for a worker, a
     reviewer and a helper. Windows PowerShell 5.1 ran the two lines as two commands;
   - a glued backtick before CR-LF (PowerShell), which escapes the CR and ends the line;
   - a comment after `{` (PowerShell): `:408` does not see `#` as a comment there;
   - a here-string with an apostrophe whose last line ends in a backtick: the join glues `'@` to the line before, the
     here-string is no longer stripped, and the machine's forbidden interpreter form passes for every caller (honest
     text, though rare);
   - the commit idiom with an odd number of double quotes and a body line ending in a backslash (Bash): `:364-365`
     skips here-document detection inside quotes, the terminator is glued, and the forbidden form passes.

   Smallest fix: leave here-string and here-document bodies untouched, using the scanners' own detection
   (`_strip_heredocs`, `_strip_here_strings`); in PowerShell join only a mark that starts a token; where the mark is
   glued or the guard cannot tell, judge both readings and refuse if either refuses; a test per form that nothing the
   unjoined reading refuses is allowed. Cost of skipping: I6, I9 and the machine rule pass on forms the previous head
   held; four of the five are crafted, but it is a new limit, and only the risk's owner can accept it (§5).

## Should fix
2. **A continued line inside text handed to another shell is still hidden** (`:515-520`, `:900-906`): `bash -c "cp
   <out>/r.md \⏎.claude/atrio.json"`, `bash -c 'git \⏎merge x'`, `eval "rm -rf \⏎.claude"` and `` powershell -Command
   "git `⏎merge x" `` pass for every caller on main, round 3 and here; real bash ran the copy and the merge. Sibling of
   `/cto/23` item 2. Fix: join inside the text before the scanner re-reads it, with that shell's mark.
3. **Bash backslash-CR-LF is not joined, and Git Bash 5.2.37 joins it** (`:392`), by `-c`, `eval`, stdin and a script
   file; Linux bash would not. Judge both readings. No CR-LF test for either shell.
4. **The tests do not pin most of the join:** of 37 mutants, 19 caught and 18 survived; the commit message says every
   mutant was caught. Untested: a continued line after a double-quoted string, a comment line or a here-document's end;
   the joining character (`rm -rf .cla\⏎ude` reads `.claude`); CR-LF both ways; `<<-` tabs and `$((1<<2))`; `#` inside
   a word and after `;`.

## Nice to have
5. Comment detection reads the raw previous character (`:408`): `cp o.md\⏎#\⏎ .claude/atrio.json` runs in bash as `cp
   o.md# .claude/atrio.json` and passes. Crafted, not new.
6. `tools/test_atrio_guard_helpers.py:666` does not test the tool check: `"Read"` with a Bash mark is unchanged either
   way.
7. A reviewer with `no_merge` is told "never merges (I3)" (`:1641-1642`); I3 is the worker's invariant. Older.
8. For the Architect at the merge: `docs/atrio-guard.md:163-164` must say what is closed and what remains.

## Findings outside the lane (the same on main, not counted)
1. A trailing comment hides `cp`'s destination: `cp <out>/r.md .claude/atrio.json # note` passes for the TL, a worker,
   a reviewer and an unnamed type (`rsync` too); the scan reads the comment's last word (`:476`, `:635-637`).
2. One unbalanced quote hides every later line (`:478-481` reads the whole text as one command): `echo done # it's
   ok⏎git merge x` for every caller; `# don't forget⏎cp <out>/r.md .claude/atrio.json`; a PowerShell commit message
   here-string with an apostrophe, then `git push origin main`, for a worker; the Bash commit idiom with an odd number
   of `"`, then a merge or a governing copy.
3. `eval` with unquoted words is not read: `eval git merge x`.
4. PowerShell `$name = <command>` is not read by the write or merge rules: `$r = git merge x`.
5. `<# note #> Remove-Item -Recurse .claude` passes for roles, a worker and a reviewer.

## Evidence
- Targeted tests at the head (helpers, guard, forms, skill copy): 2711 passed. `git diff --check` clean.
- The items probe through `main()`: 832 decisions, none exit 2; every change from round 3 is a tools-only entry now
  refused.
- The continuation matrix: 2,149 continued refused commands, none differ from the one-line decision; 614 with the other
  shell's mark, 62 differ from round 3, all the tools-only fold; 371 legitimate continued commands, every difference the
  fold or equal to the one-line form.
- Real shells: a Bash oracle (2,999 fuzz and 68 hand cases with logging stubs) and a PowerShell oracle (3,000 fuzz and
  46 hand cases by its own parser, 10 harmless lines run in Windows PowerShell 5.1). The Bash form in Must fix 1 came
  from a hand probe.
- The reviewer's own requirement checks: 54 cases; the head right on 41, round 3 on 25.
- Mutation: 37 applied, 19 caught, 18 survived.

**Not checked.** The live tests L1 to L4, the full suite, PowerShell 7, Linux or macOS bash, how the harness hands a
command to the shell, and whether another harness tool runs a shell outside `COMMAND_TOOLS`.

**Verdict:** FAIL, at `b410fe4555108d8df89024b05897ae1f9b4beda4`.
