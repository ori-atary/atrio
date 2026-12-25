---
brief: atrio-20261225-1
branch: issue/atrio-20261225-1-verdict
head: fbdc15f307bd46e6fdcce02ac8522a4558b2daa4
stage: 2
verdict: FAIL
must_fix: [1]
ceo_only: []
reader: ae03f312f5e3f3d21
---
**What this change does.** `tools/record_review.py <agent id>` copies a reader's last answer into `board/reviews/`, adds one line `reader: <id>`, and refuses when it cannot be sure. New: the tool, its tests, a part of `docs/merge-tool.md`. No other file changes.

**Stage 1:** passes. It is what the request asks for, in the right place and no larger; class high is right.

**Must fix**
1. `tools/record_review.py:288` (`names_a_user`) and `:53` (`_RELATIVE`): an absolute path into a user's folder is written to the public board when a word stands right before it. In the examples `<name>` stands for a real name; with the placeholder itself they pass, rightly.
   - Through a quote: a word, a backtick, then `/home/<name>/x`; also `rf"/home/<name>/x"`, `rb'...'`, and the same with `/Users/` or `\Users\`. The third substitution drops a quote between a word and a slash, so the line reads as the relative path `see/home/...`.
   - Through dots: a cut-off word with an ellipsis before `/home/<name>/x`, or `1./home/<name>/x`. A folder name that ends in a dot counts as plain.
   - Reproduction: a made-up reader whose finding holds the backtick, the ellipsis or the `1.` form. Exit 0 and the record is written, three times out of three. The `rf"` form I ran on the function only; inside `Path(...)` it is refused.
   - It breaks the added line of the contract ("in doubt it refuses") and makes the page untrue ("It passes only when it stands deeper in a plainly relative path"). These forms are rare. Drive paths (`C:\`, `/c/`) were refused in all 91 surroundings I tried.
   - Smallest fix: also judge each part between the quotes by itself, and let no folder name but `.` end in a dot. Tried in a copy: all six forms refused, and the test file's own PRIVATE and PUBLIC lists still come out right.

**Should fix**
- `last_answer`, `:170`: a `user` line between two lines of the last message is not seen, only a queued one is. Made-up transcript: answer, "wait, look again", then a thinking line of the same message: the old answer is recorded. In this project's real transcripts no message that ended its turn has such a line, so it is no must-fix. Fix: refuse there on any `user` line too.

**Nice to have**
- `check_branch`, `:243`: when `origin/main` exists, local `main` is not asked. A head merged into local `main` only is still recorded, though the page says "that the integration branch does not hold yet".
- `docs/architecture.md:30` lists the tools and does not name this one.

**The request, line by line**
1. One command, the reader's own last answer, unchanged: met. With CRLF and odd line ends, the record less the added line equals the answer byte for byte.
2. Refusals (no reader; compacted; no header; head absent or not the branch's; record there already): met.
3. Refuses where it cannot look, never half a record: met, but for the should-fix above.
4. The merge tool reads it with no change by hand: met.
- Added, user's folder: NOT met (1). Placeholders and `docs/home/page.md` pass, as asked.
- Added, later message: met for a later `user` line and for a queued message; the gap is the should-fix.
- Added, `must_fix` holds numbers and the refusal says so: met.
- What must not change: met. No existing code or test is touched; a config without `sub_agents` gets a plain refusal.

**My scenarios** (made-up repository and transcripts): five path forms, 3 wrongly written; CRLF answer, committed and read by `load_records`; six runs at once, one record and five refusals; asked again and then an API fault, refused; a folder named `x.md` in reviews, exit 1 and nothing written; stage-1 FAIL, recorded. Form only, on 295 real readers: 292 answers could be read; of the 22 that begin with the header, 20 count and 2 have a `must_fix` without numbers.

**Tests.** `test_record_review.py`: 203 passed. 20 parts undone one at a time: each made at least one test fail, so I found no refusal that no test holds; the forms of finding 1 are in no test. `test_git_env.py` and `test_release_payload_words.py`: 77 passed, 2 failed; both failures are `git ls-files` in my export, which is no repository.

**Docs and commits:** true but for the sentence in finding 1 and the nice-to-have on local `main`. No machine path, session id or private text in the difference; no new dependency.

**Assumed:** short piece 150 (`compactions()`) is right; it has its own review.
**Not checked:** Linux and macOS (the hard-link road); a live reader; the full suite; a kill in the middle of a write. I met no earlier finding on this branch.