---
brief: atrio-20261222-6
branch: issue/atrio-20261222-6-words28
head: a7fe48ab114e296fb600a40b9ac63214a357fa79
stage: 2
verdict: FAIL
must_fix: [1, 2, 3]
ceo_only: []
---
# Review: issue/atrio-20261222-6-words28 at a7fe48ab

The first review of lane Words28 (2.8's gated wording), against its contract. Base 4bc027c. Reviewer: a fresh Opus 5.6
agent, high effort, about 152k tokens of context, no compaction in its transcript.

**What this change does.** The TL runs a brief alone and messages the CTO at milestones; each lane gets a contract that the
worker checks and the reviewer marks. The Architect moves to Opus at high effort, `/atrio` pushes its setup and writes
`ATRIO_PY` first, and the manual, the facts page, the vision page, `CLAUDE.md` and one CI pin follow.

**Stage 1: pass.** It serves the decisions the brief names; the class is right; no governing path is in the diff.

## Contract
- **Met:** 2, 4, 5 (section 8 has the same SHA-256 at base and head), 6 (for the three files run), 7, 8, 9.
- **1:** the text is met by a scripted comparison of every block. The one place that differs, the kept tail of section 3
  Architect ("including before a brief is written"), was right to keep; it was listed in the worker's report, not in a commit.
- **3:** met in words, its purpose fails (Must fix 2).
- **10: not met** (Must fix 3).
- **Changes since the lane opened:** 5 narrowed, 8 to 11 added, "May touch" widened, all by the TL, dated and explained. 11
  came after this head.
- **Invariants touched:** I5, I6, I7. No guard or tool changes.

## Must fix
1. **STANDARD section 7, line 429: "only" forbids messages that sections 2 and 6 require.** It lists a CEO-only waiver and not
   the CTO's; not a lane that would pass its buffered size (section 6), a revert (section 2) or a question of risk. Skipped: a lane
   stalls, or a TL waives its own finding.
2. **`skills/atrio/SKILL.md`: the setup pushes, and no step commits the file the push is for.** Section 3 step 5 writes
   `.claude/atrio.json` and the board and never says to commit them; sections 4 and 6 commit other files. `tools/merge.py` line
   1535 reads that config from the remote and refuses without it, so the first merge is still refused: the fault item 147
   is for. (Confirmed by the TL in the text.)
3. **`docs/manual.md` contradicts the new text.** Lines 96 to 98 say nothing is written before the one page; `ATRIO_PY` now is,
   with a possible restart, and the page also names a push. Lines 133 to 134 say the profile names only a model for each
   seat; section 1 now puts the effort there too.

## Should fix
1. `SKILL.md` section 6: the push can publish older unpushed commits, or go out though the CEO excluded it; a refused push has no
   outcome; the pushed record holds the CEO's words and backup paths, which the page should say.
2. STANDARD lines 231 and 395: an inherited contract line's writer is sent into the lane file, whose only writer is the TL.
3. STANDARD line 330: "a gap the worker did not list" as a Must-fix covers every finding; PASS-WITH-MINORS disappears.
4. STANDARD line 275: a refusing worker's report has no home.
5. STANDARD section 5, the reviewer's output list omits the contract part.
6. Effort has no value in `SKILL.md` and no slot in `skills/atrio/LOCAL.example.md`.
7. STANDARD line 644 and manual line 185: "the grant's holder" may be read as the TL, the CTO or the CEO.
8. "Milestone" has two meanings (section 7's reporting points; section 10's raise "once per milestone").
9. `SKILL.md`: only mode B writes the variable first; an audit still meets the restart after its work.

## Nice to have
1. STANDARD section 12's tree shows no effort. 2. Section 1's "so the Architect never forks" has lost its reason. 3. Section 3
Architect: a project with no releases has no moment for its docs pass.

## Evidence
112 passed in the three test files named to it, on an export of the head; `git diff --check` clean; no test was weakened; no
machine path, secret, other project's name or co-author line in the added lines. `docs/facts.md` is true between the two tags;
v2.7.2's cut will probably edit the same lines.

**Not checked:** the full suite, `tools/test_merge.py`, `tools/test_atrio_check.py` and the guard's tests; the Architect's consult and
ensures 11; a live `/atrio` run; that 2.1.354 installs from npm in CI; the merge with v2.7.2's final text.
