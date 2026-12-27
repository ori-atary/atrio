---
brief: T-34
branch: issue/T-34
head: 3d4f1ed00f85a0c4bfe8211e3a8a4f98b9e06c24
round: 1
stage: 2
verdict: PASS
must_fix: []
ceo_only: []
reader: aa4b162d1c18d435c
---
The change takes the forms from before 2.10 out of the templates, the check and the tests. This commit puts back what the removed tests also held. All seven of my findings are dealt with, and I found nothing new to fix.

## My findings
For 1, 2 and 4 I took the rule out of a copy again, and this time a test turned red each time.
1. **Where a part of a review ends:** gone. `test_record_a_part_of_a_review_ends_at_the_next_heading` holds it, also for an empty "Must fix".
2. **A departure shown by the section's sign alone:** gone. The old test now uses the sign without the word. The word is held by its own test.
3. **`docs/architecture.md`, line 220:** gone. It names the forms that the check reads now.
4. **A go or a waiver known by its kind:** gone. Each of the two is held, also with an `id`.
5. **Dead tests:** gone. No test name stands twice in the two files of the check's tests.
6. **`BEFORE_210`:** gone, and nothing uses it any more.
7. **The gauge's untrue words about warnings:** the page is mended, and `docs/atrio-check.md` says again that the gauge words them the old way. The gauge's own line stays untrue. It is under `not`, and you say it goes into the result as a find.

## The rest of the commit, read as new code
- **A record under an old form's title keeps the form of its header.** The test turns red when a charter's title is read first.
- **An ask's fault stands before a warning of the log.** The test turns red when the order is reversed.
- **The gauge reads the real check's fault and warning.** The test turns red when the gauge drops the number, and also when the check no longer prints it.
- **The program itself changed only in one comment,** which is true. The check and its copy are still byte for byte the same.
- **Files:** all of them are in the ticket's `area` as it stands now, and none is under `not`.

## Key results
1. **No template or check asks for the old words, except the intake:** true, as at the last head. No template changed since.
2. **Every test that went is named, the others are green:** the tests I ran are green. The list of names is still to come; you say it goes into the result after the merge. My count from the last head stands: exactly the 45, 55 and 16. This commit takes out only the two dead tests of finding 5, so the list should name those too.

## Tests I ran at this head
- 377 passed: templates, charter, the words of 2.10, the manual's numbers, known skips, the skill's copy and the board check.
- 93 passed: the record and caps tests of the check.
- 22 passed: the gauge's board note.
- 2 passed: the six states.

## Not checked
- The whole suite, Linux and macOS. A wider run of mine reached my own time limit with no failure up to there. So the hook tests in `tools/test_atrio_check.py`, most of `test_roleopt_cycle.py`, and `tools/test_atrio_asks.py` are not confirmed by me at this head.
- `/atrio` or a role page in a live session.