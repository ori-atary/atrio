---
brief: atrio-20261215-1
branch: issue/atrio-20261215-1-release
head: 2a06cafdd3358804a5084119c1fee48f0e52416b
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261215-1-release at 2a06cafd

Scope `atrio-20261215-1/cto/9`, the cut of release 2.6.1, round 2. A fresh reviewer on the most capable tier but one;
the worker ran on the middle tier. Recorded by the TL from the reviewer's result. The prior review is
`issue-atrio-20261215-1-release-9ade590c.md` (FAIL).

**What this change does.** It changes one file, `skills/atrio/RELEASE.md`:
- the `version:` line goes from `2.6` to `2.6.1`;
- a "Release 2.6.1" section goes on top, in the four parts `docs/releases.md` ("The note") asks for.

The section describes lane G2 only: the guard refuses the command forms listed under `forbidden_commands` in the
machine's private profile. It covers the limits, the fail-closed case, the effect of the installer's profile-create,
and the upgrade steps.

**Does the note say anything beyond G2? No.**
- `git diff v2.6 2a06caf -- skills/` holds only G2's four files plus `RELEASE.md`, and no skills change lies between
  e212cc8 and the head.
- The installer sentence follows from G2's change to `LOCAL.example.md`.
- The gauge sentence follows from adding this entry.

**Read.**
- The change and its log back to f98a9f7.
- The G2 diff and log.
- `docs/atrio-guard.md` at the head.
- The brief's lane file, backlog item 83, scope `/cto/9`, the CEO's go, `docs/releases.md` and the prior review.
- `install.py`: profile values, render, create and keep, `apply_install`, the release resolvers, `version_of` and
  `release_problem`.
- `skills/atrio/atrio_adopt.py`: copy and `--replace`, drift, `installed_version`.
- `skills/atrio/SKILL.md` §0, §1, §4 and §5.
- `skills/compaction-roleopt/roleopt_gauge.py:176-188`.

**Stage 1 (value and placement).** PASS. The cut is what the CEO's go and `/cto/9` ask for, in the file and form
`docs/releases.md` names. Its class is code (under `skills/`). No governing path is touched.

**Stage 2 (the code and text).**

Every reader of the version line works:
- `version_of` gives 2.6.1;
- `release_problem` passes v2.6.1 and refuses v2.6 on this tree;
- `TAG_RE` sorts v2.6.1 above v2.6;
- `installed_version` gives 2.6.1.

The prior review's findings:

