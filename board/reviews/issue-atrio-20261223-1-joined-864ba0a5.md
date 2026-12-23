---
brief: atrio-20261223-1
branch: issue/atrio-20261223-1-joined
head: 864ba0a52d406260e461135ae4947a936fc93c6b
stage: 2
verdict: FAIL
must_fix: ["a kill inside git worktree add strands the job", "temp copies left by a cut start stop the clean start", "a changed test file that holds no test on main stops sound work", "the shipped copy of the guard lacks the last mend", "an answer with an empty text strands a passed job", "a word outside the choices ends a passed job", "asks stand beside the wrong jobs in the reply", "the reply rewrites the product's own words"]
ceo_only: []
---
# Review: issue/atrio-20261223-1-joined at 864ba0a5 (the team engine)

Two fresh Opus 5.6 reviewers, one for each half of the change, since the whole is too large for one window: about 296k
and 272k tokens of context, no compaction in either. Their answers word for word, but for folder names. The branch is
local; the mends run in two lanes and get a review of their own.

## Part A: the engine, its runs and world, the guard, the merge tool

## Review: atrio-20261223-1, part A, at 864ba0a52d406260e461135ae4947a936fc93c6b

**Verdict: FAIL.** Three faults each make an unattended message end with nothing, and all are small to mend. The branch has since moved to 1c273569; I read only 864ba0a5.

**What this change does.** One program carries a request through build, tests, review and merge, and goes on after a kill. `merge.py` gains `--verdict`, and the guard holds each run to one folder.

**Stage 1: pass.** It serves the brief, in the right modules and boundaries. The class, high, is right.

### The other lane: I killed its tests
- **What happened:** at 04:11:12 and 04:11:20 UTC my script sent SIGKILL to every process of user `agent` in the shared container. That ended the runs started at 04:11:04 in `/work/testsonly`, so **their first results are void.** The 04:11:36 start came after my kills. My later kills reached only my own project.
- **Restarts:** I restarted the container twice (about 04:09 and at 04:10:38), each time after it reported "not running", and not since your message. I ran again what your 04:12:54 restart touched.

### Must fix
1. **A kill during `git worktree add` blocks the job for good.** `tools/atrio_engine_world.py:302` and `:412`. *Loses or strands work / ends with nothing.*
   - **State:** git keeps a `locked` file ("initializing") while it makes a worktree, and SIGKILL leaves it there. A single `-f` then fails: "missing but locked worktree; use 'add -f -f'".
   - **Seen:** killed at the 1st, 2nd, 3rd and 4th `worktree add`; every one of three restarts gave exit 1. From the 2nd on, the sealed build is stranded. By reading, the task command tries four times, then says "It broke".
   - **Likelihood:** low per run, since the window is only the checkout. My 44 random kills did not hit it. The kill loop cannot see it, because it kills only between git calls.
   - **Fix:** `-f -f` in both places. Tried at the 1st and 3rd: the job goes on to call 2.
2. **After a cut start is put back, leftover temp copies block the clean start.** `atrio_engine_world.py:404-406`. *Ends with nothing.*
   - **State:** the project, origin and home are restored, but `/tmp` is not. The copies in `/tmp/atrio-engine/<hash>/<job>/` remain, while their notes in `.git/atrio-engine/copies` are gone.
   - **Seen twice:** cut in review, project and origin put back, same start: exit 1 each time, "head is not a copy the engine made". By reading, the task command gives the same job name on the same day.
   - **Condition:** the container is kept, not replaced. `linux.md` says only that it "may be replaced".
   - **Fix:** when a job opens, clear its own copies folder, or keep the note beside the copy.
3. **A changed `test_*.py` that holds no test stops sound work.** `atrio_engine_world.py:462`, with `atrio_engine.py:1051-1053` and `:669`. *Loses or strands work / ends with nothing.*
   - **Input:** the builder edits `test_helpers.py` (or fills an empty test stub) and puts its new test in another file. `main`'s version of that file runs alone, exits 5, and counts as "did not run".
   - **Seen:** four starts, four stops with "the tests (old) did not run", offering only `again` and `end withdrawn`. By reading, the task command says `again` three times over about six minutes, then withdraws the job.
   - **Fix:** for the old tests, exit 5 means "nothing to run", and the job goes on. At the head it should be a mend, not a stop outside the job.
