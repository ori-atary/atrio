# Lanes of brief atrio-20261214-11 (protocols, standard v2.6, the first release)

Written by the TL. The design is fixed in consults `atrio-20261214-10` (4dca14f) and `atrio-20261214-12` (8c91dae),
and in consult `-9` §3 for the three habits. It runs after brief `-8` merges, because they share the templates, their
test, `SKILL.md` and `tools/atrio_check.py`.

## The plan: three lanes, standard class, Sonnet workers and Opus reviewers
- **S, the standard's text (v2.6):**
  - the "Handoffs" section (four rules and its table) and the handoff parts in §3, §4, §5 and §7, word for word from
    consult -12;
  - brief-building (the two halves, the full and short forms), word for word from consult -10;
  - the three habits, in the Architect's wording on request;
  - the first line at v2.6.
  - One fresh reviewer reads the whole standard. A proposal for the README badge and version line goes to the CEO.
- **T, the four templates and `/atrio`'s wiring:**
  - `brief.md`, `lanes.md`, `consult.md` and `review.md`, as more entries in brief -8's template list and its tie
    test;
  - the `SKILL.md` wiring in modes A and B;
  - the drill (a mode B run and a mode A dry run in scratch projects);
  - `RELEASE.md` for v2.6.
  - It starts once S's text is reviewed, because the templates mirror the standard's words.
- **R, `atrio_check.py --record <file>`:**
  - a sibling mode beside `--caps`, holding each form;
  - a planted fault per form in the tests;
  - the byte-equal copy in `skills/atrio/tools/`.
  - It runs beside S.
- **The order of merges:** S, R, then T. Each CEO-gated file (`STANDARD.md`, `SKILL.md`) gets the CEO's go on the
  commit where it last changed. The class of each path is read from `.claude/atrio.json` before a head goes to the
  CTO.

## The estimate, in tokens (all four usage fields, sub-agents included)
**Measured basis (today):**
- **The text lane of brief -5 (v2.5):** about 8M with four review rounds. S is about twice its text.
- **Lane W2 (`--caps`):** built for about 4.5M.
- **Lanes 2 and 3 (Sonnet):** 8M and 10M.
- **This window:** about 0.5M a request now, about 0.2M after its compaction, which comes near 650k context.

| Part | Central | Buffered (x1.5) | How |
|---|---|---|---|
| S: the standard's text, v2.6 | 14M | 21M | build 4M; 2 folds x 1.5M; reviews 4M (whole standard) + 2 deltas x 1.5M |
| T: four templates, `SKILL.md`, drill, release note | 15M | 22M | build 6M; 2 folds x 2M; 2 reviews x 2.5M |
| R: `--record` and its faults | 12M | 18M | build 5M; 1 fold 2M; 2 reviews x 2.5M |
| The TL window | 22M | 33M | about 90 requests, mostly after its compaction; three CEO goes; three or four merges |
| Planning, spent | 2M | 2M | the reading and this estimate |
| **Total** | **65M** | **96M** | |

- **Against the Architect's 57M / 85M:** the difference is mostly the TL window. Today's merges ran three refused
  runs, and each CEO-gated head costs a review round and a go.
- **Not counted:** the Architect's wording of the habits and its docs after the merges (its own window).
- **Measured at each merge.** A part past 1.5x goes to the CTO at once.

## Lane state
- 2026-12-14, about 23:40Z: granted 67M / 100M (`-11/cto/2`), ceiling to 150M overnight (`-11/cto/3`). Brief -8 has
  merged (205d6db). Lanes S and R started from e4eb1f2 (Sonnet workers):
  - S in `.worktrees/atrio-20261214-11-standard`;
  - R in `.worktrees/atrio-20261214-11-record`.
  - The habits text: `docs/consults/atrio-20261214-11-tl-1.md` (131ad70).
  - **Order for the CEO's morning:** R merges overnight; T starts on S's reviewed text. S (`STANDARD.md`) and T
    (`SKILL.md`) come merge-ready together, each with the commit where its gated file last changed.
- 2026-12-15, early: lane S built at 9d42ddc (STANDARD.md at v2.6, §15 "Handoffs", in force since 2026-12-15 by
  the TL's ruling); its Opus review is running.
- Lane R built at a8616035 (`--record`); its Opus review is running. Of 238 records on main, 63 hold their form,
  since the rest predate the forms: a finding for the backlog (old records: convert, or let the check know a record's
  date). **A slip:** R's worker started the interpreter with `-` once (it hung on stdin and was stopped; nothing ran).
  That makes six on this machine; brief `atrio-20261215-1` is the mechanism.
- Lane T started early, beside S's review, from 5ff2b61 (Sonnet), because its templates take their text from the
  consults, not from the standard. If S's review changes words T mirrors, T folds them. Its templates must hold
  their forms under `--record`.
