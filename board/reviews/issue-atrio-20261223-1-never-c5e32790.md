---
brief: atrio-20261223-1
branch: issue/atrio-20261223-1-never
head: c5e3279094548ee338358314baa8f3a8510a1fc3
stage: 2
verdict: FAIL
must_fix: ["1: a refusal sent again after three pauses is not read when its first sending was cut before anyone read it, and the refused work is built"]
ceo_only: []
---

**Verdict: FAIL, with one must-fix. After three pauses in a row, the owner's last "Leave b." can still go unread, and b is built and merged.** The base's must-fix is gone in all its cases. This is a neighbouring case that section 70's rule lets through. The base does the same, so it is not new in this round.

Head read: `c5e3279094548ee338358314baa8f3a8510a1fc3`, only the difference from `8bda5604` and the code it connects to. The branch still stands there.

## Must fix

**1. A message that was cut before anyone read it still counts as "sent before", even after the owner took it back** (`tools/atrio_task.py`, `take_up`, the loop that fills `same`).

I ran this with stand-in sessions and engine:

| Sent | Result |
|---|---|
| "Log a. Log b." | plan filed, paused |
| "Leave b." | the login is still refused at the Writer: not read, paused |
| "Log b after all." | read together with "Leave b."; b is still in the plan, so the Writer only replies; paused |
| "Leave b." | **No Writer runs; b is built and merged**, exit 0, clean reply |

- **Why:** the third start holds only a `reply`, so `changed_nothing` says yes. The walk then goes back to the second start and finds the same words. Those words were only ever read together with the message that took them back.
- **It happens** whether the pause was at a or at b.
- **A wish is lost the same way:** "Log c." (the limit at the Checker), "Leave c." (reply only), "Log c.". The last one is not read, and the reply never mentions c.
- **How likely:** rare, but the Writer's answers here are the natural ones. A second refused login is a likely second pause.
- **Smallest fix I tried:** go back to an older start only if that start filed a plan. At the top of the loop: `if same and not any(x.get("did") == "planned" for x in own): break`.
  - The refusal and the wish are then both read and end right.
  - "Go on" sent twice, and the first message after an empty "go on", still run no Writer.
  - Tried together with the fix for should-fix 1, the selected `SentAgain` tests stay green: `10 passed, 202 deselected, 6 subtests passed`.
  - Section 70's rule needs the same sentence, and both cases need a test.

## Should fix

1. **An answer to a question that was asked again is not read the first time.**
   - *Case:* "Yes." brings question 2 and a pause. "Go on" shows question 2 again and pauses. "Yes." is then taken as a resend.
   - *Why:* asking again writes no `question` line. Section 70 point 3 does not quite cover this, because the last message was "go on".
   - *Harm:* nothing is lost; the next "Yes." is read.
   - *Fix tried:* also stop where `self.open_question()` is set. It works.
2. **No test holds "a start that was never read: stop".** Undoing that clause leaves the selected tests green. The head is right in my run: "Leave b." read, "Log b after all." refused at the Writer, "Leave b." is read. From the code, undoing the clause would drop that last refusal.
3. **Undoing the `answer` key or the `question` key** also leaves those tests green.

**For you to decide: a task book from `8bda5604` that already holds the old fault.** If that version left the last "Leave b." unread and paused, and the head then gets "Leave b." again, it is still not read and b is merged. By the letter of your bar this builds what was refused. I do not count it, because it needs the engine to be swapped in the middle of four pauses, and section 70 always compares with the newest start.

## The base's must-fix

| Case | Now |
|---|---|
| "Leave b." / "Log b after all." / "Leave b." | Gone: read, b is not built |
| Two pauses, the first message holds the refusal | Gone: it reaches the Writer |
| "Log c." / "Leave c." / "Log c." | Gone: read, c is merged once |

## Your questions

- **Refusal, answer, wish, "go on", same message:** right after one to four pauses, except must-fix 1 and should-fix 1.
- **A plain resend built again:** not seen. The first message sent after a new wish, or after an unread "go on", now runs the Writer once. Its page says the task goes on and what is merged. A Writer that ignored this could write the parts twice.
- **Older task books:** right for `db7c8a6c`, `d47833db` and `8bda5604`, with one, two or three starts made by the old version, except the case above.

## What this change does

An older message counts as a resend only where every start after it changed nothing and asked nothing.

**Stage 1:** pass. Value, place and class (high) are right.

## Section 70

| Point | Result |
|---|---|
| Compare with the newest start always | Met |
| Go back only past a start that changed nothing | Met as written; the rule itself causes must-fix 1 |
| Stop at a `question` line | Met as written; see should-fix 1 |
| Stop at a start that was never read | Met, but no test holds it |
| Point 3, "Yes." sent twice stays as it is | Met |
| The tests it lists | All present |
| Exit code of the second writer | Done: both undo checks now fail a test |

Sections 66 to 69: I found nothing that this round breaks.

**Repository rules:** no private text, machine path, new dependency, governing path or co-author line in the difference or the commit message.

## Tests

Linux container, `/work/reviewagain`, not restarted, at most two processes.
- `SentAgain`, `Turned` and `Clock` at the head: `43 passed, 169 deselected, 47 subtests passed in 361.28s`.
- Undo checks, run against the matching tests only: 12, of which 7 made a test fail. The five green ones are:
  - the never-read clause
  - the `answer` key
  - the `question` key
  - counting only `written` as read
  - counting only `planned` as read

  The last two cost at most a needless reading.

My scripts are in `<scratchpad>\reviewagain\checks`: `x.py` (must-fix 1), `v.py`, `w.py`, `mut2.py`, `fixr.py` and `fixq.py`. In `v.py`, some stand-in answers name the wrong job for b; `w.py` holds the corrected runs.

## Assumed

- The stand-in sessions and engine behave as the real ones do at these points.
- A real Writer answers "Log b after all." with a reply only while b is still in the plan.

## Not checked

- Any live session, including whether a real Writer follows the page.
- The whole `test_atrio_task.py`, the full suite, and any run on Windows.
- The trial fix against all of `SentAgain`, `Turned` and `Clock`.
- The race of the two writers beyond the branch's own test; this round does not change that code.

Team lead: no compaction in the reviewer's transcript. Mended, not waived.
