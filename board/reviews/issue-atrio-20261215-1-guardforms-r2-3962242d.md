---
brief: atrio-20261215-1
branch: issue/atrio-20261215-1-guardforms-r2
head: 3962242d258bc7ab6b6bf1fc8d613ecbe9c701c7
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261215-1-guardforms-r2 at 3962242d

- **Brief:** `atrio-20261215-1`, lane G2. Class: high-assurance. No CEO-gated path.
- **Head read:** `3962242d258bc7ab6b6bf1fc8d613ecbe9c701c7`, on main at 902234c.
- **Reviewer:** a fresh `atrio-reviewer` on Fable (the worker is Opus), 2026-12-15, with independent evidence.
- **Verdict: PASS-WITH-MINORS.**

## What this change does
- The guard reads `forbidden_commands` from the private installation profile's values block. It refuses a Bash or
  PowerShell call that runs one of those forms, for every role and sub-agent.
- The reader lives in `tools/atrio_paths.py`.
- The forms are data, matched against the parsed command.
- A broken or unreadable profile refuses every shell call, and names the way back.

**Stage 1:** pass. The Architect's five points are all met. No governing path, no new dependency, no docs edit.

## Must fix
None.

## Should fix (all three folded: the lane is high-assurance)
1. **Stdin without the dash** (`tools/atrio_guard.py:992`, `:1128`): `"<interp>" <<'EOF'`, `cat f | "<interp>"` and the
   bare interpreter read stdin as `-` does, and the key cannot express them. This is the natural retry after a
   refused `-`.
2. **A PowerShell here-string commit message is refused** (`:1096`) when its body mentions a launcher.
3. **PowerShell launchers that pass:** in an assignment (`$r = python x.py`) or a script block (`try { ... }`,
   `ForEach-Object { ... }`).
4. **The draft profile line, outside the diff:**
   - a values block holding only `forbidden_commands` makes the gauge report "no values for the tl seat" in every
     role window, so the draft must be the whole section with the example's `seats` placeholders;
   - every variable must be named in both spellings.
   **Corrected in the lane file.**

## Nice to have
- `:388`: an odd escaped quote can keep quotes on the program word.
- A line continuation before `-` passes.
- `${env:PY}` is not read as `$env:PY`.
- Two false refusals: `LANGS=(python go rust)`, and a `case` label `python)`.
- `tools/atrio_paths.py:260`: a heading with a mistyped fence reads as "no block" here, while the gauge calls it a
  fault.

## Evidence (the guard run as the hook runs it: hook JSON on stdin; six callers by entry)
- **Bash forms:** 118 x 6, all refused.
- **PowerShell forms:** 41 of 42 refused; the one miss is Should-fix 3.
- **Near-misses:** 116 Bash and 22 PowerShell, x 6, all pass.
- **The profile rows:**
  - no file, folder, heading, fence or key, or `[]`: nothing refused;
  - 21 broken, malformed or unreadable rows: every shell call refused, with the way back named;
  - non-shell tools, the profile's own editing included, always pass.
- **The CEO's window:** a window with no seat passes in every row.
- **Fuzz:** 6,000 profiles and 120,000 command texts, with 0 crashes.
- **The parser change:** 46,432 decisions compared, base against head with no profile, with 0 differences.
- **Mutations:** 38 of 39 killed; the survivor is equivalent for `-`.
- **The contract:** 200,000 random texts. The readers agree on values and differ only on "heading, no fence".
- **The rest:** the copies are the same blob, the allowed-text rule holds, the example holds placeholders only, and
  nothing private is in the diff.

## Tests
- Full suite at the head: `3459 passed, 3 skipped`.
- The lane's three test files: 450 passed.

## Not checked
- A live hook in a real window.
- A file locked by another process.
- The branch on the current main.
- Non-Windows systems.
