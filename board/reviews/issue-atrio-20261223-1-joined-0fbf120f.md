---
brief: atrio-20261223-1
branch: issue/atrio-20261223-1-joined
head: 0fbf120fb1eac8e9b961e168e4806b03e14a7e78
stage: 2
verdict: FAIL
must_fix: ["a job left waiting by an earlier message cannot go on after the project is put back, since its old temp copies stay"]
ceo_only: []
---
# Review: issue/atrio-20261223-1-joined at 0fbf120f (the team engine, the mends since 864ba0a5)

Reviewer: a fresh Opus 5.6 agent, about 215k tokens of context, no compaction. Its answer word for word, but for a folder's name:

**Verdict: FAIL**, on one Must fix. Full head read: `0fbf120fb1eac8e9b961e168e4806b03e14a7e78`; the branch still stands there.

**What this change does.** It mends the eight Must-fix points of `864ba0a5`, and faults 7 and 8 of section 31.
**Stage 1: pass.** The mends serve the unattended run and sit in the right modules; class high is right.

**The earlier Must-fix**
1. Kill inside `git worktree add`: **mended.** `exp1.py lock`, killed at the 1st to 4th: each goes on to call 2. The task command's own copy also recovers (`exp2.py session`).
2. Temp copies after a restore: **mended for a new job only** (`exp1.py tmp`). A job that goes on still strands: see below.
3. Changed test file without a test: **mended** (`exp1.py helper` reaches call 2).
4. Shipped guard: **mended**, byte for byte equal; `test_skill_copy.py` passes.
5. Empty text at a passed job: **mended** (`p3.py`: null, missing and list texts all end merged).
6. A word outside the choices: **mended** (`p1.py`: `merge`, `Keep`, `again` no longer end the job). See Should fix 1.
7. Asks beside the wrong jobs: **mended** (`p1.py`: the pairs are now true).
8. The product's own words: **mended** (`p1.py`: all five lines unchanged).

**Must fix**
1. **After a restore, a job left by an earlier message cannot go on.** `tools/atrio_engine.py:1577`, with `atrio_engine_world.py:412`. *Loses or strands work / ends with nothing.*
   - **Scenario:** a message ends with a job waiting (a question, or a passed job not yet taken). The next message continues it and is cut. Project, origin and home are put back; `/tmp` stays. The job's book is not empty, so its copies are not cleared, and their notes are gone.
   - **Seen on Linux (`exp4.py`, `exp5.py mend`):** four starts, four times exit 1, "head is not a copy the engine made". The same with `main`, for a job that had passed and was sent to a mend.
   - **By reading:** the task command tries four times, then says "It broke". The next message withdraws the job, or breaks again if the Writer says `finish`.
   - **Cause:** section 32, point 3 allows clearing only where "the job's book is new", so the Architect must widen that line.
   - **Fix tried on my copy:** call `clear_copies` at every `carry`, once `alone` holds the job. Both cases then go on, and the engine tests stay green (213 passed). I did not run the kill loop on it.

**Should fix**
1. `atrio_task.py:1651` and `:1746`. *Merges what a session called wrong; needs the same bad word twice.* At a passed job's open point, `mending`, `rebuild`, `cannot`, `withdraw`, `fix` or `reject`, with the text "It is wrong, y is asked.", became `keep`, then merged.
   - The objection is dropped, and the record says "Keep it as it is built". Call 2 still stands between.
   - Section 34 says "begins with", but `\b` lets `mending` through. `cannot` and `withdraw` are our own end words, cut short. `fix` and `reject` follow section 32's letter, so they are the Architect's call.
   - Fix: drop the `\b`, and add `cannot` and `withdraw`.
2. `atrio_task.py:1778`, and the `raise` in `decide`. *Ends with nothing; needs two malformed answers in a row.* I ran two-part messages: one bad answer pair at the first job's stop gave exit 1, and the second part was never started. In one of them the first job had passed.
   - Section 32 leaves `Broke` out of its net, so this is allowed today. Fix: catch `Shapeless` in `run_part` like any other fault there.

**Nice to have**
- A `keep` with a null text prints an empty "Decided for you: " line.
- `plain` still turns "The card reader" into "The request reader" where the owner's message lacks those words.

**Contract, sections 31 to 34**
- 31: A, B, C, D and E met (by reading and the head's tests). F is not built; the section allows that.
- 32: points 2, 4, 5, 6 and 7 met; 1 met but for Should fix 1; 3 met as written, but too narrow (Must fix 1).
- 33: 1 to 5 met. 34: 2 met; 1 met but for `mending` and `rebuild`.
- Brief, point 3 (goes on after a kill): **not met**, by Must fix 1. Point 6: not met, by this verdict.
- No governing path, private text or attribution line in the difference or its commits.

**Evidence, on Linux**
- World, words, skill copy: `356 passed, 2 skipped in 44.59s`. Engine: `213 passed in 201.48s`.
- Mine: 14 kills at random moments with the real merge tool: `soak 7: 14 kills, 0 differ`.
- `p2.py` still prints its old failure: it calls `clean_copy` directly, past the mend, so it is no proof either way.

**Way back:** delete the branch; nothing is pushed.

**Assumed:** `/tmp` outlives a restore, as your brief says.

**Not checked**
- The whole kill loop, `test_atrio_engine_whole.py`, and the task command's own suite as a run.
- Must fix 1 through the task command itself: I ran the engine's part and read the rest.
- A live session, several jobs at once, macOS. The lock held open on Windows was only read.

My scripts are in `<scratch>/atrio-review-c/s`. In the container I used only `/work/review-c`, and killed only processes of my own test projects. The Windows proofs left some temp folders behind.
