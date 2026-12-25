---
brief: atrio-20261223-1
branch: issue/atrio-20261223-1-private
head: 0650048218bbbaa34513101c61cdaf7c916d6c85
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: aece97cfd6d016184
---

**What this change does.** Before the required check, the merge tool searches each commit of a branch, its name and the merge message for text on a private list. The same search runs alone before a push. The newest commit makes it refuse where it could not read.
**Stage 1: pass.** Right value, file and class; nothing of the old-test check is in it.
**First, for the Team lead: this head no longer merges.** Against main at cdbf0476 git reports conflicts in `docs/atrio-check.md`, `skills/atrio/atrio_adopt.py`, `tools/test_merge_config.py` and `tools/test_skill_copy.py`. A rebase makes a new head, which needs its own reading.

**Must fix:** none.

**Should fix**
1. **A replaced object hides the text** (`premerge.py`, all its git reads). I committed a listed word, then ran `git replace` on that file object: "no hit", exit 0. After a push, origin held the word. It needs a local `refs/replace` entry, which history-rewriting tools can leave; this repository has none, so I do not call it a must-fix. Fix: `--no-replace-objects` on the search's git calls, or a line under "Not found".
2. **Parts that no test holds.** I undid each one alone and all 55 tests stayed green:
   - the refusal when a file of the base cannot be read (`_standing` with `_read`);
   - the byte-order mark at the start of a UTF-8 list; without that part the first entry would silently never match;
   - an expression tried on the folded form;
   - links that stand on the base;
   - "the whole path is on the base";
   - lines already in the file's earlier version;
   - the cap of 20 hits.
   
   The first two matter most. The commit message's "Parts that no test held have one now" is too wide; correct it at the rebase.
3. **"Not found" on the page is not complete.** Each of these gave "no hit": a name without its accents; a curly apostrophe for a straight one; a blank where the list has a dash; a path with a doubled slash; a path with a backslash before each slash (the reader's two samples, put in words by the Team lead). Add them to the page, the missing accent first.

**Nice to have**
4. After "no hit", a merge conflict in a folder whose listed name is already on the base prints that path. The text is public by then and nothing marks it as listed, but point 4 says "ever". One line on the page is enough.
5. A cut-short object ends as `ERROR`, exit 1, not as a refusal. Nothing passes and no text is printed.
6. On the local road the merge message is searched only after the suite, so a hit there costs a whole run.

**The six points**
1. Met. Composed and decomposed letters and marked UTF-16 are found. Undoing either UTF-16 reading fails a test.
2. Met. Blanks, the drive slash, CRLF and joiners work in a line, a file name and a branch name.
3. Met. Moved text passes, removed-later text counts, and the page says what counts and what a move may cost.
4. Met for the search itself: no hit, refusal or error of it printed a listed text, submodule included. See 4 for a later message.
5. Met. No list: one sentence, and the merge goes on. A bad list: a refusal naming the line. No `premerge.py`: a refusal naming the file (its test passed).
6. Met, but for 3. The shipped copies are equal. No new skip.

**The newest commit's mends:** all hold. Eleven undone parts each failed a test: lost object, both UTF-16 readings, told once, unknown error in an entry, warning, unknown error in reading, list inside the repository, zero bytes, not UTF-8, origin not known.

**My scenarios** (about 90 runs, made-up words, my own lists)
- Files: 12 odd encodings, all found; a word only in a merge commit; a link's target; a rename; one line of 10 MB (2.3 s); 400,000 lines (2.0 s).
- Lists: 22 forms, among them empty lines, one line, bad expressions, a folder in its place. No traceback, no text shown. `re:.` is accepted and refuses every branch.
- Origin: branch name out in another letter case, not out, origin away. Each was told rightly.
- Whole merges: a docs merge without a list, by main's tool and by this one, differs only in the one "NOT SEARCHED" line; the merge message is the same. `--local-branch` works. Refusals left origin unchanged.

**Tests** (Windows): `test_premerge` 55 passed; `test_skill_copy` 8; `test_known_skips` 2; allowed text of the copied files 6; `test_merge_github` 2 chosen passed. A further 24 there and 34 of `test_atrio_check` showed no failure, but my time limit cut both runs before their summary.

**Assumed:** the worker's and the Team lead's own figures and the run with the real list.
**Read beside the code:** the review of the source piece at 0ad3cd8c, which the contract names, and the mend's task, which lists the first reading's points. I opened no review of this branch.
**Not checked:** Linux and macOS; the public check's result; `test_merge.py`; the real list, by order; a list that is a link to nothing (this account may not make links); authors and tags beyond seeing that they are not found, as the page says. My small scripts ran before 07:00 UTC, the test files after it.
