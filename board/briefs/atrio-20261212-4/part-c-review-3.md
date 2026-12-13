# Review of part C (the governing patch, prepared) round 3: FAIL; part C parks under `-4/cto/8`

Recorded by the TL from the reviewer's own result (Opus, a model other than the worker's). Class: high-assurance.
This was the last round allowed by the CTO's stop rule (`-4/cto/8`, kept in `/9`).

**Files read (sha256, checked at start and end):** `part-c.patch`
`26f458db1131a85e2b77ff054997781357e92a212e9eb4c130f05b9fd21e596f`, `APPLY.md`
`7edada4674ec33fea4497ea235aa656652ccaf2bbff3e5071cccc2baffe96db4`, `part-c-drill.sh`
`97893934c6ddfecc5a8ce5b4b89a7310d6c0140170faec7d7bf9ae1847c6218a`. Base 3d1ef77.

**What holds:**
- The patch changes one word in `.claude/settings.json` (`subagent` to `session`) and the boot words of the three
  role skills, and touches no other file.
- Everything above `## Boot` hashes the same before and after.
- Stage 1 passes.

## Earlier findings
- Round 1: M1, M2, S1 and S2 are resolved. The Nice items are folded.
- Round 2: M1 (the undo reverted the wrong commit) is **resolved** (`APPLY.md:47-50`, `:191-193`, as `-4/cto/9` asks).
  S1 (the boot words) is folded as ruled, with Nice C below remaining. S2 (the pre-check) was **added but is not
  resolved**: see Must 1. Nice 1 to 6 are folded.

## Must fix
1. `APPLY.md:102-105` with `:111-114`: step 2.4 reverts the clone ("then thrown away"), and step 2.5 then takes "the
   clone's patched hook command" from it. That command is now the `subagent` line, or only the live file's `subagent`
   line is left. The `subagent` entry returns 0 silently for any main-window call, so the pre-check passes whatever
   the live seat files hold. Reproduced: with an unreadable `cto.json`, the reverted clone's command printed exit 0,
   while the `session` command gave the named refusal. The cost is the lock-out the pre-check exists to prevent: the
   CEO's window is refused every Bash, Write and Edit, its own `git apply -R` included. Fix (two lines): run step 2.5
   before 2.4, and write the literal command into it
   (`"$ATRIO_PY" -I "$CLAUDE_PROJECT_DIR/tools/atrio_guard.py" session || exit 2`).

## Should fix
None.

## Nice to have
- A. `APPLY.md:111-112`: the pre-check uses a made-up session id and a Bash call. If the `/atrio` window's own session
  is in a `replaced` list, its Writes and its step 5 Edit are then refused (reproduced; not a lock-out, since
  `git apply -R` passes). Fix: use `$CLAUDE_CODE_SESSION_ID` and a Write-shaped input.
- B. `APPLY.md:80`, `:125-126`: "`cp -p` the four files" with a flat copy keeps one of the three `SKILL.md` files.
  Fix: `cp -p --parents`.
- C. The boot words (patch `:28-30`, `:72-74`, `:116-118`; `APPLY.md:22-24`):
  - the list of judged calls leaves out protected shell writes and harness starts;
  - "a plain command passes in both" fails when a seat file is unreadable and the window holds no sound seat.
- D. `APPLY.md:163-164`: step 8.1 needs a line for a failing suite ("must pass; otherwise take the way back before
  the commit").
- E. `APPLY.md:48-50`, `:169-170`: the window's record (step 9) should note `<base HEAD>` and `<apply commit>`.
- F. `APPLY.md:191`: `git revert` stops on a dirty shared index. It fails safe; one clause on retrying would help.
- For the CTO, outside the three files: `atrio-window.md` step 1 says the review is in `board/reviews/`; it is in the
  brief's folder.

## Independent evidence (the reviewer's own, outside the repository)
- A stand-in clone of `origin/main` (9c8397f) with `core.autocrlf=true`. The extracted bytes match all three hashes.
- Step 1 would stop today, as it should: `lanes.md` has no live test 1 record against this hash yet.
- On the clone: `--check`, the apply, the drill (ALL PASS) and the undo (`cmp` on every file) all pass. The drill
  fails on an unpatched clone.
- The pre-check: a sound stand-in passes; an unreadable seat file and a seat file that is a folder give the named
  refusal; the reverted clone's command passes silently (Must 1).
- On the live checkout, read-only: both pre-check parts pass, and the TL holder's `.claude/` write is refused by
  `(session)`. No probe file was created.
- 18 of the reviewer's own hook inputs: with a broken seat file, the window's Write and `git apply -R` are refused;
  with sound seats, the window may write, apply and revert; holders' governing writes and replaced sessions' writes
  and pushes are refused.
- Steps 3 and 4 and the undo before the commit: four files, byte for byte. Targeted tests: `1583 passed`.

**Not checked:** the live harness; the after-commit `git revert` and `git commit` themselves (refused to the
reviewer); step 5's edit; lane S merged; the full suite; the merge tool's fast-forward while the patch is staged
(read in code only: `--ff-only`); Linux.
