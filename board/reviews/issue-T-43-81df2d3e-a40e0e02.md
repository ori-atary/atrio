---
brief: T-43
branch: issue/T-43
head: 81df2d3ea644db15c89fd541198c0155a4340907
round: 1
stage: 2
verdict: PASS
must_fix: []
ceo_only: []
reader: a40e0e02a943ecdfd
---
**What changed since the last head:** one new test, one sentence in `docs/tasks.md` and one in `docs/harness-facts.md`. The program is the same, so what I found true of the three key results at `515b4b22` still holds.

## The findings
1. **The terminal's tap without a test: gone.** `test_a_tap_in_the_terminal_needs_no_sentatms` uses the form I named, and also checks the recorded time and the line `marked:`. I took `"suggestion_accepted"` out of the timing line again. This time exactly that test turned red; before, all stayed green.
2. **The untried sentence on the panel: gone.** `docs/tasks.md` now says that it was not tried whether a tap in the panel leaves a mark, that none was found, and that a record without `marked:` does not say that the word was typed. This agrees with the row in `docs/harness-facts.md`.
3. **The conclusion drawn from the count: gone.** The row now calls it "the Architect's reading of this, no finding of the count".

**Did a mend break something?** No. The rest of that paragraph in `docs/tasks.md` is only wrapped anew, with no other word changed. No old test was touched, all three files are inside `area`, and the commit message is fit for the public.

**No finding, for the Architect:** `docs/consults/T-43.md` still says "the panel marks nothing". It is a dated design outside this `area`, and `docs/tasks.md` now says it rightly.

## What I ran
On a copy of the new head: `tools/test_final_word.py`, 244 passed. With the one break above: 1 failed, 243 passed.

## Not checked
- The mend of `docs/INDEX.md`, which comes with T-17 and is not in this change.
- `tools/test_atrio_tasks.py` and `tools/test_atrio_meeting.py` at this head: they were green at the last one, and no program changed since.
- As before: a real tap in the panel or the terminal, a word from the phone, Linux and macOS, and the whole suite.

**Still open for the Team Lead, after the merge:** the ticket's result, with T-29's lines for the window brought up to date and the changed tests named.