# Lanes of brief atrio-20261213-4 (TL)

Written by the TL. The brief is the record of scope; this file records the lane plan, the estimate, the lanes'
state and their findings.

## Challenge (STANDARD §4 step 2)
It serves the outcome directly. Tonight's holds cost a quarter hour each, and the flaky test cost four runs (now
fixed). Every later brief pays for merges. The design is approved (consult `atrio-20261212-2` §1.7, §7 part D; the
CEO's decision 3). The right module is `tools/merge.py`, the one merge road, with its tests. Simpler roads weighed:
- keeping board commits off `main` (a second branch for records) changes the board contract and every role's
  commits, a bigger change;
- holds alone are today's cost.

A wrong choice could land unreviewed code or refuse every merge. Hence the class, the reviewer's injected base moves,
and the rollback (revert; the old path is today's).

## Lanes (plan; the Architect's advice asked in `atrio-20261213-4/tl/2`)

| Lane | Branch | What | Model | Order |
|---|---|---|---|---|
| G | `issue/atrio-20261213-4-governing` | item 56: `tools/test_atrio_governing.py` requires the `session` line only | Sonnet, fast | first, alone; tiny |
| M | `issue/atrio-20261213-4-merge-road` | parts 1 and 2: the run lock and the board-only re-merge with the CEO's condition, in `tools/merge.py` and its tests | Opus (§1: high-assurance, the production road) | after G |
| T | `issue/atrio-20261213-4-suite` | part 3: measure where the suite's minutes go, then cut them without dropping a check | Sonnet, standard | after M merges: both touch `tools/test_merge.py` |

- **Measurement first, by the TL:** a full run with `--durations=40` before any lane starts. It runs in the
  background, costs no tokens, and gives the before figure the Definition of Done asks for. A merge run's time is
  measured on G's merge.
- **Reviewers:** a model other than the worker's: Fable for M, Opus for G and T. M's reviewer produces independent
  evidence: an injected base move of each kind (board-only, code, mixed), and a run killed while it holds the lock.

## The estimate, in tokens (all four usage fields, sub-agents included)

**Measured basis** (this machine's transcripts and the CTO's measure of brief `atrio-20261212-4`):
- **The TL window:** brief 4 took 89M, about 350 requests at about 250k each. That was the cost of a window that ran
  near 500k for hours. This brief starts after a compaction (about 115k) and has 3 lanes against brief 4's 4 lanes
  plus a 4-round part C and live runs.
- **The merge tool's past lane** (brief `ceo-trio-20261211-1` lane C, high-assurance): builds and folds about 16M over
  5 rounds, and its reviews 2M to 5M each.
- **Lane A of brief 4** (the guard, Opus): build 8M, 2 rounds, reviews on Fable at 2M to 3M.

| Part | Central | Buffered (x1.5) | How |
|---|---|---|---|
| G: item 56 | 2M | 3M | build 1M; one short review 1M |
| M: lock and re-merge | 29M | 44M | build 10M; 2 folds x 5M; 3 reviews x 3M |
| T: a faster suite | 13M | 20M | build 6M (measure, then the cut); 1 fold 3M; 2 reviews x 2M |
| The TL's window | 30M | 45M | about 150 requests x 200k (from about 115k, growing) |
| **Total** | **74M** | **112M** | |

- Not counted: the Architect's advice, in its own window (about 3M at its measured rate).
- **Measured at each merge and before each new round.** A part past 1.5x of its central figure goes to the CTO at once,
  the TL's window included.
- If the window passes 60 % mid-brief, it hands over in place. That costs one compaction, and the price per request
  drops after it.

## State
- 2026-12-13: brief acked (`-4/cto/1` of `atrio-20261213-4`). Planning only: no worker before the CEO's grant.
- 2026-12-14: the grant is 78M/118M (`-4/cto/2`, a4be1e5). The Architect's page is
  `docs/consults/atrio-20261213-4-tl-2.md` (4e5bd9c).
- **Lane G** PASS at ef3490d9 (`board/reviews/issue-atrio-20261213-4-governing-ef3490d9.md`); it merges now.
- **Lane M** in flight on Opus: `issue/atrio-20261213-4-merge-road` from 4e5bd9c.
- **Lane G merged** at `0630c5f` (head ef3490d9, PASS) on the first run: `2675 passed, 3 skipped in 896.26s`.
- **Before figures** (the Definition of Done asks for before and after):
  - **One merge run:** 911 s wall, start to finish (lane G's run). 896 s of that is the suite, so the tool's own
    steps take about 15 s.
  - **The suite** with `--durations=40` at cae05d3: `2675 passed, 3 skipped in 1144.36s`. That is an upper figure:
    the run overlapped another merge run and a worker on this machine. All 40 slowest entries are **calls**, not
    set-ups. 38 are in `tools/test_merge.py` (5.7 s to 25.9 s each); each runs the merge tool and its guard probe as a
    subprocess. The others are `test_roleopt_seats.py::test_two_processes_claim_at_once` (12.5 s) and three
    `test_rehearsal.py` tests (7.9 to 9.3 s). The output is kept in a scratch folder (placeholder
    `<scratch>/atrio-suite-measure/`).
  - **What it points to:** the time is in the calls, not the set-up. Lane T's first step is a per-module and
    set-up-versus-call total (`--durations=0`) on a quiet machine. If the calls dominate, part 3 stops there with the
    figures (`-4/cto/3`).
- **Lane M built**, head `eda11e02` (two commits on 4e5bd9c).
  - **What it does:** a run lock with a new exit code 5 (busy). A board-only base move is merged again after every
    check before the suite runs on the new base. That includes the records, the docs-class rule for each changed
    path, an exact comparison of the two results, and the new `real_checkout` marked tests (27 tests, about 5 s,
    registered in `pytest.ini`). Any other move ends in exit 3, with at most 3 rebuilds.
  - **The worker's full suite:** `2711 passed, 3 skipped in 985.84s`.
  - **Build spend:** 14.0M against 10M central (1.4x). A Fable review is in flight; it injects each kind of base
    move and kills a run that holds the lock.
  - **Untrue after the merge (the Architect's):** `docs/merge-tool.md` has no exit 5, describes the re-run and
    "nothing enforces one run" (A11) as before, still names the merge commit's old content, and says nothing of the
    marker. The worker's list is in its report; the TL passes it on at the merge.
  - **Live runs left for the TL:** two runs started together; a board commit and a code commit pushed during a run;
    a run killed mid-suite, then run again. The POSIX `fcntl` branch is not run on this machine.
- **Lane M's reviews:**
  - **eda11e02:** PASS-WITH-MINORS, two Should-fix and four Nice-to-have, all six folded.
  - **a2c469c6:** PASS-WITH-MINORS. All six resolved. Three new Nice-to-have, filed below and not folded.
- **Spend before lane M's merge:** lane M 33.7M against 29M central (1.16x; build and fold 22.1M, reviews 8.4M and
  3.2M). The TL window is 37.2M against 30M (1.24x). The brief so far is about 72M against the 78M grant, with lane T
  and the Architect still to come.

- **Lane M merged** at `92dc1ad` (head a2c469c6, PASS-WITH-MINORS). The run gave `2715 passed, 3 skipped in
  979.96s`. The first run was refused (exit 2) because my two review records lacked the verdict front matter
  (0940ed2 added it); the re-run landed. The Architect made `docs/merge-tool.md` true at 1e71b18.
- **Lane T: the measurement, and the stop** (`-4/cto/3`):
  - **The run:** `--durations=0` at 92dc1ad on a quiet machine, the only test process: `2715 passed, 3 skipped in
    951.28s`. Output in the scratch folder (placeholder `<scratch>/atrio-suite-measure/durations0-92dc1ad.txt`).
  - **The split:** 944 s of test time. Calls take 791 s (84 %), set-ups 153 s (16 %), teardowns 0 s.
  - **By module:**
    - `tools/test_merge.py`: 747 s, 79 % (293 tests; 620 s of calls, 127 s of set-ups). Each test runs the merge tool
      and its guard probe as a subprocess on a fixture repository.
    - `tools/test_rehearsal.py`: 108 s, 11 % (36 tests).
    - `tools/rename/test_rename.py`: 27 s.
    - `skills/compaction-roleopt/test_roleopt_seats.py`: 27 s.
    - Every other module is under 11 s.
  - **The stop:** the calls dominate, so part 3 stops with these figures and no worker was spent.
  - **Where the time could come from later:** fewer or cheaper subprocess calls in `tools/test_merge.py`, or its
    127 s of fixture set-ups shared. Both change the tests of a high-assurance tool, and that is the CTO's call
    (backlog item 22).
- **Before and after (the Definition of Done):**
  - **One merge run:** before, 911 s wall (lane G, 896 s of it the suite, 2675 tests). After, lane M's run: a
    980 s suite with 2715 tests. The suite is not faster. What changed is that a board-only push during a run no
    longer costs the run: it is merged again, about 5 s of marked tests plus the checks, instead of a fresh run of
    about 15 min. A second run started meanwhile is refused at once (exit 5) instead of racing.
  - **The suite alone:** 1144 s under load before, 951 s quiet after. The difference is load, not a change.
- **Spend at the end of the brief** (all four usage fields, each message id once):

  | Part | Used | Central estimate | Ratio |
  |---|---|---|---|
  | The TL window | 40.5M | 30M | 1.35x |
  | Lane M | 33.7M | 29M | 1.16x |
  | Lane G | about 1.1M | 2M | |
  | Lane T | 0 (measured in the TL window) | 13M | |
  | **Total** | **75.1M** | **78M grant** | |

  The Architect's spend in its own window is not included.

## Findings outside the lanes, for the CTO to rank
- **Unprobed (the Architect, 1e71b18):** no full suite has run with a poisoned board file. A test that reads the
  board without the `real_checkout` marker would go unseen when a board-only move is merged again.
- **From lane M's review at a2c469c6:**
  - **N1 (`tools/merge.py` about 1459-1464):** this run's line replaces the dead run's line before its clean-up.
    After a second fault (the scratch set-up or the line write raises, or a kill during the clean-up), the first dead
    run's worktree and folder stay until pruned by hand.
  - **N2:** no test covers the `realpath` comparison in the dead-run clean-up.
  - **A dead line holding `\u0000`** in `scratch` makes the clean-up raise once (exit 1). It needs a crafted line in
    the git folder.
- **The guard refuses `git push -q -u origin <branch>`** but passes `git push -u origin <branch>` (reported by lane
  M's worker; not yet reproduced by the TL).
- **One `atrio-merge-3bc97ea6` folder** from 2026-12-13 sits in the machine's temp folder, older than lane M. Lane M's
  fold stops new ones; the merge tool's docs could say how to prune old ones.
