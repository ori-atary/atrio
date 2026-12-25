---
brief: atrio-20261223-1
branch: issue/atrio-20261223-1-premerge
head: 0ad3cd8ca0864e4ec6a3befca7b79160cca30a68
stage: 2
verdict: FAIL
must_fix: [1, 2, 3, 4, 5, 6, 7]
ceo_only: []
reader: ae0bb80140dcccdce
---
**What this change does.** Before the required check, the merge tool runs the base's versions of changed test files on the merge result. It also searches the branch for text on a private list. Both run alone too.
**Stage 1: pass.** Right value, right file, right class; nothing beyond the request. The faults below are ways round it. "Merged" means the tool pushed to a made-up origin with exit 0.

**Must fix**
1. **A silently changed old test passes** (`premerge.py`, `check_old_tests`). I emptied `test_text` (body `pass`) with no word in the review: merged, and only the file was listed. A second merge then broke what the test had held: merged, nothing said. A test put behind an unset variable also merged. If another test of that file is found and allowed, even the file line is missing (`changed - blamed`), so the page's "The output lists the file" is false; past 20 files, names are cut. Fix: compare each old test function's source and name each changed one under a word of its own.
2. **An unchanged old test that stops running is not named.** The change removed `halve()`, and its old test, `skipif(not hasattr(calc, 'halve'))`, now skips: merged, "0 of them ran". The page lists this as "Not seen", but contract line 1 asks for it and I found no accepted limit in the contract. Fix: take the skipped names from the suite's own run and hold them against the base.
3. **A broken old test can be propped up by another file** (`_old_side`). All four merged with the code broken: a new `tests/calc.py` holding the old code; a new test file that patches the function; a new `pytest.toml` loading a plugin that skips the test; a changed `calc_helper.py` beside the test. The page admits only the last. The comment "a new data file changes no old test" is untrue for Python files. Fix: a new `.py` on the test side and `pytest.toml` start the old tests too; put back changed modules that only tests import.
4. **The merge goes on when the check could not run.** With a base where pytest dies while listing, a change that broke and emptied the old tests merged. The reason given ("cannot be run for single files") is false for a pytest project, and the merge commit does not mention it. Fix: refuse when pytest started but did not finish; keep the sentence for commands that never load the plugin.
5. **A shallow main checkout can no longer merge code** (`_clone`). Exit 1, "not a valid object"; today's tool merges the same case. `git clone --shared` does not share objects from a shallow source. Fix: `git init` plus an `objects/info/alternates` file.
6. **Private text gets by in another encoding of the same letters** (`_plain`, `_texts`). An accented name composed in the list and decomposed in the file, or the reverse, gives "no hit". So does an accented or Hebrew name in a UTF-16 file, though the code says UTF-16 text shows. Fix: normalise both sides (NFC), and decode UTF-16 by its byte-order mark.
7. **A killed run leaves its folder for good on Windows** (`clean_after_a_dead_run`). The clones hold read-only git objects, and `rmtree(ignore_errors=True)` cannot delete them. Same kill, same wait: today's tool leaves nothing, the new one leaves the folder and wrongly blames a running suite. The page still promises removal. Fix: use `_force_rm` there.

**Should fix**
- `fails` hides `gone`: a deleted test whose behaviour also broke is named only `fails`, so the reviewer is not told it was deleted. Name both.
- Case names that change on each run (a random id) refuse every code merge as `gone`, though the test is untouched; today it merges. List the base twice before saying `gone`.
- "A verdict counts for its own head only" is untrue: a later docs-class commit deleted a test under `docs/tests/`, and the earlier verdict's word covered it.
- Not found, and not on the page: two spaces or a no-break space, a name joined by a dash or underscore (a branch name cannot hold a space), `C://Users`, `^x$` in a CRLF file. Fold these or say so.
- Moving a page whose listed text is already on main is refused, and no word can allow it.
- Tests: no test names the old-test check on the GitHub road. With it moved after that road, one of 86 fails, and only by a crash. With the re-read of the word on a records branch removed, the 14 records tests stay green.

**Nice to have.** A killed `premerge.py` run alone leaves its temp folder, and nothing cleans it. The private search says "no hit" for a submodule with a private name; the merge tool then refuses it by mode, but prints the name.

**The request.** 1 not met (2, 3, 4). 2 not met (1). 3 not met (6); no hit from the search itself printed the text. 4 met. 5 met. 6 not met (4, 5); a non-pytest project gets its sentence. Must stay: not met (5, 7); origin was unchanged after each refusal and kill. Left open: both choices are stated; the first is too easy to pass by oversight. The changed old tests in this branch are all asked for by the fifth file, the new key or list isolation.

**What it costs.** An hour is not worth it for a few changed lines in the merge tool's tests. Two plainer ways:
- When the suite runs here, running the new versions again (step 5) repeats it. Recording skips in the suite's run gives the same and closes must-fix 2.
- Run only the old functions whose own source, or their file's shared code, changed. Of the last 80 merges on main, 52 touched old tests: 5,718 old functions stood in those files, 152 changed or went, about 2,030 would need to run. Naming each changed one is about three per merge.

**Evidence.** 20 made-up cases of my own, plus 16 spellings of private text. `test_premerge.py`: 26 passed and 22 passed. Six chosen merge-tool tests passed. Five smaller files: 134 passed. My two tests (GitHub road, records branch) pass on the head and fail with their part undone.

**Assumed.** The builder's 42 s, 58 s and 32 minutes; I did not measure them again.
**Not checked.** Linux and macOS (I ran on Windows only); the public check's result; the rest of `test_merge.py`; pytest-xdist; Git LFS; the real private list, by order. Some scratch folders remain in <scratchpad>/review-a1, because a clean-up command was refused.