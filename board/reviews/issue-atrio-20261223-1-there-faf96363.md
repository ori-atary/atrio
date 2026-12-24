---
brief: atrio-20261223-1
branch: issue/atrio-20261223-1-there
head: faf9636322f9e608d5874ff0a9b03b645928f042
stage: 2
verdict: FAIL
must_fix: [1, 2, 3]
ceo_only: []
---
**Verdict: FAIL**, with three must-fixes, all in replies and none in the merge path. 
**Head read:** `faf9636322f9e608d5874ff0a9b03b645928f042`, compared with `6272aac5`, by commit id only. `6272aac5` has none of the three must-fixes. I did not look into your two known gaps, but see the note under "For your record".

**What this change does**
- A reply for a start that broke early is told from the books.
- An answer that leaves nothing to build ends well.
- A session that fails in its shape ends only its own piece.
- The reply covers the whole talk, not only its last start.
- The Team Lead's word on the list is carried out.

**Stage 1:** right work, right place, and class high is right.

## Must fix

Line numbers are in `tools/atrio_task.py`. All three were run as whole commands.

**1. A wish that is built and merged is told as "Not settled, and not done"** (2707, from 2893 and 2855; commits 8470a6e7 and c26a692e)
- **Cause:** the new lines "... could not be turned into work; please send it once more" are saved in the plan. `load` brings them back and nothing ever removes them.
- **Reproduction:**
  1. "Log a. Log b." ends with the Writer's own question. a ran into the clock, and b is stopped on a decision.
  2. "Blue. Log c." is sent. The Writer's second call fails its shape twice, a is built, and b's question is put to the owner (exit 10).
  3. "All of them. Blue. Log c." is sent. Everything is built.
- **The last reply:** it begins "Not finished: part of what you asked for is not done.", lists `"Log c": merged` and `Merged: Part a; Part b; Part c`, and then says `Not settled, and not done: your answer "Blue. Log c." could not be turned into work; please send it once more`.
- **Two more roads give the same line:**
  - the new cards fail at the second reader and a part then asks a question;
  - a refused login follows the unread answer, and then "Go on." is sent.
- **It also marks the end `missing`,** so the talk never counts as whole.
- **Smallest fix, tried:** in `load`, drop lines with that ending unless the task goes on "as it stands". The reproduction and both other roads then read true.

**2. The owner sends the message again, as told, and nobody reads it** (1385, with 2893 and 2855)
- **Reproduction:** as above, but the start with the unread answer ends by the clock in a part (`how: time`, with `unread` in the book). The same "Blue. Log c." is sent again.
- **Result:** no Writer session runs, because the task goes on "as it stands". The reply again says it could not be turned into work and asks to send it once more. Only the third sending builds c.
- **The same happens** after new cards that failed plus the clock, and after a refused login.
- **Contract:** section 91's test line "the next message is read as a new one and is told of this one" is not met.
- **On `6272aac5`:** the second sending is read at once.
- **Smallest fix, not tried:** a start that left such a line is never "as it stands". Commit c26a692e writes no `unread`, so it needs the key too.

**3. A wish that is `there` is told as "open", and its own line is dropped** (3059 and 3121; commits 8470a6e7 and 52e37566)
- **Reproduction:** "Log a. Log z."; a is merged with z as its open point O1, and the Writer's question is open. The answer is "Log z is there: leave it.", with a valid `there` for "Log z".
- **Reply:** `- "Log z": open`. The words "there already" stand nowhere, and there is no "Not finished".
- **Cause:** `is_open` is asked before `there`. The separate line is then dropped because the list holds the same words, whatever state it gives them.
- **Contract:** this misses "told with these same words" and "never not at all".
- **A second case:** a wish listed as a question loses its `there` line in the same way.
- **Smallest fix, tried for the open wish:** ask `there` before `open`, as `refused` and `answered` are. For the second case, drop the separate line only where the list says "there already" or "merged".

## Should fix

**1. A question in the Writer's second call is lost without a word** (2897). `{"requests":[],"question":{...}}` to "Blue, and log c somewhere." gives exit 0 and `You answered "Blue": nothing more had to be built for it.` The question and the wish are gone. `6272aac5` broke loudly here. Fix, tried: keep `more.get("question")`.

**2. An honest `there` can fail for its form** (1601).
- **Refused:** `app/calc.py, x`, `app/calc.py#L1`, `app/calc.py line 1`, `x in app/calc.py`, `/app/calc.py`, `"app/calc.py"` in quote marks, and `app/calc.py.`
- **Taken:** `:10-20`, `:1:3`, `::x`, folders and `x()`.
- **Cost:** one refusal costs a session. Two in a row end the whole answer: four Writer sessions, exit 1, question still open.
- **My reading:** by the letter this misses "never fails for its form". I rate it lower because the refusal names the place, and "must exist as written" pulls the other way. The Architect should say which wins.

