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
- 2026-12-15: lane S reviewed: PASS-WITH-MINORS at 9d42ddc1, then three folds (one review item, two by `-11/cto/5`),
  then PASS at e73d5850. Merge-ready; the CEO's go names `STANDARD.md` at e73d5850.

## The drill (`-11/cto/4`, `/cto/6`): a sub-agent on the assembled tree
By the CTO's agreement, the drill ran as a sub-agent following the skill, not live. A live run would load the
machine's installed skills, which are main's (v2.5, without lane T). A live run from the real install confirms it
after the tag (at most 2M tokens, $1).
- **The tree:** main, plus the record lane at c854e71, S at e73d585 and T at e66f476 (scratch tree `4c4aa2b`).
- **Mode B: passes.**
  - The levels question is asked in `.claude/atrio/PROFILE.md` ("What P0 to P3 mean").
  - `board/BACKLOG.md` has P0 to P3, and `board/BOARD.md` has the six parts of §13 rule 6.
  - The four forms are under `board/templates/`.
  - `--caps`: 4 ok, exit 0; a planted copy warns and still exits 0.
  - `--record`: the filled brief, lane file, consult and review each hold; 5 planted gaps fail with exit 1.
  - Arming stops at its gate (`/compaction-roleopt` not run), as designed.
- **Mode A, the audit: passes.**
  - The mapping page is written: the queue to the backlog with its ids kept, the roadmap to a milestone, the root
    front page kept, and the briefs, review notes and decisions kept in place.
  - All 13 fixture files keep the same sha1, and a second run writes nothing.
- **Defaults chosen in place of the CEO:**
  - mode B's levels confirmed;
  - a go to see what arming writes;
  - no release in progress;
  - no go on the audit page;
  - the `lead` rename held;
  - the `@` import kept;
  - the root front page left at the root;
  - mode A's levels left unconfirmed.
  The skill states no default for any of them (finding F12).
- **Findings, folded before the tag** (mode A's apply step on a realistic adopter):
  - F1: mode A is chosen only when a role skill exists, so a board with no role skill goes to mode B;
  - F2: a root `BOARD.md` is kept by `SKILL.md`, but the adopt tool stops on it;
  - F3: a legacy brief under its own name fails `--record`;
  - F4: mode A never writes the project profile;
  - F5: where a lane file or a consult goes is written nowhere, while the check requires a place;
  - F6: the seats ignore rule is never written;
  - F7: "Not authorised:" fails when the line wraps.
  F3, F5 and F7 go to the record lane; F1, F2, F4 and F6 go to lane T. F1, F2, F4 and F6 come from brief -8's
  merged work.
- **Minor, for the CTO's backlog:**
  - F8: `required_check` is described in words, but the merge tool needs a JSON list;
  - F9: no rule for a second audit on the same day;
  - F10: `atrio_adopt.py`'s docstring and `SKILL.md` disagree on when the levels are pasted;
  - F11: `--record` checks a decision form that no template ships;
  - F12: no default stated for the CEO's questions.
- **Not drilled:**
  - the audit's per-role sub-agents and fresh reviewers (played by the drill agent itself);
  - the armed state;
  - §5, the upgrade;
  - any live session.
- 2026-12-15: lane T reviewed: PASS-WITH-MINORS at e66f476f. Folding by `-11/cto/7`:
  - from the drill: F1, F2, F4 and F6;
  - from the review: Should-fix 1 (tie tests fail instead of skip) and the `RELEASE.md` 2.5 sentence.
  The review's Should-fix 2 (placeholders left in a record pass the check) folds in the record lane, beside F3, F5
  and F7.

## The second drill (mode A's full apply step, tree2: the record lane c2b022c, S e73d585, T 2239324)
- **Mode A works end to end on a fresh project, from its board alone. F1 to F7 all pass:**
  - mode A is chosen with no role skill;
  - the root page is kept, with the same sha1;
  - the legacy brief and the project's own lane plan and consult hold under their names;
  - the profile is written;
  - `.gitignore` gets one line;
  - a wrapped "Not authorised:" holds.
  Of the 13 existing files, only the queue changed (one pointer line, under the go). A second run writes nothing.
- **Mode B passes every item.**
- **New findings:**
  - N1: no step writes a board-only project's role skills (the same as lane T's delta Should-fix 1);
  - N2: `--caps` does not see a root front page;
  - N3: `SKILL.md`'s part lists omit what `--record` needs to recognise a form;
  - N4: an id prefix such as `B` in `B-7-export.md` passes.
  All are folded: N1 and N3 in lane T, N2 and N4 in the record lane. N5, the second audit on the same day, goes
  with F9 to the backlog.
- **Not drilled:** the fresh reviewers and per-role sub-agents (played by the drill agent), arming, the upgrade, and
  any live session.
- **Defaults chosen in place of the CEO:** in DRILL2.md, section 3 (scratch). None is stated for the go, the mapping's
  approval, the release question or the levels. That is finding F12, for the backlog.
- 2026-12-15, about 05:00Z: the record lane's delta review is PASS-WITH-MINORS at 2eaf133c. It merges now, ahead of
  S and T. **Filed for the CTO's backlog:**
  - two missing tests: the id-shape rule, and the lookbehind's `-` and `=`;
  - a code-span placeholder is never flagged (a limit of the check);
  - `consult-<id>.md` names fail;
  - one message wording.
  **Slip:** the reviewer started the interpreter with `-` once (it read nothing, and was killed). That makes seven on
  this machine.
- Lane T is at its last fold: the brief row's budget, and the adopt tool's whitespace rule.

## Merged (2026-12-15, on the CEO's go: `2026-12-15-go-v2-6-standard.md` and `-go-v2-6-skill.md`)
- **The record lane:** f67dd8c (3076 passed, 3 skipped).
- **S:** 31e8a07 (3076 passed, 3 skipped). The first run was refused (exit 2): the verdict must name the last commit on
  a non-docs path (708b138), not the docs-only tip. It was recorded at ed224d0, and the re-run passed.
- **T:** a5a127c (3102 passed, 3 skipped). The tag v2.6 is the CTO's, on this commit.
- **Spend:** about 113M against 67M central (1.7x), inside the CEO's overnight 150M and under the CTO's 120M line.
  Lanes, reviews and the two drills 83.3M; the TL window's share about 28M; planning 2M. The cause is the drills,
  which found mode A's apply step broken for a board-only adopter; two review rounds fixed it.
- **Docs made untrue:**
  - `docs/adopting-existing-roles.md` :8, :87-101, :105-107;
  - the v2.5 mentions in `docs/facts.md`, `docs/adopting.md`, `docs/releases.md` and `docs/architecture.md`;
  - `docs/standard-vs-readme.md`;
  - the role skills' reading lists, which lack §15 (item 76, the CEO's `/atrio` window).
  The rest is for the Architect.
- **Finding for a follow-up lane** (the Architect's `-11/architect/3`): `SKILL.md`'s BOARD.md mapping row and
  `atrio_adopt.py`'s "kept BOARD.md" line say `--caps` reads only `<board>/BOARD.md`, but the record lane made it
  read a root page too. Two untrue sentences; nothing breaks.
- **Also for the backlog** (from T's last review): a `.gitignore` with a UTF-8 BOM gets the seats rule twice
  (harmless).
