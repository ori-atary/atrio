# Review of part C (the governing patch, prepared) round 2: FAIL

Recorded by the TL from the reviewer's own result (Opus, a model other than the worker's). Class: high-assurance.
This is part C's second failed round. Under STANDARD §6 the lane stops, and the TL brings the CTO options.

**Files read (sha256, checked at start and end):** `part-c.patch`
`8258ab520dc9a8604e230621b9293a98311e446a769a37d4f746696ee0cf23d1`, `APPLY.md`
`08271538683abac4f6a285cf39a800f92bdf30571cdb01a854eb312d0b7b47c1`, `part-c-drill.sh`
`74a64aa6e49558ffc412261eb5d7f62d91ecda99bcca49cf8049651a02af8d4e`. Base 1d1be7e. Tested with lane A at 3d59155b,
lane B at 4aa68ff and lane S at 9d12c426.

**What holds:** the patch touches the four files only. The skills' hook lines are byte for byte the same. `APPLY.md`
follows the CTO's order (the drill on a clone before anything live), and stage 1 passes.

## Round 1's findings
- M1 (live before the drill): **resolved**. M2 (a seat taken): **resolved**: the live seat files were untouched in
  every run.
- S1 (line endings): folded. S2 (order and file check): folded.
- Nice items: folded. One is only partly folded: each hook's part. The `role` part is still untrue (Should 1 below).

## Must fix
1. `APPLY.md:43` with `:165`: `<part C commit>` is defined as the board commit that holds the patch, and the undo
   after the commit says `git revert <the part C commit>`. Followed literally, it removes the patch files from the
   board and leaves `.claude/settings.json` on `session`, with no check to show the rollback failed. Fix: name the
   step 8.3 commit separately (`<apply commit>`), revert that one, and add
   `git diff --quiet <base HEAD> -- .claude/settings.json .claude/skills`.

## Should fix
1. Patch `:32`, `:74`, `:116` and `APPLY.md:24-25`: "refuses any call while no seat file names you or another session
   holds your seat" is untrue of the `role` hook. It allows a Read and `echo hi` in both cases (reproduced). Step 5's
   unchanged "With no seat file the guard refuses every call" now reads as if `session` refused an unseated window. A
   replaced session's shell write to `docs/` passes. Fix: both hooks refuse the same calls (file writes, spawns,
   messages, merges and pushes), and differ only in when.
2. `APPLY.md:64-99`, `:106-111`: the drill on a clone never sees the live checkout's `tools/atrio_guard.py` or the
   live seat folder. An unreadable live seat file at the moment of the apply refuses the CEO's `/atrio` window every
   Bash, Write and Edit, its own `git apply -R` included (reproduced). Fix: a read-only pre-check before step 4, with
   `git diff --quiet HEAD -- tools .claude/atrio.json` and the clone's patched hook fed one Bash input with
   `CLAUDE_PROJECT_DIR=<main checkout>`, which must print nothing and exit 0.

## Nice to have
1. `part-c-drill.sh:9-11`: an empty second argument passes the empty-folder test, and then writes at the drive root
   and runs `git add`/`commit` in the current folder. Guard both arguments.
2. `part-c-drill.sh:53`: check 5b also needs "no longer holds the tl seat".
3. `APPLY.md:37`: "its last two bullets" should read items 2 and 3.
4. `APPLY.md:97-98`: stop unless `lanes.md` records live test 1 PASS against this patch's hash.
5. `APPLY.md:49-52`: name lane A2/B2 in the merge pre-check, or leave it to the CTO's READY line.
6. `APPLY.md:147-148`: the config commit (window step 6) comes after 8.3 and uses `git commit -- .claude/atrio.json`.

## Independent evidence (the reviewer's own, outside the repository)
- A stand-in main checkout with `core.autocrlf=true` and lanes A, B and S added.
- The committed bytes extracted from the index match the reviewed hashes. A checked-out copy hashes differently
  (`0766e7b0...`), so the extraction is needed.
- On a second clone: `apply --check` and the apply exit 0, four files, CRLF kept, the drill ALL PASS with 13 checks,
  and the undo is byte for byte.
- Injected faults: the patch with a guard from before lane A fails every hook check; lane A's guard with the old
  settings line fails checks 2, 5b, 6, 8 and 11.
- The reviewer's own inputs:
  - the `/atrio` window may edit local settings, apply, commit and push;
  - holders' boot writes under `.claude\` are refused with `(session)`;
  - the TL's state commit and push pass;
  - the Should 1 and 2 cases reproduced.
- Tests on the patched clone: targeted `1583 passed`; full suite `2666 passed, 3 skipped`.

**Not checked:** the live harness (live test 1), the after-commit `git revert` actually run, the merge tool's
fast-forward while the patch is staged, the final merged `main`, the user settings' hooks, Linux.