| Prior finding | Status |
|---|---|
| Must fix 1 (the PowerShell brace hole) | Resolved at lines 42-44; both examples probed and exact |
| Must fix 2 (the fresh machine's profile) | Resolved at lines 31-34 and 60, against `install.py` |
| Should fix 1, Should fix 3, Nice to have 1 | Folded |
| Should fix 2 | Folded with the proposed wording, still loose (Nice to have 1 below) |

Every other sentence holds against the code and docs at the head:
- **Where the profile lives.**
- **What makes the guard refuse nothing:** no profile, no values block, no entry, or `[]`.
- **What makes it refuse every shell call:** a malformed entry, a misspelled field, or broken JSON. The reason
  names the profile.
- **Who is judged:** role windows and every sub-agent, including one of a type the config does not name. A window
  with no seat is not judged. File tools are not touched.
- **The refusal reason** names the program as typed.
- **Variables are not expanded:**
  - `$PY`, `${PY}` and `$env:PY` behave as stated;
  - `-m pytest` passes;
  - a bare `$env:PY` is refused.
- **A project's copy:** it runs its own copy, which `/atrio` replaces only with `copy --replace` on the CEO's word.
  A 2.6 copy never reads the profile.
- **The installer:** it never edits an existing profile. Its profile-create renders the release's own example,
  whose placeholder forms match nothing.
- **Upgrade and rollback:** as stated.
- **The gauge** reports "no values for the … seat" for a block that holds only the entry.

Three sentences are not exactly true. Each errs on the safe side: the note promises less refusal than the code gives,
or names a refusal of a harmless form.

## Must fix
None.

## Should fix
1. **`RELEASE.md:42-44`: the general sentence on the brace hole is wider than the hole.**
   - The sentence says "a command inside a script block whose brace touches it is not seen".
   - With `python` forbidden, `if ($a) { python x.py}` is refused, though its closing brace touches the command.
   - With the interpreter under `"script": "-"`, `{ & "<interp>" -}` is refused.
   - Only some glued forms pass: item 83 counts 31 of 56.
   - Fix: "may not be seen, so ... pass".

## Nice to have
1. **`RELEASE.md:23-24`: "given nothing to run (no script, no `-c` and no `-m`)" also takes in `-V`, `-h` and their
   long forms, which pass.**
   - `_script_word` returns none for them, as `LOCAL.example.md` says.
   - Fix: "(no script, no `-c`, `-m`, `-V` or `-h`)".
2. **`RELEASE.md:38` and `:41`: "matches the program as it is typed" and "by a different spelling ... is not refused"
   overstate how literal the match is.**
   - With `python` listed, `PYTHON.EXE x.py` is refused.
   - With a full path listed, its backslash form and its Git Bash drive form are refused.
   - `_form_word` folds case, `.exe`, slash direction and the drive form.
   - Fix: "as it is typed (case, `.exe` and slash direction aside)", and "a different name or path".

## Evidence
- **The export:** the head was exported with `git archive 2a06caf` into scratch. The `tools/` and
  `skills/atrio/tools/` copies of the guard and paths modules are byte-equal.
- **Guard probes** (`refuse_machine_forms`, `machine_forms`, a temporary configuration folder). The forms were
  `["py","python","python3"]`, and the interpreter, `$PY` and `$env:PY` under `"script": "-"`.
  - PowerShell, passes: `if ($a) {python x.py}`, `if ($a) {python x.py }`, `try { & "<i>"} catch {}`,
    `& $env:PY -m pytest -q`.
  - PowerShell, refused: `if ($a) { python x.py }`, `if ($a) { python x.py}`, `try { & "<i>" } catch {}`,
    `{ & "<i>" -}`, `$env:PY`.
  - Bash, passes: `"<i>" -V`, `"<i>" --version`, `"<i>" -h`, `"<i>" -c 'print(1)'`, `"<i>" -m pytest -q`,
    `$PY x.py`, `$OTHER -`, `/usr/bin/python x.py`.
  - Bash, refused: `"<i>"`, `"<i>" -i`, `cat f | "<i>" -`, `"<i>" <<'EOF'`, `${PY} -`, `PYTHON.EXE x.py`,
    `py -3 x.py`, the interpreter's backslash form with `-`, its drive form with `-`.
  - Each reason names the program word as typed.
- **Profile states:**
  - no profile, no block, no entry, or `[]`: forms=0;
  - a malformed entry, a misspelled field, or broken JSON: forms=None, and `ls` is refused, with a reason that names
    the profile.
- **Hook level** (a temporary git root holding the head's `atrio.json`):
  - a session with no seat: a forbidden command is allowed, and so is any command under a broken profile;
  - a `general-purpose` sub-agent: `python x.py` is denied;
  - the same sub-agent under a broken profile: `ls` is denied and a Read is allowed.
- **The installer's profile:** `render_profile` of the example gives forms=2. On it, every real form passes.
- **The gauge:** a block holding only the entry gives `{'forbidden_commands': []}` and the "no values" line.
- **Version readers:** as above. The sort gives `v2.10, v2.6.1, v2.6, v2.5`.
- **Text:** no disallowed characters, no CR, no machine path or personal name in the diff or the commit messages.
- **Tests:** none run. Another worker's full suite held the machine's one test process across the review. The
  version readers those tests cover were probed directly.

**Not checked.**
- No pytest run.
- A live hook in a real session (the TL's).
- An end-to-end `install.py --release v2.6.1`, as no such tag exists yet.

**Verdict:** PASS-WITH-MINORS, at `2a06cafdd3358804a5084119c1fee48f0e52416b`.
