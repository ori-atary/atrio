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
