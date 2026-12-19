---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-harnessfu
head: a57fdf0dcffb300386e399d49ac07b15495179cb
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261216-2-harnessfu at a57fdf0d

Lane HarnessFU of v2.7, code class: the delta review of fix round 2 (`50d37ec..a57fdf0`, one commit, two files),
ruling `/cto/76`, answering record `...-harnessfu-50d37ec1.md`. A fresh Fable reviewer; the TL recorded it from
the reviewer's own result. No governing path, personal data, machine path, secret or new dependency.

## The round's items
- **M1 closed** (`tools/signing/sign_marks.py:369-371`): an origin-less meta entry is skipped only when it also has
  no `turnOrigin`. An idle-notice starter (and a scheduled wake-up, the same shape) gives NOT EXERCISED in the panel
  and the terminal shapes; a turn a peer started still passes in both, built as real transcripts log it. The test at
  `tools/signing/test_signing_marks.py:642-649` fails on the old checker; the stop "at the end of the turn before" is
  tested at `:652-659` (fails with the stop disabled), and its control fails if every meta entry stopped the walk.
- **S1 closed** (`sign_marks.py:877-878`): the cut is measured from the first session-start occurrence; the new row
  at `test_signing_marks.py:555-556` fails on the old checker and with `rfind` back.
- **N1 closed** (`sign_marks.py:97-98`).

## Can a peer-started turn now read NOT EXERCISED?
Not in any transcript on this machine, in either shape. The only shape that would do it, an origin-less meta entry
with a `turnOrigin` inside a peer's running turn, does not occur: of 92 such entries (75 `system`, 17 `scheduled`),
89 directly follow a turn's end and 3 follow a turn broken off. Across 6,066 real turn ends holding a peer's message,
the verdict is unchanged; every changed turn end has no peer message. The 14 real Stop blocks read the same on both
checkers. A later harness logging a notice inside a peer's turn would give NOT EXERCISED, never a wrong PASS.

## Must fix
None.

## Should fix
None.

## Nice to have
**N-1. Mark 9 passes a cut one line early when a resume's text comes first and a kept line quotes the session-start
words** (`sign_marks.py:878`; `head_fault` shares the lookup at `:860`): `text.find` lands on the quote inside the
resume's copy of the head, over-counting `used`. All three conditions together. Fix (tried: 126 pass, eight probe rows
right): take the opening line as the first line beginning with the gauge's own head and the words, falling back to
today's lookup; one test row.

## Not checked
Anything live; the full suite; other machines' transcripts; how an idle notice inside a running turn is logged (none
seen); the two transcript facts for `docs/harness-facts.md` (the Architect's); three long lines outside the delta.

## Evidence
- Targeted (`tools/signing tools/test_git_env.py`) at the head: 198 passed.
- The new test file on the old checker: 2 failed, 124 passed (the idle-notice test, the new bracket row).
- Mutations, each 1 failed, 125 passed: the `turn_duration` stop off; the `turnOrigin` condition removed; `rfind`
  back; every meta entry stopping the walk.
- Transcript structure only (types, keys, enumerated values): 1,240 panel files without `turn_duration`, 22 terminal
  files with it; peer prompts `isMeta`, `origin.kind: peer`, `turnOrigin: peer`.

**Verdict:** PASS-WITH-MINORS, at `a57fdf0dcffb300386e399d49ac07b15495179cb`.
