---
brief: atrio-20261212-4
branch: issue/atrio-20261212-4-skill-resume
head: 5efa3d067932407edd536b0d64b98df193c5807e
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review of lane S (the gauge skill's resume line) at 5efa3d06, round 2: PASS-WITH-MINORS

Recorded by the TL from the reviewer's own result. Class: fast, in a high-assurance brief. Two commits on 335df94,
`skills/compaction-roleopt/SKILL.md` only (CEO-gated): the matcher `compact|resume` (:39-40), "compacted or
resumed" (:56) and a resume sample (:73).

**Stage 1 passes.**

## Round 1's findings at this head
- **Must fix 1** (the list matcher): **resolved.** `docs/harness-facts.md:151` on `origin/main` records the TL's
  probe: on 2.1.346 `compact|resume` fired on `--resume` and not on `startup`, while a `*` control saw all three. That
  rules out the "one exact string" failure. Under a list or a regex reading, `compact` still matches, and `compact`
  alone fires (row 48).
- Should 2 (:56): folded as `-4/cto/6` allows. Nice 4: the sample is folded; the facts list is not (Nice 3 below).
- Should 3 (merge order) and Nice 5 (lane B's docstring) still stand. The docstring is being folded in lane B.

## Must fix
None.

## Should fix
1. `SKILL.md:71` with the new :73: once lane B is merged, step 4.2's `prompt` sample, fed with the project as `cwd`,
   claims the project's real `tl.json` for the sample's session id. The live TL moves into `replaced`, and its
   guarded calls are refused (harness-facts row 147) until it types its role command again. Reproduced against B at
   2210599: generation 1 went to 2, and the old holder was moved into `replaced`. Fix: one clause, feed the samples in
   a scratch folder holding only a copy of `.claude/roleopt.json`, with `ROLEOPT_STATE_DIR` in scratch. Line 71 is
   outside `-4/cto/3` and `/6`: a scope question for the CTO.
2. Merge order: :39-40 and :73 describe B's code. S merges after B, and the CEO's go binds to S's head after that.

## Nice to have
3. `SKILL.md:77-80`: the measured-facts list (headed 2.1.340) gains one line, "SessionStart with matcher
   `compact|resume` fires on a resume and not on a fresh start (2.1.346, 2026-12-13)".

## Independent evidence (the reviewer's own, in scratch, against lane B at 2210599)
Step 4.2's samples: `prompt /demo-tl` records the role and the tl seat; `pre-compact` prints nothing; `session-start`
with `resume` prints the resume line ("boot again in place now, since a resume drops the skill's hooks. It holds the
tl seat ..."); `compact` gives the compaction line; `startup`, and `resume` for a window with no role, print nothing;
`status` prints OK and exits 0. The seat takeover is reproduced as in Should 1.

**Not checked:** a live compaction through the list form (the TL's live test 1); whether an interactive `/resume`
keeps the session id; the full suite in a real checkout.
