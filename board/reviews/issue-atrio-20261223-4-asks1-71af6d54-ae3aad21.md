---
brief: atrio-20261223-4
branch: issue/atrio-20261223-4-asks1
head: 71af6d54f828f16a8e4a867b098bf19aaf2871d0
stage: 2
verdict: FAIL
must_fix: [1, 2]
ceo_only: []
reader: ae3aad2157a49e668
---
**What this change does:** `new` takes its number above every `CEO-<n>` on the CEO's page and in the asks folder, and option letters with a gap are a fault. Stage 1: PASS; needed, in the right place, class standard fits.

**Must fix** (both in `tools/atrio_asks.py`, lines 61-66, and its copy; both reproduced with `new` in a scratch project)
1. A full date right after `CEO-` is taken for an ask, though the request excepts full dates. A page with "The brief atrio-ceo-2026-12-11 is done." or a file `ceo-2026-12-11.md` in the asks folder gives CEO-2027. The date check guards only the later numbers of a list. Fix: apply it to the first number too, with a test. If skipped, one such name moves all later asks past 2026.
2. Ordinary text after an ask's number makes the number jump by thousands. "- CEO-3: 2027 prices, may we publish them?" gives CEO-2028, "- CEO-3: 1500 words or fewer?" CEO-1501, "Answered: CEO-3, 2026." CEO-2027, "Fixed for CEO-3, 8104f2a." CEO-8105. `_BULLET` accepts the first two as hand-written bullets. Fix: drop the colon as a list mark, refuse a number that runs into a letter, and do not follow a list to a lone year or a leap of thousands. The test "CEO-35 to 9999" then needs a decision.

**Should fix**
3. Some ranges and lists lose their far end: "CEO-35 → 40", "CEO-35 ~ 40" and "CEO-35 (answered), 36 and 40." each give CEO-36. If 40 is written nowhere else as CEO-40, it can be given twice. Fix: add the arrows and the tilde, and allow a short remark in brackets.

**Nice to have**
4. The note about the next number (line 67) misses "Next: CEO-41" and "CEO-41 is the next number."; the "written ..." line still names the number given.

**The request, line by line**
- 1: not met (findings 1 to 3). Met for any case, any neighbouring character, file names and full text, five or more digits, and dates later in a list. This repository's own page gave CEO-42, 43, 44, 45, and no line of it was lost. `new` stays quick: 0.25 s on a 3 MB page; the worst made-up 2 MB run took 1.1 s.
- 2: met. AC, BC, CBA and ABD each give one plain sentence; A, AB, ABC and A to G give none.
- 3: met; the own page's "the next is CEO-41" brings the note with the right number.
- 4: met. Both copies are identical. The one changed old test had to change: its old form fails on the new tool.

**Tests:** `test_atrio_asks.py` 312 passed; `test_skill_copy.py` and `test_merge_config.py` 46 passed. With the tool put back to 8df22098: 44 failed, 268 passed.
**Assumed:** a colon after an ask's number starts its text, not a list.
**Not checked:** the full suite; `test_atrio_adopt.py`; the panel's own reading of the options; other systems than Windows; anything before 8df22098.