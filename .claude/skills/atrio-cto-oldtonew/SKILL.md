---
name: atrio-cto-oldtonew
description: >
  Hands the CTO seat of the ATRIO repository over: in place at the gauge's hand-over line, so the same window works on
  and boots again as /atrio-cto after the compaction; or to a new window, only when the CEO or the CTO asks. Use when
  the gauge says to run /atrio-cto-oldtonew, when the CEO runs it, or when the CEO asks to hand the CTO over.
---

# /atrio-cto-oldtonew

The rules: `skills/atrio/STANDARD.md` §8.

## In place (the default)
1. Reach a safe step: no merge cleared and half-done, no brief unacknowledged.
2. Tell the Architect and the TL, in one line: "CTO handed over in place; working on".
3. Rewrite `board/state/cto.md` in place, under its headings, at most about 150 lines and 10,000 characters.
   Never cut a message id handled since the last hand-over, an unacknowledged message or an agent id to fit. Never
   append; history goes to git. Write pointers (brief ids, agent task ids, paths, commits), not copies. The file is
   public: name a file outside the repo by a placeholder, never a machine path.
4. Run the `handed-off` command that the gauge's hand-over line gives. If no line gave one, run from the repo root, in
   Bash: `"<PY>" -I skills/compaction-roleopt/roleopt_gauge.py handed-off <first 8 of $CLAUDE_CODE_SESSION_ID>`. On a
   refusal, fix what it names and run it again.

Then work on from the state file in steps no longer than the step limit, keep it current, and do not wait
for the compaction. When it comes, this window boots again as `/atrio-cto`.

## To a new window (only when the CEO or the CTO asks)
1. Stop your own sub-agents and verify their work is pushed: they die with this window.
2. Steps 1 to 3 above, with the line "CTO handing over to a new window".
3. Run the same `handed-off` command with `--retire`.
4. Tell the CEO: open a new window with the CTO launch line, then `/atrio-cto`, then close this one. The new
   session's claim raises the seat's generation.