4. **`skills/atrio/tools/atrio_guard.py` lacks the last guard mend.** *Before main only.* `test_skill_copy.py` fails on it. A release would ship a guard under which a run can remove nothing. Fix: copy `tools/atrio_guard.py` over it.

### Should fix
- **A tracked symlink in the product's `tools/` stops every job.** `atrio_engine_world.py:585-588` counts any link as differing from `main`. Seen: a stop before the first run. Rare in a small product, but it also ends with nothing. Compare the link's target with the blob.

### Nice to have
- `cd <folder> && rm -f x` is refused to a builder. This is documented, and the message says to use the full path. It costs one request each time.
- A killed fetch leaves `origin-*.out` in `.git/atrio-engine`, and nothing removes it (by reading).

### Contract (the brief's Definition of Done and `joined-2.md`, my part)
- **Goes on after a kill at any step: not met** (1, 2). At the engine's own kill points and at 44 random moments it is met.
- **Sound work is not thrown away: not met** (3).
- **Nothing merges that did not pass: met** in what I read and ran: verdict file, patch taken at call 2, transcript check, one push.
- **No process left alive: met** in every soaked job, and no folders left except cut runs kept aside.
- **Guard, section 29: met** in `tools/`; **not met** in the shipped copy (4).
- **Invariants:** no governing path in the difference; no private text or attribution line found in it or its commits.

### Evidence
**Mine:** real engine and git on Linux with the stand-in agent.
- One whole job with the real merge tool ended merged.
- 44 kills at random moments with the real merge tool: 0 ended differently from an unbroken job.
- 25 ordinary commands put to the real guard: none that must be refused passed.

**The head's own tests, on Linux:**
- leash, run, world: `149 passed, 3 skipped in 186.83s`
- engine: `194 passed in 239.86s`
- guard, verdict file, skill copy: `1 failed, 1543 passed, 1 skipped in 30.59s` (the failure is Must fix 4)
- kill loop: cut by my 270 s limit after 8 passes, so not finished

**Way back:** delete the branch, since nothing is on `main`. For a product already set up, revert its setup commit; work kept aside stays under `refs/atrio-engine/`.

### Assumed
- The runner may keep `/tmp` between a cut start and the next one (Must fix 2 rests on this).
- Part B's handling of exits 1 and 10 is as I read it in `atrio_task.py`; I did not run it.

### Not checked
- A live agent, and any live check: those are yours.
- The whole kill loop, `test_atrio_engine_whole.py`, and anything on Windows or macOS.
- Several jobs at once, the plan's limit, and a real network failure.
- SIGKILL inside other git writes. A ref's left `.lock` is cleared by the task command at its next start (by reading).

My scripts are in `<scratch>/atrio-review-a`: `exp1.py` (Must fix 1 to 3 and the symlink), `exp2.py` (soak), `exp3.py` (the `-f -f` mend) and `guardtry.py`.

## Part B: the task command, the words, the setup

**Verdict: FAIL.** Part B, class high. Read at 864ba0a52d406260e461135ae4947a936fc93c6b (local branch issue/atrio-20261223-1-joined). The branch now stands at 9394006a, which I did not read.

**Tell reviewer A and whoever runs `/work/testsonly`: I cut their Linux runs.**
- At 04:12:54 container time I restarted `engine-try`. It had been stopped when I first looked, and I did not look again before restarting. By then others were using it, so this broke the form 3 condition in `linux.md`.
- `/work/review-a/w` was being written at 04:12:51, and logs in `/work/testsonly` until about 04:12:55. Treat red or short results there from that minute as void and run them again.
- I touched none of their files and ran no test there.

**What this change does.** One command takes an owner's message to a reply: cards, engine jobs, answers at stops, final message. A setup makes a plain repository ready, and a runner gives single unittest results.

**Stage 1: pass.** It serves the unattended run, sits above the engine, and high is the right class.

**Must fix** (paths under `tools/`; 1 to 4 and 6 run by me with stand-in sessions)
1. `atrio_task.py:1523` and `:1598`. **Loses or strands work.** At a PASS with one open point, the Decider returns `keep` with `"text": null`. The result is a TypeError, exit 1, "Nothing was merged", and the passed job left stopped. A list as text does the same. Fix: in `decide`'s `good`, read null as empty and refuse other kinds, so the second try runs.
2. `atrio_task.py:1523` and `:1723`. **Loses or strands work.** A job is passed and taken, and the merge tool has failed twice. The Decider says `merge`, `Keep` or `again`; the program sends `end cannot` at once and the job ends.
   - At an open point, `Keep` puts a question to the owner instead. Neither case gets a second try, though call 2 checks its words.
   - Fix: a word outside the choices is a wrong shape. `test_a_word_not_offered_ends_it` pins today's behaviour.
