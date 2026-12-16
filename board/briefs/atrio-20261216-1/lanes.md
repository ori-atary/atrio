# Lanes of brief atrio-20261216-1

**Challenge.** No lane: `atrio-20261216-1` is a consult, which is advice and read-only work. This file holds the TL's
part 7 of it, the build's cost by part. The build is brief `atrio-20261216-2`, whose lane file holds the plan.

Written by the TL, in answer to `atrio-20261216-1/architect/4`, on 2026-12-16. It prices the lane sketch in the
consult's part 5 and the checks in its part 6 (`docs/consults/atrio-20261216-1.md` at 2324329). These are figures for
the consult. No lane is open, and nothing here is granted. When the CTO writes the v2.7 brief, its own lane file gets
the plan.

**Answer:** about **89M central, 133.5M buffered** for v2.7's three lanes, the two drills and the TL window. On top of
that come the evidence runs that need the CEO or an outside person, priced below. The split is the Architect's, with
one change in order: the drills run on an assembled tree before the CEO's two gos, not after the merges.

## What the figures rest on (exists: read in this repository's lane files and review records)
| Brief or lane | Central estimate | Measured | Ratio | Source |
|---|---|---|---|---|
| `-8` (W1 templates and `SKILL.md` wiring, W2 `--caps`) | 52M | 53.3M | 1.0x | `atrio-20261214-8/lanes.md`, the CTO's state |
| `atrio-20261215-2` (README, Sonnet) | 19M | 20.5M | 1.1x | its lanes.md, the CTO's state |
| `-1` lane 1a (Opus, two Fable reviews) | 34M | about 38M | 1.1x | `atrio-20261214-1/lanes.md` :121 |
| `atrio-20261215-1` G2 (Opus, Fable reviews) | 25M | about 38M, plus a delta review running | about 1.5x to 1.8x | its lanes.md |
| `-11` (S, T, R, two drills) | 41M for the lanes | 83.3M for lanes, reviews and drills | 2.0x | `atrio-20261214-11/lanes.md` :161 |
| `-11`, the TL window | 22M | about 28M | 1.3x | same |
| `-4` | 83M | about 172M | 2.1x | the TL's state, honest misses |

- **Review rounds per lane:** `board/reviews/` holds 3 to 4 records per lane for `-8`, `-11` and the README, and 5 for
  `-5`'s text lane. The estimates assumed 2. That is the main cause of the overruns, so the figures below price
  **3 rounds centrally** (a first review and two deltas).
- **The drills:** `-11`'s two drills found mode A's apply step broken, and the folds and reviews that fixed it took its
  lanes to 2.0x. A drill's own run is not split out in any record. Its figure is **inferred**: about 5M, as the
  Architect guessed, plus an allowance for the fold and delta review it triggers.
- **The models:** a Sonnet worker and an Opus reviewer, as `-8` and `-11` ran. None of the three lanes has a
  high-assurance trigger, so no Opus worker and no Fable reviewer are priced.

## The cost by part (tokens, all four usage fields, sub-agents included)
| Part | Central | Buffered (x1.5) | How |
|---|---|---|---|
| **T, code:** `charter.md`, `intake.md`, the `charter` form and its cap in `atrio_check.py` and its copy, the template list in `atrio_adopt.py`, the tie tests, `LOCAL.example.md` (item 88), `NOTICE` | 20M | 30M | build 8M (like `-11`'s R at 5M plus two templates); 2 folds x 2.5M; reviews 3M + 2 deltas x 2M |
| **S, CEO-gated:** the standard's lines (§4 step 1, §8, §12, §13, §15) | 8M | 12M | build 2M; 2 folds x 1M; reviews 2M + 2 deltas x 1M. A handful of lines, about half of `-5`'s text lane (8M with 4 rounds) |
| **K, CEO-gated:** `SKILL.md`, the intake's flow, budgets, stop rule, the page, re-running, the upgrade, the first hour, the record's measures; items 86, 88, F8, F9, F10, F12; item 90's one line | 23M | 34.5M | build 8M; 3 folds x 2.5M (the design's core, so one more fold than T); reviews 3M + 2 deltas x 2M + 0.5M for item 90's line |
| **Drill 1, empty folder** (a fresh agent with a written persona, on an assembled tree) | 9M | 13.5M | the run 5M (inferred) + one fold and delta it triggers 4M |
| **Drill 4, mode A** (`-11`'s realistic-adopter fixture, every hash unchanged) | 9M | 13.5M | as drill 1 |
| **The TL window** | 20M | 30M | about 80 requests at about 0.25M each: a fresh window, three lanes, two drills, two CEO gos, three merges. `-11`'s window measured 28M at a larger context |
| **Total** | **89M** | **133.5M** | |

**For comparison:** `-11` (v2.6) is the nearest shape: three lanes, two of them CEO-gated, and two drills. It measured
about 113M.

## The evidence runs outside the build
| Check | Central | Buffered | Note |
|---|---|---|---|
| 1. The CEO's own empty-folder run | 5M | 7.5M | his `/atrio` window. No measured figure for that window is on the board, so this is the Architect's guess, unverified |
| 2. A real project at M2: the reviewer's comparison | 2M | 3M | one Opus review, like a delta review. M2's own run sits in M2's budget |
| 3. A stranger from the README alone | 5M | 7.5M | only if it runs on this machine's account. A person's own account costs this organisation nothing |
| 4. Mode A on a real adopter | none | none | inside that adopter's own adoption |

## Where my split differs
- **The order: T first, then S and K side by side.** That is the Architect's order, and it holds: S and K share no file,
  and both name T's files.
- **The drills come before the CEO's gos.** They run on an assembled tree of T, S and K's reviewed heads, as `-11`'s
  did. A fault a drill finds is folded before the CEO is asked. Run after, it would need a second go on the same file.
- **K stays one lane.** Items 86, 88 and F8 to F12 are small lines in the same file as the intake, and one file has
  one writer. Splitting them out would make two lanes in series on `SKILL.md` and save nothing.
- **The v2.7 release note and tag** are not priced here. The release note goes with K or the Architect's docs, about
  1M either way. The tag is the CTO's.

## The figure to watch
The number of review rounds. Each round past 3 adds about 2M to 3M per lane. A drill that finds a design fault, rather
than a wording fault, could take K past its 1.5x line. That is the overrun `-11` had.

Not checked: the CEO's `/atrio` window spend, and any per-drill split. Both are marked above as guesses.

## Lane states
- None: this consult opens no lane. Its build is brief `atrio-20261216-2` (`board/briefs/atrio-20261216-2/lanes.md`).
