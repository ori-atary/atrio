---
brief: atrio-20261222-6
branch: issue/atrio-20261222-6-guardquote28
head: c8f0b2ca815eeb645fed6ec2d9f94f29c4fdcbd5
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261222-6-guardquote28 at c8f0b2ca

One commit on 30a73acb, which passed two reviews with minors (its own record). It replaces e170db3c, which failed (its own record): the loosened reading that failed is out, whole.
Three fresh Opus 5.6 reviewers, high effort, read the change in steps, each step at its own head; the guard's code is the same byte for byte in all three:
- at 13511d1d (110k tokens of context): the reading of here-documents is that of 30a73acb again, 72,000 judged answers with no difference; nothing is looser than 30a73acb or `main` in 100,640 more. PASS-WITH-MINORS;
- at 08a96ce5 (198k): tests and page only. PASS-WITH-MINORS;
- at c8f0b2ca (59k): three test lines, the test file's top note and the commit message. PASS-WITH-MINORS.

**Must fix:** none, at any of the three.
**Should fix:** the first two reviews' points are done (the page's way round, test lines, the commit message). The last one's, on the wording of one test line, is accepted by the Team lead as it stands.
**Nice to have, left for the guard's follow-up (item 171):** a refusal's words read badly when an unknown value is glued to other text; the answer never changes.

**Ran:** `test_atrio_guard_words.py` 356 passed; `test_skill_copy.py` 6 passed; the new tests against older guards and altered copies.
**Not checked by the reviewers:** `test_atrio_guard.py` whole, the full suite and live hooks (the Team lead's, before and in the merge run); Linux and macOS.
