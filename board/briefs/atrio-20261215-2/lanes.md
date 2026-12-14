# Lanes of brief atrio-20261215-2 (the CEO's new README, and the current one moved to docs/vision.md)

Written by the TL. Standard class; one docs lane. It merges after brief `-8`'s two merges, and only on the CEO's go
recorded in `board/decisions/` (README.md is docs-class, so the merge tool will not ask for it: the TL holds the merge).

## The plan
- **Lane R** (Sonnet worker, Opus reviewer), branch `issue/atrio-20261215-2-readme`:
  - `docs/vision.md` from the current README: a one-line header, re-pointed relative links and `<picture>` paths, and
    nothing else, shown by a filtered diff;
  - `README.md` as the CEO's draft, `docs/assets/atrio-logo.png` from the supplied picture, and the corrections, each one
    a row with the draft's words, the new words and the evidence; where wording is a choice, both go in the report;
  - the claim table (every claim, the comparison table and the day-to-day bullets first);
  - the link and picture table, both colour schemes, checked against the pushed branch;
  - the README pointers re-pointed (`docs/standard-vs-readme.md`, `docs/INDEX.md` and any found by search);
  - the website answer (one read-only GET of its docs page).
- **The reviewer** checks the claim table against the sources itself and adds rows; it reads the `docs/vision.md`
  diff for anything beyond the three allowed changes.
- **Why Sonnet builds:** the work is reading and checking, not code. The Opus reviewer is the independent half of the
  fact check, as the brief asks.

## The estimate, in tokens (all four usage fields, sub-agents included)
**Measured basis:** Sonnet lanes 2 and 3 of brief `-1` cost about 8M and 10M; a delta review on Opus costs about 2M to
3M. The draft is about 200 lines; the old README, about 770, moves with few edits.

| Part | Central | Buffered (x1.5) | How |
|---|---|---|---|
| R: build | 7M | 10.5M | Sonnet; the move, the corrections, about 40 claims, the link checks |
| R: one fold | 2M | 3M | the review's rows and any correction the CEO asks for |
| R: reviews | 6M | 9M | Opus; the first with its own fact check (4M), one delta (2M) |
| The TL window | 4M | 6M | about 15 requests after this window's compaction |
| **Total** | **19M** | **28.5M** | |

Measured at the merge. A part past 1.5x goes to the CTO at once.
