# Lanes of brief atrio-20261216-2

Written by the TL. The brief is `board/briefs/atrio-20261216-2.md` (d80041f, full form, class standard). The design
is consult `atrio-20261216-1` (`docs/consults/atrio-20261216-1.md` at e48129b). The grant is 90M central with a 135M
ceiling (`board/decisions/2026-12-16-charter-design-and-grant-v2-7.md`).

**Challenge.**
- **T (code; standard class).**
  - It serves the outcome: without the charter's template, the intake's questions and a `--record` form, the start
    has nothing to write and nothing to check.
  - It must come first, because S and K name its files. It extends the existing parts (the template list, the form
    table, the cap list) and adds no new tool.
  - A wrong choice costs a re-fold of S and K. So T's file names and the charter's field names are fixed here (see
    "Contracts") before S and K open.
- **S (CEO-gated text; standard class).** One rule in its one home (§11): the charter exists, has one writer, is cited
  and never restated, and holds no guess as a fact. It is five places in the standard and nothing more. The simpler
  road, leaving the standard silent and only the skill saying it, fails §13 rule 1: one writer must be a rule every
  role reads.
- **K (CEO-gated skill; standard class).** It is the design's core: the case, the study's guesses, the intake, the
  one page, the writes, the report and re-running. It also carries items 86, 88, F8, F9, F10 and F12, because they
  live in the same file: one file has one writer. Item 90 is one line in another CEO-gated file, under the same go.
  The cost of a wrong choice is the CEO's time in a bad intake. That is why the drills run before his go.
- **None is high-assurance.** No auth, money, personal data or production road. `--record` gains a form, but a form is
  an additive reading, not a changed interface. The reviewer may raise the class (§4 step 3).

**Reused.**
- `skills/atrio/atrio_adopt.py`'s `TEMPLATES` list. Its `None` placement ("the window pastes it") already exists for
  `profile-section.md`, and the charter and the intake both take it.
