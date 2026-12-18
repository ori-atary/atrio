---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-cycle-text
head: a1f5f0ab0e432d04341044ddeffa344837bfd40a
stage: 2
verdict: FAIL
must_fix: [M1 the /cto/69 sentence misstates the measure (about 44,000 tokens of growth, not 44,000 past the setting)]
ceo_only: []
---
# Review: issue/atrio-20261216-2-cycle-text at a1f5f0ab (delta from 62a8b84c)

Lane Cycle-Text of v2.7, governing text, CEO-gated: a delta review (Fable) of fix round 2, one commit on 62a8b84c,
against the record `issue-atrio-20261216-2-cycle-text-62a8b84c.md`. Recorded by the TL from the reviewer's own result.

**Verdict: FAIL** on one must-fix. Every other item of the round is done as the record asks and is true against the
gauge.

## Must fix
1. **`skills/atrio/STANDARD.md:453-454` (pin `skills/atrio/test_atrio_templates.py:1100-1102`): "ten holds grew the
   context about 44,000 tokens past the setting" is not the measure.**
   - **What was measured:** run B grew the context from 81,937 to 126,435 tokens at a setting of 100,000. That is
     about 44,000 of growth, ending about 26,000 past the setting.
   - **The records:** `docs/harness-facts.md:107`, `docs/gauge-failures.md:189-190`, and the lane line of 18:55 UTC.
   - **Origin:** the wording is word for word the previous record's. That record was the TL's, so the miss is the
     TL's, not the worker's.
   - **Fix:** "...and ten holds grew the context by about 44,000 tokens, to past the setting." The pin follows.

## Should fix
None.

## Nice to have
- `STANDARD.md:509`, "the check-in is asked for once": true of `booted`, but gate 1's boot hold names the check-in at
  each turn's first stop until a `booted` has been refused. Smallest fix: "`booted` asks for the check-in once"; the
  wording is the consult's and the gauge's own, so it may go to the backlog.
- `STANDARD.md:452-453`: the new rule gives no way to follow it. Gate 2 has no key and is off only when the PreCompact
  entry lacks `--may-hold`, which `hooks` then reports. This is for backlog item 129.
- `test_atrio_templates.py:1108`: the skill's numbers are pinned as bare substrings of the whole file. "1,000,000-token
  model" and "no key of their own" are unpinned.
- `test_atrio_templates.py:1086`: a literal "10" stays beside the new tie to `GATE2_HOLDS`.

## The listed items, against the gauge (main's, unchanged)
- **M1 gate 1's record:** fixed and true (`roleopt_gauge.py:1124-1140`, `:254-257`). Driven: a shell commit leaves no
  record and no block. A sent message, a spawn, Write and Edit in the project each block. A write outside the
  project, a write of the state file, and a Read do not.
- **M2 the `/cto/69` line:** present. The rule and "ten tries, not tokens" are true; the measured clause is must-fix 1.
- **S1 the drain:** "After its hand-over, it resumes..." matches consult `-18-1` direction (d).
- **S2 at most once:** true (`:1171-1179`), driven.
- **S3 the boot hold with `boot_gate` alone:** true in both files (`:1164`, `:1247`, `:1324`), driven.
- **S4 the check-in asked once:** as asked; see the first nice.
- **S5 no per-gate key:** fixed.
- **S6 shell and timeout:** fixed.
- **S7 the pins:** all four done.
- **Nice 1 "an automatic compaction":** true (`:1220`). Driven: a manual compaction past the short-step line is not
  held; an automatic one is.

Nothing outside the list changed, by a word-level diff. The strict xfail, the context-plan table and the sentences
resting on Lane Lines are untouched, and nothing was rewrapped. The persistence paragraph is still the CEO's word for
word (161 words, by script).

## Evidence the reviewer ran
- **Targeted tests:** 564 passed, 20 skipped (the differential tests, which need history), 1 xfailed.
- **Mutations:** 39 single mutations; 37 caught (every STANDARD sentence of the round, and the skill's numbers,
  shell, timeout and key line). Not caught: the two skill items of the third nice.
- **Drives of the gauge:** eight, all passed.
- **Hygiene:** no personal data, machine path or secret.

## The STANDARD.md sentences changed since 62a8b84c, for the CEO
1. `:452-454`, new: a project whose model window lies close above its auto-compact setting does not switch the
   compaction gate (gate 2) on as it is: gate 2 is bounded by ten tries, not by tokens, and ten holds grew the context
   by about 44,000 tokens (must-fix 1's wording).
2. `:492-493`: gates 1, 2, 4 and 5 act only where the role has a `state_file` key; during a boot, gates 1 and 4 hold
   with `boot_gate` alone (gate 6).
3. `:495-496`, new, gate 1: the gate notes a sent message, a spawn, or a tool write of a project file; a commit or
   push made in a shell is not seen.
4. `:496-497`, gate 1: it blocks at most once for each record, and never while the turn already goes on after a block.
5. `:498`, gate 2: "an automatic compaction" past the short-step line waits for `handed-off`.
6. `:508-509`, gate 6: "...a line went to each other role; the check-in is asked for once."
7. `:543`, the drain: "After its hand-over, it resumes each ended sub-agent by its id."

**Not checked:** any live run; the full suite; Lane Lines' arithmetic; `stop_hook_active` in a real harness.
