---
brief: atrio-20261225-1
branch: issue/atrio-20261225-1-verdict
head: 3bb6b219bc698a2063d630e75bd721fc107774a0
stage: 2
verdict: FAIL
must_fix: [1]
ceo_only: []
---
**What it does:** one command takes a reader's own last answer from the transcripts and writes it to `board/reviews/` with one added line, `reader: <id>`. **Stage 1: pass.** Right place, right class, no more than asked.

**Must fix**
1. `tools/record_review.py:39-43`, `_PRIVATE`. Ruling `/cto/3` point 1 and `docs/merge-tool.md` say such a verdict is refused. With a real name in place of `<name>`, these four end with exit 0 and stand in the record: `\\wsl.localhost\Ubuntu\home\<name>\x`, `\\wsl$\Ubuntu\home\<name>`, `file:///c%3A/Users/<name>/x`, `-I/home/<name>/inc`. A plain `/home/<name>/x` is refused.
   - Cause: a letter, digit or `$` directly before the slash ends the look, so that `docs/home/page.md` can pass.
   - Smallest fix: also look inside network paths, after `%3A`, and after an option letter; add these forms to the test list `PRIVATE`.
   - Cost of skipping: a user's name goes to a public `main`.

**Should fix**
1. `:143`, a later message counts only as a `user` line. A `queued_command` attachment after the answer is passed over, and the old answer is written (exit 0). I never saw this order: 0 times after an ended turn in 871 agents of this project. But 570 such attachments stand elsewhere in the readers' transcripts. Fix: refuse on that attachment too.
2. `:198`, a git fault in the look "is the head in main already" counts as "no". With `origin/main` pointing at a missing object, a head that is main's own was written (exit 0); with a sound ref it is refused. Request line 3 wants a refusal. Fix: accept only git's exit code 1 as "no".
3. For the Team Lead, not a fault of the branch: the readers' task asks for `must_fix` as quoted sentences, but the merge tool reads numbers only. So this command refuses every such FAIL, this answer included. Ask for `[1, 2]`, and let the refusal at `:175` say that `must_fix` holds numbers.

**Nice to have**
1. The flattened folder form `C--Users-<name>-...` passes; it names the user too.
2. `GET /users/42` and `/home/index.html` are refused. That is the safe side, but it costs a round with the reader.
3. `:283` makes the reviews folder before the write; if the write then fails, an empty folder stays, against the "Only a written record leaves anything on disk" of the file's head.

**The request, line by line**
1. One command, from the reader's own last answer, unchanged: met. Text blocks are joined with a line break, and the one added line is ruled.
2. The named refusals: met, all of them. The added path refusal: **not met** (must-fix 1). The added later-message refusal: met for the only form seen (should-fix 1).
3. Refuses where it cannot look, never half a record: met, but for should-fix 2. No half record in any run.
4. The merge tool reads what it writes: met, seen through a real merge in a made-up repository.

**What must not change:** held. The diff is one new tool, its test file and the docs; no old test and no old tool is touched. A config without `sub_agents` gets a clear refusal. **Docs and commit messages:** true, except the sentence on paths into a user's folder. No machine path, session id or private text found in them.

**My scenarios, on made-up data**
- Asked again after a first record: refused while the message waits and while the reader works; then the new answer is written for the new head, the first record untouched.
- FAIL with `[1]`: recorded, and the merge tool then refuses the merge for the open must-fix.
- Four runs at once for one reader: one record, three refusals, no temporary file left.
- A main checkout that converts line ends: the record is still read and the branch merges.
- Odd line ends in the header: the merge tool reads each record that was written.

**Tests:** `test_record_review.py`: 75 passed. `test_docs_release_true.py` and `test_skill_copy.py`: 9 passed. My own: 49 passed, most of which print and do not judge, and 5 path runs through the whole command.
**Undone in a copy, one part at a time:** 23 parts; for 21 a test fails. No test holds "this repository has no integration branch" (`:195`) or "the record would not read as the answer does" (`:215`). Some of these runs first overlapped in one copy; I threw those out and repeated them alone.

**Assumed:** the form of a transcript stays as on this PC today. I counted record kinds in this project's own agent transcripts by a script that printed no text and no id; 21 of 351 readers' last answers begin with `---`.
**Not checked:** the full suite; Linux or macOS, so the hard-link road of `write_new` was only read; a live reader recorded by this command; short piece 150 itself, which is not on `main` yet and must be there first.