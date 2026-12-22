# Brief atrio-20261222-12 (2.8.1): lanes (written by the TL)

**Merge order.** Nothing here merges before v2.7.2's tag. The aim (`atrio-20261222-6/cto/9`) is one joined branch for 2.8 and 2.8.1, one review of
its head and one merge run; that waits for the CEO's yes. Until v2.7.2's tag the workers commit locally and push nothing.

**Sizes** (lane agents, central / buffered; the TL's estimates, none measured yet): SeatWords 5M / 9M (the consult's lane 2 said 10M / 15M; lane Words28's
agents measured about 12M for a much larger text); SeatForms 5M / 8M; MergeFast's page 3M / 5M, apart.

## Lanes

- **Lane SeatWords**: `issue/atrio-20261222-12-seatwords`, from lane Words28's head eff3746: the words for several Team Leads. CEO-gated: `skills/atrio/STANDARD.md`, `skills/atrio/SKILL.md`.
- **Lane SeatForms**: `issue/atrio-20261222-12-seatforms`, from lane Templates28's head; lane Matcher28 of 2.8, which changes the same tool, waits for the next release. No CEO-gated path.
- **Lane MergeFast**: `issue/atrio-20261222-12-mergefast`, a design page only. No change to `tools/merge.py` or its config.

The `/atrio` window's text and the live trial (TwoTLs) follow when SeatWords and SeatForms are in.

### Contract: lane SeatWords
- May touch: `skills/atrio/STANDARD.md` §1, §7, §13 and §14; `skills/atrio/SKILL.md`; `docs/manual.md`; the tests that pin their words; no outside call.
- Requires: `docs/consults/atrio-20261222-9.md` part 1 and its forward lines on `main`; lane Words28's head eff3746 is this branch's base.
- Ensures:
  1. STANDARD §1: the TL's row says "one or more", and "For a TL, "each other role" in §7 and §8 means the CTO and the Architect."
  2. STANDARD §7 and §13: with a named seat the message ids and the lane and state files are by seat (`<brief-id>/<seat>/<n>`); the bare seat `tl` keeps today's ids.
  3. STANDARD §14 rule 3: one brief for each TL; two briefs at once only with separate areas, on the CTO's word.
  4. `skills/atrio/SKILL.md` gains a step of its own, "Open a second Team Lead", used only when the CEO asks for one. It changes the three values the consult's
     forward lines name, reads them back, says to run it again after any `/compaction-roleopt`, and says that no signing run has seen a named seat.
  5. A project with one TL is set up exactly as before: no other step's meaning changes.
  6. `docs/manual.md` tells the CEO in plain words how to open and close a second TL.
  7. STANDARD §8, `skills/compaction-roleopt/`, the gauge and its hooks do not change: `git diff` against the base shows none.
  8. Each gated file has its own commit; the tests that read the changed files pass.
- Invariants: all.

### Contract: lane SeatForms
- May touch: `skills/atrio/templates/brief.md`; `tools/atrio_check.py` and its copy under `skills/atrio/tools/`; their tests; the page under `docs/` that describes the check; no outside call.
- Requires: `docs/consults/atrio-20261222-9.md` part 1, lane 3, on `main`; lane Templates28's head 93dcbea is this branch's base.
- Ensures:
  1. The brief's form says that `to:` names a seat (`TL`, or `TL <name>` for a named one), and has an `area:` line in the front matter that lists the paths the brief may change.
  2. `atrio_check.py` warns, and does not fail, when two briefs in work for different seats have areas that share a path; a folder and a file in it count as shared.
  3. A brief without `area:`, or addressed to plain `TL`, reads as it does today: every brief on this repository's board gives the same answers before and after.
  4. A new test fails when 1 or 2 is undone; the two copies of the check are byte-identical.
  5. No CEO-gated path, nothing under `skills/compaction-roleopt/`, and no line of `ROLE_MATCHER` changes.
- Invariants: all.

### Contract: the live cycle (before the tag, `atrio-20261222-12/cto/2`)
- One whole cycle of a named Team Lead (warned, handed off, compacted, booted), read from the gauge's event log, in a scratch project set up by the new text of `skills/atrio/SKILL.md`, on the joined head, beside its review.
- The plain `tl` seat is held by another session, and its seat file and state file are untouched at the end. An unclear record is a fail.
- 10M central, 15M ceiling. The TL runs it, capped; a fresh reviewer reads the record.

## Lane states
- 2026-12-22 06:43 UTC Lane SeatWords: opened from eff3746 (`atrio-20261222-6/cto/9`); one Sonnet 5.6 worker (medium), then one Opus 5.6 review and the Architect's reading, then the CEO's page through the CTO.
- 2026-12-22 06:43 UTC Lane SeatForms: opened from 93dcbea; one Sonnet 5.6 worker (medium), local commits only; then one Opus 5.6 review.
- 2026-12-22 06:43 UTC Lane MergeFast: not open yet; it is not on the path to today's tag and starts when a place is free.