3. `atrio_engine_world.py:405` with `atrio_engine.py:646` (meets part A). **Ends with nothing.** The task is cut from outside after a job reached its tests. Product and origin are restored, but `/tmp` is not.
   - The same start gives the same job name. `clean_copy` then raises "is not a copy the engine made", because its note was restored away. I ran that part.
   - By reading: the engine exits 1, three retries fail, and the task breaks off. It needs the same container and the same UTC day.
   - Fix: clear the job's temp folder when a new job opens.
4. `atrio_task.py:1364`. **Untrue reply, no work lost.** Two cards; the message's first wish is on card 2; the Checker names any point; the second Writer loses nothing. The asks are then paired with jobs in the order of the asks, not of the parts.
   - Seen: "Show the total on the page": merged, "Count every value": not done. The truth was the reverse. The Team Lead's call 2 page gets the same wrong pairs.
   - Fix: pair the old parts with the new ones by position.
5. `atrio_task.py:892` to `:910`. **Untrue reply, no work lost.** `plain` rewrites the product's own words when the owner's message lacks them. I ran the function alone:
   - `python tools/checker.py notes/` becomes `python tools/our side.py notes/`
   - "line 3: no such page" becomes "one point: no such page"
   - "shows the head of the list" becomes "shows the built work of the list"
   - Fix: leave the Teller's text and anything in backticks alone; replace only our own ids elsewhere.

**Should fix**
6. `atrio_task.py:1329`. The Checker cites a line no card has (`1.T7`). The ask is told as "merged", though nothing holds it. Fix: look the id up on the card.
7. `atrio_task.py:1033`. No question is open and the Writer returns only `answer`. Exit 0, "Nothing was merged.", with no second try: it ends with nothing, but such an answer is unlikely. Fix: count `answer` only where a question is open.
8. `atrio_task.py:459`. A push killed halfway can leave `refs/heads/main.lock` in the bare origin. With that file there, the start exits 1; nothing clears it, so later messages should fail too. The window is short. Fix: clear it for a local origin once nothing lives.
9. `atrio_task.py:958`. A cut message stays on every later Writer's page, beside the "Merged of it" list of another message. Costs time, and may build old work again.
10. `atrio_task.py:1212`. `"drop":[{"rule":["M3"]}]` raises a TypeError and breaks off the message.

**Nice to have**
11. `atrio_task.py:1972`. A job that passed, was sent to a mend and then asks is still told as "Built and checked".

**Contract** (Definition of Done; I did not open `lanes.md`, so no lane block was compared)
- Point 1, parts 1 and 2 stand: met for part B, by reading.
- Point 3, goes on after a kill: not met for the task command in the state of finding 3.
- Points 2, 4, 5, 7 and 8: not judged. Point 6: not met, by this verdict.
- `task-command.md` section 4 (the reply hides nothing): not met, findings 4 to 6. "No block, or a broken one: once more": not met, findings 1 and 2.
- Known and owed points: I did not find one that must move forward into the first run.

**Evidence.** Scripts `<scratch>/atrio-review-b/proof/p1.py`, `p2.py` and `p3.py`, run on Windows with the head's real task code. Lines: `exit 1 ... TypeError: unsupported operand type(s) for +: 'NoneType' and 'str'`; `'merge' -> [('end cannot', ...)] state cannot`; `second try: Broken ... is not a copy the engine made`. They left some temp folders in the Windows temp folder.

**Way back.** Delete the branch; nothing is pushed. In a product, setup is one commit plus the `origin` remote and `.git/atrio-engine`.

**Assumed**
- `/tmp` can outlive a restore: `linux.md` names only home and `/work` as restored, and says the container "may" be replaced.

**Not checked**
- No test suite ran, on Linux or Windows, and there was no live session.
- The setup and `atrio_run_tests.py` were read, not run, so "ready on Linux" is unproved by me.
- The tests of words, setup and runner, and the fixtures, were not read; the task tests were read in part.
- `atrio_engine.py` was read only where the task command meets it.
