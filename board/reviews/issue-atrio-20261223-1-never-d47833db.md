---
brief: atrio-20261223-1
branch: issue/atrio-20261223-1-never
head: d47833dbffc5942fc61e770afc56ba0aa988b063
stage: 2
verdict: FAIL
must_fix: ["1: after a pause, a word of refusal that also stands in the first message is not read, and the refused work is built"]
ceo_only: []
---

**Verdict: FAIL, one must-fix. After a pause, an owner's "Cancel", "Stop" or "no" is taken for the same message sent again if that word stands anywhere in the first one. The refused work is then built and merged.**

Head read: `d47833dbffc5942fc61e770afc56ba0aa988b063`, only the difference from `db7c8a6c` and the code it connects to. The branch still stands there. The base's must-fix (all three rows) and its should-fixes 1 and 2 are gone.

## Must fix

**1. A word of refusal that also stands in the first message is not read.** `tools/atrio_task.py:1302`, `if quoted(whole, said)`.

I ran these with the stand-in sessions and engine. In each, the plan was filed and job a then met the plan's limit:

| First message | Then sent | Head | Base |
|---|---|---|---|
| "Make the Cancel button red. Log b." | "Cancel" | No Writer runs; **both parts merged**, exit 0, clean reply | a withdrawn, nothing merged |
| "Log a. Log b, with no header." | "no" | **Both parts merged** | not run |
| "Stop the double count. Log a. Log b." | "Stop" | **Both parts merged** | not run |

- **An answer is lost the same way.** The first message was "Log a, all of them or one. Log b.", with a question open beside a refused job. The owner answered "all of them"; it was not read, and the same question was asked again.
- **The builder followed the contract.** Section 66 point 1 says "Where N's words stand in C, the message is C", so the Architect must change that sentence too.
- **Smallest fix I tried:** a message counts as the same only when it equals a whole message already sent, compared as whole paragraphs. All four cases then go right. With the two trial fixes named below in the same copy, `SentAgain` and `Turned` stay green: `26 passed, 36 subtests passed`.
- **Cost of skipping:** the owner says stop, and the work lands on `main`.

## Should fix

1. **"Nothing was merged." while part a of the same task is on `main`.**
   - Part a is merged and b refused. The owner sends "I signed in. Go on." and the login is still refused.
   - The base says the same words, and elsewhere they mean "this start merged nothing", so I did not make it a must-fix. Under section 66 it is now one task, and your bar can be read the other way.
   - Tried fix: in `course`, set `self.parts` and `self.asks` from the plan when `goes_on`. The reply then names a as merged.
2. **What a cut start finished of an older job is not told to the next start.**
   - An old job is taken up and merged, then the Checker meets the limit. On the resend the Writer's page says "Nothing.".
   - The reply said `"Finish the total": not done`, though that job is on `main`. The stand-in Checker chose that reading, but no page told it otherwise.
3. **A pause, then a start that breaks and is refused in its second course, loses the plan.**
   - The next start no longer knows that a is merged. A stand-in Writer that wrote both again got both built and merged twice.
   - Tried fix: `take_up` also passes over an end `broke` once it has met a pause. The page then names what is merged.
4. **The backstop can leave the reply at "This was cut before its end."** See "The clock".
5. **The reason for an undone part is lost on a resend.** "it changes app/secret.py, which only you may approve" becomes "it was ended".
6. **Undo checks that stayed green.**
   - *Section 66:*
     - a `closed` line that is passed over (I tried this road by hand, and it works)
     - a job's question on a resend, both ways (also tried, and it works)
     - the count of questions asked
     - a question whose job is over
     - a second question beside an open one
     - a leftover of another task
     - the cut message told twice
     - the old report kept
     - the page's "it goes on"
   - *Section 60:*
     - `judged` for a refused or limited stop
     - a refusal in the drift reading
     - "once" for the wait to the reset
     - the 600 seconds (0 also passes)
     - the engine's `unbegun` round
     - the engine's `aside` after a refusal
   - *The task's temp folder:* dropping it before a session. The existing test does not put the git folder back.

