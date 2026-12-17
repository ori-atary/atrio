---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-gauge
head: 64d73b33bdf3e1f01aee8ffec56c18c53472fa1f
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261216-2-gauge at 64d73b33 (Opus)

The v2.7 gauge lane is high-assurance and gets two independent reviews. This is the strong tier's; the top tier's
is recorded beside it. The worker ran on the middle tier. Recorded by the TL from the reviewer's result.

**What this change does.** The gauge now places its warning and hand-over lines in tokens, by the accepted rule:
- **The compaction point** is the setting less a gap: 32,500 by default, then the gap learned per setting in
  `learned/compaction-gaps.json`.
- **The hand-over** is the earlier of `hand_off_at` % and (compaction - M).
- **The warning** is the earlier of (the hand-over line - 5 points) and (hand-over - S).
- `CLAUDE_CODE_AUTO_COMPACT_WINDOW` beats the profile.
- **A window below the floor** is told once per boot.
- **The warning** names the step rule, and the drain for the TL.
- **`status`** gains a lines part.
- **The tests:** 26 new ones in `test_roleopt_lines.py`. The differential test masks the warning's body and ignores
  two new state keys.

**Read.**
- The diff and the whole gauge at the head, the five test files, STANDARD §5 and §6, the scopes `/cto/3` and `/cto/4`,
  the lane file's M and S sections, consult `-17-6` whole, consult `-13-2` §2.2 and §3, and the CEO's decision.
- `docs/facts.md`, `docs/gauge-failures.md`, the compaction rows of `docs/harness-facts.md`, and
  `.claude/roleopt.json`.
- The 23 commits on `origin/main` since the base. None touches the gauge or these docs.

**Stage 1 (value and placement).** PASS. The change is the consult's gauge row, in the named file. The class
(high-assurance) is right. It adds no governing path and no dependency, and holds no personal data or machine path.
It delivers part of "the real compaction point" (finding 4).

**Stage 2 (the code and text).**
- **No hook can raise or block a role.** Each entry point was fed corrupt, empty and wrong-typed state and gap files,
  bad `preTokens`, odd environment values, and extreme profile numbers. Every run exited 0, and the re-boot line
  survives a broken learned folder. The one input that stops monitoring is the environment value `²` (finding 5).
- **No deadlock.** The two locks are always taken in the same order, each with a bounded wait.
- **The weak points** are the rule's edges and the tests (findings 1 to 3).

## Must fix
None.

## Should fix
1. **The TL's drain is never said when one reading jumps past the warning** (`roleopt_gauge.py:738-756`).
   - The drain is attached only to the warning branch. A jump from below the warning to past the hand-over fires the
     hand-over branch, with `fired = ['soon','line']`, and the warning never comes.
   - Probe: a TL at a 1M window and autocompact 682,500, read at 540,000 and then 601,000, gives the hand-over line
     with no drain.
   - Fix: on a TL, when the hand-over fires and the warning has not, append the drain. Add a test for the jump.
2. **Four defensive paths are right but untested.** Each of these mutations passes every test:
   - M20: the `suppress` around `learn_gap` removed (`:699-700`). With a `learned` path that is a file, the re-boot
     line becomes a fault line.
   - M21: no dict check on a gap record (`:275`). The window hears "not being watched".
   - M4: no range check when a gap is read (`:276`).
   - M17: learning under the profile's setting while the environment pins another.

   Fix: test the re-boot line and the default lines for:
   - bad, list, non-dict, bool and out-of-range gap files;
   - a `learned` path that is a file;
   - learning under a pinned environment setting.
3. **A floor value is pinned "as found" against the rule's purpose** (`test_roleopt_lines.py:67-72`). At 348,616 the
   warning lands 47,170 after the boot, under S. The smallest window that leaves a full step is 353,332, so windows
   from 348,616 to 353,331 hear nothing.
   - The code follows the formula. The formula has the gap, because the 60 % line binds before (C - M) above about
     292k.
   - Fix: have the Architect rule, and have the test cite the ruling.
   - (The Architect has since ruled; see `-16-2/architect/2` in the lane file. The floor becomes 353,334.)
4. **Part of §2.2 is missing, and a far-off compaction is dropped without a word** (`:83-85`, `:305-316`, `:709-715`).
   - The settings files are not read.
   - An automatic compaction more than 64,000 from the expected point is ignored. §2.2 says it is "said once, in the
     window".
   - Example: a panel window with no setting, on the legacy numbers, compacts near 367k with no hand-over, every time
     and silently. `status` prints a compaction point as if known.
   - Fix: on an automatic, non-idle compaction past that gap, say once that it came far from the expected point. Or
     record the settings reading as out of scope with the Architect.

## Nice to have
5. **The environment value:** `isdigit` accepts `²`, so use `isdecimal`. Clamp the value to 100,000 at least and to
   the window at most: with `50000`, every prompt repeats the hand-over line, and with a huge value the alarm never
   fires.
6. **The learned gap is "last one wins", keyed by setting where §2.2 says by model.**
   - A small learned gap can put the hand-over after the real compaction where (C - M) binds.
   - An idle-like automatic compaction at a low setting is learned: a 292,500 setting with a compaction at 240,000
     was learned as 52,500.
   - This needs the Architect's ruling.
7. **A test name:** `test_at_300k_the_minimum_m_moves_the_hand_over_too` tests 250k.
8. **Loose or missing pins:**
   - `test_roleopt_health.py:99-102` accepts any hand-over up to 301k.
   - The legacy 967k lines (warning 530,200, hand-over 580,200), this repository's live configuration, are pinned
     nowhere.
   - Mutations M6, M22 and M23 survive.
9. **Drifted text:**
   - The docstring's "15k-20k below" contradicts `GAP_DEFAULT`.
   - The pre-compact line "handed over at its {line}% line" is wrong once (C - M) binds.
   - `docs/gauge-failures.md` and `docs/facts.md` are for the Architect after the merge.

## Evidence
- **The head's suite,** from a `git archive` export: 251 passed in 56s.
- **The mutation runs,** one at a time against a baseline of 83 passed. 26 mutations were run:
  - caught: M1, M2, M3, M5, M8 to M16, M18, M24, M25;
  - survived: M4, M6, M17, M20, M21, M22, M23;
  - survived, but covered or equivalent: M7, M26.
- **The probes:**
  - environment `²`: "context monitoring failed: ValueError";
  - environment `50000`: compaction 17,500, hand-over 2,900, warning 1;
  - at the floor: the warning at 159,170, 47,170 after the boot; the smallest window that leaves one step is 353,332;
  - the TL's jump to 601,000: the hand-over line with no drain.

**Not checked.**
- Live behaviour:
  - whether `SessionStart(compact)` finds its boundary within the last 256 KB of the transcript;
  - whether `--autocompact` reaches hooks as the environment variable;
  - where the panel fires with no setting.
- The POSIX lock path.
- The full suite.
- T1 to T3.

**Verdict:** PASS-WITH-MINORS, at `64d73b33bdf3e1f01aee8ffec56c18c53472fa1f`.
