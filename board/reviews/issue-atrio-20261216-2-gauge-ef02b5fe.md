---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-gauge
head: ef02b5fe9d7965c49a25973af9cedac201279a9f
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261216-2-gauge at ef02b5fe

The v2.7 gauge lane (high-assurance), round 3, narrowed by the CTO's scope ruling `atrio-20261216-2/cto/16` (option
(b)). A fresh reviewer on the top tier read it as a delta from 9907d540; the worker ran on the middle tier. The TL
recorded it from the reviewer's result.

**What this change does.**
- **Learning and the far line are removed:**
  - the learned store, the transcript walk, the 64,000 band and the 30-minute idle clock;
  - their SessionStart block and their state keys;
  - 31 tests, with 2 added, so 257 in the folder.
- **The compaction point** is always the setting less 34,000.
- **The drain bound** stays at 40 minutes. Its comment now cites the Architect's ruling.
- **The environment value:** a digit string over 12 characters is no setting.
- **The docstring** points to backlog item 101.

**Read.**
- The delta, the whole gauge and the lines tests at the head, and the full diff against `main`.
- The prior review, scope `/cto/16`, the consult's forward lines at 5d4c844, and backlog item 101.
- The lane file's M and S sections and its "Part 5's runs".
- The compaction rows of `docs/harness-facts.md`.
- STANDARD §5 and §6.

**Stage 1 (value and placement).** PASS. It is what `/cto/16` ordered, in the right file, at the right class.

**Stage 2 (the code and text).**
- **The removal is complete in the code.** No function, constant, state key, status field or fault path of learning is
  left, and nothing in `skills/` or `tools/` reads a removed key. The leftovers are comments (finding 2).
- **No kept behaviour moved.** 60 random hook sequences give the same output and state as the prior head, apart from
  the two removed keys.
- **One behaviour change:** a value of 13 or more digits is ignored instead of clamped. Its lines sit at or before the
  clamped ones.
- **The other tests are unchanged.** The differential, health and gauge tests are byte-identical to the prior head, and
  the differential test ran.
- **The narrowing matches the ruling.** The diff holds no governing path, dependency or private data.

**The prior review's findings:**
- Must-fix 1 and 2: resolved by removal.
- Should-fix 3, m38 and m45: moot.
- m35: still open (finding 1).
- Nice-to-haves 6 and 7: folded.

## Must fix
None.

## Should fix
1. **`roleopt_gauge.py:682`: no test pins the alarm's percent under an environment value (m35).**
   - With that line removed, all 257 tests pass.
   - Fix: one test. Hand over, then a reading at 429,999 is silent and one at 430,000 gives the alarm.
2. **`test_roleopt_lines.py:19` still describes learning.**
   - Also: the header at `:276` names "a broken store", and `boundary()`'s unused `trigger` parameter at `:106`.
   - Fix: three one-line edits.

## Nice to have
3. `:680-681` with `:255-260`: `effective_setting`'s `return setting` branch is reached only by its unit test, and the
   environment is read twice.
4. `:727`: the floor line's "65%" is not pinned (`NOMINAL_COMPACTION_PCT` at 66 passes).
5. `:86` and `:251`: say that the 100,000 is the harness's floor and that the 12 is a choice.
6. `GAP_DEFAULT` and "the default gap" now name a default for nothing. That is fair while item 101 is near.
7. For the Architect, `:82-84`:
   - The comment's "largest setting-less-count measured" holds only for windows launched with a setting.
   - Where (C - M) binds, a real 39k gap leaves 9.6k against the 11.2k hand-over; 37k leaves 11.6k.
8. For the TL: lane S (`STANDARD.md:419`) and lane K (`compaction-roleopt/SKILL.md:58`) still say the gauge learns.

## Evidence
- **The folder's tests,** from a blob-checked export of the head, with no full suite running: 257 passed in 55.77s.
- **The rule, rewritten from the consult:** 1,971 cases, 0 mismatches; 40 random windows through the hook, 0 mismatches.
  The floor by search is 353,334 (bounds 294,546, 353,334 and 348,616).
- **The live configuration, by bisection, for all three seats:**

  | Gauge | Warning | Hand-over | Compaction | Alarm |
  |---|---|---|---|---|
  | `main` | 531,850 | 580,200 | not kept | 657,560 |
  | this head | 529,950 | 579,950 | 594,550 | 657,560 |

- **A compaction:** 48 records, automatic and manual, at 11 distances from the setting.
  - Every line was the same before and after.
  - Only the session's state file was written.
  - On the prior head's learned store, the head ignored it and left it untouched.
- **The environment:** 32 crafted values, all exit 0 with no fault.
  - The long strings that faulted at the prior head are ignored here.
  - Under 400000, the alarm comes at 430,000.
- **Head against prior head:** 60 sequences, 507 steps, 0 differences.
- **Mutation:** 40 mutants of kept rules, 38 killed. The survivors are findings 1 and 4.
- **The worker's full suite at this head:** 3654 passed, 3 skipped, in 25:20.

**Not checked.** Live behaviour: whether the environment variable reaches a hook. Linux and macOS. The POSIX lock path.

**Verdict:** PASS-WITH-MINORS, at `ef02b5fe9d7965c49a25973af9cedac201279a9f`.
