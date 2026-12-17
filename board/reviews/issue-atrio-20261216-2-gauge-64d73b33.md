---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-gauge
head: 64d73b33bdf3e1f01aee8ffec56c18c53472fa1f
stage: 2
verdict: FAIL
must_fix: [1, 2, 3]
ceo_only: []
---
# Review: issue/atrio-20261216-2-gauge at 64d73b33

The top tier's review of two of the v2.7 gauge lane (high-assurance). The strong tier's review is
`issue-atrio-20261216-2-gauge-64d73b33-opus.md` (PASS-WITH-MINORS). The worker ran on the middle tier. Recorded by the
TL from the reviewer's result.

**What this change does.**
- **The lines:** the gauge places its warning and hand-over in tokens. The hand-over is the earlier of `hand_off_at` %
  and (C - M). The warning is the earlier of five points lower and (hand-over - S), with M = 14,600 and S = 50,000.
- **The compaction point C:** a setting less a gap. The gap is 32,500 until learned at the re-boot after an automatic
  compaction within 64,000 of the setting, and is kept per setting in the state folder.
- **The setting:** the profile's `autocompact`, else the window times `compacts_at`, with the environment variable
  above both.
- **New messages:** a window below the floor is told once per boot, and the TL's warning carries the drain.
- **`status`** shows the lines.

**Read.**
- The diff, five files under `skills/compaction-roleopt/`, and the whole gauge at the head.
- Consult `-17-6` whole, consult `-13-2` parts 1 to 4, the CEO's acceptance, scopes `/cto/3` and `/cto/4`, and the
  lane file's M and S sections.
- `docs/gauge-failures.md`, the compaction rows of `docs/harness-facts.md` and `docs/facts.md`.
- The P2 result of brief `-17-3`, `.claude/roleopt.json` and `/compaction-roleopt`'s skill.
- `main` moved during the review; no commit touched the gauge.

**Stage 1 (value and placement).** PASS. The change serves the accepted rule, in the gauge, at the right class. It holds
no governing or CEO-gated path, no dependency, no machine path and no personal data.

**Stage 2 (the code and text).** The arithmetic is right. No fault in the learned-gap store costs a hook its line. Three
things stop the merge.

**Each line against the rule:**
- `place_lines` agrees with an independent exact computation on 16,896 cases.
- The hook gives the hand-over order at exactly C - M.
- With only a percent known, the input C is 65 % of the window less a gap, not the rule's C (finding 5).

**Existing behaviour:**
- On the live 967,000 window the hand-over stays at 580,200. The warning moves from 531,850 to 530,200, which the
  rule asks for, but it is not named and no test pins it (finding 6).
- The alarm is unchanged unless the environment variable is set.
- The differential mask is narrow.

**Poisoning:**
- A manual compaction, a resume, or a compaction far from the setting is not learned.
- An idle or late compaction within 64,000 is kept, and the last one wins (finding 4).
- The lock holds with eight concurrent learners.
- Nine broken store shapes each keep the reading line and the re-boot line.

**The worker's choices:**

| # | Choice | Ruling |
|---|---|---|
| 1 | Keyed by setting | Accepted |
| 2 | Within 64,000 | Accepted for the 650k class; it does not scale down (finding 4) |
| 3 | Default 32,500 | Accepted as a rounding; it is not the largest measured, 33,148 |
| 4 | The setting's sources | Not the reviewer's to accept (finding 3) |
| 5 | The floor at the first reading | Accepted |
| 6 | Drain bound of 40 minutes | Accepted, marked as a choice |
| 7 | The far-from-expected line not built | Not the reviewer's to accept (finding 3) |

**The floor:** the formula is wrong, not the code. By the rule's own lines, the floor is the largest of
(boot + S)/0.55, (boot + 2S)/0.60 and (boot + M + 2S)/0.65: 294,546, 353,334 and 348,616 (finding 7). The Architect has
since ruled it 353,334.

## Must fix
1. **`roleopt_gauge.py:284`: the learner reads only the last 256 KB, and real compaction records lie further back.**
   - On this machine the record sits 205,108 to 316,147 bytes before the hook's own record. It is outside the tail in
     7 of 21 compactions, and in 4 of the 7 above 600,000.
   - A replay of the 21 in time order ends with C = 691,448, a wrong value that stays.
   - Every test fixture puts the record on the last line.
   - Fix: walk `TAILS` as `used_tokens` does (256 KB, then 4 MB); the replay then ends at 617,771. Add a test with
     the record 300 KB back. If the records are not yet on disk when the hook runs, move learning to the first
     reading after the compaction.
2. **`test_roleopt_lines.py:212`: no test fails when the hand-over goes back to the plain percent.**
   - A mutant with `pct >= line` for `used >= hand_at` at `:738` passes all 83 tests.
   - The assertion matches the warning's own "or at the hand-over line".
   - Fix: assert on `run /demo-tl-oldtonew`, and probe 292,899 (warning) against 292,900 (order).
