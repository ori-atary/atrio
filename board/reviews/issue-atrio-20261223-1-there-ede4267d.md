---
brief: atrio-20261223-1
branch: issue/atrio-20261223-1-there
head: ede4267d60ab5a224c2fba136d16b605dcf8d0c7
stage: 2
verdict: FAIL
must_fix: [1]
ceo_only: []
---
**Verdict: FAIL**, with one must-fix. It is in the talk with the owner, not in the merge path.
**Head read:** `ede4267d60ab5a224c2fba136d16b605dcf8d0c7`, against `6272aac5`. The branch still stands there.

The three must-fixes and four should-fixes of `faf96363` are mended on the roads their scripts showed. The must-fix below is a neighbour of the old must-fix 2, on a road that mend did not cover.

**What this change does:** the reply tells the whole talk and is true to the books. An answer that leaves nothing to build ends well. A message that could not be turned into work stands until work came of it.

**Stage 1:** right work, right place, and class high is right.

## Must fix

**1. The owner sends the message again, as the reply asks, and a stopped, built and checked part is withdrawn** (`tools/atrio_task.py` 1390 and 2911; b977d917)
- **Reproduction** (`r2.py`, `test_b1_send_again_beside_question`):
  1. "Log a. Log b." ends with the Writer's question. a is merged and b ran into the clock.
  2. "Blue. Log c." is sent. The Writer's second call fails its shape twice, then b passes and stops on a decision. Exit 10. The reply asks b's question and says `Built and checked, waits for your answer: Part b`. It also says `your message "Blue. Log c." could not be turned into work; please send it once more`.
  3. "Blue. Log c." is sent again. The Writer rightly gives `no_answer`, because those words are older than the question.
- **Result:** c is built, but the question is closed and b is withdrawn. The reply says `From before: "Part b": it was withdrawn; its work is kept` and `- "Log b": not done`.
- **Worse form** (random talk, seed 2004): the message to resend was "Blue. Log b.". Nothing was built, b was withdrawn, and the reply said "nothing more had to be built for it".
- **Without a job:** if the open question is the Writer's own, it is closed in the same way (`test_b4`).
- **Cause:** `resent` is set only where the last start was a pause. A start that ended with a question is none. The commit message says the question "is asked again at the end"; that holds only after a refusal or the clock.
- **Hidden by a test:** `test_after_a_question` sends the same words and lets "Blue" answer question 2. Section 94, point 1.7, rules that out.
- **Smallest fix, tried:** in `take_up`, under `if not pauses`: where a question is open and the message equals a standing one, set "with more" and `resent`, and join the standing messages. Then c is built, b stays, and its question is asked again. In the nine tests of that class I ran on it, only that one sub-test turned red.
- **On `6272aac5`:** resending withdraws b there too, but that reply neither asked b's question nor said "send it once more" beside it.

## Should fix

**1. The builder's deviation in `standing` is right, but only half** (1428)
- **Right:** without it, the second course would lose the message. Undoing it turns a test red.
- **Wrong:** "nothing of that plan goes on" fails where the second course is itself refused or killed. The next start then takes up the first course's plan. The page says "no card holds them" and also `"Part c" ... not started; it goes on`.
- **Result:** c was built and merged twice, `Merged: Part c; Part c` (`test_b2`, both ways).
- **Fix, not tried:** such a start counts as work once a later start goes on with its plan.
- `6272aac5` does not have this. It is rare.

**2. A sentence about one message is told again for the next** (2930, kept through 2817)
- **Reproduction:** "Log b." is read as new and ends with question 2. "Large." answers it.
- **Result:** the reply to "Large." says again `I read your message as a new one, and not as the answer to my question "Which colour?"`. That is untrue of this message.
- `6272aac5` repeats its older sentence too, but that one stayed true.
- **Fix, not tried:** do not store this sentence in the plan.

**3. `held` with another card's number counts for this card** (1073)
- **Reproduction:** two parts; at part a's merge the Team Lead gives "Log z" with "2.T1". Card 2 then cannot be finished.
- **Result:** `"Log z": merged`.
- Section 94, point 3, allows dropping the number, and the builder names the assumption, so I do not count it as a must-fix.
- **Fix, not tried:** take the number only where it is this card's own.

