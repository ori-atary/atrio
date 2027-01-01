---
brief: T-68
branch: issue/T-68
head: d241118ed489e1b4f099c89283ec349f59533111
round: 1
stage: 2
verdict: FAIL
must_fix: [1, 2]
ceo_only: []
reader: aff4d4a844f6ac915
---
When only the board moved while a project's own test command ran, the merge tool now merges again on the new base and does not run that command twice. The code does what the ticket and the design ask, and I found no fault in it. What fails is one page sentence that still says the opposite, and a condition in a CEO decision that only the CEO can lift.

**Key results**
1. **The merge goes in and the command runs once: true.** The builder's test uses a real command and a real remote.
   - I also ran the project copy of the tool by itself, from a bare folder. The project worked on `trunk`, kept its records on a branch of their own, and its command pushed three board commits. It merged after one run.
   - It merged too when one commit deleted a board file, and when the board moved again during the rebuild (second rebuild, still one run).
   - A command that pushes to the board and then fails is refused.
2. **Anything else stops it, with nothing changed: true.** Code, `docs/`, and board with code in one commit all end with exit 3, and so does a second result that differs in more.
   - With `board_only_move` taken out, the three "any other move" tests turn red. With `compare_results` taken out, the "differs in more" test turns red.
   - The ticket's "a board change that meets the branch" can't be made for real, because a branch may not touch board paths. The made-up second result stands in for it.
3. **The message names both bases and says that no test that reads the board ran again: true.** I read it in real merge commits.

With the old early return put back, all seven new test cases turn red. Forcing the marked tests on this road makes the "pytest was started" guard fail.

**Must fix**
1. **`docs/merge-tool.md`, lines 865 to 867, "When `main` moves during a run", still states the old rule.**
   - It says: "This holds for the built-in suite only; with a project's own required check every rejected push is exit 3".
   - That contradicts point 5 of the same list and the new paragraph further down. Whoever believes it holds back the board or plans for a whole second run.
   - The design named this section as one of the places to change. The line of the definition of done about this page is therefore not met.
   - *Mend:* say that it holds for both kinds of check, and that with a project's own check no test runs again. Keep the pointer to "The three keys for an adopting project".
2. **The change goes against a condition in a CEO decision, and the page calls it covered by that decision.**
   - Decision 3 in `board/decisions/2026-12-12-revision-decisions-and-guard.md` lets a merge survive a board move on one condition: every check that reads a `main_only` path runs again on the new base before the push. With a project's own check, this change drops that condition.
   - The design says it "keeps to" the decision and does not mention the condition. `docs/merge-tool.md`, lines 250 to 255, now rests the carried result of any required check on that decision.
   - After I had found this in the decision, I saw that it is already put to the CEO as CEO-82, still open.
   - *Mend:* no merge before the answer is on record. On yes, lines 250 to 255 name the new decision for a project's own check, and keep the 12 December one for the built-in suite. On no, this change does not go in.

**Should fix**
3. **`tools/merge.py`, line 61, and its copy in `skills/atrio/tools/`:** the comment on the default check says "only with it does a board-only move re-merge". That is no longer so. It is the same kind of fault as 1: one search for the old rule would have found both. *Mend:* "only with it do the marked tests run again after a board-only move".

**Old tests**
- `test_no_re_merge_with_the_projects_own_check` was taken out and replaced, as the ticket asks. Exit 3 for every other move is held by the new `test_any_other_move_still_stops_it_with_the_projects_own_check`.
- Its check that a lost race is not called a "pull requests only" branch is no longer written out. It is still held, because the new test asks for a line that can only be printed once that exit has been passed.
- `test_a_push_that_a_protected_branch_refuses_names_the_way_out` is unchanged and green. No other old test was changed.

**Also seen, no finding**
- Both copies of `merge.py` are byte for byte the same, and no file outside the ticket's `area` was changed.
- The search for private text over this commit had no hit.
- Finding A24 and its line in `docs/INDEX.md` still call this open and name the removed test. They lie outside the `area`, so whoever closes the ticket should update them.

**Not checked**
- I ran picked tests only, all before 17:30: the new ones, the protected-branch test, and five re-merge tests of the built-in suite in `tools/test_merge.py`. All were green. I ran neither test file as a whole.
- Not run: Linux and macOS, `--local-branch` together with a project's own check, a real project on a real host, and how this joins with T-72, which merges first.
- The load I judged by: up to four board commits in one run, and one more push during the rebuild. That a board which never stops moving ends after three rebuilds I saw only with the built-in suite; the loop is the same.