3. **`:183-238` and `:305-309`: a wrong setting stays silent, and nothing on record accepts that.** The row names
   `-13-2` §2.2, which has four parts. Only the environment variable is built. Missing are:
   - the settings files;
   - the harness's default;
   - the line said once for a first compaction far from where it was expected.

   **How it fails:** a window set at 500,000 compacts near 467,000 with no warning and no hand-over, every cycle,
   silently. Counts of 691,448 and 710,772 against 650,000 are in this machine's history.

   **The fix, either one:**
   - an Architect's forward line narrowing the row, with the rest named as a backlog item;
   - or the once-said line for an automatic, non-idle compaction more than 64,000 off.

   Idle compactions here came 54.8 minutes or more after the last reply, and full ones within 1.9 minutes.

## Should fix
4. **`:305-316`: the last compaction wins, and no test covers idle or late ones.**
   - A count of 691,448 is kept as gap -62,898.
   - At the live setting, an idle compaction at 570,000 moves all three seats to 505,400 and 555,400.
   - The comment at `:83-84` holds only above about 564,000.
   - Fix: drop a compaction that came more than about 30 minutes after the last reading, and ask the Architect about
     high counts.
5. **`:196` and `:229`: with only a percent, the setting is 65 % of the window, where the rule calls that C.**
   - For a 400,000 window the lines are 162,900, 212,900 and 227,500, against the rule's 190,000, 240,000 and
     260,000.
   - It is safe, but the choice is not marked.
   - The stored gap is measured against the gauge's setting, not the harness's: it would read 11,012 where the real
     gap is 32,462. Lane K must take `pre_tokens` as the measure.
   - Fix: mark the choice, and keep the setting's source in the record.
6. **No test pins the live configuration.**
   - A mutant that treats the whole window as the setting passes.
   - Fix: a hook test at 967,000 and 65 with no profile value: 530,200, 580,200 and 596,050, and 580,200 still after
     a learned 617,538.
   - Name the 1,650-token move of the warning.
   - The hand-over stays at 580,200 by a margin of only 1,250. A default gap of 33,750 or more moves it.
   - The docs for the Architect: `docs/gauge-failures.md` ("The legacy road") and the table in consult
     `ceo-trio-20261211-2-2`.
7. **`:255-265`, the floor:** the three-bound result above, for the Architect. Also suggested: check the lines
   themselves (warning less boot against S), which catches a 1M window set at 200,000.
8. **Four mutants survive:**
   - the environment ignored when learning (`:700`);
   - an older automatic record read behind a newer manual one (`:301`);
   - learning on a resume;
   - a window-only profile taken as its own setting (`:229`).

   Add one test each.

## Nice to have
9. **`:235-238`, the environment value:**
   - `'²'` raises, and monitoring fails;
   - `65` gives lines of 1;
   - a value above the window blocks the alarm.

   Fix: `isascii()`, a floor of 100,000, and a cap at the window.
10. **The numbers:**
    - `:12` still says "15k-20k";
    - `:82`'s 32,500 is unmarked;
    - `test_roleopt_lines.py:164` says "today's profile" and 617,500, against the measured 617,538 and 617,714;
    - `:56` is named at_300k but tests 250,000.
11. **`:699`:** a learning fault leaves no trace. Use `note_fault(..., say=False)`.
12. **`:669`:** the summary brief says "handed over at its 60% line" in a window whose line moved earlier.

## Evidence
- **The gauge's tests at the head:** 251 passed in 1:44.
- **The rule, computed independently:** 16,896 cases, 0 mismatches. Four rule mutants give 1,144, 13,680, 16,888 and
  24 mismatches.
- **The live configuration, by bisection:**
  - base: order first at 580,200, warning at 531,850;
  - head: order at 580,200, warning at 530,200;
  - at 531,000 the head warns and the base says nothing.
- **The trigger at C - M** (a 500,000 window set at 340,000):
  - head: 292,899 gives the warning, and 292,900 the order;
  - mutant: 292,900 gives the warning.
- **The tail:** 7 of 21 compactions lie outside 256 KB (max 316,147, min 205,108), 4 of them above 600,000. The
  replay misses 617,771 at 283,531 bytes back and ends at 691,448. With 4 MB, it ends at 617,771.
- **Learning:**
  - a real fire at 617,538 is learned;
  - an idle compaction at 570,000 is learned (wrong);
  - a jump to 690,000 is learned as gap -61,450;
  - a manual compaction, a record 300 KB back and a resume are not learned.
- **Idle against full:** of 21 records, 14 came 54.8 to 391.9 minutes after the last reply, all at 210,333 to 500,535.
  Seven came within 1.9 minutes.
- **The store:** nine broken shapes all kept their lines. Eight concurrent learners all exited 0 and kept 8 of 8.
- **Mutation:** 22 mutants, 16 killed. Six pass the 83 tests: m13, m14, m16, m18, m19, m20.

**Not checked.**
- Live behaviour: whether the compaction record is on disk when the SessionStart hook runs, and whether the
  environment variable reaches a hook when it comes from a flag or a settings file.
- The full suite. Linux and macOS.

(The TL adds, from the part 5 run S1 at 929152f: these hooks DO fire for a sub-agent's compaction, carrying its
`agent_id` and the parent's `session_id` (folded as finding 13 in the TL's round-2 brief).)

**Verdict:** FAIL, at `64d73b33bdf3e1f01aee8ffec56c18c53472fa1f`.
