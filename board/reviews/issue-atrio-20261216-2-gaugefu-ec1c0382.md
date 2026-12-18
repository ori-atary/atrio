---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-gaugefu
head: ec1c03825be592e1e17d63f84344848603ccbfdd
stage: 2
verdict: FAIL
must_fix:
  - "check's rule for a compaction gate 2 held hides a wrong setting: the bound reduces to first_r <= hi, so a first try below the band passes as the holds' doing"
ceo_only: []
---
# Review: issue/atrio-20261216-2-gaugefu at ec1c0382

This is Lane GaugeFU of v2.7, code class: the whole lane, one commit on main fb6aef2. It was reviewed by one fresh Opus
reviewer, capped near 150k context, and recorded by the TL from the reviewer's own result.

**Verdict: FAIL.** There is one must-fix and there are two nice-to-haves.
- **Tests:** 553 passed in the targeted run at the head, nothing skipped.
- **The new tests bite:** each of the four fails when only its own guard is removed.
- **Paths:** no governing path, and no personal data.

## The requirements
- **Item 128's two missing tests:** done, and each fails when its guard is removed:
  - the record-miss guard;
  - the resume's clear of `boot_blocked`.
- **Nices 1-2** (the docstring re-flow and "1 check missing"): done.
- **`check` for a compaction gate 2 held:** the literal case is met. The live run's figures are now marked as the
  holds' doing. The rule is not sound (must-fix 1).

## Must fix
1. **A fault can hide behind the holds** (`roleopt_gauge.py:2362-2370`).
   - The condition `got - hi <= got - first_r` is the same as `first_r <= hi`. So once the first hold is at or below
     the top of the band, any excess is printed as "the holds' doing, not a fault".
   - Gate 2 holds from the short-step line on, which is far below the band's floor.
   - A setting stated higher than the harness's real compaction point therefore makes a first try below the band. The
     holds then carry it past the band, and `check` now passes it. Before this change it was "OUT OF the band".
   - Probes at the head:
     - first hold at `lo - 10,000`, compaction at `hi + 8,000`: "the holds' doing";
     - one hold at `hi - 1,000`, compaction at `hi + 400,000`: "the holds' doing".
   - The anchor is right: the first hold's reading is where the harness first tried to compact. It must itself be in
     the band.
   - Fix:
     - Change the condition to `lo <= first_r <= hi`.
     - Word the line by what is checked, e.g. "the first try came at N, in the band; it grew M across K holds".
     - Add a test where the first hold is below `lo`: it stays "OUT OF the band".

## Nice to have
1. **The hold count** (`:2365`) adds every gate-2 hold since the boot, across a `handed-off` that clears the gauge's
   own count. Count only the holds after the last `handed-off` in the span.
2. **"It grew"** (`:2369`) subtracts the gauge's first reading from the harness's count when the transcript has one.
   They differed by about 2,000 tokens in the live run. Name the count used.

**Not checked:** a live gate-2 run against the new marks.
