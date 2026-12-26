---
name: atrio-tl-oldtonew
description: >
  Hands the Team Lead's seat of the ATRIO repository over in place when the gauge says so. The same window writes what it
  knows and goes on as the same role after the compaction. To a new window only when the CEO or the CTO asks. Use when
  the gauge says to run /atrio-tl-oldtonew, or when the CEO or the CTO asks for it.
---
# /atrio-tl-oldtonew

**At the short-step line, before all this:** start no new agent. Send each one that runs one line: finish your step, commit, end with your report. A reader or a helper: answer now. Hand over when all have ended, or at the hand-over line, or after 40 minutes, whichever comes first. Never stop one for this: a stopped one cannot go on.

Your window is nearly full. What you do not write down now, the next one does not know. Why and how: `docs/gauge.md`.

## In place (the usual way)
1. **Come to a safe step:** no merge half-done, no reader's verdict unrecorded, everything committed.
2. **Write `board/state/<seat>.md` anew,** in place (`<seat>` is `tl`, `tl-second` or `tl-third`), at most about 150 lines and 10,000 characters. Never append: what was is in git. Five parts:
   - **In work:** which ticket, at which step, on which branch, with which agents.
   - **Waiting for:** what, and from whom.
   - **Decided, and where:** the path of each record, not its text.
   - **Known and written nowhere:** what you would have to find out again.
   - **Lessons:** what went wrong and what you now do instead. If it helps others, put it where they will look, and only point to it here.
   The file is public: no machine path, nothing personal.
3. **Commit and push it,** then run `<PY> -I skills/compaction-roleopt/roleopt_gauge.py handed-off <first 8 of the session id>`. If it refuses, it says why: mend that and run it again.

Then go on working from the file, in short steps, and keep it true. Do not wait for the compaction, and send nobody a message about it. An agent that still runs goes on through the compaction: write its id, branch and step under "In work". Afterwards go on with it by its id; is the id refused, start a fresh one from the branch. What is committed counts, and an answer only if it arrived. When it comes, begin again with your command as you typed it, `second` or `third` with it.

## To a new window (only when the CEO or the CTO asks)
1. Your own agents end with this window. Let them finish or stop them, and see that their work is committed.
2. Steps 1 to 3, with `--retire` behind the command.
3. Tell the CTO, who gives the CEO the line to type: the Team Lead's line in `LOCAL.md`, then your command as you typed it (`/atrio-tl`, or with `second` or `third`). After that this window is closed.
