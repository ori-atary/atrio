---
brief: atrio-20261223-1
branch: issue/atrio-20261223-1-joined
head: 22e13d6abe486805dce7aa80f4b9ec59a15329a2
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261223-1-joined at 22e13d6a (the team engine, the last three mends)

Reviewer: a fresh Opus 5.6 agent, about 155k tokens of context, no compaction. A narrow review of 0fbf120f..22e13d6a; the
rest of the head rests on the reviews of 864ba0a5 and 0fbf120f. Its answer word for word, but for folder names:

**Verdict: PASS-WITH-MINORS.** Full head read: `22e13d6abe486805dce7aa80f4b9ec59a15329a2`; the branch still stands there.

**What this change does.** Every start of an unfinished job clears its old temp copies. Two malformed answers at one job's stop no longer end the message. At a passed job, an unoffered word merges only if the whole word says keep.
**Stage 1: pass.** The mends are in the right modules, and class high is right.

**The earlier findings**
- **Must fix 1 (a waiting job after a restore): mended at its cause**, `atrio_engine.py:1577`. In `exp4.py`, `exp5.py clock` and `exp5.py mend`, the first start after the restore now ends at exit 10, passed and waiting to be taken. Before, it was exit 1 four times.
- **Should fix 1 (`mending`, `rebuild`, `cannot`, `withdraw`, `fix`, `reject` became `keep`): mended.** In `w1.py` or the head's tests, each leaves the job stopped and told, with nothing merged. One gap remains, below.
- **Should fix 2 (two malformed answers ended the message): mended**, `atrio_task.py:1890`. A wrong shape at call 2 leaves the job kept (`w1.py`). The head's test with a second part merges that part.

**New Must fix: none.**
- By reading, clearing at each start loses nothing: every use of a copy makes it afresh, a finished run is read from the job's folder, and the merge tool uses no job copy.

**Should fix**
1. `atrio_task.py:1754`. *Wrongly merges, rare; not new, `0fbf120f` reads the same.* At a passed job's open point, with both owner questions used, the Decider twice gives an empty or null `word` with `ask: true` and "It is wrong, y is asked." Seen: `keep`, then merged. `w and` skips the empty word, against the letter of 37.3. I rank it Should fix because an offered `mend` with `ask` also becomes `keep` there, on purpose (section 21). Fix: count an empty Decider word as "other".

**Nice to have:** the tests lack that empty-word case.

**Contract**
- 37.1 met; 37.2 met; 37.3 (a) and (b) met; (c) met but for the empty word.
- 32: point 1 met but for the same gap; point 3 met as widened. 34: point 1 met. I did not judge the other points of 32 and 34 again; this change does not touch them.
- No governing path, private text, new dependency or attribution line in the change or its commit message.

**Evidence, on Linux**
- Mine, `back.py`: random kills with the real merge tool, project, origin and home mostly put back, temp kept. 22 cases (20 with a kill), 32 kills, 25 restores: none differed from an unbroken course. My time limit cut both runs, so there is no closing count line; only 3 cases were a `mend` at the take.
- Engine tests: `214 passed in 322.88s`. `RealAnswers`: `27 passed, 82 deselected, 58 subtests passed in 24.24s`. An earlier engine run was cut by my own limit.

**Way back:** delete the branch; nothing is pushed. A job keeps the engine copy it began with, so one opened by an older head keeps the old fault.
**Assumed:** the temp folder outlives a restore, as your brief says.

**Not checked**
- The restore case through the task command itself, and the rest of the task command's suite.
- The whole kill loop, `test_atrio_engine_whole.py`, and random kills of a brand-new job.
- A live session, several jobs at once, macOS; on Windows I ran only `w1.py`.

The guard refused one command of mine that made a commit in my container copy; I left that step out. My scripts are in `<scratch>/atrio-review-d/s`; nothing of mine still runs in the container.
