---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-k
head: f53fae2267c0b7dbe56f6969c709ab74a0953e05
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261216-2-k at f53fae22

Lane K of v2.7, round 6, a delta review of `0d9df87f..f53fae22` after round 5's PASS-WITH-MINORS. The CEO's go binds
this head. A fresh Opus reviewer read the head from a `git archive` copy and wrote nothing in the repository. The worker
ran on Sonnet. Recorded by the TL from the reviewer's report.

**What this change does.** One commit carries out `/cto/28`. In `skills/atrio/SKILL.md` §2 step 7 the worker, reviewer
and helper definitions set `autoCompactWindow` "by the same rule as the roles'", citing
`skills/compaction-roleopt/SKILL.md` "The skills": 65 % of the model's context window plus the 34,000 gap, 684,000 for
a 1,000,000-token window. The fixed 650,000 and "the roles' value" are gone; the peaks stay as evidence (336,074 and
423,188, both under 684,000); the paragraph is reflowed. In `skills/atrio/test_atrio_charter.py`, `sizing()` reads the
percent, gap, value and window from the rule's sentence and checks value = window x percent / 100 + gap, the gap
against the gauge's `GAP_DEFAULT`, the roles' sentence in compaction-roleopt, 684,000, each sum's first term against
its peak, and that "650,000" and the margin wording are gone from the skill.

**Read.** STANDARD §5 and §6; the round-5 record; `/cto/28` and the decision's forward line; the delta and its commit
message; `skills/atrio/SKILL.md` :160-170 and :230-260, `skills/compaction-roleopt/SKILL.md` §3 and the gap paragraph,
`test_roleopt_lines.py:150-175`, `roleopt_gauge.py`; `docs/harness-facts.md` rows 49, 55, 97 and 189; lane S's §8 at
ef9a3bc5; the economical tier's window in the private profile (not stated there).

**Stage 1 (value and placement).** Pass. The ruling is done in K's own files, at the right class, with no governing
path; no fixed number is named as "the roles' value".

**The wording "one gap below the setting"** reads clearly and agrees with S §8's "the setting less a fixed gap"; it
avoids "less the gap", which `test_atrio_charter.py:360` forbids. **The remaining 650,000s** are all about the roles'
launch line or measurements (`compaction-roleopt/SKILL.md:94`, `test_roleopt_lines.py:160`, `roleopt_gauge.py:11-12,
704`, and `docs/`); none is left in `skills/atrio`.

## Must fix
None.

## Should fix
1. **`skills/atrio/SKILL.md:250-252`: "A helper is given the same value" and "where a model's window is smaller, the
   harness caps the value at that window" treat 684,000 as fixed for every model.** By the rule, a sub-agent on a
   200,000-token model sets 164,000 and compacts near 130,000 (65 %); following the text it writes 684,000, the harness
   caps it at 200,000, and it compacts near 166,000, about 83 %. Fix: "A helper takes the same rule for its own model's
   window. 684,000 is under the 1,000,000-token window of the models the agents run on here; for a smaller window the
   rule gives less (164,000 for 200,000), and the harness caps any value at the model's window." Update the pinned
   sentence at `test_atrio_charter.py:337`.
2. **`skills/atrio/SKILL.md:253-254`: "The TL ... raises the value when one shows" now goes against the rule:** raising a
   reviewer to 800,000 moves its compaction to about 77 %. Fix: "...and, when one shows, the review is re-run and the
   TL tells the CTO", or any wording that sends the case to the CTO instead of changing the value.

## Nice to have
3. `skills/atrio/SKILL.md:239-240`: "the CTO's of round 6" is an internal label; write "and the CTO's correction of the
   same day", or drop the clause.
4. `skills/atrio/test_atrio_charter.py:336`: three mutations survive (the citation to compaction-roleopt dropped, "one
   gap below" to "above", "as the roles'" to "as the workers'"). Extend the pinned sentence to the citation and assert
   "one gap below the setting".
5. Outside the lane: `skills/compaction-roleopt/roleopt_gauge.py:11-12,704` name `--autocompact 650000` as the launch
   line in the docstring and the alarm text; it goes stale when seats move to 684,000 (the gauge lane's). The private
   profile says compaction fires 15k to 20k below the setting, against harness-facts row 97 (32k to 34k).

## Evidence
- The gap is 34,000 in the text, `GAP_DEFAULT`, S §8 and compaction-roleopt; the 650,000 point agrees with row 97; the
  cap clause with row 189.
- Targeted run at the head (the name check, `skills/atrio`, `skills/compaction-roleopt`): 427 passed and 10 skipped,
  with the name check failing only for want of a git checkout in the export; re-run on a scratch index of the head's
  466 tracked files, 53 passed. Net 428 passed, 10 skipped.
- 20 mutations, 17 caught (the value, percent, window and gap; each first term; an "under" value; a total; a
  consistent switch to 60 %; a peak over the value; "650,000" put back; "near 62 %"; "by the same rule" removed; the
  helper sentence removed; compaction-roleopt's rule changed; the ceiling clause; "rounded up" restored); 3 survived
  (Nice to have 4).
- Privacy: no machine path, personal data, secret, dependency, governing path or other project's internals.

**Not checked.** The full suite, a live sub-agent at 684,000, the economical tier's real window, and the gauge lane's
launch-line text beyond the grep.

**Verdict:** PASS-WITH-MINORS, at `f53fae2267c0b7dbe56f6969c709ab74a0953e05`.
