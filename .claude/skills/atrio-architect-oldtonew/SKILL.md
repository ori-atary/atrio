---
name: atrio-architect-oldtonew
description: >
  Hands the Architect seat of the ATRIO repository over: in place at the gauge's hand-over line, so the same window
  works on and boots again as /atrio-architect after the compaction; or to a new window, only when the CEO or the CTO
  asks. Use when the gauge says to run /atrio-architect-oldtonew, when the CEO runs it, or when the CEO or the CTO
  asks to hand the Architect over.
---

# /atrio-architect-oldtonew

The rules: `skills/atrio/STANDARD.md` §8.

## In place (the default)
1. Reach a safe step: no docs change half-written, no advice owed to a lane left unsent.
2. Tell the CTO and the TL, in one line: "Architect handed over in place; working on".
3. Rewrite `board/state/architect.md` in place, under its headings, at most about 150 lines and 10,000 characters.
   Never cut a message id handled since the last hand-over, an unacknowledged message or an agent id to fit. Never
   append; history goes to git. Write pointers (agent task ids, paths, commits), not copies. The file is public: name a
   file outside the repo by a placeholder, never a machine path.
4. Run the `handed-off` command that the gauge's hand-over line gives. If no line gave one, run from the repo root, in
   Bash: `"<PY>" -I skills/compaction-roleopt/roleopt_gauge.py handed-off <first 8 of $CLAUDE_CODE_SESSION_ID>`. On a
   refusal, fix what it names and run it again.

Then work on from the state file in steps no longer than the step limit, keep it current, and do not wait
for the compaction. When it comes, this window boots again as `/atrio-architect`.

## To a new window (only when the CEO or the CTO asks)
1. Stop your own sub-agents and verify their work is saved: they die with this window.
2. Steps 1 to 3 above, with the line "Architect handing over to a new window".
3. Run the same `handed-off` command with `--retire`.
4. Tell the CTO: the CEO opens a new window with the Architect launch line, then `/atrio-architect`, then closes
   this one. The new session's claim raises the seat's generation.
