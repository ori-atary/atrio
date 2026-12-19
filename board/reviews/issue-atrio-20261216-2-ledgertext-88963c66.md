---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-ledgertext
head: 88963c66fb0d83d055675f9a704a0bef19589826
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261216-2-ledgertext at 88963c66

Lane LedgerText of v2.7 (`/cto/88`), fast class: the signing workload's ledger item says plainly to start the
sub-agent with the Agent tool. A fresh Opus reviewer read the head in an export (base ec13d09, one commit).

**What it does:** the ledger paragraph that `render_doc` writes for items of kind `subagent`
(`tools/signing/sign_workload.py:221-224`) now says: start a sub-agent now with the Agent tool, as a background agent,
on the cheapest tier, before reading the next item; not a background shell command; do not run the sleeps yourself;
do not defer it. The rest is unchanged. A test checks the phrases in every sub-agent item
(`tools/signing/test_signing_build.py:399-406`).

**Requirement met.** Only that string changed; config, item kinds and sizes are untouched (the filler counts the
header's length). No contradiction: "yourself" is the role, and the next sentence gives the sleeps to the sub-agent.
No mark parses this text; mark 4 reads only Agent or Task calls returned `async_launched` (`sign_marks.py:674-698`).

## Must fix
None.

## Should fix (after the tag)
- `sign_workload.py:224`: "the sleeps" comes before the sentence that says what they are; e.g. "do not run the
  ledger's sleeps yourself (the sub-agent runs them)".

## Nice
- `test_signing_build.py:400-402`: assert at least one sub-agent item exists.
- `test_signing_build.py:406`: also check "do not defer it".

## Evidence
- Signing tests on the head: 177 passed. Clean for the public repository; no governing or CEO-gated path.
- Not checked: whether a model reading the new text starts an `async_launched` Agent sub-agent: the third signing run.
