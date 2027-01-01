---
brief: T-58
branch: issue/T-58
head: 6b88c6c1e9bdc9452ee44501147d96c97049cc55
round: 2
stage: 2
verdict: PASS
must_fix: []
ceo_only: []
reader: a1be84b6b5d156330
---

Since 2de69c0d the branch adds one test and replaces one sentence in `docs/notes/project-copy.md`; no program changed, and `docs/manual.md` is the same as on `main`. There are no findings.

**Is the sentence true:** yes, I tried both halves.
- **"The gauge looks for no page":** with the page at the root and `front_page` naming the board's, the gauge's boot text holds nothing of the page and says nothing about it to the CTO. With `front_page` naming `BOARD.md`, it gives the page's "Next for the CEO".
- **"That line is changed by hand":** the setup's `roles` step keeps a `roleopt.json` that is there and only names the keys that differ.
- **The untrue sentence is gone:** the one that said the meeting reads the board's page only.

**Does the test hold what it says:** yes. `test_a_folder_with_the_pages_name_is_no_page` turns red when `isfile` becomes `exists`, which is the one break that stayed green in my first reading. It is also red against the program as on `main`. It compares the meeting's function with `_page_rel`, and checks that the start names the decision from the root's page.

**Did anything break:** no.
- **Tests in my copy:** 638 passed, 2 skipped, over `tools/test_atrio_meeting.py`, `tools/test_skill_copy.py`, `tools/test_known_skips.py` and `skills/compaction-roleopt/test_manual_numbers.py`.
- **Old tests:** none changed or removed; the test file has 52 added lines and no removed ones.
- **Both copies of the program** are byte-equal, and `main` has not touched any of the change's files since the branch began.
- **Area and public:** the note's file is in the ticket's `area` as it stands on `main`; the two new commit messages hold nothing private.

**For T-54:** at 695afb3c the sentence in the manual turned a test red, `test_the_manual_states_the_length_of_the_ceos_page_that_the_check_allows` in `skills/compaction-roleopt/test_manual_numbers.py`. That test reads the form of that sentence, so whoever mends the manual must change both.

**A correction to my first answer, on key result 2.** I wrote that `tools/atrio_check.py` looks in both places. That holds only where a board folder exists. With a page at the root and no board folder at all, `--caps` says there is no board folder and `--board` says nothing is stale; neither looks at the root. I ran both. The key result is still true, by its second half: the ticket now names this case and the gauge's silence, each with its reason, and both were there before this change.

**Still to carry into the result, from my first answer:** every meeting folder written before says `Hands NOT tied` after the merge, until `open` runs again.

**One line for the ticket's keeper:** the CTO's note of 2026-12-31 in "Today" still says the notes file is out of the `area`, while the header and the table say it is in.

**Not checked:** Linux and macOS, the whole suite, a live window, the plain session's build and the private comparison.

My copies and scratch files are taken away; the worktree is unchanged.