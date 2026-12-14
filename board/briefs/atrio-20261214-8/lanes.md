# Lanes of brief atrio-20261214-8 (the work mechanism in /atrio)

Written by the TL. Scope: `-8/cto/3`, the Architect's consult `docs/consults/atrio-20261214-9.md` (4b81257),
section 3 items 1 to 5 and section 5's answers.

## The plan: two lanes side by side, standard class
- **W1, the board templates and `/atrio`'s wiring** (Sonnet worker, Opus reviewer):
  - **The templates under `skills/atrio/`:**
    - the backlog (four levels in §14 rule 1's order, a header pointing to the profile, the kit's item fields:
      id, level, size, class, estimate central and buffered, and the measured cost on acceptance);
    - the board's folders;
    - the CEO's page (§13 rule 6);
    - a state file born with §8's eleven headings;
    - the architecture's standing-rules page, named `docs/architecture.md` in the project, with the five headings of this
      repository's copy (485ddfe), word for word: the module map and its boundaries; conventions; the interfaces
      between modules; the dependency list; decisions,
      named by one line in the profile.
  - **A test** ties the templates to the standard's wording.
  - **The profile:** its P0 to P3 section, and one line in `skills/atrio/LOCAL.example.md` on the transcripts as the
    only cost record (the harness keeps them 30 days unless the setting is raised).
  - **`SKILL.md` wiring** in modes A and B, with mode A's mapping table.
  - **The release note** gains these, still v2.5.
  - **The drill in scratch projects:** a mode B run, and a mode A dry run on a project with an existing board.
- **W2, the cap check** (Sonnet worker, Opus reviewer):
  - `tools/atrio_check.py --caps`: the caps of §13 rule 7 for the state files and the CEO's page. It warns and never
    blocks.
  - Its byte-equal copy in `skills/atrio/tools/` (the copy test holds).
  - The boot-line wording that calls it, handed to W1 for `SKILL.md`.
  - W2 merges first, because W1's text names `--caps`.
- **Room for the next brief** (brief-building, consult `atrio-20261214-10` §5, 4dca14f; the CTO's note, no scope
  change): W1's copy step and its tie test take the templates as a list, so a later `brief.md` is one more entry.
  W2's `--caps` is one mode among siblings, so a later `--brief` is added beside it without reshaping the check.
- **Who owns which files:**
  - **W1:** `skills/atrio/SKILL.md` (CEO-gated), the new templates and their test, `RELEASE.md`,
    `LOCAL.example.md`.
  - **W2:** `tools/atrio_check.py`, its tests, and `skills/atrio/tools/atrio_check.py`.
- **The CEO's go:** on the commit where `SKILL.md` last changed, checked against `.claude/atrio.json` and
  `git log -1 -- <path>` before the head goes to the CTO.

## The estimate, in tokens (all four usage fields, sub-agents included)
**Measured basis (today):**
- **Lane 2 (Sonnet, the installer):** about 8M, with a FAIL and a fold.
- **Lane 3 (Sonnet, a new skill):** about 10M.
- **Lane 1b (Opus, `/atrio` arming):** 23M.
- **The TL window:** about 0.5M a request at this window's 520k context, falling to about 0.2M after its compaction,
  which comes near 650k during this brief.

| Part | Central | Buffered (x1.5) | How |
|---|---|---|---|
| W1: templates, profile, `SKILL.md` wiring, mapping, release note, drill | 19M | 28M | build 8M; 2 folds x 2.5M; 2 reviews x 3M |
| W2: `--caps` and its copy | 10M | 15M | build 4M; 1 fold 2M; 2 reviews x 2M |
| The TL window | 20M | 30M | about 60 requests, half of them before the compaction |
| Planning, spent | 3M | 3M | the reading, the consult and this estimate |
| **Total** | **52M** | **76M** | |

- **Not counted:** the Architect's consult -9 and its docs after the merges (its own window). Also outside this brief:
  the repository's own rules page, which the consult prices at 3M central, 4.5M buffered.
- **Measured at each merge.** A part past 1.5x goes to the CTO at once.

- 2026-12-15: W2's third round reviewed at `93324313`: PASS-WITH-MINORS (`board/reviews/issue-atrio-20261214-8-caps-93324313.md`).
  The Must-fix is resolved, as a real probe shows. **Finding for the CTO's backlog:** no test covers the inner guard
  of the "could not be checked" line in `--caps` (`tools/atrio_check.py:516-519`); one where every print fails would.
  It was not folded, under the no-polish rule. W2 merges next, then W1 on the go at `4b181d31` (`-8/cto/7`).
