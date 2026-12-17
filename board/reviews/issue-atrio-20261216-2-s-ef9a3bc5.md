---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-s
head: ef9a3bc54979f22b148d1dafecd60eac8f9c9ef2
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261216-2-s at ef9a3bc5

Lane S of v2.7, round 5: one row, on the Architect's decision `atrio-20261216-2/architect/3`. Class standard;
`STANDARD.md` is CEO-gated, and the CEO's go binds this head. A fresh Opus reviewer read the one-commit delta from an
export and probed the guard; it wrote nothing in the repository (one relative write was refused by the session guard).
The worker ran on Sonnet. Recorded by the TL from the reviewer's report.

**What this change does.** It rewrites the "Held by" cell of I4's row in §2 (`skills/atrio/STANDARD.md:100`) from "its
writes only outside the repo, no commit or push" to "file tools: writes only outside the repository; commands: no
write to a governing or CEO-gated path, no commit or push", the Architect's wording (`docs/consults/atrio-20261217-7.md`
:452-466). A new test (`skills/atrio/test_atrio_templates.py:943-946`) holds it. Nothing else changed.

**Read.** STANDARD §5, §6 and §2 at the head; the diff and commit message; the consult's forward line; the round-4
record; `subagent_decide`, `refuse_shell_writes` and `_write_rels` in `tools/atrio_guard.py` on main and on the guard
lane at 2ed63ee; `to_repo_relative` in `tools/atrio_paths.py`; the `atrio-reviewer` entry in `.claude/atrio.json` on both;
`docs/atrio-guard.md:66-68`, `:79-80`; every other statement of the reviewer's write rule, by `git grep`.

**Stage 1 (value and placement).** Pass. The text now says what the guard does, as decided, in the one row that states
it. No governing path, dependency, personal data or machine path; the commit message is for an outside reader.

**The row against the guard,** called as `atrio-reviewer` on main and on 2ed63ee, the same on both: a file-tool write
inside the repository (main checkout or worktree) is refused, outside passes; a command's write to `STANDARD.md` or
`.claude/atrio.json` is refused, to `tools/` or `board/` passes; `git commit`, `push` and `checkout` are refused. The
guard lane's whole-repository rule applies only to an entry with `tools`, which the reviewer's has not.

**`STANDARD.md:295-296` does not contradict I4.** "Write outside the repo, never inside it" is the behaviour rule; I4's
row says how much of it a guard enforces, as I1 to I3 and I6 do. No fix needed.

## Must fix
None.

## Should fix
None.

## Nice to have
1. `skills/atrio/test_atrio_templates.py:944-946`: the test does not catch the old claim put back beside the new one,
   or a whole-repository command rule appended. Add `assert "its writes only outside the repo" not in row`.
2. `STANDARD.md:100`: "no commit or push" is fewer than the guard refuses (merge, rebase, reset, checkout and others,
   `docs/atrio-guard.md:79-80`). Not wrong; the Architect fixed this wording. Only if the Architect wants it: "no
   commit, push or other git change".

## Evidence
- `skills/atrio/test_atrio_templates.py` on an export of the head: 70 passed.
- Mutations of the new test: the old wording put back, 1 failed; "governing or CEO-gated" cut to "governing", 1 failed;
  the old claim kept beside the new, passed (Nice to have 1); a whole-repository command rule appended, passed.
- The guard probe on main and 2ed63ee, as above.

**Not checked.** The full suite, the guard lane's round 4 (in flight), and a live reviewer session.

**Verdict:** PASS-WITH-MINORS, at `ef9a3bc54979f22b148d1dafecd60eac8f9c9ef2`.
