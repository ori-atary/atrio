# Review of part C (the governing patch, prepared) round 4: PASS-WITH-MINORS

Recorded by the TL from the reviewer's own result. Class: high-assurance. Round 4 is the narrow round the CEO allowed
(`board/decisions/2026-12-13-part-c-round-4.md`, `-4/cto/10`): `APPLY.md` only. The Architect read it first
(`-4/architect/10`, forward line e349e3a), and the reviewer pressed the Architect's five points.

**Files (sha256, checked at start and end), against repository HEAD 6e5e47a:**
- `part-c.patch` `26f458db1131a85e2b77ff054997781357e92a212e9eb4c130f05b9fd21e596f` (unchanged; live tests 1 and 2
  ran on it);
- `part-c-drill.sh` `97893934c6ddfecc5a8ce5b4b89a7310d6c0140170faec7d7bf9ae1847c6218a` (unchanged);
- `APPLY.md` `48b17472a7b3e472337bdaa83794af4ae93c67d4be86e8fdb91bf513f92a85e4`.

## Round 3's items
- **Must 1** (the pre-check could never fail): **resolved.** It now runs before the clone's undo, with the literal
  `session` command. On a stand-in it gives the named refusal for an unreadable seat file and passes a sound one, and
  its text matches the patched settings line byte for byte.
- Nice A (own session id, a Write call): folded. Nice B (`cp -p --parents`): folded, with `cmp` matching all four.

## Must fix
None.

## Should fix
1. `APPLY.md:199` with `:196`: the road for a window that cannot act (copy the backups back) restores the working tree
   but leaves the patch **staged**. The check at `:196` compares only the working tree, so it reports clean
   (reproduced: `MM` on all four files). The next plain commit in the main checkout, such as "Locked out" step 5's
   repair record, would carry the governing patch to `main`. Fix: add `git diff --cached --quiet -- .claude/settings.json
   .claude/skills` to the check, and on failure run `git reset -q -- <the four paths>`.
2. `APPLY.md:116`: "repair the cause by the named way back". For the `replaced` case, the guard's way back is "type your
   role command in this window". Typed in the CEO's `/atrio` window, that would claim a live seat and replace the
   working holder. Fix: "if this window's session is in a `replaced` list, type no role command here; open `/atrio` in
   a new window".
3. `APPLY.md:154-156`: nothing keeps merge runs out while the patch is staged. `tools/merge.py:951` runs
   `git merge --ff-only` in the main checkout. A merge between step 2.4 and 8.3 (lane A2/B2 changes
   `tools/atrio_guard.py`) would run a guard the drill never judged. Fix: "From step 2.4 to the apply commit, no merge
   run; if HEAD has moved from `<base HEAD>` before step 4, run step 2 again."
4. `APPLY.md:169-170`: step 8.1 gives no rule for a failing suite, and the known flaky test refused 2 of tonight's
   runs. The suite (13 to 15 minutes) also outlasts a 10-minute foreground call. Fix: "It must pass; if that one test
   alone fails, run it once more on its own; any other failure: the way back before the commit. Run the suite in the
   background."
5. `APPLY.md:144-153`: in a loaded role window the skill's hook refuses whether or not `session` runs, so step 4.3
   proves only that no window lost its guard. A crash answer fits neither case. Fix: the three lines name the prefix
   each window saw, and any other answer fails. Optionally, one role window resumed by the CEO gives the `(session)`
   proof live.

## Nice to have
- `APPLY.md:112`: backslash paths break the pre-check's printf and JSON. That is a false stop, never a false pass.
  Write the paths with forward slashes.
- `APPLY.md:112`: an empty `$CLAUDE_CODE_SESSION_ID` passes silently. Prefix the check with `test -n`.
- `APPLY.md:112`: point the probe's `file_path` at `<main checkout>/.claude/settings.local.json`, so a window that
  holds a seat is caught too (tested).
- The pre-check covers only this window. A session holding two seats would be refused. Checked read-only today: none
  does.

## Independent evidence (the reviewer's own, outside the repository)
- A stand-in clone of `origin/main` at 6e5e47a with `core.autocrlf=true`. The extracted bytes match the three hashes.
- Step 2: `--check` and the apply give four files, and the drill gives ALL PASS (13).
- The pre-check on seven stand-in states:
  - sound: passes;
  - unreadable `cto.json`: named refusal;
  - this session in `replaced`: refusal;
  - the session id unset: passes (Nice above);
  - this window holds a seat: passes (Nice above);
  - changed guard: the first check fails.
- Read-only on the live checkout: both parts pass, and no probe file was made.
- Undos: `apply -R --index` is clean, with `cmp` matching all four. The before-commit undo restores all five files
  byte for byte. The backup road leaves the patch staged (Should 1).
- The patched hook, fed by hand: the window's own steps pass. A holder's `.claude/` write is refused with `(session)`.
  A broken seat file refuses the window's `git apply -R`, which is what the pre-check is for.
- Targeted tests on the patched stand-in: `1583 passed`.

**Not checked:** the live harness (two denials on one call; `session` in a loaded role window); `merge --ff-only`,
`commit -- paths` and `revert` over a staged patch, which were refused to the reviewer and read only; step 5's real
edit; the full suite; Linux.