## Nice to have
- These places are still refused: `**app/calc.py**`, `app/calc.py:L2`, `main:app/calc.py`, `app/calc.py|total`, and a quoted file name with a blank. The ruling covers the colon forms.
- If the Writer and the Checker both overlook a standing message beside a new wish, it is dropped without a word. The section accepts this.

## The findings of `faf96363`

| Finding | Mended at the root? | Neighbour opened? |
|---|---|---|
| Must-fix 1, built wish told as unsettled | yes | no |
| Must-fix 2, sent again and not read | after the clock and a refusal, yes | must-fix 1 and should-fix 1 above |
| Must-fix 3, `there` told as open | yes, both cases | no |
| Should-fix 1, lost question | yes | no |
| Should-fix 2, form of a place | yes, all seven forms | no |
| Should-fix 3, `no_answer` alone | yes | no |
| Should-fix 4, wish and question on the page | yes | no |
| TypeError; `1.T1` and `t1` | yes | should-fix 3 above |

## The commits

| Commit | Right? | More than it must? |
|---|---|---|
| bfc9b2ec, 8470a6e7, c26a692e, 52e37566, d9d1f40d, faf96363 | yes, with the later mends; d9d1f40d has should-fix 2 | no |
| ee292b26, replaced line | yes | no |
| df8435cd, serious fault | yes | no |
| c24edb48, part never started | yes | no |
| b977d917, message stands | no: must-fix 1, should-fix 1 | no |
| 99b89ce8, `there` first | yes | no |
| adcfad44, question kept | yes | no |
| 59714439, place exists | yes | no |
| ede4267d, `held` line | yes, but for should-fix 3 | no |

## Contract

| Ensures | Result |
|---|---|
| (i) reply true where a start broke early | met |
| (ii) an answer that leaves nothing to build ends well | met |
| (iii) a failed session ends only its own piece | met |
| (iv) the whole talk told, no answer passed over | met, but for should-fix 2 |
| (v) one fate for each wish | met |
| Section 93, points 1, 2 and 3 | met |
| End of section 92 | met |
| Section 94, point 1 | **not met** on the road of must-fix 1; 1.2 deviates as judged above |
| Section 94, points 2 and 3 | met |
| Nothing else on a page or in a reply changes | met in what I compared |

- **"Not finished":** in my random talks it was the first line wherever something was told as undone at exit 0.
- **Exit codes and the clock's words** are unchanged in the diff. The dated contract lines show no loosening.

## Evidence
All runs were in the container, in `/work/rthere2`, with at most two processes.
- **Tests on the head:** nine finished parts, none failed: `15`, `11`, `9`, `8`, `8`, `10`, `11` and `7 passed`, plus the two-process parts counted within them. A few tests ran in two parts.
- **Mends undone:** 23, at least one for each commit. A test failed each time.
- **Old against new:** 71 commands of the old tests, 32 the same and 39 different. Each kind of difference is one the sections name, or a time stamp.
- **My own scenarios:** 12 new ones from the contract, and 8 of the earlier review's again. Four ran on the tried fix or on `6272aac5` too.
- **Random talks:** several short batches with kills, the clock, refusals and bad answers. They found must-fix 1 by themselves. The other flags were my tester's own or older behaviour.
- **Places:** 66 forms tried directly.
- **Repository rules:** only the two files differ. I found no machine path, co-author line, new dependency or governing path.

## Not checked
- The full suite and the kill file.
- `RealAnswers`, the rest of `WholeTalk`, and the older test classes on this head. Three parts were cut by my time limit with no failure shown.
- The old-against-new comparison beyond three test classes.
- Any real session, and Windows. A live look at the new pages is yours.

**Assumed:** the sections and your brief record every limit they accept.
**Assumed:** a real Writer gives `no_answer` to words older than the question. If it takes "Blue" as the answer instead, part b gets a wrong decision.

**For your record:** my search for the contract lines in the lane file also showed me the lane's dated state lines, which the brief told me not to read. They hold the builder's test totals and the deviation your prompt names. I rested no finding on them.

My scripts are in `<scratchpad>/rthere2`: `r2.py` has must-fix 1 and should-fix 1, `r1.py` has should-fixes 2 and 3, and `fixit.py` has the tried fix.
