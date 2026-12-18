---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-lines
head: 22b6ea6487b0257c1bfa302a656dd56d0b5414cc
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261216-2-lines at 22b6ea64

Lane Lines of v2.7 (backlog item 124's gauge part; scope `/cto/62` to `/cto/64`), code class: one full review (Fable)
on base df1872f. Recorded by the TL from the reviewer's own result.

**Verdict: PASS-WITH-MINORS.** No must-fix; three should-fix, four nice. This head does not merge as it stands: on
its base it fails one test of the full suite (main's STANDARD said 14,600). It merges rebased onto main after Lane
Cycle-Text (63beb2d), and the rebased head needs a delta review.

## What the change does
- **The lines:** they come down from the auto-compact setting in tokens:
  - compaction point = setting - 34,000;
  - hand-over line = that - 20,000 - 16,000;
  - short-step line = that - 50,000.
- **The values:** boot load 123,000, hand-over room 16,000. The floor is 223,000 of range and 293,000 of setting.
- **The setting:** from the profile's seat, then a new `autocompact` key, then the old keys for one release, with a
  note in `status`.
- **The text:** the alarm, the repeated order, the floor line and `status` are in tokens and in the picked names.
  States and event names are unchanged.

**Stage 1: pass.**
- It serves the CEO's named lines, in the one gauge, and removes more percent code than it adds.
- Eight paths, all code class; none governing or CEO-gated.

## Must fix
None.

## Should fix
1. **The alarm blames a launch line where the launch is not the cause** (`roleopt_gauge.py:1816-1822`).
   - **Only one way named:** the text names only the launch flag `--autocompact`. A panel window has no launch line;
     it takes `autoCompactWindow` from the settings files.
   - **A false alarm on gate 2's path:** a hand-over that gate 2 delayed gets the alarm at once ("Tell the owner").
     Reproduced: nine holds, then `handed-off`.
   - **A derived number:** with the old keys the number in the text is derived, so nobody launched with it.
   - **Fix:** state the fact and name both places, with no derived launch line. For the gate 2 case, keep the
     reading at `handed-off` and alarm only after it has grown, or name the limit in the comment.
   - **Tests that pin the text:** `test_roleopt_differential.py:45-47`, `test_roleopt_gauge.py:134-140`.
2. **A role's own `hand_off_at` is dropped without a word in the window** (`:1673`, `:1776-1777`, `:154`).
   - **How it fails:** `usable_tokens` 967000, `compacts_at` 65, role `hand_off_at` 40. The hand-over line moves
     from 386,800 to 558,550, and only `status` says so. Any value under 58 moves later.
   - **Fix:** say the note once per boot in the window, as the floor line is said.
3. **`status` names the wrong source of the setting** (`:425`, printed at `:2008`).
   - **How it fails:** a profile seat without `autocompact` plus a project `autocompact` prints "setting from
     profile". With only old keys, `status` contradicts itself.
   - **Fix:** pass the setting's own source at `:425`, and move `test_roleopt_health.py:118-124`.

## Nice to have
1. The example at `roleopt_gauge.py:6` is `{"autocompact": 330000`, and `test_roleopt_lines.py:53` is named for 330k.
   The reference setting is 400,000: copied as written, the example puts the hand-over at 260,000.
2. `:1817` says a reading at the setting "means it did not" compact. `docs/harness-facts.md` has one headless run
   compacted above its flag. Use "most likely".
3. Leftover wordings: `:1812` "the project's own setting" when the number is the built-in default; `:152` "comes
   from the old keys" in that case; `:2010` "capacity not yet known".
4. Files outside the diff, before the signing run:
   - `tools/signing/sign_config.json:5-6`: its 294,000 is 1,000 over the floor, and the lines move to 174,000 /
     224,000.
   - `sign_workload.py:39` requires `hand_off_at`.
   - `sign_fixture.py:155-157` writes the old keys.
   - `signing_scenario.py:18` models the old lines.
   - `sign_marks.py:49-51` uses the working names.
   - `docs/gauge-failures.md` lines 12, 37, 69, 80, 90 and 138 still describe percents (the Architect's).

## The five judgments
1. **The two changes past the brief are in scope** (consult `-18-3` part 3: "the alarm, the reminder and every
   printed line in tokens") **and right in value:**
   - **The alarm at the setting:** it leaves at least 15,000 of margin over the measured gaps. The exception is
     should-fix 1.
   - **The repeat each 10,000:** at most three repeats on tool calls, one inside the hand-over room.
2. **The old-key fallback holds.** 967,000 x 65 % = 628,550; lines 508,550 / 558,550 / 594,550. `status` prints the
   note naming `autocompact`, exit 0, with no percent sign.
3. **Merge order confirmed.** A three-way merge with af10dc7d conflicts only in
   `skills/compaction-roleopt/test_roleopt_lines.py`, `test_the_skill_text_names_the_gauges_gap`. Take Cycle-Text's
   line: `assert f'the harness gap of {G.GAP_DEFAULT:,} tokens' in text`. The strict xfail's condition is already
   false with this gauge. Removing the marker (`test_atrio_templates.py`: three comment lines, `GAUGE_BY_PERCENT` and
   the decorator) is clean-up and keeps the file green. The last commit's report goes stale and is restated.
4. **The gates hold at the reference setting 400,000** (lines 280,000 / 330,000 / 366,000):
   - **Gate 5:** refuses a 33k read at 300,000, naming 30,000 of room; passes a part and the state file.
   - **Gate 2:** holds from 280,000, not at 279,999, and never a manual compaction.
   - **Gate 4:** refuses the TL from 280,000.
   - **Gate 1:** reads no line.
5. **Hygiene:** clean.

## Evidence the reviewer ran
- **Targeted suite at the head:** 553 passed, 20 skipped (the differential tests); the differential tests in a clone
  passed, 20 of 20.
- **This branch alone against main's standard tests:** 1 failed (`14600 == 16000`).
- **Cycle-Text's two test files against this gauge:** 129 passed.
- **A simulated rebase onto af10dc7d, the whole suite:** 5501 passed, 4 skipped. With the marker removed, 164 passed
  in the three files.
- **Mutations:** 19 of the gauge, all caught.
- **The reviewer's own checks of the arithmetic, the floor and the hook paths:** none failed.

**Not checked:** a live role window; the signing run; the rebase against 63beb2d itself; other projects' configs;
the docs.
