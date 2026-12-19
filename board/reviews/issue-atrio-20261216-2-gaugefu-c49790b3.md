---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-gaugefu
head: c49790b3c6b529f17dc7ad2dfe3fd77435d9c645
stage: 2
verdict: FAIL
must_fix:
  - "counting only gate-2 holds after the last handed-off leaves none on gate 2's own path (hold, handed-off, compaction), so that compaction is OUT OF the band again"
ceo_only: []
---
# Review: issue/atrio-20261216-2-gaugefu at c49790b3

This is Lane GaugeFU of v2.7, code class: the delta review of fix round 1 (`ec1c038..c49790b`). It was done by one
fresh Opus reviewer and recorded by the TL from the reviewer's own result. The earlier record is
`...-gaugefu-ec1c0382.md` (FAIL).

**Verdict: FAIL.**
- **Tests:** 555 passed in the targeted run.
- **Earlier must-fix 1 (the first try inside the band):** done, probed at `lo`, at `hi`, at `lo - 1` and at `hi + 1`.
- **Nice 2 (naming the count):** done.

## Must fix
1. **The `last_ho` filter** (`roleopt_gauge.py:2365-2367`), which the earlier record's nice 1 asked for, rests on a
   wrong premise.
   - `gate2` never holds after a `handed-off` (`:1247`), and `handed_off` is reset only at the session-start, which
     closes the span. So on the path gate 2 is built for (holds in the band, `handed-off`, the compaction past the
     band), no hold is counted, and the compaction is "OUT OF the band" again.
   - The probe at the head gives OUT. The same probe at ec1c038 gives "the holds' doing".
   - The test at `test_roleopt_cycle.py:803` builds holds after a `handed-off`, which the gauge never logs.
   - Fix:
     - Drop the filter, and count every gate-2 refusal in the span.
     - Replace the test at `:803` with the real path: holds, `handed-off`, a compaction past the band. It must be
       "the holds' doing", across 2 holds.
     - Keep the below-band test.

## Nice to have
1. A one-line comment saying the first-try anchor is the gauge's reading, while `got` may be the harness's count.
2. Name two safe-side OUT cases in the comment:
   - the first hold carries no reading;
   - the compaction has a transcript count but no gauge reading.

**Not checked:** a live gate-2 run that ends with `handed-off`.
