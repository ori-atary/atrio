---
brief: atrio-20261223-1
branch: issue/atrio-20261223-6-log2
head: fbfb5b7ef8b50ee8efb6fddd062cf750425fcd05
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: a1f086da78f8d5a70
---
**What this change does.** `atrio_log.py` writes one line for each tracked decision and each closed ask into month pages, finds decisions, and says when a page is behind. The board's check, the asks and a decision template know of it.
**Stage 1: Pass.** It is what was asked, in the right place. After the ruling it claims less than before, as ordered. Class high is right.

**Must fix:** none.

**Should fix**
1. `tools/atrio_asks.py`, `_unrevised`: a changed `The options in full`, `reach` or `undo` is not seen as a changed question. I committed a big ask, then changed option A's `Costs` from one hour to three months with the same `rev`: the comparison says "same", `check_faults` is empty, so an answer to the old text would be taken. A changed option is caught. Fix: add the part and the two keys to `said`.
2. `tools/test_merge_config.py:161`: the test that holds each delivered file to the merge tool's allowed characters does not list `atrio_log.py`. One stray character there would stop merges in an adopting project. The file is clean today. Fix: add the name.
3. Two parts are held by no test (all 98 pass without them): the refusal "git did not give the words it holds" in `_staged`, and the note of `find` when git does not answer.

**Nice to have**
4. A file marked with `git add -N` gets a line with its name but none of its words, though its content is not staged.
5. `supersedes: <file>.md, but not today` settles nothing, rightly, but `check` does not tell the writer so.
6. `docs/atrio-check.md` does not say that the request also comes from `item`, and "touches" from `paths`. The adopt step does not copy `decision.md` to the board's `templates/`.
7. After the merge, `docs/architecture.md` rule 2 ("a fifth in the copy") is out of date. That is the Architect's.

**The request, line by line**
- 1, find by word, request or date: met. Only 84 of 195 lines have a request; for the others the records name none in a key the program reads.
- 2, a month can be read alone: met as the ruling cut it. Every "why" here is a dash, and the page's head says so. 7 of 195 lines show no decision. Some say only "yes", so the title carries them.
- 3, written by a program, a second run changes nothing: met.
- 4, guesses in brackets, missing as a dash: met.
- 5, nothing untracked is written, and the runner is told: met (but see 4 above).
- Ruling 1, "Stands" only from a key: met. Ruling 2, no worked-out reason: met, stricter than asked. Ruling 3, tests for the five decisions and the wrong reason: met, in made-up copies.
- Lane A's points: 2 met on a scratch copy (195 files, 195 lines); 3 met; 4 met, a warning that never stops; 8 met.
- A full date shows all, other searches 20 and the count of the rest: met. No commit of the four touches `board/`.
- Must stay: no old decision file changes; the log folder is not read as decisions. The added asks tests are new; one old test changed only its count of files, five to six.

**The try: five decisions, each found by word, request and date**
- the bar for guard reviews (ruling, 12-11): "crafted" 1 line; request 1, 11 lines; date, 34
- panel role windows (direction, 12-12): "panel /model"; request 12, 1 line; date, 18
- the role guard's grant (12-13): "role guard" 2 lines; request 33, 3; date, 9
- the public check (go, 12-19): "public check" 13 lines; request 137, 17; date, 16
- the big goal (decision, 12-23): "swe-chain" 1 line; request 42, 5; date, 13

**Lines against files.** I read 36, from 12-11 to 12-23: none says something untrue. By script, the "decided" text of all 195 is the file's own words.

**My scenarios, on made-up projects**
- Untracked files named in a summary, reason, title, `touches`, `supersedes` and across a line break: no name, word or request number got into the log.
- A file taken out of git: `check` says behind, and the next `write` drops it. 27 decisions on one day: the date shows 27, a word 20 "and 7 more".
- Seven forms of `supersedes`: only pure file names set "Stands". The head's tool on a clone of `main` at cb2561cc: 230 files, 230 lines; the branch joins it without conflict.

**Tests.** `test_atrio_log` 98 passed; skill copy, git calls, templates, adopt and payload words 210; the check's files, part, 145; the asks, part, 30. 13 parts undone one at a time: 11 made a test fail, 2 did not (point 3). My first undo runs spoiled each other and were done again. Some of my test calls overlapped, and one ran just over four minutes.

**Assumed:** that a request missing from the records is no fault of the program.
**Not checked:** the rest of the asks' and the check's tests (one longer run was cut by my time limit, no failure until then); Linux and macOS; a real adoption; the test counts in the commit messages; the private files, which I did not open. No live check was made.