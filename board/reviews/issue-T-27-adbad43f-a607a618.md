---
brief: T-27
branch: issue/T-27
head: adbad43f7a1d9305c00c93951a92984c0e12345b
stage: 2
verdict: FAIL
must_fix: [1, 2]
ceo_only: []
reader: a607a618c31fd0808
---
Lens B (checker, tests, docs). **What this change does:** a refusal by gate 4 or 5 now carries a line that is due, and the signing checker reads the line there too. Stage 1: PASS, right value and right files. The code and the checker hold. Both must-fixes are docs text only.

**Must fix**
1. `docs/architecture.md:179-181`, rule 19, is now false: "The one such wait, the post-tool hook's". The pre-tool hook waits too after a refusal, and `docs/gauge-failures.md` points to this rule. The builder's report names it as open. Fix: name both waits, and say in rule 18 that the gate judges at once and only its hook waits afterwards. If skipped, the rule contradicts the code.
2. `docs/gauge-failures.md`, "A late reading": three sentences of the new text are false. I reproduced each at the head.
   - "Where no line is due and no wait ran out, the state stays as the refusal saved it." After a reading fault (a usage value that is no number; gate 4; no line due; 0 pauses), the state file and the log both changed (`reading fault`). Fix: add "and the reading had no fault".
   - "is not said again by the next hook". When the next hook is a prompt, it says the hand-over line again, as line 24 of the page says. Fix: "by the next tool hook".
   - "The same holds for a refused call: its refusal then comes alone." With an earlier reading over the unsaid short-step line and the wait for the hand-over line running out, the refusal came with the short-step line. The page never says that an earlier real reading can bring a line. Fix: say so here and in "After a refusal".

**Should fix**
3. No test holds that the post-tool hook does not wait below a line. With `low = ESTIMATE_LOW` for both hooks (`roleopt_gauge.py`, `await_entry`), all 89 tests of `test_roleopt_late_reading.py` pass. Such a slip could cost up to 1 second on every call near a line. Add one test: estimate 3,000 under, post-tool, 0 pauses.
4. No test holds that a peer's message or a user text quoting the line does not count. With `line_text` returning any entry's text, the 20 selected checker tests pass. The gap is older: the same slip at the base passes all 141 of `test_signing_marks.py`. The code itself is right (trials below).
5. The gauge commit's message ("With no line due, nothing is waited for and the saved state is untouched") and the docstring of `refused_line` are inexact. At 3,000 under the line with no entry coming, it waited 20 pauses and wrote `reading late`.
6. `docs/gauge-failures.md:498`, "pre-tool ... hooks cannot carry a line", now needs "a fault line".

**Nice to have**
7. A tool's own error text that begins exactly like a gauge refusal passes marks 5 and W4. It needs crafted input; asking that the log holds a matching gate 4 or 5 refusal would close it.

**The choice beyond the ticket:** right. The number said is a real reading, never an estimate, and without it the role would again need another call to hear the line. It only has to be documented (2).
**Contract:** line with the refusal: met (gates 4 and 5, estimate over and under). Said once: met between tool hooks. No old test asks less: met, only imports and a file comment changed. Kept run still fails mark 5: met. Docs true: **not met** (1, 2). New live run: open, the Team Lead's.
**Kept run:** 23 of 24, mark 5 FAIL; all 24 verdicts and texts equal the kept `marks.json`, at base and head.
**Checker, 14 edits of that run:** the line in the refusal passes, also when repeated after it. A request late fails mark 5. All of these fail 5 and W4: quoted in a file, a command's error output, that output quoting a refusal, another hook's refusal quoting it, a peer's message, a user text, a result not marked as an error. Only 7 passed wrongly. Mark 5 does not notice a line said twice; its code never counted that.
**Without the key:** 400 random hook sequences, 5,938 outputs, base against head: every output that is no refusal was the same. State differed only in log times one second apart. 152 refusals gained a line, 17 waited in vain. With the key, 300 sequences: the same picture, but its 3 state differences I did not open.
**Tests:** `test_roleopt_late_reading.py` 89 passed; `test_signing_marks.py` with `test_signing_words.py` 246 passed. 22 rules undone one at a time: 19 made a new test fail. The others are 3, 4 and "crossed by the estimate", which changes nothing because that case always waits first.
**Public text:** no machine path, session id or attribution line in the diff or the messages.
**Guard:** it refused one command of mine for a stray `-` after the interpreter. I removed that fragment, which did nothing, and ran the rest.
**Assumed:** the harness begins every gate refusal as the 6 in the kept run do.
**Not checked:** the gauge's other test files, Linux and macOS, real wait times, held locks and simultaneous processes (lens A), any live run.