---
brief: atrio-20261222-12
branch: issue/atrio-20261222-12-seatwords
head: c66face78cfc3e8590ae969cd962f1f3fd02653c
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261222-12-seatwords at c66face7

The words for a second, named Team Lead, judged on top of eff3746. Reviewer: a fresh Opus 5.6 agent, high effort, about 164k tokens of context.
All eight ensures are met. Nothing changes for a project with one TL.

**Must fix:** none.

**Should fix** (S1 to S4 before the CEO reads the text)
- S1. STANDARD §1: at its first boot a named TL sees every branch, worktree and open brief, and nothing says that the rest is the other TL's. Say that each TL acts only on the brief sent to its seat.
- S2. `skills/atrio/SKILL.md` section 7 does not say that it runs alone; a model asked for a second TL would run a full audit first.
- S3. The setup check tries the first entry of a role's write list and takes `{seat}` literally: where the state file is the first entry, the check would fail. Move the entry to the end.
- S4. The skill never says how to close a second TL; only the manual does.
- S5. The gauge that runs must fill `{seat}` in `state_file`; this head's own gauge does not yet, `main`'s does. The live cycle and the release use the joined head.
- S6. `docs/seat-files.md` still says that named seats are switched off, and the manual links to it. Outside the lane; for the Architect before the tag.

**Nice to have**
- `docs/manual.md:161-162` misses a second TL that is already running when the values are lost.
- STANDARD §12 writes `<role>` where a named TL has `<seat>`; outside the contract.
- There before: §7 and §13 give the message id in two forms.

**Ran:** the four text test files (208 passed, 1 skipped); probes of both gauges, the guard and the check's write-list probe: the named window claimed its own seat, `tl.json` did not change, the guard
refused each TL the other's state file, and the text after a compaction named the seat and its file.
**Not checked:** a live window or compaction; two windows at once; Linux; a plugin install; the larger test files.
