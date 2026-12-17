---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-k
head: 0d9df87fee06e9b95c8752c0ae9af1a82b6b0ffa
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261216-2-k at 0d9df87f

Lane K of v2.7, round 5, a delta review of `ff229fc4..0d9df87f` after round 4's PASS-WITH-MINORS. The CEO's go binds
this head. A fresh Opus reviewer read the head from `git archive` copies and wrote nothing in the repository. The worker
ran on Sonnet. Recorded by the TL from the reviewer's report.

**What this change does.** Two commits. c409557 removes the repository's old name from the sizing paragraph in
`skills/atrio/SKILL.md` and its test (the full suite at ff229fc4 failed the name check on it): the earlier agent types
are now "any names they had before a rename". 0d9df87 carries out the CEO's decision `/cto/26`: every worker, reviewer
and helper definition sets `autoCompactWindow` to 650,000, replacing 400,000, 500,000 and the margin rule, with the
measured peaks kept as evidence (302,074 + 34,000 = 336,074 and 389,188 + 34,000 = 423,188, both under 650,000). The
sizing tests pin 650,000 for all three kinds, check each peak plus the gap is under it and the gap equals the gauge's
`GAP_DEFAULT`, and check the margin wording is gone.

**Read.** STANDARD §5 and §6; the round-4 record; the diff and both commit messages; the decision
`board/decisions/2026-12-17-guard-option-a-and-subagent-windows.md` and `/cto/21` and `/cto/26`; at the head,
`skills/atrio/SKILL.md` §2 step 7 and §3 step 2, `skills/compaction-roleopt/SKILL.md`, `roleopt_gauge.py` and
`tools/rename/test_name_check.py`; lane S's `STANDARD.md` §8 at ef9a3bc5; `docs/harness-facts.md` rows 49, 50, 55, 78,
97 and 189; the launch lines in the private machine profile.

**Stage 1 (value and placement).** Pass. Only `skills/atrio/SKILL.md` and its test change, both in K's set; no governing
path; both round-5 jobs are done; no line in K's files still gives 400,000, 500,000 or the margin rule as the setting.

## Must fix
None.

## Should fix
1. **`skills/atrio/SKILL.md:237-239` and `:250`: "the roles' value ... it compacts near 65 % as the roles do" disagrees
   with this release's own rule.** `skills/compaction-roleopt/SKILL.md:56-58` sets a seat's value to 65 % of its window
   plus 34,000, which is 684,000 for a 1,000,000-token window; lane S's §8 defines compaction as the setting less a
   fixed gap. At 650,000 the harness compacts near 616,000, about 62 % (harness-facts row 97: 616k to 618k). Once seats
   take `/compaction-roleopt`'s value, roles run at 684,000 and sub-agents at 650,000, so the release gives two "roles'
   values" for one window and "as the roles do" is false; it also leaves item 108's future 60 % line 16,000 below
   compaction, against a hand-over room M of 14,600. For other projects, a fixed number does not equal their roles'
   value. The wording is the decision's own, so it goes to the CTO and, if needed, the CEO. Smallest fixes: (a) keep
   650,000 and say "650,000, where the harness compacts near 616,000 (about 62 %)"; (b) set the definitions to the
   roles' value under the v2.7 rule, 684,000, and update the pin at `test_atrio_charter.py:319` and the two "under"
   figures.

## Nice to have
2. `skills/atrio/test_atrio_charter.py:322-324`: the first term of each sum is not checked against the stated peak
   ("so 302,000 + 34,000 = 336,074" survives). Capture `so ([\d,]+) \+` and assert it equals the peak.
3. `skills/atrio/SKILL.md:245-253`: short lines mid-paragraph; join them when next touched.
4. Outside the lane: this repository's `.claude/agents/` definitions set no `autoCompactWindow` (filed as item 109).

## Evidence
- The name check at ff229fc4 failed on `SKILL.md:246` and `test_atrio_charter.py:348`; at the head it passes, live.
- Targeted run at the head (the name check, `skills/atrio`, `skills/compaction-roleopt`): 428 passed, 10 skipped.
- 16 mutations of the new assertions, 14 caught (the set value, each "under" value, the totals, a peak with its total
  kept, the gap, the helper sentence, the rounding rule restored, the rename clause, a peak over the value, the ceiling
  clause, the workers group dropped, the `agentType` selection); survived: the first term (Nice to have 2) and "near
  65 %" changed (untested; Should fix 1).
- The gap agrees with `GAP_DEFAULT` and S §8; the cap clause with harness-facts row 189.
- Privacy: no machine path, personal data, secret, dependency, governing path or other project's internals.

**Not checked.** The full suite, a live sub-agent at 650,000, the helper's model and its real window, and a re-measure.

**Verdict:** PASS-WITH-MINORS, at `0d9df87fee06e9b95c8752c0ae9af1a82b6b0ffa`.
