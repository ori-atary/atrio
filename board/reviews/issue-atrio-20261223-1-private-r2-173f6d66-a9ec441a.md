---
brief: atrio-20261223-1
branch: issue/atrio-20261223-1-private-r2
head: 173f6d669f6f71ea874a09b8805087da98b8f37d
stage: 2
verdict: FAIL
must_fix: [1]
ceo_only: []
reader: a9ec441aa41d4cee4
---
**What this change does:** before the required check, the merge tool searches a branch's commits, file names, messages and name for the entries of a private list. The same search runs alone before a push. Stage 1: pass; right place, class high is right, nothing of the old-test check is in it.

**Must fix**
1. **A listed text reaches main after "no hit" when `git replace` is in use.** The search now reads the originals, but `build` in `tools/merge.py` still runs `git merge` on what `git replace` shows, and that result is pushed.
   - Reproduction: list `Quillfeather`; push a docs branch without it; in the main checkout, `git replace <head> <a commit whose docs/a.md holds it>`; run the merge tool. It says "no hit", exits 0, and main's `docs/a.md` holds the text. Replacing only the file object does the same when both sides changed the file.
   - It is new: the older state 06500482 refuses both. It is rare, since it needs a replacement made in that checkout.
   - The page ("the original is searched: a push sends that one") and the commit message are therefore untrue for a merge.
   - Smallest fix: `--no-replace-objects` before every git command in `merge.git`. In a scratch copy, both cases then left main clean. The new `options` arguments could then go. `GIT_NO_REPLACE_OBJECTS` in `_env` does not work, because `run_git` drops it. Add a test for a replacement that holds the text. See PRIVATE.md.

**Should fix**
2. `.git/info/grafts`, git's older way to do the same, still hides a commit. A text added in one commit and removed in the next gave "no hit", alone and in a merge, and stood in main's history. The older state has the same code. Refuse when that file exists, or list it under "Not found".

**Nice to have**
3. A config folder on a drive that is not there counts as "no list", and the merge goes on. One line on the page would do.

**The six points**
1. Letters and UTF-16: met by reading; their tests are not all run here.
2. Blanks, slashes, joiners, CRLF: met; 9 tests, and my runs.
3. Moved text passes, text removed later counts: met, except for 1 and 2.
4. No listed text printed: met in all my runs, submodules by reading only.
5. No list, unreadable list, missing `premerge.py`: the first two met in my runs, the third by reading.
6. Page and shipped copies: the three copies are equal; the page is untrue in the sentence named in 1.

**The seven new points:** 1 is done for the search but opens must-fix 1. 2 to 6 are done. 7: the message has the untrue sentence named in 1. The rebase kept both sides in the four files. `skills/atrio/SKILL.md` still says four files; the lane file already leaves that for the CEO's window.

**merge.py without the new argument:** `tree_diff` and `read_blobs` build the same git commands as on main (read). The three places that make the merge commit now go through one function that searches the message first; the commit command is the same.

**Fit with main:** merges without conflict onto origin/main at 140c0723, which holds the guard's mend 3c2f9557. I did not run tests on the joined result.

**My scenarios** (made-up data, `<scratchpad>/review-priv-4/mine/scen.py`)
- Replaced commit and replaced file on this head, the older state and a fixed copy: as in 1. Grafts: as in 2.
- 14 forms of the list: malformed, UTF-16 and match-everything lists are refused without their text; one-line, empty-line and CRLF lists work.
- 8 ways to carry the text (branch name, folder, CRLF message, removed later, 20 MB line, new file with a joined name, binary, only in a merge commit): all found, none printed.

**Tests, on a busy PC**
- `10 passed, 61 deselected`; `8 passed, 63 deselected`; `9 passed, 62 deselected` (all test_premerge); `22 passed, 425 deselected` (merge tool, config, GitHub road, skill copy, known skips).
- Undone in a copy, tests that failed: originals 5, dead link 3, CR in a message 1, the message's search 2, the search in `build` 1.
- Two earlier runs were cut by my time limit and each showed one F at the cut. The group they were in then passed 9 of 9. I take the cut as the cause; I did not prove it.

**Assumed:** the two earlier readings hold for the parts that did not change.
**Not checked**
- The rest of test_premerge, the setup check's, adoption and docs tests, and the full merge and GitHub-road files.
- Linux, macOS and the public run.
- This machine's own list: never opened, never used.
- One command of mine held a forbidden interpreter form; the guard refused it, it did not run, and I used a script file instead.