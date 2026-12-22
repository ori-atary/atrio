# Lanes of brief atrio-20261223-1

Written by the Team lead. The design, its interfaces and what touches the guard are in the installation's private folder; this file names lanes and states only.

## Lanes

All from `main` at f500fb28fbede28b4b66fa487b40e952381de071, each in its own worktree. **Every branch stays local until the CEO's yes on the design page.** High-assurance class, all. They join on `issue/atrio-20261223-1-engine`.

- **Engine**: `issue/atrio-20261223-1-engine`: `tools/atrio_engine.py` and its tests. The commands, the states, the book, the locks, the look. Opus 5.6: high-assurance, and every other part meets here (STANDARD section 1).
- **World**: `issue/atrio-20261223-1-world`: `tools/atrio_engine_world.py`, the option `--verdict` in `tools/merge.py` with its copy and page, tests.
- **Run**: `issue/atrio-20261223-1-run`: `tools/atrio_engine_leash.py` first, then `tools/atrio_engine_run.py`, tests, Windows and Linux.
- **Words**: `issue/atrio-20261223-1-words`: `tools/atrio_engine_words.py`, tests.
- **Standin**: `issue/atrio-20261223-1-standin`: the stand-in agents, the stand-in merge tool and the loop that kills the engine at each step.
- **Guard**: `issue/atrio-20261223-1-guard`: the guard's one small change that the design needs, with its copy, page and tests.

### Contract: every lane
- Challenge: it serves the CEO's direct order for tonight; one engine in five files, because five can be built at once; a wrong choice costs the night, never `main`, since nothing merges before the CEO's yes.
- May touch: its own files above, nothing else.
- Requires: the design page at its saved text; the probe's findings; the first live try (done by the Team lead, met: see below).
- Ensures: 1. The interfaces of the design's section 14 as written. 2. Each act and each refusal has a test that fails without it. 3. Windows and Linux. 4. A misfit with the design is named in the report, not bent.
- Invariants: all.

## Lane states

- 2026-12-22 22:27 UTC The Architect's ten corrections to the contract (atrio-20261222-22/architect/9) are passed to the engine, run, world, words and standin lanes, each its own; the guard's lane has none. The bench gave a Linux container for the leash and the kill test.
- 2026-12-22 22:20 UTC All six workers run since 22:20 UTC: engine a9d15e081501a873a (Opus), world abfdb69934161c8fb, run a8776bb3d24a8d8e1, words a718d7a0c8fd56fd9, standin afde786486d908bc9, guard a357d9123ec5d8865. To add once the first files stand: the one command around the engine that the long test's side C needs (tools/atrio_task.py).
- 2026-12-22 22:17 UTC All lanes: opened; one worker each, started together; the bench and these lanes share the machine, targeted tests only.
- 2026-12-22 22:17 UTC The first live try (Definition of Done 2): MET on Windows: allowed acts run once the tools are named in the start line, refused ones are refused, one last answer comes back, the hook sees the folder.
