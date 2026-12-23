---
brief: atrio-20261223-1
branch: issue/atrio-20261223-1-never
head: 89288fc6a94fb78e729020e8b56392c20b9d3f4a
stage: 2
verdict: FAIL
must_fix: ["M1: a start cut before it has read the book says that nothing was merged, of work that is on main"]
ceo_only: []
---

**Verdict: FAIL, on one narrow must-fix.** Head read: `89288fc6a94fb78e729020e8b56392c20b9d3f4a` (the branch still stands there), only the difference from `991b0d16`.

M1 is older than this mend: `991b0d16` gives the same untrue line. It loses no work, and on this head the next start puts it right. I call it a must-fix only because your bar names an untrue word about `main`. The repair is small; I tried it in a copy.

**What this change does:** a start that was killed, or stopped by the clock or by hand, is no longer forgotten. The same message goes on from its plan, and old jobs are told in the reply.
**Stage 1:** right work, right place, class high is right.

## The five questions
- **Q1: yes.** Only `tools/atrio_task.py` and `tools/test_atrio_task.py` changed.
- **Q2: yes.** All 36 module-level texts and values are identical. I also drew the pages of 17 clean scripts and 6 clock scripts on both heads: same bytes, times and ids apart.
- **Q3: yes, it passes changed lines, with the same steps and pages.**
  - 16 of the 17 clean scripts were identical, book too. The 17th (the engine refuses the card) has one more book line, `broke`.
  - Changed lines that every run passes:
    - the new fields
    - `pauses`, `take_up` with an empty `recall`, `chain()`, `cut_messages`
    - the condition in `before_text`
    - the `settle_leftovers` arguments, the first-line test in `compose`, `late` in `finish`, `stood` in `carry`
  - An answer also passes the end of `resume`. A refusal or a break also passes `from_what_stands`, which now does one more `git fetch`.
- **Q4: yes.** Replies and exit codes were the same in all 6 clock scripts. The new "Not finished: work from an earlier message is not done." matches none of the bench's three patterns. The book now says `how: time`, where it had no end line or `done`.
- **Q5: no, one gap: M1.** The other moments held in what I ran. I did not run every combination.

**Is the second course's page the only other changed page? No.** These change too:
- After a refusal, "Withdrawn of it: ..." is new, and "Merged of it: ..." now comes without a plan too (both seen). By reading, the limit does the same.
- After the clock, another message no longer sees the cut message or "Merged of it" (seen). By reading, a stop by hand does the same.
- A cut message is no longer told once a later start has ended (seen).
- After a kill, the page says that the task goes on (seen).
- The Team Lead's page for an old job quotes the plan that held that job (by reading).

## Must fix
**M1. A start that is cut before it has read the book says "Nothing was merged." of work that is on `main`** (`from_what_stands`; `course` reads the earlier lines only after `end_living`, `free_origin` and `make_whole`).
- **Reproduction:**
  1. "Log a. Log b.": a is merged, then kill it while b is built.
  2. Leave a push lock on origin's `main`, as a killed push does.
  3. Send the same message and stop it by hand after 6 seconds, or let the clock end it.
  4. The reply is "This was cut before its end. / Nothing was merged.", or the clock's line and the same. a is on `main`, and the owner was never told.
- The same happens with an old job: "Finish a. Log c.", killed while c is built.
- **The window is long just after a kill:** up to 2 minutes for that lock, and up to 10 for a merge that still runs.
- **Smallest fix:** where this command wrote no `started`, `from_what_stands` first calls `take_up` (it only reads), and takes `parts` and `asks` from the plan if the task goes on. In my copy all four cases then told the truth, and 6 selected tests passed.

## Should fix
1. **"Go on" after the clock can end with nothing.** If the clock ended the start before its plan, the Writer's page now says "Nothing."; on `991b0d16` it still held the old message. A part that was never started is lost to "Go on" in the same way. Sections 77 and 78.2 accept this until `main`, so it is no must-fix. But 77 says "as on `991b0d16`", and here that is not so. It would fit tonight's round.
2. **No test I ran holds `task.again`.** With it always false, the 7 tests I chose still passed. Add one where the first course broke after its plan.
3. **The test row "break of a living engine" has the wrong order.** It writes `started` first, but at the start of a course that break comes before `started`. That is M1's gap.
4. **The stand-in engine is kinder than the real one** (by reading). The real one stops a job when a run is cut the second time in the same step, and the Decider then answers. The stand-in simply builds on. Add a test with two kills in one builder's run.

## The earlier review of `5dd30bf9`
- **Its M1 is gone** in all three rows, with the same message and with "Go on, please."
- **Its three should-fixes are gone:** 1 and 2 by their tests, 3 by the code and the clock test.

## Sections 75 to 77

| Point | Result |
|---|---|
| 75.1 what did not end is a pause; `broke`; `time` | met |
| 75.2 `finish` in every state, one exception | met |
| 75.3 the words on the leftover's line only | met; they allow `finish` for half-built work |
| 75.4 old work is no clean end | met |
| 75.5 cut messages are forgotten at an end | met |
| 76 no fixed text touched | met |
| 77.1 two kinds of pause | met, with should-fix 1 |
| 77.2 old jobs outlive a kill | met for the next full start; not for one cut early (M1) |
| 77.3 the three should-fixes | met |

- **A job that can never start** still breaks no later message (test passed).
- **Books of `991b0d16`:** a kill reads rightly. By reading, one that broke for good, or that the clock cut, reads as a kill, so any message goes on with it. 76.4 accepts the first; the clock case is not named there.
- **The trial's books:** this head goes on from the plan with the half-built part. `991b0d16` does not.

## Evidence
- **One end, then the next message:** kill, clock and signal, each with four messages: 12 of 12 right.
- **Two ends in a row:** 45 cases seen, all right. Nothing was lost, built twice, built after a no, or withdrawn without a word. Three more could not be set up, because nothing was being built at the kill.
- **Sweeps, 774,004 sequences each:** kill and refusal gave 0 wrong. On `991b0d16` the kill sweep finds the fault (625,957 wrong).
  - The builder's copies do not run on this head, so I adapted them and gave the clock the rule of 77.
  - Clock: 0 wrong. Mixed ends: 1,500 mismatches. The 12 I saw come from my model of "Yes."; I did not go through the rest.
- **Parts of the mend undone:** 10 of 25 tried; 9 made a test fail (the tenth is should-fix 2).
- **Tests on the head:** 13 passed, 83 subtests passed. A wider choice was cut at 80 seconds and gave no count.
- **The stand-in Writer** answers a leftover as the real one did: only `finish`, no card.
- **Repository rules:** no machine path, co-author line, new dependency or governing path.

## Not checked
- The full test file; I leave that to the builder's run.
- The other 15 undone parts, two ends in a row that begin with a signal, and the last few that begin with the clock.
- M1 with a really living engine or a broken configuration (by reading only).
- An origin that hangs, beyond the builder's test; it was in the 13.
- Any real session, and Windows.

**Assumed:** the Architect's sections 77 to 79 are the recorded decision for the limits they accept.

My scripts and the tried fix (`fix_task.py`) are in `<scratchpad>/rk2`. None of my processes is left running in the container.

*Added by the Team lead:* no compaction in the reviewer's transcript. The whole test file (246 tests) was green in the builder's run on this head.
