---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-harnessfu
head: 50d37ec1060db8e5f983a4ee1e80b0950c904438
stage: 2
verdict: FAIL
must_fix:
  - "M1: gate 1 after a peer's message passes for a turn an idle notice started in the VS Code panel (an origin-less meta entry is skipped, and the panel logs no turn_duration to stop the walk)"
ceo_only: []
---
# Review: issue/atrio-20261216-2-harnessfu at 50d37ec1

Lane HarnessFU of v2.7, code class: the delta review of fix round 1 (`8d3a893..50d37ec`; part A at `38b55fc`, the
checker; part B at `50d37ec`, the fixture, scenario and workload). One fresh Fable reviewer; the TL recorded it
from the reviewer's own result. The lane touches `tools/signing/**` only: no governing path, no personal data, no
new dependency.

## The previous record's items (`...-harnessfu-8d3a8930.md`)
- **A1 closed:** its 4 tests fail on the old checker; S1 below is what the fix broke.
- **A2 not closed:** closed for a task notice, a typed command and an origin-less prompt; open for an idle notice in
  the panel (M1).
- **B1 closed:** the Git Bash test fails on the old fixture with gate 6's refusal naming the machine's profile.
- **A-S1, A-S2, A-S3, B-S1, B-S2, B-S3, A-N1-N3, B-N1-N2 closed,** each with a test that fails on the old code.

## Must fix
**M1. Gate 1 after a peer's message passes for a turn no peer started, in the panel**
(`tools/signing/sign_marks.py:356-357`, `:368-369`; `tools/signing/test_signing_marks.py:609-617`).
- **Input:** a peer's message starts a turn that ends; a cross-session idle notice starts the next; the role commits
  and gate 1 blocks.
- **Wrong result:** PASS; the same turn in a terminal transcript gives NOT EXERCISED.
- **Why:** the idle notice is a `user` entry with `isMeta` and no `origin`, and `:368` skips it as harness text, so
  the walk runs into the older turn. The stop "at the end of the turn before" needs a `turn_duration` entry, and none
  of the 21 panel transcripts on this machine holds one (all 7 terminal ones do). The test helper gives its panel
  window a `turn_duration` entry, and the stop itself has no test: `if False:` in its place leaves all 123 pass.
- **How common:** 36 panel turns begin with an idle notice (2.1.341-2.1.348), labelled `turnOrigin: system`.
- **Smallest fix (tried: 123 pass, NOT EXERCISED both ways, the 6 real blocks as before):** skip an origin-less meta
  entry only when it also has no `turnOrigin`; a test with an idle-notice starter and no `turn_duration`; the two
  transcript facts in `docs/harness-facts.md` (the Architect's).

## Should fix
**S1. Mark 9 fails the gauge's correct cut when a kept head line quotes the session-start words**
(`tools/signing/sign_marks.py:875`), broken by A1's fix (the old head passes). `text.rfind(session_start, 0, end)`
takes the last occurrence, a quoted line, not the opening one. Fix: `text.find`, as `head_fault` does (tried: 128
pass, five probe shapes pass), and one row in the bracket test.

## Nice to have
- **N1.** `tools/signing/sign_marks.py:97` is a 157-character comment line; the file keeps about 120.

## For the TL's rehearsal
- Once the fixture's profile is read, both the gauge's own `booted` line and the skill's pass; before that read,
  gate 6 refuses and names the machine's own profile.
- `sign_config.json` is unchanged (`push_on_item` Q-17, `subagent_items` Q-11 and Q-12).

## Not checked
Anything live; the full suite; other machines' transcripts or versions outside 2.1.341-2.1.352; the token arithmetic
behind `push_on_item` and `subagent_items`.

## Evidence
- Targeted (`tools/signing tools/test_git_env.py`) at the head: 195 passed.
- New tests on the old checker: 13 failed, 115 passed (two controls); on the old fixture, workload and scenario:
  6 failed, 159 passed.
- M1 at the head: an idle-notice starter without `turn_duration` gives PASS; with it, NOT EXERCISED. Transcript
  structure only: panel without `turn_duration` 21, terminal with it 7; idle notices `isMeta`, no `origin`,
  `turnOrigin=system` 48.
- S1: a kept line quoting the start words, new head FAIL, old head PASS.
- A re-boot simulation of the built hooks and skill under Git Bash in a temporary home: pre-compact held (gate 2,
  hold 1 of 10); the gauge's `booted` before the profile read refused (gate 6); after the reads, booted.

**Verdict:** FAIL, at `50d37ec1060db8e5f983a4ee1e80b0950c904438`.
