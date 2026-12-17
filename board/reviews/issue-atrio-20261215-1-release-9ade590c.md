---
brief: atrio-20261215-1
branch: issue/atrio-20261215-1-release
head: 9ade590ca16ffc8c9b749f9846da6b41bd388b02
stage: 2
verdict: FAIL
must_fix: [1, 2]
ceo_only: []
---
# Review: issue/atrio-20261215-1-release at 9ade590c

Scope `atrio-20261215-1/cto/9`, the cut of release 2.6.1. A fresh reviewer on the most capable tier but one; the worker
ran on the middle tier. Recorded by the TL from the reviewer's result.

**What this change does.** It changes one file, `skills/atrio/RELEASE.md`. The `version:` line goes from `2.6` to
`2.6.1`, and a "Release 2.6.1" section goes on top, in the parts that `docs/releases.md` ("The note") asks for. The
section describes lane G2 only: the guard refuses the command forms listed under `forbidden_commands` in the machine's
private profile. Every sentence stays within G2 (`git diff v2.6 e212cc8 -- skills/`). No part goes beyond G2, so it is
not a CEO matter. But two of its plain statements are false against the code at this head, and the brief requires
every claim to be true.

**Read.**
- The change: `git show 9ade590`, and `git diff origin/main...9ade590`, which touches only `skills/atrio/RELEASE.md`.
- G2: its diff `v2.6..e212cc8` under `skills/` (`atrio_guard.py`, `atrio_paths.py`, `LOCAL.example.md`, the
  contract test), and `docs/atrio-guard.md` at the head.
- The brief's records: `board/briefs/atrio-20261215-1/lanes.md`, backlog item 83, the CEO's go
  (`board/decisions/2026-12-17-go-v2-6-1-tag.md`), scope `/cto/9`, and `docs/releases.md`.
- `/atrio` and the installer: `skills/atrio/SKILL.md` §1, §4 and §5, `skills/atrio/atrio_adopt.py` (copy, drift,
  `installed_version`), and `install.py` (`TAG_RE`, `release_tags`, `version_of`, `release_problem`,
  `render_profile`, profile-create).
- The gauge: `skills/compaction-roleopt/roleopt_gauge.py:183-188`.

There are no skills changes between e212cc8 and `origin/main`.

**Stage 1 (value and placement).** PASS. The release cut is what the CEO's go and `/cto/9` ask for, in the place
`docs/releases.md` names. Its class is code (`classify('skills/atrio/RELEASE.md')` gives `code`). No governing path is
touched.

**Stage 2 (the code and text).** The version line works for everything that reads it:
- `install.version_of` reads `2.6.1`.
- `release_problem(tree, "v2.6.1", ...)` returns None, and a `v2.6` tag on this tree is refused.
- `TAG_RE` sorts `v2.6.1` above `v2.6`.
- `atrio_adopt.installed_version` reads `2.6.1`.

The text uses only allowed characters, and holds no machine path and no personal data. These claims hold against the
code:
- the profile's location;
- no profile, no block, no entry or `[]` refuses nothing;
- a malformed entry or a broken block refuses every shell call;
- file tools are unaffected;
- `$PY`, `${PY}` and `$env:PY` behave as stated;
- `-m pytest` passes;
- `/atrio` replaces a project's copy only with `copy --replace` on the CEO's word;
- an old copy keeps its old behaviour;
- the gauge reports "no values for the … seat" when the block holds only this entry;
- the upgrade and rollback steps.

Two statements are false (Must fix), and four are loose (Should fix, Nice to have).

## Must fix
1. **`RELEASE.md:24`, "The guard refuses a Bash or PowerShell call that runs a listed form", is false for a known
   PowerShell form, and the note leaves out that limit.**
   - With `python` forbidden, `if ($a) {python x.py}` passes. With the interpreter forbidden under `"script": "-"`,
     `try { & "<interp>"} catch {}` passes. The same commands with spaced braces are refused.
   - Backlog item 83 (P1) records this as G2's hole: glued-brace forms pass, and the glued-brace form is the one that
     hung the desk. The note's list of limits (lines 35-38) does not name it.
   - Fix: one sentence in "What changed for a project", saying a command inside a PowerShell script block whose brace
     touches it is not yet refused, while spaced braces are.
