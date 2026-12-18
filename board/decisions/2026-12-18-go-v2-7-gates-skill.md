---
date: 2026-12-18
kind: go
brief: atrio-20261216-2
paths: [skills/compaction-roleopt/SKILL.md]
branch: issue/atrio-20261216-2-gates
head: 62e46e935e1a21c527930cd64ec931a437162ef8
---
# The CEO's go on Lane Gates' setup instructions

**The CEO's words** (2026-12-18, about 20:05 local, in the CTO's window, after the CTO's summary of the change):
"Go on the gates."

**What the go covers:** `skills/compaction-roleopt/SKILL.md` on `issue/atrio-20261216-2-gates` at `62e46e93`
(15 lines added, 4 removed, in sections 2 and 4; the last commit on that path is the head).
- **What it changes:** setup adds seven hook entries instead of four. The three new ones are `Stop` (gate 1, the
  turn's end), `PreToolUse` on `Agent` (gate 4, the spawn) and `PreToolUse` on `Read` (gate 5, the big read), on
  those two tools only. `PreCompact` runs `pre-compact --may-hold` through a command that maps the gauge's hold
  (exit 75) to the harness's block (exit 2) and every other failure to exit 1, so nothing but the gate can hold a
  compaction. A project set up before keeps its entries until it is set up again. Verify first runs the gauge's
  `hooks` command, which lists the seven entries.
- **Its records:** `board/reviews/issue-atrio-20261216-2-gates-597d0297.md`, `-e87ad4d2.md` (second top-tier,
  PASS-WITH-MINORS) and `-62e46e93.md` (delta, PASS-WITH-MINORS), no must-fix; rulings `atrio-20261216-2/cto/51`,
  `/cto/52`, `/cto/59`, `/cto/65`; the Architect's `atrio-20261218-1/architect/8` and `/9`.
- **Owed:** the delta review's two should-fix for the boot gate are backlog item 128, before the tag. Both act only
  with `boot_gate` on, which is off everywhere.
- **Not checked live:** the gates in a real role window. The TL's live checks after the merge and the signing run do
  that before the tag.
- **A new commit on this path needs a new go.**
