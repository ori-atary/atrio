---
brief: T-68
branch: issue/T-68
head: 4d1d73f592c21516f5a4a73927bf3300894973e1
round: 2
stage: 2
verdict: PASS
must_fix: []
ceo_only: []
reader: a24a89ce0bab3005d
began: 2027-01-01T18:05:35Z
ended: 2027-01-01T18:07:07Z
---

All three must-fixes are gone at their root and no mend broke anything, but I ran no test on this head: the machine's rule forbade every run. The two mend commits change words in the page, one comment and the head text in both copies of `merge.py`, and one assertion in a test. The logic of `remerge` is as I read and ran it at `d241118e`.

## Key results

1. **True, by the first reading.** The code that merges again is untouched by the mends.
2. **True, by the first reading.** The test of every other move gained one assertion and lost none.
3. **True, by the first reading.** The message lines are untouched.

## My must-fixes

1. **Gone.** Under "When `main` moves during a run" the page now says that the re-merge holds for the built-in suite and for a project's own check, and that with the second no test runs again. The comment above `PYTHON_ARG` now says that only the marked tests belong to the built-in suite, and the head text says "every check but the required one". A search of the page, both copies and the tests finds the old rule nowhere else.
2. **Gone.** `test_any_other_move_still_stops_it_with_the_projects_own_check` asks again that a lost race does not print "pull requests only", in all three cases. By reading it is green at this head: the tool prints those words only where the base did not move. That it turns red where they are printed is the builder's word in the commit message, not my run.
3. **Gone.** The CEO's answer is on record and the ticket carries the CTO's dated line of 19:08.

## Does the page say what the answer says

Yes, no more and no less.
- **The tests run once:** the page says the command does not run a second time.
- **The message says so openly:** the page says the merge commit says so, and quotes the sentence.
- **In ATRIO itself the condition stays:** the page says it holds for the built-in suite.
- **No more:** it lifts the condition only for a project's tests that read the board. The same paragraph still says every other check runs again on the new base, and the code does that.

The answer draws the line by project, and the page and the code draw it by the kind of check, as the record's own last paragraph does. The two agree because this repository names no `required_check`.

The record is on `main` and not on the branch. The page cites it by path; every record the page cites exists on `origin/main`, so the citation is true once merged.

## Did a mend break something

No.
- Both copies of `merge.py` are the same object.
- The four files are all inside `area`, none under `not`.
- The added lines are plain ASCII.
- The head text changed only above "Exit codes", so the help text is as before.
- No program or test reads the words that were replaced.
- The two commit messages hold nothing personal and no machine path.

## New, no finding

- `docs/architecture.md` line 289, the row of decisions, says "merged again without the suite" and names only the record of 12 December. It is outside the ticket's area. A line for the Architect: add the answer of 2027-01-01 to that row.
- `docs/consults/T-68.md` still says of decision 3 "this keeps to it". It is a dated design on `main`, outside the area, and the page and the ticket now say how it stands.

## Old tests that changed

None since `d241118e`: one assertion was added, and nothing was taken out or switched off.

## Not run, not checked

- No test at all on this head, neither the new assertion nor the copy test. The whole suite runs at GitHub in the merge, and that is the first run of this head I know of.
- Linux and macOS.
- The other reader's record.
- The rest of the code was not searched anew.

There is nothing for the private folder, and I changed nothing in the repository or the worktree.