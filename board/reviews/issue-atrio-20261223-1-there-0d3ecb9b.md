---
brief: atrio-20261223-1
branch: issue/atrio-20261223-1-there
head: 0d3ecb9b41e702d9af024eb16d2cde9dd2dfef45
stage: 2
verdict: FAIL
must_fix: [1, 2]
ceo_only: []
---
**Verdict: FAIL**, with two must-fixes. Both are untrue lines in the closing reply. Nothing wrong is merged and no work is lost on either road.

**Head read:** `0d3ecb9b41e702d9af024eb16d2cde9dd2dfef45`, against `b91fb3b2`. The branch still stands there.

**What this change does:** a course that broke and was started again at once now counts as never sent, for its second course and for every later start. A question about a waiting message no longer vanishes beside an open one. A part that a first course withdrew is told however the second course ended.

**Stage 1:** right work, right place, and class high is right.

## Must fix

**1. What was decided in a first course that broke does not count for its second course** (`tools/atrio_task.py` 3560, `carry`; 2696, `decided_on`)
- **Contract:** section 97, point 1: what such a course did to jobs (`taken up`, `withdrawn`, `decided`, and all else) "stays and counts for the start that follows it". `sent` does this for later starts. The second course gets the book cut at `first.stood`, and `task.before` carries only `taken up` and `withdrawn`.
- **Reproduction** (`r.py`, `test_a2`):
  1. "Log a. Log b. Log z." runs into the clock. No card holds z.
  2. The same message goes on. Part a is merged, and the Team Lead says a's line holds z (`held`).
  3. Part b breaks the course, by four engine faults or by four sessions without an answer. The second course merges b.
  4. The reply says `Not finished: part of what you asked for is not done.` and `- "Log z": not done`. Without the break it says `- "Log z": merged`.
- **The same cause** (`test_a1`): a point decided for part a in the first course is never told. `Decided for you: all of them` is missing, and the next reply does not bring it back.
- **Smallest fix, tried** (`fix.py`): after line 3560, add the first course's `decided` lines to `task.earlier`. Both scenarios are then right.
- **Merged wrongly:** nothing. **Work lost:** none; only the word about it.
- **How common:** rare.
  - An interrupted task goes on, and an older part is decided or merged.
  - Then another older part breaks the course before any new part starts, with over 45 minutes left. One outage of about six minutes is enough.
  - The false "not done" also needs a wish without a card. The lost "Decided for you" does not.
- **Older heads:** `b91fb3b2` has both. `6272aac5` loses the "Decided for you" line too. It says "not done" of z even without a break, since it does not know `held`.

**2. The builder's third open road: "Not settled, and not done" of work that is on main** (3022 and 3158)
- **Reproduction** (`r.py`, `test_b1`):
  1. b asks and a message waits. "Blue. Log c. Log d." comes. The Writer writes d and asks "Which file shall hold c?".
  2. That question is not asked. The reply says `Not settled, and not done: Which file shall hold c.`
  3. "All of them. And c goes in app/c.py." a, b, c and d are all merged.
  4. The reply opens with `Not finished: ...` and holds both `- "Log c": merged` and `Not settled, and not done: Which file shall hold c.`
- **A second road** (`n.py`, `test_p1`): no message waits. The task goes on after a refused login, a's question is open, and the Writer only asks. The same untrue reply comes at the end.
- **Is it a fault by the contract?**
  - Section 97, point 2 speaks only of a question without requests, so the first road is outside its words. It is a must-fix by the brief's rule on untrue words about `main`.
  - The second road fits the words of the rule but not its heading ("the waiting words"). The mend follows the earlier review's fix, which has the same limit.
- **Fix:** for the second road, `(self.owed or self.question)` in line 3022, tried in `fix2.py` and right. For the first road I tried none. The stored sentence must go once the Writer has read an answer to it, and that question must reach the Writer's page.
- **Merged wrongly:** nothing. **Work lost:** none.
- **How common:** rare. The first road needs an open question, a waiting message, and a Writer that both writes and asks. The second needs a refused login or usage limit while a question is open, then a new wish the Writer asks about.
- **Older heads:** `b91fb3b2` has the first road (run). The second is older: the last review saw it on `6272aac5`. I did not run the first road there.

## Should fix

**1. A stop by hand between the two courses no longer ends the old message** (1361 to 1366; new at this head)
- **Reproduction** (`s.py`, `test_u1`; I cut the book as such a stop leaves it): the book ends with `ended: broke`, `ended: stopped`. Then "Log d." comes.
- **Result:** the start reads "Log c." and "Log d." together. On `b91fb3b2` it reads "Log d." alone. The Writer is so asked for what the person had stopped.
- **Cause:** for the last course `sent` drops every `ended`, also the one that says `stopped`.
- **Fix, not tried:** drop only the `ended` that says `broke`.
- **How common:** very rare; the gap between the courses is short.

