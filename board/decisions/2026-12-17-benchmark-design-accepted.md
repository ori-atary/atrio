---
date: 2026-12-17
kind: direction
---
# The benchmark design is accepted; the benchmarks are ATRIO's next major epic

**The CEO's words** (2026-12-17, about 07:50 local, in the CTO's window), on the CTO's page of the design's seven changes,
each recommended yes: "Accept the design, keep me updated as benchmark is the next major epic of atrio. Also I want to
know when 2.7 is released and what it bring to the table".

**Accepted** (`docs/consults/atrio-20261217-2.md` at f56ef36, "The answer" and "Who decides what"):
1. Three arms: plain Claude Code, a standardized single agent, and ATRIO.
2. One model tier for every seat and arm, an equal token ceiling per task, and the equal-cost reading.
3. ChainSWE as the main benchmark, with SWE-EVO if its runner takes another agent. Multi-step SWE and ICAE-Bench are
   added. CompactionBench and RigorBench are used for their methods only.
4. The runs are Linux runs on a Windows 11 host, reported as Linux.
5. A separate public repository for the harness and the results. The CEO creates it.
6. The frozen version is the first release tag that runs on Linux and holds v2.7.
7. The scripted CEO follows ICAE-Bench's method.
8. The grants at the five gates. Inside the standing envelope (`2026-12-17-standing-token-envelope.md`) they are the
   CTO's; the pilot's and the main run's sizes are the CEO's, on the smoke run's measured cost per task.

**His standing asks:** updates on the benchmark epic as it moves, and word when v2.7 is released, with what it brings.

**Order** (the consult, part 7): the three probes now; the driver after v2.7 merges and after item 48's Linux half;
then the smoke run (about 110M), the pilot and the main run, through their gates.

**Forward line, 2026-12-17 08:36 local** (relayed by the CEO's `/atrio` window, which put it to him there): on token limits in the benchmarks, the CEO said "Bur for benchmark by definition i guess ill need "no limit" as thats what were testing". The window read it back to him: no tight token cap inside a run; the same rule for every arm; tokens reported; the equal-cost comparison kept; a safety stop set far above measured normal use; and his go still needed at each of the five gates. He answered "I believe yes". So decision 2's equal token ceiling per task becomes the safety stop, set after the smoke run. **Open:** point 8 above put the gates inside the standing envelope under the CTO, and this reading puts every gate with him. The CTO asked him which stands. Until he answers, no gate past the probes opens without his go.

**Forward line, 2026-12-17 08:37 local** (closes the Open line above): the CEO, in his `/atrio` window, relayed by it: "go with what i accepted first, tell the cto". Point 8 stands as written. The gates inside the standing envelope are the CTO's, and the pilot's and the main run's sizes are the CEO's. The rest of the relayed reading stands: no tight cap inside a run, the same rule for every arm, tokens reported, the equal-cost comparison, and the safety stop after the smoke run.
