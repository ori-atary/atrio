---
brief: atrio-20261212-4
branch: issue/atrio-20261212-4-gauge-seats
head: 15cd9042506c10f257514803e480ea26c8b6d4c6
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review of lane B (the gauge's seats) at 15cd9042, round 2: PASS-WITH-MINORS

Recorded by the TL from the reviewer's own result. Class: high-assurance. A fresh reviewer read the delta
`42f57a89..15cd9042` (the fold f9335383 and the table 15cd9042) and what it connects to.

**Stage 1 passes:** part B, in the module that writes the seat files, inside the contract. Only
`roleopt_gauge.py` and two test files change. No dependency.

## Round 1's findings at this head
- **Must fix 1** (a refused claim switched the role): **resolved.** Every refusal hands back the held seat
  (`roleopt_gauge.py:428, 434, 441`), and `_run` keeps the role when that seat's kind differs (`:530-533`). Shown by
  the reviewer's test E1.
- Should 2 (conditional resume line): folded, `:568-570`. Should 3 (`seats` from a worktree): folded, `:654-678`.
- Nice 4: folded, `:562-563`. Nice 5: folded as consult `atrio-20261212-4-tl-2`'s forward line requires,
  `:392`, `:311-318`. Nice 6: `seat_kind` is now called by `_run`, `:531`.
- The seat-name table is byte for byte lane A's at c0b6d9d4 (`tools/test_atrio_guard.py:1438`).

## Must fix
None.

## Should fix
None.

## Nice to have
1. `roleopt_gauge.py:531`, with named seats on only: a window with no seat that types `/demo-tl Bad` gets the
   role `demo-tl` with no seat. One reply can then carry both "no seat was claimed" and, at 62 %, the TL's
   hand-over line (reproduced). The guard refuses a TL with no seat, so nothing is written. Fix: `claim` tells a
   refusal apart from a failure, and `_run` takes no new role on a refusal.

## Independent evidence (the reviewer's own, outside the repository): 111 of 111 checks pass
- E1: a window holding the CTO seat, at 62 %, types five other role commands with named seats off and on. Each is
  refused, and the role, the seat, the hand-over line, the compaction line and the files stay the CTO's.
- E2: twelve invalid-file shapes against the forward line. Each result matches. Lane A's reader at c0b6d9d4 and
  today's guard read the results correctly.
- E3, load plus an injected fault: an invalid file, ten claims at once, two reader threads running lane A's reader
  19,765 times. No torn or locked read, the old holder never returns, generation 10, `replaced` in the right order,
  no temp file left.
- E4: `seats` from `.worktrees/x/skills` without `CLAUDE_PROJECT_DIR` finds the seat, and outside a project it
  reports no seat.
- Ten mutations: all caught by the lane's tests. The lane's tests: `185 passed, 10 skipped` in an export (the
  differential test needs history). The worker's full suite at this head: `2504 passed, 3 skipped`.

**Not checked:** the live harness (SessionStart with `resume`: the TL's live test), the full suite, the non-Windows
lock branch. `docs/seat-files.md:24` is now untrue: the Architect's.
