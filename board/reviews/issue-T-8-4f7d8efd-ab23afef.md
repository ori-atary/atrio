---
brief: T-8
branch: issue/T-8
head: 4f7d8efd4cdfda3038459845ebbf507e9dd10edd
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: ab23afef11504b366
---
**What this change does:** a six-turn run now counts only with an answer inside each turn and a last row saying that the session ended by itself with exit 0. On Linux and macOS the ending survives a failed `ps`; the reason is written and printed separately. One docs sentence is corrected. **Stage 1:** passes: right place, class normal is right, no governing path, dependency or private text.

**Must fix:** none.

**Should fix**
1. **An error that ends the last answer can still be signed, in a made-up case.** After turn 6 `converse()` reads no more `result` lines, and the checker takes an API error entry for an answer.
   - Reproduction: after message 6 came a stray `result`, then an error `result`, then a good one, then exit 0. With an API error as turn 6's only answer, "the six turns" passes and `signed()` is true.
   - Not a must-fix, by reading: it needs sub-agents still reporting in turn 6. A run that passes mark 12 has decided their items by then, and gate 4 refuses the later spawn. If the error is the last `result`, the harness's exit code decides; I did not see that code.
   - Fix: after the last turn, take any later error `result` as a `why`.

**Nice to have**
2. When `ps` fails three times during the ending (counted in all, not in a row), only the session's group is killed. On my made-up table two processes that had left the group stayed, though an earlier look had found them, and the runner said "1 process(es)". Fix: also end the ones already known, and say that the number is not known.

**The second review's findings**
- **1, sixth message never answered: closed.** I cut the clean run at each entry after message 6: never signed, with exit 0 or 3. A session that died after a stray `result` is refused through the real runner's own row.
- **2, second Ctrl-C and `ps`: closed, by injection.** One or two failed looks, a hanging `ps` and "no room for a process" all end everything, a shell outside the group too. `ps` runs in a session of its own.
- **3, the lost reason: closed.** With the disk full at four points, a failing print after turn 6 and one at the very end, the session and its child were gone, the reason was printed or written, and no cut-short run was signed. On a full disk the runner still ends in a traceback, after giving the reason.
- **4, SIGQUIT: closed;** the docstring's named limit is now true.

**Can the new row fail a right run?** Not in what I ran: a child left running, or a report after the last answer, still gives exit 0 and is signed. A full disk that loses the row leaves a right run unsigned, which is the safe side.
**Linux, by reading:** no job object there, so SIGKILL leaves the session until its input closes, as the docstring says. A `ps` that fails at the start ends the session at once with a traceback.
**`docs/gauge-failures.md`: true.** On Windows a child of git holding on for 7 s made the gauge's look take 7.1 s and report "timed out after 3 seconds". The 15 seconds match the hook entries. The harness ending a longer hook was not run.
**Part A otherwise:** I read the rest of the change quickly and saw nothing to refuse. The commit messages are true.

**Tests (Windows), all passed:** turns and known skips 36, words 98, build, marks and tables 187. I took out 12 parts of the mend one at a time; tests failed each time.
**Assumed:** the made-up transcripts have the harness's shape.
**Assumed:** a right live session exits with 0.
**Not checked:** Linux and macOS by running; the brief gave me no Linux machine.
**Not checked:** the public run of this head.
**Not checked:** the live run (part B), and whether a model obeys the six messages.