- `tools/atrio_check.py`: the `FORMS` table, `record_form`, the `_need`/`_part`/`_placeholders` helpers, and `--caps`
  with its `PAGE_CAP = 60`. All three changes are entries in these, never a new mode (the file's own rule at :544).
- `skills/atrio/test_atrio_templates.py`'s `section()` helper and its tie-test style: the standard's words must match
  the template's.
- Brief `-11`'s drill method: a sub-agent that follows the skill from an assembled tree, in scratch
  (`board/briefs/atrio-20261214-11/lanes.md`, "The drill").

**Method and architecture.**
- **No standing rule of the architecture changes.** The consult says so ("Who decides what"): the charter's place and
  class bind through S and K on the CEO's go.
- Templates go under `skills/atrio/templates/`, the standard holds the rule and the template holds the fields (consult
  part 5; §15 rule 4). Models are named by tier in templates and docs.
- **The `charter` form** is picked by the title `# Charter:`. It is checked after the existing pickers, so a record with
  `id:`, `kind:` or `verdict:` keeps its form. Its parts are the template's nine fields. Each content line carries a
  source mark ("the CEO's words", "from the study, confirmed" or "Unknown"). Placeholders fail.
- **The `--caps` line for `<board>/CHARTER.md`** at 60 lines, a WARN like the others. Its comment cites the standard as
  S writes it. The cap and the rule meet on `main` before the tag, because the tag waits for all three lanes.
- **The byte-equal copies** (`tools/` and `skills/atrio/tools/`) stay equal, as the existing copy test holds them.
- **`NOTICE`:** the grill-me entry, with its copyright line copied from the licence at its source, read again by T's
  worker (the brief's grounding, "inferred"). No text of grill-me is copied anywhere.
- **The drills.**
  - **The tree:** an assembled scratch tree: `main` with T, plus S's and K's reviewed heads merged in a scratch
    worktree outside the main checkout (the brief's definition).
  - **The drill agent:** an Opus sub-agent that follows `SKILL.md` from that tree, as `-11`'s did. It plays the human
    from a written persona. Item 88 asks for the most capable tier at high effort for a real window; Opus is the
    nearest a TL sub-agent may run (§1: workers never run on the deepest tier).
  - **The stranger check:** after each drill, a fresh Opus reviewer runs consult part 4's three-question check on the
    drill's result.
  - **Drill 4's fixture is not in this repository** (unverified until rebuilt). It lived in a scratch folder of the
    old TL window. The drill agent rebuilds it from its description in `-11`'s lane file ("The second drill": 13
    files, among them a queue, a roadmap, a root front page, a legacy brief `B-7-export.md`, a lane plan, a consult,
    review notes and decisions). It adds a README that states the purpose and users, so the study has `stated` fields
    to skip. The fixture's file list and hashes go in the drill record.

**Contracts between lanes.** One owner per file, at each time:

| File | Owner | Note |
|---|---|---|
| `skills/atrio/templates/charter.md`, `templates/intake.md` (new) | T | S and K cite these paths and the nine field names as T merges them |
| `tools/atrio_check.py` and `skills/atrio/tools/atrio_check.py`, `tools/test_atrio_check.py` | T | the `charter` form and the cap |
| `skills/atrio/atrio_adopt.py`, `skills/atrio/test_atrio_adopt.py` | T | the template list. It also takes the code halves of item 86 (the "kept BOARD.md" line) and F10 (the docstring says when the levels are pasted, as the code does) |
| `skills/atrio/LOCAL.example.md` | T | item 88. **T opens only after G2 merges or stops**, since G2 changes this file |
| `NOTICE` | T | grill-me |
| `skills/atrio/test_atrio_charter.py` (new) | T, then K | T: ties between the template, the intake's order and the form. K, after T merges: ties between `SKILL.md`'s budgets and order and the intake template |
| `skills/atrio/STANDARD.md`, `skills/atrio/test_atrio_templates.py` | S | the five places, and their ties to the charter template. T adds only its list entries to `test_atrio_templates.py`, before S opens |
| `skills/atrio/SKILL.md`, `skills/roadmap-page/SKILL.md`, `skills/atrio/RELEASE.md` | K | the design, items 86, 88, F8 to F10, F12, item 90's line, and the v2.7 release note |

- **The merge order:** T first, through the merge tool. S and K are built side by side on T's merge and reviewed. The
  drills run on the assembled tree, and their folds are re-reviewed. Then the CTO asks the CEO for his two gos, then S
  merges, then K. The CEO's go binds to the commit where each gated file last changed: before asking, check
  `git log -1 -- <path>` for each one.
- **A drill fault in T's merged code** is fixed on a short fix branch from `main`, reviewed, and merged before the gos.

**Testing.**
- **The floor:** `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 <PY> -m pytest skills tools -q -p no:cacheprovider`, run by each
  worker before the push and by the merge tool at each merge. One test process at a time on this machine.
- **Lane T:**
  - the `charter` form passes the filled template;
  - planted faults fail: a missing field, a line with no source mark, a placeholder, an over-cap page;
  - a record with `id:`, `kind:` or `verdict:` and a `# Charter:` title keeps its old form;
  - `--caps` warns over 60 and exits 0;
  - `board` lists the two templates and copies neither;
  - the copy test holds.
- **Lanes S and K:** the tie tests above, and each fails when its word is changed (a mutation, run by the reviewer).
- **Independent evidence:** each reviewer produces one piece from the requirements. The drills are the brief's own
  evidence (DoD 4).
- **No live `claude` run is planned.** If one is needed, it is the TL's own, capped under $1 and announced.

**Phases and estimate.** The figures are part 7's, in tokens (`board/briefs/atrio-20261216-1/lanes.md`, 8fca458),
granted at 90M / 135M. Measured at each merge and before each new round; a part past 1.5x goes to the CTO at once.
1. **Planning,** this file, now (inside the TL window's 20M / 30M).
2. **T:** Sonnet worker, Opus reviewer, 20M / 30M. It opens when G2 merges or stops.
3. **S:** 8M / 12M, and **K:** 23M / 34.5M, side by side after T merges. Sonnet workers, Opus reviewers. A lane moves to
   an Opus worker only after a failed round on Sonnet (§1), with the reason recorded here.
4. **Drills 1 and 4,** 9M / 13.5M each, on the assembled tree, with their folds and stranger checks. Drill 4 adds about
   0.5M to rebuild its fixture, inside its buffer.
5. **The gos** (the CTO and the CEO), then S's and K's merges, the report, and the docs named for the Architect.

## Lane states
- 2026-12-16: planned. T waits for G2 (brief `atrio-20261215-1`): its fresh delta review is running. Nothing is open.
- 2026-12-17: scope `/cto/2` (46f51bc): lane S also adds one rule to STANDARD §10. The CEO may set a standing token envelope per item and per period. Inside it the CTO grants and raises without asking and reports each period. The current figures live in the project profile, and the 1.5x alarm stays. It is one sentence, inside S's estimate, and goes into S's worker brief.
- 2026-12-17: scope `/cto/3`: v2.7 also carries the compaction rules (`board/decisions/2026-12-17-compaction-rules-in-v2-7.md`), once consult `atrio-20261217-6` is answered. The standard text goes in S, the gauge in a code lane the TL places, `/compaction-roleopt`'s skill in K, and the consult's tests come first. A re-estimate follows the consult. The grant may rise to at most 180M central inside the CTO's envelope.