2. **`RELEASE.md:30-31` and `:51-52`, "does not write or change your profile: you add the entry yourself", is false
   on a machine with no profile yet.**
   - `install.py` creates `LOCAL.md` from `LOCAL.example.md` when no profile exists (`install.py:439-445`). G2 added
     a `forbidden_commands` block to that example.
   - Rendered with `install.render_profile`, the new profile already holds the entry, with two placeholder forms. The
     guard reads `forms=2`, and the placeholders match nothing.
   - Fix: keep the sentence for an existing profile. Add that on a machine with no profile, the installer creates it
     from the example, which holds this entry with placeholders that match nothing until replaced. Under "How to
     upgrade", write "add or fill in".

## Should fix
1. **`RELEASE.md:41-42`, "refuses every shell call in every project on the machine whose guard is armed", is too
   broad.** A project armed with the 2.6 copy never reads the profile, which line 34 itself says. A main window that
   holds no seat is not judged either (`docs/atrio-guard.md`, "Named limits"). Fix: "every shell call of a role window
   or a sub-agent, in every project that runs this release's guard".
2. **`RELEASE.md:23`, "it also catches the program given no script at all", is loose.** `"<interp>" -c 'print(1)'` has
   no script and passes. The rule is about a program given nothing to run: no script, no `-c` and no `-m`.
3. **`RELEASE.md:45-46`, "What still runs", leaves out the known false refusals.** In PowerShell, a bare `$env:PY`
   (only printing the variable) is refused as "with no program". Item 83 lists more. Add one clause.

## Nice to have
1. **`RELEASE.md:25`, "says in its reason which form it matched".** The reason names the program word as typed, and
   the script word where there is one, not the form itself. Say "names the program, as typed, that it refused".

## Evidence
- The head was exported with `git archive 9ade590` into scratch. The `tools/` and `skills/atrio/tools/` copies are
  byte-equal.
- Probes called `machine_forms` and `refuse_machine_forms` with a temporary configuration folder:
  - `py -3 x.py`: REFUSED.
  - `cat f | <interp> -`: REFUSED.
  - `<interp> <<'EOF'`: REFUSED.
  - `<interp> -c 'print(1)'`: PASS.
  - `<interp> -m pytest -q`: PASS.
  - `${PY} -`: REFUSED.
  - `$OTHER -`: PASS.
  - PowerShell `if ($a) { python x.py }`: REFUSED.
  - PowerShell `if ($a) {python x.py}`: PASS.
  - PowerShell `try { & "<interp>"} catch {}`: PASS.
  - PowerShell `$env:PY`: REFUSED.
  - A broken file, a malformed entry or a misspelled field: refuse-all.
  - An empty list or no entry: forms=0.
  - No profile: no forms.
- The installer: a rendered profile holds `forbidden_commands`, and the guard reads `forms=2`. `py -3 x.py`,
  `python -` and `$PY -` all pass on it.
- Version readers: `version_of` gives 2.6.1, the tag check for v2.6.1 gives none, and v2.6 is refused.
- Allowed text: no disallowed characters, no CR.
- Targeted tests at the head:
  - `skills/atrio/test_atrio_adopt.py tools/test_install.py -k "version or release or profile or upstream or record"`:
    47 passed, 76 deselected.
  - `tools/test_atrio_profile.py skills/compaction-roleopt/test_roleopt_profile_contract.py`: 40 passed.

**Not checked.** The full suite. A live hook in a session (live checks are the TL's). An end-to-end
`install.py --release v2.6.1`, since no such tag exists yet. Whether a release install's profile-create reads the
example from the release folder or from the checkout; both hold the same example at this head.

**Verdict:** FAIL, at `9ade590ca16ffc8c9b749f9846da6b41bd388b02`.
