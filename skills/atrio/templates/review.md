---
brief: <id>
branch: issue/<slug>
head: <full sha>
stage: 2
verdict: <PASS, PASS-WITH-MINORS or FAIL>
must_fix: []
ceo_only: []
old_tests: []
---
# Review: <branch> at <head8>

**What this change does.** <Two or three sentences, in plain English.>
**Read.** <The class. Who reviewed: a fresh agent, its model tier, when. The diff and the connected code that was
read. The load it was judged against.>
**Stage 1, value and placement.** <Pass or fail, in a line (§5).>

## Contract
<The lane's contract, after Stage 1 (§5). An unmet ensures line, an ensures line or a check the worker left
undone and did not say so, and an unexplained change to the contract are each a Must-fix.>
- **Ensures:** <each ensures line of the lane's contract, met or not met, with its evidence.>
- **Invariants:** <each invariant the lane touches.>
- **The worker's lists:** <what the worker assumed and did not check.>
- **Changes:** <any change to the contract since the lane opened, with its writer, or "none".>

## Must fix
<Numbered. Each: file and line; how it fails; the smallest fix; the cost of skipping. Or "None".>
## Should fix
## Nice to have

## Evidence
<The checks run, with their literal PASS and FAIL lines. High-assurance: the reviewer's own independent piece (§5).
Each old test that `premerge.py old-tests` names as fails, gone or stops: right or not, and why. Only the right ones go
into the header's old_tests, each as its word and its name, as that program prints them.>

## Assumed and not checked
**Assumed.**
- <each thing this review assumed, or "None">

**Not checked.**
- <each thing this review did not check, or "None">

**Verdict:** <the header's word>, at <full head>.
