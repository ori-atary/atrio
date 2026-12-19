---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-marksfix
head: 6cff2f49c8c060a662dc665785fc3360f806fedc
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
---
# Review: issue/atrio-20261216-2-marksfix at 6cff2f49

Lane MarksFix of v2.7, fast class: the delta review of fix round 1 on 67c44e6 (record `...-marksfix-67c44e62.md`,
FAIL on M1). A fresh Opus reviewer read the head in a detached worktree and judged `git diff 67c44e6 6cff2f4`.

## Must fix
None. M1 is fixed: mark 11's message scan stops at the first step, the first queue Read or the first entry more than
`SLACK_S` after the first decision (`tools/signing/sign_marks.py:966-970`). The reviewer's case passes
(`test_signing_marks.py:758`); a message before the decision still fails (`:764`). With the two limit lines taken out,
exactly that test fails (1 failed, 175 passed).

## Should fix (after the tag)
- **S1 has no test** (`sign_marks.py:963`): the filter `and i not in opened` is right, but with it removed all 176
  tests still pass. A cheap test: patch `decided()` on a `no_reread` check so an earlier open item's decision falls
  just after the compaction; with the filter mark 11 passes, without it it fails. The reviewer ran this outside the
  repository.

## Nice
- N1 is fixed (`sign_marks.py:628-630`); no test checks the text.
- A message within `SLACK_S` after the first decision still fails mark 11 (`:966`): deliberate, since decision times
  are whole-second commit times; a comment would help a later reader.

## Evidence
- Signing tests on the head: 176 passed. The rest of the lane holds: the crash fix, mark 11 by the first decision with
  the Read fallback, mark 5's one reading of lag, mark 2 with none; `wrong_first_step` still tests a real skip.
- No machine path, personal data or secret; no governing or CEO-gated path.
- The branch's tool on the real signing run (the TL's): marks 5 and 11 pass; mark 12 and the stale-state check fail
  on gate 1 (Lane Gate1Bash).
