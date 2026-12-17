---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-guard
head: 2ed63ee4e0d7bc6f96d435e3d09c76e8ccedab26
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261216-2-guard at 2ed63ee4

The guard lane of v2.7, round 3, high-assurance: the one top-tier delta review after the lane's second FAIL
(`/cto/19`). A fresh Fable reviewer read the head from exported copies and probed it in a scratch fixture; it wrote
nothing in the repository. The worker ran on Opus. Recorded by the TL from the reviewer's report.

**What this change does.** Round 3 moves a helper's whole-repository check to the top of the loop in
`refuse_shell_writes`, so the root and worktree branches can no longer skip it (the Architect's shape, consult
`atrio-20261217-7`). It also reads a `spawn_agent_types` that is present but not a table, null included, as malformed;
refuses a helper a name the path rules cannot place (`docs/a.`); refuses everyone with a protected class the removal or
move of a folder that holds the repository (`rm -rf ..`); adds the tests; and trues up the module docstring.

**Read.** The brief's guard lane and `/cto/9`, `/cto/17`, `/cto/19`; the records at 42e39521 (both) and 4a2c5538; the
Architect's answer in consult `atrio-20261217-7`; the head commit closely and the lane's whole change against main;
STANDARD I1, I2, I4 and I9 on main and in lane S; the rebase (the guard blob unchanged from 4a2c5538).

**Stage 1 (value and placement).** Pass. It is what `/cto/17` and `/cto/19` ask, in the named file, at the right class;
three files change (both guard copies and the helpers test file); no governing path, dependency, machine path or
personal data.

**Round 2's findings.** Must fix 1 resolved: all ten inputs and their `cd` forms are refused, for a full and a
tools-only entry, in both shells and both entries. Should fix 2 resolved: all 840 role spawns under a null table are
refused; a missing key keeps the v2.6 fallback. Should fix 3 resolved: both round-2 survivors are caught. Nice to have 4
resolved. Nothing fixed earlier regressed.

## Must fix
None.

## Should fix
1. **No test pins that a role's or worker's unplaceable name still passes** (`tools/atrio_guard.py:756-757`). Changing
   that `continue` makes `tp.fold(None)` raise at `:769`, so the guard exits 2 on a TL's or worker's `echo x > docs/a.`
   or a UNC target, and every test still passes (mutant M11). Fix: a test that the TL (role and session entries) and a
   worker pass `echo x > docs/a.` and `echo x > //server/share/x.txt`.
2. **The holder rule is tested only for the direct parent** (`:690-693`; tests at
   `tools/test_atrio_guard_helpers.py:300-309`). "Equals the parent" in place of the ancestor test survives (M23), so
   `rm -rf ../..` or the drive root would pass unseen. Fix: add both to the parametrized list.
3. **The guard and lane S's I9 disagree for a tools-only entry** (`:1559` against `:1563` and `:1580`). The docstring
   calls any entry with a `tools` list a helper, but the commit, push and merge refusals still need `no_commit_or_push`
   and `no_merge`. With `{"tools": [..., "Bash"]}`, `git commit`, `git push origin issue/x`, `git merge`,
   `git reset --hard`, `git clean -fd` and `git checkout -- docs/a.md` pass. S states I9's shell clause with no
   condition. Fix: treat `"tools" in entry` as carrying both keys at `:1563` and `:1580`, with a test; or narrow the
   texts to "`tools` plus the three keys".

## Nice to have
4. A helper removing a holder folder is told `..` "is inside" the repository (`:758-761`); it holds it.
5. A new refusal for roles and workers: a pure climb after a `cd` elsewhere (`cd .worktrees/w1/docs && rm -rf ..`) is
   read against the session folder and refused. It follows the documented `cd` rule, and the reason says so. No other
   newly refused call was found.
6. A helper's unplaceable name outside the repository is refused too (`//server/share/x`); the commit message says
   "inside the repository". The refusal text is right.
7. Scope: the holder rule changes the I6 drift guard for roles and workers, past `/cto/19`'s "exactly the reviewer's
   two-line fix". Sound and tested; for the TL to record for the CTO.
8. For the Architect at the merge: `docs/atrio-guard.md:239-254`'s "Removing a worktree folder passes" is untrue for a
   helper; the page needs the holder rule and the helper's unplaceable-name rule.
9. The guard and I4 disagree, on main and in S: a reviewer's shell is refused only on governing and CEO-gated paths
   (pinned at `test_atrio_guard_helpers.py:201-204`), so a helper is held tighter than a reviewer. The Architect
   decides: the same rule for `write_only_outside_repo`, or narrower text.

## Findings outside the lane (the same on main)
1. **A line continuation hides the rest of a command from every text rule** (`:344-357`, `_split_lines`): a
   backslash-newline (Bash) or backtick-newline (PowerShell) splits one command in two. Allowed at base and head: for
   the TL, a worker and a reviewer, a copy onto `.claude/atrio.json` or `rm -rf` of `.claude` across a continuation;
   for a worker, a helper and a reviewer, `git` and `merge` or `push origin main` across one; for a helper, a copy into
   `docs/` or `rm -rf` of a worktree across one. Not in the docs' limits, the backlog or a test. Fix: join
   continuations before splitting, with a test per rule; high-assurance, the same file as item 83. The reviewer
   recommends it before the v2.7 tag, since I6 and I9's shell clause rest on it.
2. Forms the scanner does not read: `rd /s /q` and `rd -Recurse`, `clc`; `cmd //c del x` unquoted; `iex "Remove-Item
   x"`; `Copy-Item -Dest . <src>`; a `<<WORD` inside double quotes, which swallows the lines after it.
3. Git forms beyond the four the docs name: `git worktree remove --force`, `git apply`, `git pull` pass for a helper and
   a reviewer with all three keys; the first removes a worker's uncommitted work.
4. Git Bash paths read as outside: `/proc/self/cwd/...`, `/proc/cygdrive/<d>/...`; `\\?\D:\...` read as a glob.
   Crafted forms, for the docs' limits.

## Evidence
- Targeted tests at the head (helpers, guard, skill copy): 2168 passed. The two guard copies are byte-equal.
- The reviewer's own tests from the requirements: 125 passed at the head; 45 failed on round 2's guard.
- Probes through `main()` in a scratch fixture (junctions, a short-name root, Git Bash and upper-case forms): a
  helper's in-repo writes, 21,028 decisions, 19,572 refused, the 1,456 allowed on four crafted targets; legitimate
  helper commands, 804, 764 allowed (the refusals by design or on `nul`); roles, worker, reviewer and an unnamed type,
  241,056 decisions, none newly allowed, 13,404 newly refused, all destructive forms on a holder of the root; helpers,
  80,352, none newly allowed; spawn tables, 21,840, 440 newly refused, all under a null table. No call exited 2.
- Mutation: 23 mutants of the new checks; 21 caught, 2 survived (Should fix 1 and 2).
- Hygiene: printable ASCII only, no line over 120, `git diff --check` clean.

**Not checked.** The live tests L1 to L4 (a helper's real hook `cwd` and tool names), the full suite, Linux or macOS,
whether another harness tool runs a shell command outside `COMMAND_TOOLS`, and lane K's setup check for the three keys.

**Verdict:** PASS-WITH-MINORS, at `2ed63ee4e0d7bc6f96d435e3d09c76e8ccedab26`.
