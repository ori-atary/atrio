---
brief: T-49
branch: issue/T-49
head: 7edd13f33cb9133e89c647e0b3f41ce4176a6d26
round: 2
stage: 2
verdict: PASS
must_fix: []
ceo_only: []
reader: a91a95bece3194160
---

**What changed since `e4e5e0fb`.** One commit, only `tools/test_skill_copy.py`, 13 lines added and none taken away. A second test reads each of the eleven delivered programs and requires `sys.dont_write_bytecode = True` in any that imports a neighbour anywhere, inside a function too.

**Finding 1 is gone at its root.** I tried made-up faults against the two tests in copies of the new head (Windows, 2026-12-31, 09:22 to 09:23 local):

| Made-up fault | First test (the start) | New test (the reading) |
|---|---|---|
| Nothing changed | green | green |
| `atrio_spend.py`: an import of a neighbour inside `main`, behind the arguments (the builder's own case) | green | red |
| `atrio_meeting.py`: `import atrio_paths` after the arguments are read (my case from before) | green | red |
| The same as `import atrio_paths as tp` | green | red |
| The same as `from atrio_paths import git_env` | green | red |
| `atrio_tasks.py`: its line taken out | red | red |
| `merge.py`: its line taken out | red | red |
| `atrio_tasks.py`: its line moved to the end of the file | red | green |

Each fault turned red only the one program it was put into.

**The mend broke nothing.**
- The whole of `tools/test_skill_copy.py` gave 37 passed in 3.0 s (09:22 local).
- No old test is touched.
- The commit message says what I saw and holds nothing personal.

**Key results and definition of done.**
- **Key result 1:** true, as tried on the first head; the four programs are unchanged since.
- **Key result 2:** true, now for an import inside a function too.
- **Both copies the same:** true, the equality tests are among the 37.
- **Tests green:** GitHub's public check for this head finished green, 15 of 15 jobs, on Linux, Windows and macOS (07:44 UTC).

**One limit, no finding.** A neighbour loaded by name through `importlib.import_module` is seen by neither test; I tried it and both stayed green. None of the eleven loads a neighbour that way.

**The line for `docs/trust.md`** that I proposed in my first answer stands as a proposal, no finding.

**Not checked.**
- The whole suite on this machine; it rests on GitHub's run.
- Linux and macOS by hand.
- A live session.
- `merge.py --on-github`.
- A project that already holds such folders in git (out of scope, T-42).
- The first reader's findings, which I have not read.