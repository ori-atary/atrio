---
brief: atrio-20261223-1
branch: issue/atrio-20261223-1-private
head: 1381fb1bb86eab7b8937871c0852dc65bbd4f46e
stage: 2
verdict: FAIL
must_fix: [1, 2, 3, 4]
ceo_only: []
reader: aa48130e477c062b8
---
**What this change does:** `premerge.py` searches a branch's name, commit messages, new file names and added lines for a private list. `merge.py` calls it before the required check, and it also runs alone.
**Stage 1:** pass. Right place, right class, nothing of the old-test check in it.

**Must fix**
1. **An object that cannot be read counts as empty, and the merge goes on** (`tools/premerge.py:195-196`, `or b""`). Commit 1 adds a listed name, commit 2 removes it: refused. With commit 1's file object missing from the main checkout, the same command said "no hit" and merged (exit 0). Fix: refuse when a regular file's new object comes back as None.
2. **Plain text in a file that starts with a UTF-16 mark is missed** (`:113-116`). A UTF-16 file with one ASCII line appended, holding a listed name: "no hit", merged, and the name is on main in plain bytes. A binary file starting FF FE is missed too. The page does not name this. Fix: search such a file both ways.
3. **With no list the merge can still be refused** (`:75-76`; point 5). When the config folder lies inside the main checkout (a versioned home folder, a project-local `CLAUDE_CONFIG_DIR`), both commands say "the private list is inside the repository", though none exists. The test for this rule writes no list either. Fix: refuse only when the file is there.
4. **A bad expression gives a traceback that prints a listed text** (`:57-58`; points 4 and 5). List: the tool's own folder, then `re:zorvex{99999999999999999999}`. Both commands exit 1 with an OverflowError traceback that shows the folder; 3000 nested brackets also give a traceback. `re:[[]zorvex` prints the folder in a FutureWarning and goes on. The page's own sample entry is such a path. Fix: catch OverflowError and RecursionError as well, and silence the warning.

**Should fix**
5. `:147-150`: moving a file is refused when the entry spans two folders (`quill/feather`, whole path already on the base). It errs on the safe side and is rare, so not a must-fix.
6. `:171-173`, called at `merge.py:2013` before the branch is fetched: a private branch name that origin already has was reported "not on origin as last fetched: take it out of the commit before any push". The owner is not told it is out.
7. A page moved on the branch, or main merged into it, is refused once main has since dropped the listed line. That text is in the base's history. Hold it against the merge base too, or say so on the page.
8. The page's "Not found" list lacks look-alike letters of another alphabet, full-width letters, invisible characters inside a name (zero-width space, soft hyphen), and tags. All were tried and none is found.
9. Parts no test holds. Undone in a copy, the selected tests still passed for: zero bytes taken out of unmarked UTF-16, link targets, an expression tried "as written". By reading only: the message search on the `--on-github` road and in the re-merge.
10. A list saved as UTF-16 without its mark is accepted and can never match ("no hit for 2 entries"). Refuse a list that holds zero bytes.

**Nice to have**
11. `merge.py` prints a branch name of the wrong shape before any search. The first lines of `tools/test_atrio_check.py` still say four files.

**The six points**
1. Met: composed and decomposed letters, and UTF-16 with its mark, are found and tested. Must-fix 2 is a new gap beside it.
2. Met: blanks, drive slashes, CRLF line ends and joiners, in branch name, file name and line.
3. Met for lines, whole paths and single names; not for 5 and 7. A text removed by a later commit still counts.
4. Not met (4). A submodule's name is not printed; for a branch name the "already on origin" part can mislead (6).
5. Not met (3, 4). No list elsewhere: one sentence, and the merge goes on. An unreadable list, or no `premerge.py` beside the tool: refused in plain words.
6. Partly met: the page is clear, but see 2 and 8. The shipped copies of `merge.py`, `premerge.py` and `atrio_check.py` are byte-equal. No new skip.

**My scenarios** (made-up repositories and lists, `<scratchpad>/review-priv-1/checks`)
- Found: a rename, a link target, a message trailer, a submodule, text only in a merge commit, an 8 MB line, CR-only lines, an ordinary binary, a thin space.
- Not found, as the page says: author, Latin-1, UTF-32, `%20`, a name cut over two lines.
- Merges that should pass did: no list, a one-line list. An excepted project was recognised from its worktree.
- Time on this repository: 2 to 3 seconds for this branch, 116 seconds for 180 commits of main.

**Tests:** all 40 in `test_premerge.py` passed, over two runs because the first hit my time limit at 38. Copy, skip list and adopt: 48 passed. `test_merge.py`, local road: 18 passed; an earlier run showed one F as my time limit cut it, and that test then passed alone and in the full selection. `test_merge_github.py` with copy and skip list: 29 passed, then cut by the limit, no failure seen. Undoing the search in the build, the early name check or the inside-the-repository rule each failed a test.

**Assumed:** the merge tool's refusal of merge commits in a branch stays, so the merged-main case in 7 touches only the search run alone.
**Not checked:** Linux and macOS.
**Not checked:** the full suite, the setup check's and git environment tests, and the rest of the merge tool's tests.
**Not checked:** a real `--on-github` run, a partial clone, a list that is a link to nothing (no right to make links here).
**Not checked:** this machine's real list, never opened; the public check's result.