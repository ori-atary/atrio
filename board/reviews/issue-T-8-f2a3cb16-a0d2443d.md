---
brief: T-8
branch: issue/T-8
head: f2a3cb16bf5b7f8620c4b2570c2cce62025b3c56
stage: 2
verdict: FAIL
must_fix: [1, 2]
ceo_only: []
reader: a0d2443d5aaac3ad8
---
**What this change does:** it restores the standing word, adds the check "the six turns", makes the runner end the session before it writes or prints, and corrects a facts row. **Stage 1:** passes; class normal is right, with no governing path, dependency or private text.

**Must fix**
1. **A run whose sixth message was never answered is still SIGNED.** `turn()` in `sign_marks.py` calls `ended(i1)`, which looks back past the turn's own message to the last reply of turn 5.
   - Checker: I cut the clean made-up run right after message 6 and its hook line, and left the runner's row as it was. "The six turns" says PASS, `signed()` is true and `run`'s exit rule gives 0.
   - Runner: it can write such a row. My made-up session gave a stray `result` (a sub-agent's report) after the last message and then died with exit 3. The row has an `end` and no `why`; only the exit code shows it. This is rare, but the signature then lies.
   - Fix: also require an assistant entry between `i0` and `i1`. Tried in a copy: this run is refused, my right runs still pass, and the words tests stay green (89). Add this case as a test.
2. **"A second one cannot cut the ending short" is false on Linux and macOS** (`sign_turns.py` docstring; the commit message says the same). `ps` runs in the runner's own process group, so a second Ctrl-C at the keyboard hits it too. `PosixTree.end()` then takes its error path: it kills the session's group and returns 1.
   - Shown by injection on a made-up process table, not on Linux: with `ps` failing once, a shell that had left the group stayed alive. Without the failure it was ended. The session itself is ended, and the runner does say "1 process(es) still run".
   - Fix: `start_new_session=True` for `ps`, and one more try in `end()` before giving up. Add a test where `ps` fails once.

**Should fix**
3. **The reason can be lost.** If the disk is full for `turns.jsonl` too, `rows.write` raises in the `finally`, so neither the reason nor the "still run" warning is printed. If the print "turn n ended" breaks, no reason reaches `turns.jsonl`. A stop after the last turn is only printed, which a closed terminal loses. The session was ended in both cases I ran; a traceback names the error.

**Nice to have**
4. The docstring names SIGKILL as the only limit; SIGQUIT (Ctrl-\) is not taken either.

**The earlier findings**
- **1, standing word: closed.** Prompt, key and items equal 9ea6db97 for 301 seeds. Two whole builds and the launch plan are equal too, except git's own clock-based data. At 54c92776 they differ.
- **2, turn ends: not closed** (must-fix 1). A missing end, line or file, or a cut file, is refused.
- **3, runner: closed on Windows,** except 3 above; on Linux see must-fix 2.
- **4, facts row: closed.** It matches the review record; only "Windows 11" is more exact than the record's "Windows".
- **6, two untested rules: closed.** **5, config:** I found no false statement about it.

**Part A otherwise:** I saw nothing else to refuse. No test file from before T-8 changed, except the one new entry in the known-skips list.
**Right runs still pass:** a report's own turn before each of messages 2 to 6, one after the last, and late lines. Two messages in one turn: NOT EXERCISED, as the ticket asks.
**Tests (Windows), all passed:** turns 24, words 89, build 39, marks, tables and known skips 150. I undid nine parts of the mend one at a time, and tests failed each time.
**Assumed:** `ps` ends with an error on Ctrl-C; the made-up transcripts have the harness's shape.
**Not checked:** Linux and macOS by running; the public run of this head; closing a console window; the live run. The guard refused one rename in my scratch folder; I left the file and went on without it.