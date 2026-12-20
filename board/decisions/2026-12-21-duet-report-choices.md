---
date: 2026-12-21
kind: decision
brief: atrio-20261219-1
---
# The CEO's choices on Duet's report of 2026-12-20

**The CEO's words** (2026-12-21, 00:07 local, in the CTO's window, after the CTO's six recommendations on Duet's report of the
four hand-over pieces): "all as you recommended".

**What it means:**
1. **GuardQuote leaves v2.7.2** for 2.8's backlog. v2.7.2's release note says plainly that the three guard forms
   stay known and open, and why, against v2.7.1's note.
2. **2.8 is a minor release**, driven by the TL to the tag's door (item 142). The pilot of items 142 and 143 passes
   when all three hold:
   - the role windows' share of spend is at most 40% (it was 65% on v2.7.1);
   - no lane merges with an unmet ensures;
   - review findings and rework are no worse than on v2.7.1.
   Otherwise it stays a pilot. The standard's wording needs his go at its head.
3. **One Claude Code version, 2.1.353**, for both v2.7.2 signing runs and the benchmark, which moves its pin from
   2.1.345.
4. **The order of work:**
   1. the cleanup PRs (site 13, atrio-bench 2, atrio-vscode 10), each reviewed and merged in its own repository;
   2. atrio PR 8, adopted as v2.7.2's plan;
   3. atrio PR 6 (the plugin), with a fresh review by ATRIO's TL, on the merge road, the CTO writing the merge gos
      for its gated files after reading them;
   4. atrio PR 7 (2.8), last.
   Merges wait for ATRIO's TL window.
5. **Answered decisions:** Part 2 goes into 2.8. Part 3 (the two keepers) comes after 2.8's pilot.
6. **The signed-in Windows run of PR 6** is the TL's capped test, not the CEO's. His own steps: the portal's Validate
   on `plugins/claude-code`, and the sign-in inside the Linux lab.

**The PR 6 go:** the CEO's words also confirm the gos his PR 6 description records (`skills/atrio/SKILL.md`,
`skills/compaction-roleopt/SKILL.md`, `.github/workflows/check.yml` and the two pinned CI tools), as asked in the
same message. The CTO writes the merge tool's go records at their heads after reading each change.

**Addendum (2026-12-21, 00:10 local).** The report, pasted again, carries one new line from the CEO (12-21) on Part 3: the CTO keeper is brief-focused, so his view and the VS Code panel stay live and accurate without the CTO spending its own context on looking and tidying; the TL keeper does the same for git and the lane and task files. It is the keepers' purpose when they are designed, after 2.8's pilot.