**3. `no_answer` alone breaks the task** (1636). The page says "Else give `no_answer`". For "Thanks." a Writer that gives only that gets "every part of it is empty" twice, then exit 1 after four sessions. The question stays open. This is new with d9d1f40d.

**4. "Please send it once more" cannot work where only a question was asked** (2895).
- **Reproduction:** "Make the header nice." leads to a question, the answer "Blue." is unread, and "Blue." is sent again. The Writer's page holds only "Blue.", without the question or the first wish.
- **On `6272aac5`:** by reading, it loses them too, but it did not promise this road.
- **Fix, not tried:** store `self.report` in `unread` instead of the message.

## Nice to have
- `there: true` or a number beside requests in the second call gives `It broke: TypeError` (2899).
- An unread answer is shown to the next start only. If that one is cut by the clock, nobody hears of it again.
- `held` with `1.T1`, `t1` or `Log z.` is refused. Given twice, the merge goes on and a built wish stands as "not done".
- By reading: where a task's only part fails in `prepare`, it now ends with exit 0 and no second course. Section 91 orders this.

## The commits

| Commit | Right? | More than it must? |
|---|---|---|
| bfc9b2ec, early break | yes | no |
| 8470a6e7, nothing to build | no: must-fixes 1, 2, 3; should-fixes 1, 4 | no |
| c26a692e, own piece only | no: must-fixes 1, 2 | no |
| 52e37566, place must exist | no: must-fix 3; should-fix 2 | no |
| d9d1f40d, whole talk | yes, but for should-fix 3 | no |
| faf96363, `held` | yes | no |

## Contract

| Ensures | Result |
|---|---|
| (i) reply true where a start broke early | met |
| (ii) an answer that leaves nothing to build ends well | not met: must-fixes 2, 3 |
| (iii) a session without an answer ends only its own piece | the piece: met; its reply: not met (must-fixes 1, 2) |
| (iv) earlier starts told, no answer passed over | met beside an open question; must-fix 2 is the hole |
| (v) one fate per wish, carried out | met |
| Section 89, points 3 and 4 | met |
| Section 93, point 3 | met, but for should-fix 1 |
| Nothing else on a page or in a reply changes | met |

- **Your five points:** must-fixes 1 and 3 fall under point 1, and must-fix 2 under point 2.
- **Point 3:** in my random talks "Not finished" was the first line wherever something was told as undone after exit 0. Should-fix 1 is the one place I found where a former break now hides a loss.
- **Point 4, `held`:** wrong lines, wrong shapes, a restart, a new reading and a job that ends undone all came out right.
- **Exit codes and the clock's words** are unchanged. The lane's dated contract lines show no loosening.

## Evidence
All runs were in the container, in `/work/rthere`.
- **Tests on the head:** 12 chosen classes of the task test file: `169 passed, 123 deselected, 426 subtests passed in 870.02s`.
- **Old against new:** I ran the old test file on both heads and compared 571 commands by exit code, reply, pages and book.
  - 394 were the same, leaving aside the ordered page text and the `missing` key.
  - 177 differed. I read the kinds of difference; each is one the sections name, or a time stamp.
- **Mends undone:** 21 tried, at least two for each commit. A test failed each time.
- **My own tests from the contract:** about 25 scenarios. Five of them also ran on `6272aac5`, covering must-fixes 1 to 3 and should-fix 1.
- **Random talks:** more than 150, with kills, the clock, refusals and bad answers. The only faults were your known gap 1. My tester did not send the message sequences of must-fixes 1 and 2.
- **Repository rules:** no machine path, co-author line, new dependency or governing path. Only the two files differ.

## Not checked
- The full suite and the kill file.
- The classes `Killed`, `Clock`, `Turned`, `Cut`, `SentAgain` and `Living` with this head's own tests. All but `Killed` and `Living` ran in the comparison.
- My trial mends against the test file.
- Section 93, points 1 and 2.
- Any real session, and Windows. A live check of the new pages is yours.

**Assumed:** the sections and your brief record every limit they accept. I had only your brief's words for the ruling on how a place may be named.

## For your record
- Known gap 1 also shows after a start that broke for good, not only after the clock.
- One process listing in the container also showed other lanes' test command lines. I used nothing from it.
- My scripts are in `<scratchpad>/rthere`: `mine.py` holds must-fixes 1 to 3, `mine2.py` and `mine3.py` the rest, and `trial.py` the tried mends.
