---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-cycle-text
head: 62a8b84c59ef1d8a9c840e3a7222fa1d8dbbd4cf
stage: 2
verdict: FAIL
must_fix: [M1 gate 1's record is not the standard's record (a shell commit is not seen), M2 the /cto/69 line is absent]
ceo_only: []
---
# Review: issue/atrio-20261216-2-cycle-text at 62a8b84c

Lane Cycle-Text of v2.7 (items 114 and 124's text), governing text, CEO-gated: a delta review (Fable). It covers fix
round 1 and the rebase onto main at df1872f (Lane Gates merged), against the record `...-cycle-text-30ca76a7.md`.
Recorded by the TL from the reviewer's own result.

**Verdict: FAIL** on two must-fixes, each about one line of text. The earlier M1 is resolved: no sentence has a role
wait for a compaction.

## The rebase: clean
- `git range-diff a279338..30ca76a7 df1872f..d56de2c`: the first commit is equal. The second differs only in
  `skills/compaction-roleopt/SKILL.md` §2.
- In §2, Gates' seven entries, the PreCompact command and the `hooks` verify step are byte-identical to main.
- `roleopt_gauge.py` is main's.

## The fix round against the record
- **M1:** resolved; both sentences changed and pinned. The wording is should-fix 1.
- **S1:** as ruled. Gates' sentences are checked; Lane Lines' are unchanged; the strict xfail stays.
- **S2:** done; it opens should-fix 6.
- **S3:** gates 5 and 2 true; gate 1 is not (must-fix 1, should-fix 2).
- **S4:** done; it matches the decision and `/cto/67`; the sums are right.
- **S5 to S8 and the nices:** done; S5, S7 and S8 are pinned and caught mutations. Only the three named lines were
  rewrapped.
- **The persistence paragraph:** the CEO's word for word, 161 words, compared by script.

## Must fix
1. **`skills/atrio/STANDARD.md:491-492` (with `:463-464`): gate 1's "record" is not the standard's record.**
   - The standard defines a record as a commit or push of the role's own paths, or a sent message.
   - The gauge's gate 1 notes a sent message, a spawn, or a tool write of a project file
     (`roleopt_gauge.py:1124-1140`). A commit or push made in a shell is not seen (`:254-255`).
   - Driven: a commit by a shell call with the state file older, then stop: the turn ends with no block and no miss.
   - Fix: name the three, add "a commit or push made in a shell is not seen", and pin it. `docs/gauge-failures.md`
     ("The gates", row 1) already names them.
2. **`STANDARD.md:451`: the line `/cto/69` rules into this fix round is absent.** It goes beside the smaller-window
   sentence: a project whose model window lies close above its auto-compact setting does not switch the compaction
   gate on as it is. The reason is measured: ten holds grew the context about 44,000 tokens past the setting. The
   ruling is newer than the head.

## Should fix
1. **`STANDARD.md:538`, "As the drain allows":** names no moment. Consult `atrio-20261218-1` direction (d) says
   "after its hand-over, not after its boot". Fix: "After its hand-over, it resumes…";
   `test_atrio_templates.py:942`, `:961` follow.
2. **`STANDARD.md:492-493`, "It blocks once for each record":** a record made while the turn goes on after a block
   is never blocked (under `stop_hook_active` it is a logged miss, `roleopt_gauge.py:1173`). Fix: "at most once for
   each record, and never while the turn already goes on after a block".
3. **`STANDARD.md:489-490` and `compaction-roleopt/SKILL.md:43`, "only where the role has `state_file`":** gates 1
   and 4 also hold during a boot with `boot_gate` alone (`:1164`, `:1247`, `:1324`). Fix: add "; during a boot,
   gates 1 and 4 hold with `boot_gate` alone (gate 6)".
4. **`STANDARD.md:503-505`, gate 6:** the check-in is asked for once (`:1102-1105`); the second `booted` passes with
   a note. Fix: "the check-in is asked for once".
5. **`compaction-roleopt/SKILL.md:112`:** "each gate's key in `roleopt.json`" contradicts `:43` ("no key of their
   own"). Fix: "each role has `state_file` and `boot_gate`".
6. **`compaction-roleopt/SKILL.md:57`:** the PreCompact entry's `"shell"` and `"timeout": 15` are no longer stated,
   and the harness default timeout is 600 s (`docs/harness-facts.md:87`). Fix: "**Each entry** has shell and
   timeout. **Each but `PreCompact`** has this command".
7. **Pins (`test_atrio_templates.py`):**
   - The roleopt skill's starting numbers (`:81-82`) are unpinned.
   - Dropping "changes them after its own retro" passed.
   - `:1093` is arithmetic on literals; use `plan_value`.
   - `:1080` fixes "10" by hand; tie it to `GAUGE.GATE2_HOLDS`.

## Nice to have
- `STANDARD.md:494`: "an automatic compaction"; a typed one is not held (`roleopt_gauge.py:1220`).
- `STANDARD.md:544`: the check-in line says "handed over" at step 2, before `handed-off` has run; move it after
  step 4.
- `STANDARD.md:489`: "act on the state file" is loose; gate 2 and the TL's gate 4 read no state file.
- `compaction-roleopt/SKILL.md:43`, `:57` unpinned.

## The five claims checked
- **Gate 5's exception for the state file:** true.
- **Gate 2 at most 10 in a cycle, each later try logged:** true. 13 tries driven gave ten holds and three misses.
- **Gate 1 once for each record:** true for a second stop on the same record, not under the flag (should-fix 2).
- **Gates 1, 2, 4, 5 only with `state_file`:** true except for the boot hold (should-fix 3).
- **Each entry but PreCompact carries `|| exit 1`:** true.

**Resting on Lane Lines, as ruled:** `STANDARD.md:448-454` and the floor; `compaction-roleopt/SKILL.md:30`, `:35-36`,
`:44`, `:81-82`. Main's gauge puts a 400,000 setting on a 1,000,000 window at 301,400 / 351,400 / 366,000, not
280,000 / 330,000. The starting numbers are true only once Lines is merged.

## The STANDARD.md sentences the fix round changed, for the CEO
1. `:448-451`, new: a new project starts from the reference repository's measurements on a 1,000,000-token model:
   setting 400,000, hand-over line 330,000, short-step line 280,000, compaction point near 366,000. The project
   changes them after its own retro, and a model with a smaller window derives its own by the named lines.
2. `:460-461`: the step limit's source names the consult for the rule and the 50k, the lane file for the steps.
3. `:489-490`, new: gates 1, 2, 4 and 5 act only where the role has a `state_file` key.
4. `:492-493`, gate 1: blocks once for each record; a second stop for the same record is let through, logged.
5. `:494-496`, gate 2: held at most 10 times in a cycle past the short-step line, then let through, each logged.
6. `:501-502`, gate 5: between the short-step and hand-over lines, a larger read is refused, except of the state file.
7. `:505`, gate 6: "the turn's end is blocked".
8. `:517-518`, the step rule: "keeps the file current".
9. `:523-524`, new: the TL sizes each lane so its sub-agent ends under the roles' hand-over line.
10. `:538`, the drain: "As the drain allows, it resumes…".
11. `:544`, old-to-new step 2: "<role> handed over in place; working on".
12. `:573`, boot step 4: "On a refusal, fix what it names and run it again."

## Evidence the reviewer ran
- **Targeted tests:** 564 passed, 20 skipped (the differential tests, which need history), 1 xfailed.
- **Byte-exact mutations on a scratch copy, caught:** the persistence paragraph's middle clauses, the check-in line,
  the drain, gates 1, 2 and 5, the starting numbers, the step rule, boot step 4, and the sizing and "cites both"
  sentences.
- **Not caught:** should-fix 7's items, and rewordings of gate 2's "past the short-step line", gate 4 and gate 6.
- **Drives of the gauge:** eight, through its own fixtures, all passed.
- **Sessions:** no live session started.

**Not checked:** any live run; the full suite; Lane Lines' arithmetic; `stop_hook_active` in a real harness; the
harness's default `shell`.
