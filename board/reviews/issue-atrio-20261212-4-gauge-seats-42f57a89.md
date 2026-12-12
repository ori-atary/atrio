---
brief: atrio-20261212-4
branch: issue/atrio-20261212-4-gauge-seats
head: 42f57a89246e08e3990df1cdc97af9270e828ffa
stage: 2
verdict: FAIL
must_fix: [1]
ceo_only: []
---
# Review of lane B (the gauge's seats) at 42f57a89: FAIL

Recorded by the TL from the reviewer's own result. Class: high-assurance. Two commits on bfee618, four files under
`skills/compaction-roleopt/`, no governing, CEO-gated, docs or board path, no dependency.

**Stage 1 passes:** part B of the brief, in the module that already writes the seat files, inside consult
`atrio-20261212-4-tl-2` §2. The class is right.

## Must fix
1. `roleopt_gauge.py:525-528`: **a refused claim still switches the gauge's role.** A window holding `cto` that
   types the TL command is correctly refused ("already holds the cto seat"), but `_run` records the TL key as the
   window's role. Its compaction line then reads "It holds the cto seat. Invoke the demo-tl skill ...", and its
   hand-over line points at `/demo-tl-oldtonew`, which could overwrite the real TL's hand-over. The same happens with
   named seats on, when a CTO window types a bad TL name (refused at :423-431 before the held-seat check). The test
   `test_the_seat_is_in_the_session_state` checks `seat` but not `role`. Fix: `claim` returns the held seat on every
   refusal, and `_run` does not take the new role when that seat's kind differs from the command's. Add a test on
   `role` and on the compaction line's skill.

## Should fix
2. `roleopt_gauge.py:561-563`: the resume line asks for a re-boot only "if the guard asks for it". No guard asks, and
   a resume drops the skill's hooks (the docs; B5b and B5c). Fix: make the line unconditional, like the compaction
   line.
3. `roleopt_gauge.py:650`: `seats` reads `CLAUDE_PROJECT_DIR`, else the current folder. That variable is absent in a
   role's Bash shell, so from `.worktrees/x` the TL's own session gets "holds no seat" with exit 0 (reproduced). Fix:
   walk up to the first folder that has `.claude/atrio/seats`, and print the folder read.

## Nice to have
4. `roleopt_gauge.py:555-557`: with the seat file missing (not unreadable), the re-boot line still names the state's
   seat (an injected fault: `tl.json` deleted after the claim). Use the state's seat only when the file exists.
5. `roleopt_gauge.py:390`: a file with a valid holder but an invalid `generation` loses its holder: the holder is
   neither kept nor moved into `replaced`, so the guard would let that window through. This is the contract as
   written. Only a hand-edited file causes it. A contract question for the Architect.
6. `roleopt_gauge.py:275`: `seat_kind` has no caller outside tests. Finding 1's fix gives it one.

## Independent evidence (the reviewer's own, outside the repository, on the exported head): 11 of 14 checks pass
- T1, a second role command in a seated window: no new seat file, but the role is wrong (finding 1).
- T2, load: 12 sessions claim `tl` at once while a thread rereads the file about 26,000 times. Generation 12,
  `replaced` holds exactly the 11 others, no torn read, 23 sharing violations absorbed by the guard's retries, no
  temp file left.
- T3, injected fault: seat file deleted after the claim (finding 4).
- T4: today's guard `_check_seat` reads the new files. The holder passes; the replaced session is refused.
- T5, negative: a replaced window's resume line names no seat.
- The lane's tests: `147 passed, 10 skipped` in an export (the differential test needs history); `10 passed` for it
  in a clone.

**Not checked:** the live harness (whether `--resume` keeps the session id and fires SessionStart with `resume`: the
TL's live test), lane A's reader, the full suite, the non-Windows lock branch.
