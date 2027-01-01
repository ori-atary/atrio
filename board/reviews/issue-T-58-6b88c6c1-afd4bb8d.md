---
brief: T-58
branch: issue/T-58
head: 6b88c6c1e9bdc9452ee44501147d96c97049cc55
round: 1
stage: 2
verdict: PASS
must_fix: []
ceo_only: []
reader: afd4bb8dfc0117d41
---
Since 2de69c0d, one test and one sentence in `docs/notes/project-copy.md` are new. No program changed, and `docs/manual.md` is the same as on `main`.

**The sentence is true.**
- The old one, that the meeting reads only the page in the board's folder, had become untrue and is gone.
- The new one says that the gauge looks for no page and reads the one that `front_page` in `roleopt.json` names. That is what `boot_body` in `roleopt_gauge.py` does: it joins that path to the project and has no second place.
- "Changed by hand" is true as well: `atrio_adopt.py roles` never changes a settings file that is there.

**The test holds what it says.** A folder named `BOARD.md` in the board's folder is not taken for the page, and the one at the root is read. I let the meeting's program accept a folder too, and this test alone turned red. The same change in `atrio_asks.py`, tried at 695afb3c, turned it red as well. Before this test, the fault in the meeting's program passed unseen.

**Nothing broke.** The meeting's tests, the test of the copies and the manual's own tests give 636 passed, 2 skipped. At 695afb3c the sentence in the manual had turned one of the manual's tests red (`test_the_manual_states_the_length_of_the_ceos_page_that_the_check_allows`). With the sentence out, it is green again. No old test was changed, and the branch merges cleanly with `main`.

**Area:** the ticket on `main` now names `docs/notes/project-copy.md`, so no changed file lies outside it.

**Key results:** both stay true. No new findings.

**To know at the merge** (no finding)
- Each meeting folder that exists today needs one run of `open` after the merge. Until then it says "Hands NOT tied".
- The note for the Architect about `docs/notes/project-copy.md` is settled by this change.

**Not checked**
- Linux and macOS, a real meeting window, and the whole test suite.
- The line of the definition of done about the plain session: whether it is met is for the Team Lead to say.

**My copies** are removed. A folder `t58c` appeared in the shared temporary folder after I had removed mine of the same name. I took it for another reader's and left it.