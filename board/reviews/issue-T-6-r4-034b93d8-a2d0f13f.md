---
brief: T-6
branch: issue/T-6-r4
head: 034b93d8dcbd3d6bd23d3f8fa288e5782471cc8f
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: a2d0f13ff342515b7
---
**What this change does.** The docs now say which FAILs a merge message names. A refusal for want of a second reader also names a stage-2 record without `reader:` at a commit where a named reader passed and the last reader has no named verdict. **Stage 1:** passes: right files, no more than the two readers' findings asked, class risky is right. The branch, here and on origin, is at this head.
**Must fix:** none. **Should fix:** none.
**Nice to have**
1. `second_reader`, the hint: A passes X by name, D passes X without the line, B never read X. The hint names D's record and says that, where it is "the other reader's pass", the line "may be all that is missing". I added the line and it was still refused, because B has no verdict there. "May" keeps it from being false, and the refusal still says to read again at the last head. Fix: in this case speak only of B's own verdict.
2. If both A's and B's records at X lack the line, neither is named, though adding both lines let it merge. The refusal is safe, as before this commit.
3. No test of the project holds two details of the hint: that a stage-1 record is not named, and that a record is named once when two readers passed there. With either taken out, the project's 4 hint tests passed and only mine failed. Only the text depends on them.
4. Docs, "from there on": C's FAIL on a docs commit after the last head, answered by C's pass on a later one, is not named. The known limit "is not read, whatever it says" covers it. The commit message's "only those from the commit on" leaves out that B's own later FAIL is not named; the page says it.
**The new paragraph, sentence by sentence:** true in every run, within the limit in 4. C's FAIL at X or after it, answered by a pass or a waiver, is named with its answer; a FAIL before X is not. B's own FAIL after X is not named, while B's FAIL at X is. After two passes at the last head no earlier FAIL is named (A and B both failed first; C failed at X, then passed). The earlier must-fix is closed.
**The hint:** names B's bare record, and adding the line then merged. If C also failed X, the next refusal names C's FAIL and its ways out.
**Can it let a merge through or refuse one?** No. The code change only fills a list that is read just before a refusal that comes anyway.
**The contract:** two readers for a risky change, and rule 4 as made stricter: met, untouched here. Each refusal says what, for whom and at which head: met. Docs true: met. Shipped copy: the same blob. Commit message: true, see 4. No user path, secret, new dependency or governing path in the difference.
**Rules taken out, one at a time, in scratch copies:** the new line, "B has read it" and "it passes" each made a new test fail; the other two are in 3.
**Tests:** `test_merge_two_readers.py` 70 of 70 and `test_skill_copy.py` 9 of 9 passed. Four parts first hit my two-minute limit and passed when run again smaller. My own scenarios: 11 cases, <scratchpad>/rev-t6last-a; the suite and guard probe were stood in for.
**A refusal of the guard:** it stopped one shell command of mine as a merge; that command only made the scratch copies above and tested them. As the brief allows, I wrote the script with the Write tool and ran that; nothing was merged outside made-up repositories.
**Assumed:** the earlier commit 69f0436c is as its two readers found it; I read its two-reader code, not its whole difference.
**Not checked:** the other test files that read the merge tool, the full suite, and the public run's result.
**Not checked:** Linux, macOS, and a real run against GitHub.