---
name: {{name}}-architect-oldtonew
description: >
  Hands the Architect's seat of the {{title}} repository over in place when the gauge says so. The same window writes what it
  knows and goes on as the same role after the compaction. To a new window only when the CEO or the CTO asks. Use when
  the gauge says to run /{{name}}-architect-oldtonew, or when the CEO or the CTO asks for it.
---
# /{{name}}-architect-oldtonew

Your window is nearly full. What you do not write down now, the next one does not know. Why and how: `docs/gauge.md`.

## In place (the usual way)
1. **Come to a safe step:** no page of docs half-written, no answer that somebody waits for unsent.
2. **Write `{{board}}/state/architect.md` anew,** in place, at most about 150 lines and 10,000 characters. Never append: what was is in git. Five parts:
   - **In work:** which ticket, at which step, on which branch, with which agents.
   - **Waiting for:** what, and from whom.
   - **Decided, and where:** the path of each record, not its text.
   - **Known and written nowhere:** what you would have to find out again.
   - **Lessons:** what went wrong and what you now do instead. If it helps others, put it where they will look, and only point to it here.
   The file is in the repository: no machine path, nothing personal.
3. **Commit and push it,** then run `<PY> -I {{gauge}} handed-off <first 8 of the session id>`. If it refuses, it says why: mend that and run it again.

Then go on working from the file, in short steps, and keep it true. Do not wait for the compaction, and send nobody a message about it. Your helpers go on running through the compaction. When it comes, begin again with `/{{name}}-architect`.

## To a new window (only when the CEO or the CTO asks)
1. Your own agents end with this window. Let them finish or stop them, and see that their work is committed.
2. Steps 1 to 3, with `--retire` behind the command.
3. Tell the CTO, who gives the CEO the line to type: the Architect's line in `LOCAL.md`, then `/{{name}}-architect`. After that this window is closed.
