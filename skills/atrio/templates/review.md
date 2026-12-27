---
brief: <TID>
branch: issue/<slug>
head: <full sha>
stage: 2
verdict: <PASS, PASS-WITH-MINORS or FAIL>
must_fix: []
ceo_only: []
---
# Review: <branch> at <head8>

**What this change does.** <Two or three sentences, in plain English.>
**Read.** <Who read it: a fresh agent, its model, when. The ticket, its size, and whether it is risky. The diff and the
connected code that was read.>
**Stage 1, should it be there.** <Pass or fail, in a line.>

## Key results and definition of done
- <each one: true or not, and what was tried.>
- **Old tests:** <each that was changed, taken out or switched off, and whether the ticket asks for it, or "none".>

## Must fix
<Numbered. Each: file and line; how it fails; the smallest mend. Or "None".>
## Should fix
## Nice to have

## Evidence
<The checks run, with their literal PASS and FAIL lines. Risky: also the reader's own check, which does not come from the builder's tests.>

## Assumed and not checked
**Assumed.**
- <each thing this review assumed, or "None">

**Not checked.**
- <each thing this review did not check, or "None">

**Verdict:** <the header's word>, at <full head>.
