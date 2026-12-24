---
brief: atrio-20261223-1
branch: issue/atrio-20261223-1-there
head: b91fb3b25a475026789ca6073a6bdc013eaffd47
stage: 2
verdict: FAIL
must_fix: [1, 2]
ceo_only: []
---
**Verdict: FAIL**, with two must-fixes. Both are in the talk with the owner, not in the merge path.
**Head read:** `b91fb3b25a475026789ca6073a6bdc013eaffd47`, against `ede4267d` and `6272aac5`. The branch still stands there.

**What this change does:** while a message waits to become work, no message closes an open question by not answering it. A second course in the same command now starts from the book as the command found it. "I read your message as a new one" is told once, and `held` counts only this card's own number.

**Stage 1:** right work, right place, and class high is right.

## Must fix

**1. The builder's gap: the reply asks for the message again, and sending it withdraws a built and checked part** (`tools/atrio_task.py` 1575, with 1429 and 3534)

- **Reproduction** (`g.py`, `test_g3_outage_at_the_new_part`):
  1. Part a is merged. Part b is built, checked and asks. "Blue. Log c." stands as not turned into work.
  2. "Blue. Log c." is sent again. The first course files its plan with c, then breaks. The second course breaks for good at the Writer. Exit 1. The reply says `your message "Blue. Log c." could not be turned into work; please send it once more`.
  3. "Blue. Log c." is sent again. The question is closed and b is withdrawn: `From before: "Part b": it was withdrawn; its work is kept`.
- **Cause:** the reply of the second course leaves out the first course, so the message still stands there. The next start reads the first course's plan as work, so the message no longer stands and the rule of 95.1 does not apply.
- **It is reached more easily than the commit message says.** No engine fault is needed, and no unusable answers. One outage is enough, if it begins between the plan and the new part's start:
  - Four sessions in a row bring nothing, then four more at the Writer. The waits alone add up to about 12 minutes.
  - I saw it where the Team Lead mends a refused card (`g3`), and at the stop of an older part (`g2`).
- **A second road** (`g4`): the first course breaks the same way, and the clock or a stop by hand ends the second. The owner then answers in other words ("Please do it: log c too."), and b is withdrawn. The same words are safe there.
- **Older heads:** `ede4267d` and `6272aac5` also lose b on this road, by the older cause that any non-answer closes the question. On `6272aac5` the reply does not ask for the message again.
- **Class:** must-fix by the brief's rule, since it strands sound work. The record of `ede4267d` classed the same result so. Section 95.4 does not cover it, because our own reply says the message still stands.
- **Smallest fix, tried** (`trial.py`): `go_on_beside` also applies in this case:
  - the last start filed no plan;
  - the one before it ended `broke` with a plan;
  - a message stood before both.

  With a Writer that reads its page, c is then built once, b stays, and the answer merges it. This held for the same words, other words and a new wish (`g5.py`).

**2. The Writer asks about the waiting words: its question is not asked, and the reply later says "not done" of work that is on main** (3001 and 3158; new on this road since d3ba4ff9)

- **Reproduction** (`n.py`, `test_n2b_the_same_answered_together`):
  1. As above, b asks and "Blue. Log c." stands.
  2. "Blue. Log c." is sent again, and the Writer asks "Which file shall hold c?". The reply asks only b's question, and says `Not settled, and not done: Which file shall hold c.` The message no longer stands.
  3. "All of them. And c goes in app/c.py." a, b and c are all merged.
- **Result:** the first line is `Not finished: part of what you asked for is not done.` The reply holds `- "Log c": merged` and also `Not settled, and not done: Which file shall hold c.`
- **Also** (`test_n2`): where the owner answers c's question in a later message, the Writer's page no longer holds the words "Log c". A card that quotes them is refused as not in the report.
- **Older heads:** `ede4267d` asked c's question properly here, but withdrew b. `6272aac5` gives the same untrue reply on another road, after a refusal (`test_p1`).
- **Class:** the brief lists "not done" of a wish that is built as untrue about `main`.
- **Smallest fix, tried** (`trial2.py`): where a question of ours is already open and the answer has a question but no requests, call `not_work()` in place of filing the question. The message then keeps standing. I tried it on `test_n2` only.

## Should fix

