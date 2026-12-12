---
brief: atrio-20261212-4
branch: issue/atrio-20261212-4-skill-resume
head: 5105600272a6ecf18c4933227b19620e15723a7f
stage: 2
verdict: FAIL
must_fix: [1]
ceo_only: []
---
# Review of lane S (the gauge skill's resume line) at 51056002: FAIL

Recorded by the TL from the reviewer's own result. Class: fast, in a high-assurance brief. One commit on 335df94,
three lines of `skills/compaction-roleopt/SKILL.md` (CEO-gated).

**Stage 1 passes:** it does what `-4/cto/3` asks, in the file `/atrio` and adopters install from. The class is right.

## Must fix
1. `skills/compaction-roleopt/SKILL.md:39`: the matcher `compact|resume` rests on a form `docs/harness-facts.md`
   records only for tool events (row 66). No row or test shows a SessionStart matcher read as a `|` list, or matched
   on `source`. If SessionStart reads it as one exact string, the compaction re-boot line, which works today
   (row 48), goes silent in every project installed from this skill. Fix: a doc citation recorded in the facts, or
   two entries (`compact` and `resume`); a live check turns either into a test.

## Should fix
2. `SKILL.md:56`: the role-skill template still says only "the gauge says this window was compacted". The file now
   says at :40 that the gauge also speaks on a resume. Fix: "compacted or resumed". This is slightly wider than "the
   one line" of `-4/cto/3`.
3. Merge order: lines 39 and 40 describe lane B's gauge. S merges after B, and the CEO's go binds to S's head after
   that.

## Nice to have
4. `SKILL.md:70-73`, `:76-79`: a `session-start` sample with `"source": "resume"` in step 4.2. The measured-facts list
   could say the resume line is not yet measured.
5. Lane B's `roleopt_gauge.py` docstring (line 13 on B's branch) still names only SessionStart(compact).

## Independent evidence (the reviewer's own)
Lane B's gauge at 15cd9042, fed SessionStart input for every source: a role window gets a line on `compact` and on
`resume`, and the resume line says to boot again. Nothing on `startup`, `clear`, `fork` or no source, and nothing
for a window without a role. So the words are true of lane B's code. The claim that a resume drops the skill's hooks
has sources: harness-facts rows 41, 69 (docs) and 149-150 (B5b, B5c).

**Not checked:** the live harness (the matcher form, and whether an interactive resume keeps the session id); the full
suite (stopped at 93 % with no failure).