## Your questions

- **A wish or job lost, or built twice?** Only as above. I sent the same message, "go on", a new wish and a plain no, but not each one at every place. A new wish after a cut at the Writer, the Checker, the Team Lead, between two parts and at the take was built once each time.
- **The Teller:** a refusal or limit there ends as done, exit 0, and is not taken for a pause.
- **An ordinary "It broke":** as before.
- **A pause taken where the task had ended?** I found none.
- **Leftovers in `<tmp>` after a put-back:** a fresh start does not read them.
  - *Task:* I killed a start in a session, marked its folder, put back the project, git folder and origin, and started again. No session saw the mark, and the job merged.
  - *Engine:* `clean_copy` alone refuses the old folder ("is not a copy the engine made"). `start` calls `clear_copies` first, and after that the copy was fresh. I tried these two functions directly, not a whole engine start.

**The clock.** The builder's reading is right: whichever thread comes second to the reply returns at once and ends the process while the first is still writing.
- **What the owner gets:** the placeholder text, nothing on standard output, and exit 0.
- **How wide the gap is:** it hit at every offset I tried, from 20 ms before the backstop to 40 ms after, under load. I did not find its edges.
- **With the real clock it can happen, but it is very unlikely.**
  - Work ends at 5100 s, an engine is ended by about 5230 s, a session by 5280 s, and the backstop fires at 5340 s.
  - So the last steps would have to take about 60 s and land in that gap. The failing test has only about 0.7 s of room.
- **Fix:** the second thread waits for the first to finish writing.

**The builder's three departures:** all good for the owner.
- **Older jobs go on:** no work is withdrawn.
- **The dropped question:** it is asked again when the job is taken up, and a real answer still reaches it.
- **Only the new words for the Writer:** a withdrawal then needs the owner's new words.

## What this change does

A refusal or the plan's limit becomes a pause. The next message goes on from the filed plan, or is read as if for the first time where no plan was filed.

**Stage 1:** pass. Value, place and class (high) are right.

## Contract, section 66

| Point | Result |
|---|---|
| 1, the message | Built as written; the rule itself causes must-fix 1 |
| 2, no plan filed | Met; one departure (the dropped question), judged good |
| 3, plan filed | Met, except where the owner's words are not read (must-fix 1) |
| 4, an answer is kept | Met |
| 5, the question stays open | Met; an answer whose words stand in the first message is asked for again |
| The tests it lists | Present, with the cap in `sound` |
| 60 to 64 as changed | Met; "What was begun is kept" now holds after an answer |

**Repository rules:** no private text, machine path, new dependency, governing path or co-author line in the difference or the commit messages.

## Tests

Linux container, `/work/reviewresend`, not restarted.
- `test_atrio_task.py`, whole: `200 passed, 395 subtests passed in 2147.98s`. `Clock::test_a_job_that_hangs` passed this time. This run includes that file's one kill test.
- Undo checks for 58.2, 60, 61.1 and 63, with the engine and the run: 36, of which 30 made a test fail.
- Undo checks for section 66: 24, of which 14 made a test fail. For the two temp folders: 2, of which 1.
- The green ones ran against the matching test classes, not the whole file. The two engine ones ran against the whole engine file (`265 passed`).

**The guard refused three commands:** one that named the checkout command, one that removed a relative folder, and one inline interpreter call. I dropped the last one, a wider measurement of the clock gap.


## Assumed

- The stand-in sessions and engine behave as the real ones do at these points.

## Not checked

- Any live session, including whether a real Writer follows the new page text.
- The separate kill file, the full suite, and any run on Windows.
- The trial fixes against the whole test file.
- A task paused by an older version and taken up by this head.
*Added by the Team lead:* no compaction in the reviewer's transcript.