**1. After a second course that broke or was refused, the reply no longer says that a withdrawn part's work is kept** (3452; new since b91fb3b2)
- **Reproduction** (`m.py`, `test_m2`): b asks and nothing waits. "Log c." closes the question and withdraws b, then breaks. The second course is refused or gets no answer.
- **Result:** the reply says `Merged: Part a` and `Not done: Part b, because it was ended`. On `ede4267d` it was `Nothing new was merged.`, `Merged earlier: Part a` and `From before: "Part b": it was withdrawn; its work is kept`. `6272aac5` also has the last line.
- After a break for good, the next reply does not mention b either.
- **Cause:** the check for `closed` looks only at the second course's own lines.
- **Fix, tried** (`trial3.py`): look at all lines since `self.sent_at`. The old lines come back.

## Nice to have
- The commit message of b91fb3b2 says the gap takes "a lasting engine fault and four unusable answers". That is not so, as shown above.

## The findings of `ede4267d`

| Finding | Mended at the root? | Neighbour opened? |
|---|---|---|
| Must-fix 1, message sent again closes the question | yes, on every road but must-fix 1 above | must-fix 2 |
| Should-fix 1, second course | yes; c is built once | must-fix 1 has a new cause; should-fix 1 |
| Should-fix 2, sentence told again | yes | no |
| Should-fix 3, number of another card | yes | no |

## The commits

| Commit | Right? | More than it must? |
|---|---|---|
| d3ba4ff9 | no: must-fix 2 | no |
| b91fb3b2 | no: must-fix 1, should-fix 1 | no |

I did not judge the earlier commits again. For them the record of `ede4267d` stands.

## Contract

| Ensures | Result |
|---|---|
| (i) reply true where a start broke early | met, but for should-fix 1 |
| (ii) and (iii) | met; not touched by the two commits |
| (iv) the whole talk told | met, but for must-fix 2 |
| (v) one fate for each wish | met |
| Section 93, points 1 to 3; end of section 92 | met; not touched |
| Section 94, points 2 and 3 | met |
| Section 94, point 1 | **not met**: on the road of must-fix 1, the reply and the next start disagree on whether the message stands |
| Section 95, point 1 | **not met** on that road; met on all others I ran |
| Section 95, points 2 and 3 | met |

- **Exit codes and the clock's words** are unchanged in the two commits.
- **The dated contract lines** show no loosening.

## Roads that were right
- The start before ended by a bad answer, an outage (twice in a row too), a kill, the clock or a refusal. Each was followed by the same words or by others.
- The open question was about a part that never started.
- The new part needed the same file as the waiting part. It waited, and was built after the answer.
- The waiting words took b back, or b had landed on main meanwhile.

## Evidence
All runs were in the container, in `/work/rthere3`, with at most two processes.
- **Tests on the head:** ten parts finished, none failed. That is 125 tests passed, with 274 subtests, and includes all 29 of `NotTurnedIntoWork`.
- **Two parts were cut by my time limit** with no failure shown: `ThereAlready` after 12 tests, and `Cut` with `Leftovers` after 15. `Leftovers` then passed in another part.
- **Mends undone:** ten, six of d3ba4ff9 and four of b91fb3b2. A test failed each time. Two needed a second try, because my first choice of test or change was wrong.
- **My own scenarios:** 18, seven of them also on older heads or on the tried fixes.
- **The three tried fixes together:** 11 tests of the head, none red.
- **Random talks with outages:** one batch of 15 finished and two were cut by time. The four flags were an older double line for a finished old job, or came from my tester's Writer.
- **Repository rules:** only the two files differ. I found no machine path, co-author line, new dependency or governing path.

## Not checked
- The full suite and the kill file.
- The rest of `Cut` and `ThereAlready`, and the older test classes I do not name.
- The builder's comparison of 1378 commands. I did not repeat it.
- Any real session, and Windows. A live look at the changed Writer's page is yours.
- The tried fixes against the whole test file.

**Assumed:** the sections and your brief record every limit they accept.
**Assumed:** a session without any answer in the stand-in behaves like a real outage.

**For your record:** a `git log` on the lane file showed me the title of a commit that says the full suite is green on this head. I rested nothing on it.

My scripts are in `<scratchpad>/rthere3`: `g.py` (must-fix 1), `n.py` (must-fix 2), `m.py` (should-fix 1), `g5.py`, and the fixes in `trial.py`, `trial2.py` and `trial3.py`.
