---
brief: T-58
branch: issue/T-58
head: 1fadcc582eb23f375f84539eaeef347c075fcab7
round: 1
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: afd4bb8dfc0117d41
---
The meeting's start check now looks for the CEO's page in the board's folder first, then at the project's root. Each sentence it prints names the page it read. This is what the ticket asks, in the right place and no larger.

**Key results**
1. **True.** I ran `open` and `start` as real processes, with both copies of the program.
   - With the page at the root only, the decision is named from `BOARD.md`. This also holds with a board folder of another name, and with a byte mark and Windows line endings.
   - In the board's folder only, in both places and in neither, it does what the design says.
   - An empty page in the board's folder does not give way to the one at the root.
   - The window may read the page at the root.
2. **True.** I searched all tracked programs for the page myself and found none that the design's table leaves out. In a project with the page at the root only, `atrio_asks.py`, `atrio_status.py`, `atrio_adopt.py` and `atrio_check.py --caps` all found it. `atrio_check.py --board` ran clean but names no page; its code looks in both places. The gauge searches nothing: it takes the path that the setup wrote.

**Tests**
- The meeting's tests and the test of the copies: 607 passed, 2 skipped.
- With the old program put back, 9 of the 10 new cases turn red. The tenth, the page that cannot be read, turns red when the order is swapped.
- No old test was changed, removed or switched off. No file outside the `area` was touched.

**Should fix**
1. **No test holds the new words on the meeting's own page** (`PAGE` in `tools/atrio_meeting.py`, "The decisions that wait"). I put the old sentence back, which names the board's folder only, and all 570 tests of the file stayed green. The design asks for this page by name, and a comment in `test_every_sentence_names_the_page_at_the_root` says that it names both places. Smallest mend: in `test_the_ceos_page_is_found_where_the_other_programs_find_it`, check that the folder's `CLAUDE.md` names `<path>/BOARD.md` and the `BOARD.md` at the root.

**To know at the merge, no finding**
- The meeting's page has new words, so each meeting folder that exists today says "Hands NOT tied" at its next start, until `open` is run again. I tried it: one run of `open` mends it. `docs/meeting.md` says so for a release, but here the main checkout is live, so it counts from the merge on.
- The last sentence of `docs/notes/project-copy.md` becomes untrue with the merge. The ticket gives its removal to the Architect.

**Not checked**
- Linux and macOS.
- A real meeting window.
- The whole test suite.
- A board folder that this user may not enter. From the code, the page at the root would then be read, as in `atrio_asks.py`.
- The line of the definition of done about the plain session: I was told not to look there, so whether it is met is for the Team Lead to say.