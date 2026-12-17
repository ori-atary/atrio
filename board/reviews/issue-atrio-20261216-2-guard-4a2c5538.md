---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-guard
head: 4a2c55389322a49db435e8728871438647073392
stage: 2
verdict: FAIL
must_fix: [1]
ceo_only: [1]
---
# Review: issue/atrio-20261216-2-guard at 4a2c5538

The guard lane for the role helpers (v2.7, high-assurance), round 2. A fresh top-tier reviewer read the whole change.
The worker ran on the middle tier. Recorded by the TL from the reviewer's result, kept short at the TL's context warning.
This is the lane's second FAIL. Under STANDARD §6, "No endless loops", the lane stops.

**What this change does.** Round 2 folds both reviews of 42e39521:
- A: a helper's (an entry with a `tools` list) shell write inside the repository is refused.
- B: a present, non-table `sub_agents` value refuses every sub-agent call.
- C: an existing spawn table must hold exactly `cto`, `architect` and `tl`.
- D: the five outward tools are refused to every sub-agent (ruling `/cto/17`).
- E: more message targets are tested.
- The Nice-to-haves.

**Read.** The diff `main...4a2c5538`; at the head `refuse_shell_writes`, `_write_rels`, `_role_rules`, `_spawn_list`,
`_entry`, `_tools_list`, `subagent_decide`, `session_decide` and `main`; `atrio_paths.py`; today's config, settings and
agent definitions; consult `-17-7`'s Addendum, rulings `-17-7/cto/5` and `-16-2/cto/17`; both prior reviews;
`docs/atrio-guard.md`'s shell-write section; STANDARD §5 and §6.

**Stage 1 (value and placement).** Pass. It is A5's guard row and the two rulings, in the named file, at the right
class. There is no governing path, dependency or private data.

**Stage 2 (the code and text).** B, C, D and E are correct under every input. A is correct for every file target, but
two placements the scanner itself makes are skipped before the new check (finding 1).

On today's config, 3,340 calls through `main`: 2,646 decide the same, 52 differ in wording, and 642 change from allow
to refuse, all of them sub-agent calls:
- `mcp__` tools (102);
- SendMessage not to `main` (414);
- the five outward tools (126).

Beyond those: a broken, missing or non-object config refuses every sub-agent call, which follows from judging every
tool. Role windows and a plain window are unchanged. No normal call reaches a fail-closed path: 0 exit-2 blocks in
76,820 calls. Nothing loosened from the prior head. The copies are byte-equal (blob `e542bb14`).

**The prior findings:**
- Resolved: top tier 2, 3, 4, 7 and 8; strong tier 1 to 5.
- Still open: top tier 1 in part (finding 1), 5 and 6 (finding 7), and 9 (the docs).

## Must fix
1. **A helper's shell write that lands at the repository root, or in or on a worktree folder, passes**
   (`tools/atrio_guard.py:735-741`, both copies). The scanner places these targets in the repository (`rel` is `"."` or
   `.worktrees/<slug>`), but two `continue` lines run before the whole-repository check at `:750-752`.
   - **Allowed for a helper:** `cp <outside>/r.md .`, `cp -r`, `mv ... ./`, `cp -t .`, `rsync -a <outside>/ ./`, a copy
     to the checkout's full path, `cd docs && cp ... ..`, `cp ... .worktrees/w1`, `rm -rf .worktrees/w1` and
     `mv .worktrees/w1 <outside>/gone`.
   - **Why it matters:** it breaks ruling `/cto/17`, A1's row, and the function's docstring. A helper could drop a file
     into the live checkout or a worker's worktree, or remove a worker's uncommitted work.
   - **Fix:** refuse inside the `rel == "."` branch when `whole_repo` is set, and skip the worktree `continue` when
     `whole_repo` is set. Add tests, and one that the TL's own `rm -rf .worktrees/w1` still passes.
   - **ceo_only:** a containment gap with a data-loss path.

## Should fix
2. `"spawn_agent_types": null` is read as an absent table (`:1413-1414`, `:1423`). Fix: test for the key's presence,
   and add `None` to the malformed-table tests.
3. Two parts of rule A have no test: a tools-only entry (`echo x > docs/a.md`), and destructive forms (`rm docs/a.md`,
   `mv docs/a.md <outside>`). Both mutations survived.

## Nice to have
4. The module docstring (`:8-11`) still describes round 1.
5. A tools-only entry carries only the shell rule, so a helper entry must be `tools` plus the three keys. That is for
   the guard page and the setup check.
6. A helper's relative write after `cd <scratch>` is refused by design. The helper definitions should say to use a full
   path.
7. Top tier 5 and 6 still need filing. `Atrio-TL-Helper`, with a different case, gets the unnamed rules.

## Evidence
- **Tests:**
  - the brief's command at the head: 1913 passed;
  - the helpers file: 229 passed;
  - `tools/test_skill_copy.py`: 6 passed.
- **Crafted inputs:** 23 configs times 3,340 calls on the head, the prior head and the base. The `session` and
  `subagent` entries agree on 24,288 pairs.
- **Finding 1:** the ten inputs above are allowed. The same helper's `echo x > docs/a.md` is refused (I9).
- **The reviewer's own 23 tests from the requirements:** 21 failed and 2 passed at the head. With the fixes of findings
  1 and 2 applied to an export, the whole set gives 1936 passed.
- **Mutation:** 38 mutants, 35 caught. Two survivors are finding 3; the third is a stricter variant.
- **Processes:**
  - another project's nine processes were listed throughout, origin unknown and left alone;
  - two short runs of the reviewer overlapped this lane's full suite.

**Not checked.**
- Live tests L1 to L4.
- Whether the harness hands a helper tools beyond its list.
- Other tools that reach outside the session.
- The full suite.

**Verdict:** FAIL, at `4a2c55389322a49db435e8728871438647073392`.
