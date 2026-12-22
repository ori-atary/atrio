# Lanes of brief atrio-20261222-17

Written by the Team lead. Part A is the Architect's own; the website is brief atrio-20261222-18.

## Lanes

- **Lane README**: `issue/atrio-20261222-17-readme`, part B (`/cto/4`, `/cto/5`): the new README and the manual's opening, word for word from `docs/proposals/readme-and-manual-opening-v2-8.md`, and two lines on cost. High class. CEO-gated: `README.md`, `docs/manual.md`. 3M central, 5M at most.
- **Lane README-r2**: `issue/atrio-20261222-17-readme-r2` (`/cto/7`): the text of 0d648d1f with the CEO's three lines, one commit from `main`. High class. CEO-gated: `README.md`, `docs/manual.md`. 1M central, 2M buffered.

### Contract: lane README-r2
- **Challenge:** it serves the brief's part B; it must exist, since the CEO chose the words; no simpler road, because the old branch's history holds the withdrawn line.
- **May touch:** `README.md`, `docs/manual.md`; nothing else.
- **Requires:** 0d648d1f holds the approved texts (its record); `main` has not changed either file since that head's base.
- **Ensures:** 1. both files equal 0d648d1f's but for the three lines of `/cto/7`, word for word (`/cto/7`). 2. One commit from `main`; neither its text, its message nor its history names the withdrawn line or any benchmark figure or comparison (`/cto/6`, `/cto/7`). 3. The tests that read the two files pass (part B).
- **Invariants:** all.

## Lane states

- 2026-12-22 18:12 UTC Lane README: PASS-WITH-MINORS at 8e521e0a31a4a1313241e24219ba9bf129be4af8, no must-fix; records `board/reviews/issue-atrio-20261222-17-readme-0d648d1f.md` (the whole) and `board/reviews/issue-atrio-20261222-17-readme-8e521e0a.md` (the two lines). Two Sonnet 5.6 workers (104k and 60k tokens of context), two Opus 5.6 reviews (97k and 54k). Its go was withdrawn after this (next line).
- 2026-12-22 18:25 UTC Lane README: STOPPED by ruling `atrio-20261222-17/cto/6`: neither 8e521e0a nor 0d648d1f merges; a new wording comes from the CEO, then a new head, a fresh review and a new go.
- 2026-12-22 18:35 UTC Lane README-r2: opened by `/cto/7`, one Sonnet 5.6 worker, then one fresh Opus 5.6 review of the difference. The old branch is deleted, here and on `origin`, once the new one is pushed.
- 2026-12-22 18:38 UTC Lane README-r2: built at eb15686e2c3a90004721d69e68fb25560a3297c5 (Sonnet 5.6, 66k tokens of context; 86 passed), pushed; one fresh Opus 5.6 review is running. The old branch is deleted on `origin` now, and here after the review, which reads it, on the CEO's yes (`/cto/7`).
- 2026-12-22 18:40 UTC Lane README-r2: PASS-WITH-MINORS at eb15686e2c3a90004721d69e68fb25560a3297c5, no must-fix; record `board/reviews/issue-atrio-20261222-17-readme-r2-eb15686e.md` (Opus 5.6, 44k tokens of context, no compaction). READY: it waits for the CTO's go record. The old branch is deleted here too. For the backlog, the CEO's text: one clause in docs/vision.md on the fast path (N1).
- 2026-12-22 18:41 UTC Lane README-r2: Merging on its verdict `board/reviews/issue-atrio-20261222-17-readme-r2-eb15686e.md` at eb15686e2c3a90004721d69e68fb25560a3297c5, on the go `board/decisions/2026-12-22-go-readme-r2.md` (`/cto/8`).
- 2026-12-22 19:18 UTC Lane README-r2: MERGED at 3ea9fc034bf7e8ff4f8665b6e884d41eda2d5eb2 (6264 passed, 5 skipped, 36:37). Measured 0.8M tokens against 1M / 2M; with the first head's lane, 3.4M against 3M / 5M, without the Team lead's own window. Docs the merge made untrue: the proposal's line in `docs/INDEX.md:63` (the Architect's).

## Report: part B

| Definition of Done | Met by | Record |
|---|---|---|
| The approved README and manual opening, word for word, with the CEO's three lines (`/cto/4`, `/cto/7`) | README-r2, ensure 1 | `board/reviews/issue-atrio-20261222-17-readme-0d648d1f.md`, `board/reviews/issue-atrio-20261222-17-readme-r2-eb15686e.md` |
| No benchmark figure or comparison in the text, the message or the branch (`/cto/6`) | README-r2, ensure 2 | the second record |
| The tests | README-r2, ensure 3; the merge run | 6264 passed, 5 skipped |

Outside the lane: docs/vision.md:125 and :400 speak of small work and the fast path without the README's new caution (the CEO's text). Not checked: GitHub's rendering and outside links; the public check on the merge (51147077962) is running.