## Nice to have
- While the Writer's question about a waiting message is held back, the reply says "please send it once more" (`test_b3`). Sending it again changes nothing, and other words add a line each. It ends once the owner answers the open question or gives the wish up.
- No test holds a decision made in a first course, so must-fix 1 passed unseen.

## The builder's other open roads

| Road | Fault by the contract? | How common |
|---|---|---|
| A course files its plan and ends with no time for a second | No: section 97 leaves it, with 95, point 4 | More common than it sounds. The plain clock reaches it (`q2.py`, `test_f2`): with b's question open, the same words sent again withdrew a and b. This is told, and the work is kept. |
| A message broke for good while no other waited | No: 95, point 4. The same message without a break closes the question too | One outage while a question is open |
| The page holds the question and not the message it was about | No: older than this lane | I did not test it separately |

## The findings of `b91fb3b2`

| Finding | Mended at the root? | Neighbour opened? |
|---|---|---|
| Must-fix 1 | Yes, on every road I ran: outage, clock and stop; same and other words; twice in a row | Should-fix 1 |
| Must-fix 2 | Yes, for a question alone about a waiting message | No; must-fix 2 above is older |
| Should-fix 1 | Yes | No |

## The commits

| Commit | Right? | More than it must? |
|---|---|---|
| `50f67df8` | No: must-fix 1, should-fix 1 | No |
| `ac9429d7` | Yes for what it names; must-fix 2 stays beside it | No |
| `0d3ecb9b` | Yes | No |

## Contract

| Ensures | Result |
|---|---|
| (i) reply true where a start broke early | **Not met**: must-fix 1 |
| (ii), (iii) | Not touched by the three commits |
| (iv) the whole talk told | **Not met**: must-fix 2 |
| (v) one fate for each wish, carried out | **Not met** on the road of must-fix 1 |
| Section 97, point 1 | **Not met** for the second course; met for later starts |
| Section 97, point 2 | Met as its fix was written |
| Section 97, point 3 | Met |
| Section 95, points 1 and 2 | Met on the roads I ran |

- **Invariants:** exit codes and the clock's words are unchanged in the difference.
- **Contract changes:** section 97 takes back 96, points 2 and 3, written by the Architect. I saw no other loosening.

**Your four questions**
1. **Roots and neighbours:** see the table of findings.
2. **Section 97's reach:** two breaks in a row, a kill between the courses, and a merge or a decision in a course whose second one broke for good all came out right. The one wrong reader is the second course itself. The rule for old books is held by a unit test that passed.
3. **The question beside an open one:** the owner is asked it after the answer, and the task then ends. It goes round only while the owner leaves the open question unanswered.
4. **Other text:** I found no other changed page or reply text.

## Evidence
All runs were in the container, in `/work/rthere4`, with at most two processes.
- **Tests on the head:** 36 passed with 75 subtests, none failed. They came in five parts.
- **Cut by my time limit:** two first tries, without a result. Most of their tests then ran in smaller parts.
- **Mends undone:** six (three of `50f67df8`, two of `ac9429d7`, one of `0d3ecb9b`). A test failed each time.
- **Own scenarios:** 17 new ones, five also on older heads, and six of the last review's run again.
- **Tried fixes together:** 16 tests of the head passed. One further part was cut by time after 11 passes.
- **Repository rules:** only the two files differ. I found no machine path, co-author line, new dependency or governing path.

## Not checked
- The full suite, the kill file, any real session, and Windows.
- Two of the new tests: the open question after the clock or a stop, and after a refusal or a kill. I ran the clock and stop roads as scenarios, but not the refusal or the kill.
- The builder's counts (363 and 294) and its comparison of 1591 commands.
- The tried fixes against the whole test file.

**Assumed:** a session without any answer in the stand-in behaves like a real outage.
**Assumed:** sections 94 to 97 and your briefs record every limit they accept.

**For your record**
- My search of the lane file for the contract lines also showed me its status lines, among them the builder's green test counts and the CTO's word on freezing a head with rare faults. I rested nothing on them.
- The guard refused one command because its search pattern held a barred word. I left that check out and ran the rest.

My scripts are in `<scratchpad>/rthere4`: `r.py` (both must-fixes), `s.py` (should-fix 1), `q.py` and `q2.py` (the open roads), `mut.py`, `fix.py` and `fix2.py`.
