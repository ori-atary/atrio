---
brief: T-68
branch: issue/T-68
head: 4d1d73f592c21516f5a4a73927bf3300894973e1
round: 1
stage: 2
verdict: PASS
must_fix: []
ceo_only: []
reader: aff4d4a844f6ac915
began: 2027-01-01T18:05:30Z
ended: 2027-01-01T18:05:59Z
---
Both must-fixes and the should-fix are gone, and the mends broke nothing that I can see by reading. I ran no test at this head, as you asked. Since my first reading two commits changed the page, comments in both copies of `merge.py`, and one line of a test. No line of code that runs was changed.

**My findings from the first reading**
1. **The old rule in "When `main` moves during a run" (must-fix): gone at its root.** The section now says that the re-merge holds for the built-in suite and for a project's own check, and that with the second no test runs again. That agrees with point 5 below it and with "A re-merge with a project's own check". I searched the docs, the tools and the skills again and found no present-tense statement of the old rule, apart from finding A24 (below).
2. **The condition in the CEO's decision of 12 December (must-fix): gone.** The CEO answered CEO-82 with A, and the record is on `origin/main` under the name that the page gives.
3. **The comment on the default check in `tools/merge.py` (should-fix): gone, in both copies.** The opening text of the file had the same fault ("every check but the suite"), which I had not named. It is mended too.

**Does the page say what the CEO's answer says?** Yes, no more and no less:
- It names the condition of 12 December: every check that reads a main-only path runs again on the new base.
- It keeps that condition for the built-in suite.
- It lifts it for a project's own check only, and names the later answer as the reason.
- It says that the merge commit tells the reader so. The code does write that sentence.

**Key results:** all three stay true. I tried them at the earlier head, and the code that does the work is unchanged since.

**Old tests:** none was changed in the mends. `test_any_other_move_still_stops_it_with_the_projects_own_check` got one more line: a lost race must not be called a branch that takes pull requests only. By reading, it would turn red if that message were printed, since the tool's message holds those very words. This brings back what the replaced test had held.

**New findings:** none.

**Seen, no finding**
- Both copies of `merge.py` are the same file by object id. All changed files are in the ticket's `area`.
- Finding A24 and its line in `docs/INDEX.md` still call this open and name the removed test. They lie outside the `area`, so whoever closes the ticket should update them.

**Not checked**
- No test ran at this head, neither the picked ones nor the new line in the test. The whole suite at GitHub in the merge has to show it green.
- I did not run the search for private text over the two new commits. I read both and saw nothing private.
- How this joins with T-77, which merges first. On `origin/main`, as this computer last fetched it, `merge.py`, the page and `tools/test_merge_config.py` have not changed since the branch was made.