---
brief: T-25
branch: issue/T-25
head: 4d47d0fa0e303926d4fa5d0065f76e1c4ad4d3e0
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: abeb3210ab4b9fec3
---
**What this change does:** the version in the standard's first line decides which tests run. From 2.10 on, 45 old cases stop, 13 new ones start and 19 read a new place. Programs name a rule by its subject. **Stage 1:** pass: right place, no more than asked, "risky" is right.

**Must fix:** none.
**Should fix**
1. `skills/compaction-roleopt/test_manual_numbers.py`, `reference_setting()` and `_standard()`: from 2.10 on they read `docs/gauge.md`, but on failure still say "STANDARD section 8 no longer states ..." or "STANDARD no longer states ...". If the page loses its setting row, the reader is sent to the wrong file. Mend: name `docs/gauge.md` in both messages. It can go with T-9.

**For the Team Lead, not the branch**
2. The ticket on `main` does not yet say which of its 64 tests are old. `tools/test_known_skips.py` names all 45; copy them before closing.
3. `docs/facts.md` is still missing from T-9's `area`. Without its new line, two tests fail on the day.

**The brief's questions**
- *Must-fix closed:* yes. The comment in `test_governing_wording_is_not_the_old_one_alone` is true: two pages name `ceo_gated`, and the patterns stand in `governing`. The head's message corrects the one before it. On the gauge page, five changed constants of the gauge and a changed setting each turned a test red.
- *Tests of today:* they ask the same. I compared each old test's statements at base and head: none is gone for today's words, and the changed ones keep their old form there.
- *Both skipped at once:* no. One value feeds both conditions, and they are opposites. The wrong first line on either text, a byte-order mark, or a switch forced wrong either way: 12 to 45 failures each, never green.
- *Programs:* nothing different. The eight syntax trees differ only in docstrings, two messages of the check, one of the merge tool and its help line. The three copies equal their originals.

**The contract:** key result 1 is met on Windows in the files I ran. Key result 2 is met in the files that touch the change. Key result 3 is met for what programs say. `atrio_check.py:1026` still knows a departure by the sign for section 2, written as an escape, so a plain search misses it. That is behaviour, and T-18 already holds it. `sign_marks.py` still names section 8 at this head, and no longer does once joined with `main`. Definition of done: met, but for point 2 and the merge itself.

**My own single changes,** on the joined copies: 32 of 32 red, both controls green. They cover the gauge's constants and commands, a fourth verdict, the reader's header, a renamed ticket command, a missing program, a missing section, role pages, config, profile, manual, the skip list both ways, and a seventh change of state.
**Joined with `main` at 8be5058c:** no conflict. `main` is now at 8bb251f6, four board files further, and still joins cleanly.

**Tests, Windows**
- Nine files that touch the change: today's words `698 passed, 13 skipped`, new words `666 passed, 45 skipped`; the same alone and joined.
- The merge tool's own files, joined, today's words, in parts: `test_merge.py` 305 passed, 3 skipped; config, two readers and lane line 132 passed; `test_merge_github.py` 122 passed; `test_premerge.py` 77 passed. No failure. Parts cut off by my time limit were run again from the test they stopped at.
- New words, joined: release words and most of `test_merge_config.py`, `31 passed`.

**Fit for the public:** no machine path, session id or secret in the added lines or messages. No run of six words from the private texts is new, except the title line.
**Assumed:** the private words I was given are the ones that will come into force.
**Not checked:** Linux and macOS; the public run; the whole suite on either text; `test_atrio_check.py` beyond its first 36 tests (all passed), though I triggered both changed messages by hand; which 3 tests of `test_merge.py` were skipped; the join with T-9's two settings.
**Guard, one refusal:** showing the merge tool's help was read as a merge. I left it undone and read the text in the code.
**My slip:** a leftover run of mine made three test runs at once for some minutes, over the limit of two. I ended it.