---
brief: atrio-20261223-1
branch: issue/atrio-20261223-1-never
head: 505dc40bffeaa1022252d0d08732eff019fc23a4
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---

**Verdict: PASS-WITH-MINORS.** No must-fix.
**Head read:** `505dc40bffeaa1022252d0d08732eff019fc23a4`; the branch still stands there. I read only the difference from `89288fc6a94fb78e729020e8b56392c20b9d3f4a` and the code it touches.

**One line for you to weigh:** should-fix 1 is an untrue "Nothing was merged." By the letter of your bar it could count as a must-fix. I grade it lower because:
- only a signal within about 1.3 ms (longest seen 5.5 ms) causes it;
- it is older than this round;
- it loses no work, and the next start's reply is right.

**What this change does:**
- A changed failure that the reviewer passed is now asked about, not sent back.
- After an answer, the Checker's first page lists the wishes already known.
- An owner's question is told as a question.
- A start cut before it has begun tells what the killed start before it merged.

**Stage 1:** right work, right place, class high is right.

**The base review:** M1 is gone in all four cases (part or old job, signal or clock). Should-fixes 2 and 3 are answered: undoing `task.again` now fails a test, and the living-engine break now comes before `started`.

## Q1 to Q4
- **Q1: yes.** Six files changed: `atrio_task.py`, `atrio_engine_words.py` and four test files.
  - By program, `CHECKER`, `AGAIN` and `POINT_RULE` are section 82's text, line breaks apart. The two new labels match too.
  - Every other module-level text and value is identical (39 names in the task file, 23 in the words file).
- **Q2: almost.** I ran 17 clean scripts on both heads and took the new Checker and `POINT_RULE` sentences back out.
  - 16 were the same byte for byte. The 17th is an answer to a question, where the known wishes now stand on the page, as asked.
  - A first message can also see the Decider's new `consult` sentence at an open point, and `AGAIN`'s new words at a second reading.
- **Q3: no, on both counts.** The kill file's stand-in reviewer writes only `"change": "new"` (`tools/fixtures/engine_agent.py:257`). `lower` is a pure function, and its point leads to a stop that already exists. I did not run the kill file.
- **Q4: yes for a start that has begun.** All 6 clock scripts gave the same replies and exit codes. A start cut before it began keeps its first line and code 0, but now lists what is merged. Its "because it was not finished" is not read as "Not done" by the reader of replies.

## Should fix
1. **A signal during the write of `started` still gives "Nothing was merged."** (`course`)
   - *Reproduction:* "Log a. Log b.", kill it after a is merged, send it again, and send SIGINT as `started` is written. The reply is "This was cut before its end. / Nothing was merged."
   - *Fix:* set `self.parts` and `self.asks` before `write_state("started")`. I have not tried this.
2. **An answer cut before it has begun also says "Nothing was merged."**
   - *Reproduction:* b is merged and a waits for the owner; the answer is stopped early.
   - The base does the same. The reply before it did say "Already merged: Part b".
   - *Fix:* take the plan's parts here too.
3. **"Nothing was built for it" can be untrue.** If the Writer builds a card from a quote and the Checker calls that quote a question, the reply says this beside "Merged: Part a".
   - Seen with "Log a." The new test holds the same case.
   - Section 82 orders this text, so it is the Architect's to settle. "Not answered here" would be true in both cases.
4. **Three undone parts fail no test I ran:**
   - The `consult` sentence in `POINT_RULE`.
   - `if not begun`: with it undone, a start that took on "Log c." drops c from its reply without a word (seen).
   - `left_by` set only after `recall`.

## Nice to have
- A book that cannot be read from the start gives "It broke: PermissionError ... / Nothing was merged." The base does the same.
- A quote the Checker lists twice stands twice in the reply.
- One line of `AGAIN` is far longer than the rest.

## Sections 82 and 83

| Point | Result |
|---|---|
| 82 M1: point at a pass, must-fix at the reviewer's FAIL | met |
| 82 M1: `keep`, `mend`, FAIL tests | met |
| 82 M1: the `consult` sentence | met, no test |
| 82 M2: known wishes on the first page, listed once | met |
| 82 M3: question, `tied`, reply, call 2 | met, with should-fix 3 |
| 82 M4: the racing test | met |
| 83: a `try` of its own; a broken configuration still replies | met |
| 83: `take_up` never runs twice | met |
| 83: nothing is written; two early cuts, then it goes on | met |
| 83: the second course tells the first's old jobs | met |
| 84 (newer): no change asked | read |

Sections 40, 50.2, 80 and 81 hold where 82 names them.

## Attempts to break it
- **Failures:** I ran `lower` on both heads over 228,096 answers, with one or two failures and one other fault.
  - No changed failure passed unseen, and nothing changed at the reviewer's own FAIL.
  - Where the program adds another must-fix to a pass, the job now stops and asks before the mend. A neighbour's failure already takes that road.
- **Moments before and just after `started`:** 42 of 44 were true; the other two are should-fix 1.
- **An origin that hangs:** a true reply 5.1 seconds after the signal.
- **A book that becomes unreadable at the cut:** the reply was true.
- **Long and short quotes:** no wish was lost. An unbuilt part stays "open" or "not done".
- **Questions:** listed once after a kill, the clock and an answer. A wish misread as a question is still named in the reply.
- **The mixed sweep:** all 1,500 mismatches come from the model. In each, "Yes." answers a question still open from before a clock end, which the model forgets. No wanted part is missing in any.
- **Stand-ins:** the stand-in engine is still kinder at a second cut of one step (owed under section 83).

## Tests
- **Words file:** 294 passed. In my first export 7 failed only because it was no git repository.
- **Run file:** passed.
- **Engine file, chosen tests:** 45 passed.
- **Task file, chosen tests:** 13 passed, 49 subtests passed.
- **Parts undone:** 23 tried, 20 caught.
- **Repository rules:** no machine path, co-author line, new dependency or governing path.

**The guard refused one command of mine,** a here-document that named `python3`. I then used the documented form, a script file sent into the container.

## Not checked
- The full suite, which is yours, and the kill file.
- Any real session, and Windows.
- The full chain and trials A, B and E on this head.
- A signal at every moment after `finish_merged`.

**Assumed:** sections 82 to 84 are the recorded decision for the limits they accept.

My scripts are in `<scratchpad>/rr3`. None of my processes is left running in the container.

*Added by the Team lead:* no compaction in the reviewer's transcript. Should-fix 1 stays a should-fix, as the reviewer graded it: it needs a signal within milliseconds, is older than this round, loses no work, and the next start tells it right. All four should-fixes are owed before `main`. One wording on a reader of replies was made general here.
