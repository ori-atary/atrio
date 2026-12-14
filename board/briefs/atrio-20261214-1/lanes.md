# Lanes of brief atrio-20261214-1, and the joint plan of briefs -1, -2 and -3

Written by the TL. The briefs are the record of scope. This file holds the plan the three run on side by side from
Wednesday, the estimate of brief -1, and the TL window's share of all three. Briefs -2 and -3 have their own
lanes.md for their parts. The Architect's advice is `docs/consults/atrio-20261214-1-tl-1.md` (ae0284a).

## Three decisions for the CTO before the grants
**Ruled at 0ef5360:** decision 1 by `-1/cto/2` (three config keys: the check command, the integration branch,
and where the records live, on the integration branch or on another branch; nothing else configurable; this
repository keeps today's values); decision 2 by `-3/cto/3` (no new dependency; the reviewer renders in a browser);
-2's link moves only after the CEO's `/atrio` window re-points the hooks (`-2/cto/2`, item 66). Decision 3 is open;
the figures keep its recommendation. The text below is the question as it was asked.

1. **Brief -1: how far the merge tool reaches an adopter.** Today `tools/merge.py` is fixed to this repository:
   `pytest skills tools`, `main`, the records under `board/reviews` and `board/decisions`, `board/**` main-only, and
   a pytest marker. The guard holds the same record paths.
   - **Recommended: a fixed shape.** An adopter has `board/` and `main`, and only the required check's command (and
     the marked-test command, or none) comes from the config `/atrio` writes. This is the smaller change to a
     high-assurance tool, and it matches STANDARD §12's default board.
   - **The alternative: everything configurable** (board folder, branch, record paths in the tool and the guard).
     About +15M central, +23M buffered, and one more review round.
2. **Brief -3: the render test.** The source's render test runs the page's JavaScript in `jsdom`, a package from
   npm, and a new dependency needs the CEO's go. The fill and check scripts are ported to Python either way, as the
   Architect advises.
   - **Recommended: no new dependency.** The reviewer renders the page as its own evidence at each change of the
     template.
   - **The alternative:** a development-only dependency, with a pytest wrapper that skips where Node or `jsdom` is
     absent. About +2M, and the suite's skipped count rises.
3. **Brief -2: where the release notes live.**
   - **Recommended:** the version and the notes in one small file inside `skills/atrio/`, so the installer
     delivers them and the upgrade audit can read them. The road goes on a page in `docs/`. Lane -2 owns that one
     file; lane -1 owns `skills/atrio/SKILL.md` and takes -2's upgrade-audit paragraph as a hand-over.
   - **The alternative:** the notes in `docs/` only. The audit then names two versions and points to the public
     page, and -2 stays out of `skills/atrio/`. About 1M less.

**Decision 4, ruled by `-1/cto/3` (ababae4): no 1c.** The two limits are named and documented; the records are
read again just before the push, best effort. Decision 3 is ruled by `-2/cto/3`: the version file goes inside
`skills/atrio/`. The question as asked: Where the records sit on another branch, a
second checkout holds them, and the guard does not cover a second checkout today (`tools/atrio_guard.py`). The
records branch must also be listed in `no_push_to`.
- **With 1c:** the guard learns that place, so who writes records there is enforced. +14M central, its own branch
  after 1a.
- **Without 1c:** the rule is written down as policy, and the limit is named in the docs and the adoption report.
  Only 1a's +4M.

## The joint plan from Wednesday
- **One TL, four branches, three lanes.** Merges run one at a time through the merge tool, with its run lock.
  Holds stay as ruled (`atrio-20261213-4/cto/3`).
  - **Lane 1** (brief -1, high-assurance; worker on Opus per STANDARD §1, reviewers on Fable):
    - **1a, the check and the merge tool's three config keys** (`tools/`): rebuild the check parked at c6bf79f on
      today's tree, carrying its three new files and redoing the probe split in `tools/merge.py` by hand. Then the
      three keys of `-1/cto/2`: the required check's command, the integration branch, and where the records live
      (a path on the integration branch, or a path on another branch, read from that branch on the remote). The
      guard's fixed record paths and the board-only re-merge follow the same key. This repository's config keeps
      today's values, and its suite proves its behaviour unchanged.
    - **1b, `/atrio` copies and arms** (`skills/atrio/SKILL.md`, CEO-gated): the four-file copy in
      `.claude/atrio/tools/`, the upstream record with a hash per file, the tracked hook, the ignore rule for
      `seats/` only, both modes, backlog item 28, and the drill. It starts on 1a's merged head.
  - **Lane 2** (brief -2, standard; worker on Sonnet, reviewer on Opus): the release road, the version file, and
    `install.py` installing a release and linking every folder under `skills/`. That last change removes lane 3's
    need to touch the installer.
  - **Lane 3** (brief -3, standard; worker on Sonnet, reviewer on Opus): a new `skills/<name>/` only.
- **Who owns which files:**

  | Lane | Owns | Leaves alone |
  |---|---|---|
  | 1 | `skills/atrio/SKILL.md`, `tools/atrio_check.py` and its tests, `tools/merge.py`, `tools/test_merge.py`, `tools/atrio_guard.py` if needed | everything else |
  | 2 | `install.py`, `install.ps1`, `tools/test_install.py`, the version file in `skills/atrio/`, a new `docs/` page for the road | `SKILL.md` |
  | 3 | its new folder | everything else |

  The Architect keeps every other docs page. `pytest.ini` is touched only by the lane that adds a marker, and is
  merged first.
- **One README draft.** Lanes 1 and 2 each draft their wording in their lane file. The TL joins the two drafts into
  one for the CTO before the CEO sees either.
- **The machine step of -2** (the skills link moves to a release): the Architect's way is to re-point this
  repository's four gauge hooks at the main checkout first. Those hooks are under `.claude/`, so that is a governing
  act in the CEO's `/atrio` window, with the old lines kept as the way back. It runs only after the CTO tells the
  CEO. It is not a lane's work and is not in the figures below.
- **The live run:** one capped `claude -p` run of the TL's in a scratch project, for 1b's wiring (the hook runs, the
  interpreter variable reaches it, the role command claims the seat). Every per-role refusal is shown by running the
  copy as the hook runs it, and each pasted line is labelled "as the hook runs it" or "live".
- **Lane T of brief -4 stopped** at its measure, so `tools/test_merge.py` has no other writer.

## The estimate, in tokens (all four usage fields, sub-agents included; recommendations taken)
**The measured basis:**
- **Brief -4's lane M** (high-assurance, merge tool, Opus worker): 33.7M. That was 22.1M of build and fold, plus
  Fable reviews of 8.4M (independent evidence) and 3.2M (delta).
- **Brief -4's TL window:** 40.5M for two lanes, three reviews, two merges, the planning and one compaction.

**Brief -1:**

| Part | Central | Buffered (x1.5) | How |
|---|---|---|---|
| 1a: check rebuilt, probe split, three config keys | 34M | 51M | build 14M (records read again just before the push, and the records commit named in the merge message: +2M); 2 folds x 4M; reviews 8M (first, with independent evidence) + 4M (delta) |
| 1b: copy, record, hook, item 28, drill | 30M | 45M | build 11M; 2 folds x 4M; reviews 8M + 3M; live wiring run 0.5M |
| The TL window's share (half) | 30M | 45M | see the window line below |
| **Brief -1** | **94M** | **141M** | |

**The TL window across all three briefs:** about 300 requests at about 200k, which is 60M central and 90M buffered.
The window hands over in place whenever it passes 60 %, which keeps the price per request near 200k. It is charged
half to -1 and a quarter each to -2 and -3, by expected review and merge events.

**Planning, spent before the grants:** about 5M of this window. That is 2.9M measured at 00:47Z, plus the rest of
the writing. The Architect's consult is in its own window. The final figure goes in the report to the CTO.

**All three** (the details are in each brief's lanes.md):

| Brief | Central | Buffered |
|---|---|---|
| -1 | 94M | 141M |
| -2 | 34M | 51M |
| -3 | 35M | 53M |
| Planning (spent) | 5M | 5M |
| **Total** | **168M** | **250M** |

- **The largest single part is the TL window,** at 60M. The way to lower it is fewer review rounds, and that rests
  on the worker briefs.
- **Measured at each merge and before each new round.** Any part past 1.5x goes to the CTO at once.

## State
- **Lane 1a merged** at `5ee8642` (head aee8547a, two Fable reviews): `2857 passed, 3 skipped in 1241.27s`. Spend
  about 38M against 34M central.
- **Lane 1b built** at `52f6343`. On the Architect's option (b): a byte-equal copy of the four files in
  `skills/atrio/tools/`, with a copy test. `skills/atrio/atrio_adopt.py` does copy, drift and arm. `SKILL.md` §4
  (copy, gate, arm) and §5 (upgrade). Item 28 is folded. Re-priced at about 39M central (`-1/cto/6`). A Fable review
  is in flight.
- **The drill** (the worker's, in a scratch project; run as the hook runs it):
  - one refused write per role;
  - a one-character hook change refused at the check;
  - a project with its own PreToolUse hook: arming stops with nothing written;
  - a project with its own SessionStart, UserPromptSubmit and PostToolUse entries: the gate passes, and arming
    inserts only the guard's hooks.
- **The TL's own runs in that scratch project:**
  - **The copied `merge.py`:** `REFUSED: no verdict names issue/drill-1 at fd6f6889...`, exit 2.
  - **One live run** (`-1/cto/6`; Sonnet, `--max-budget-usd 1`, one start; 105,890 tokens):
    - typing the role command claimed the seat, `tl` at generation 1;
    - the project's tracked hooks ran the copied guard from `.claude/atrio/tools/`, which refused the boot's
      governing write: "atrio guard: (role harbor-tl) .claude/guard-probe.txt is a governing path: it changes only in
      an /atrio window the CEO opens (I6)" (live);
    - the "Base directory for this skill" line was **not observed**: `atrio` is marked `disable-model-invocation`,
      so the Skill tool refused it, and only a typed `/atrio` would show the line. The skill does not rely on it; it
      falls back to the config folder's skills link, then asks the CEO.

## Findings outside the lanes, for the CTO to rank
- **The guard does not see git run from inside a script** (lane 1b's worker): a setup script that ran `git push`
  through Python's subprocess pushed a scratch repository's `main`, which the guard refuses when typed in Bash. It
  was scratch only. The guard reads Bash command text, not what a script does (a known limit of a text guard; worth
  a line in `docs/atrio-guard.md`).
- **Lane 1a's review:** the unnamed type's records lookup runs for every Bash call. On a malformed adopter config, a
  read-only call is denied (fail-closed).
- **Lane 1a's review:** an adopter's merge commit says "Merged by tools/merge.py", and before arming an adopter's
  merge refusal names `tools/atrio_guard.py`.
- **Lane 1b reviewed** through three rounds on Fable:
  - **52f63430:** three Should-fix, folded;
  - **a6676387:** one Should-fix, folded;
  - **6245c2a2:** PASS-WITH-MINORS, no Should-fix. This is the head for the CEO's go (`skills/atrio/SKILL.md` is
    CEO-gated).
  - **Filed, not built:**
    - no test reaches the branch of `arm` that names a file it could not put back;
    - in the ATRIO repository itself, `SKILL.md` §4's steps 3 and 4 name an absent copy (both stop safely with
      exit 2).
- **The README drafts for the CEO, joined** (the README is the CEO's text; nobody edits it):
  - **"Establish your first Trio"** (lane 1b): "The generated configuration includes the three leadership roles,
    their context handover skills, worker and reviewer definitions, persistent role state and context monitoring.
    `/atrio` also copies the role guards and the merge tool into your project, records which ATRIO release they came
    from, and switches them on only after a check passes. A hook your project already has is never changed; one that
    would sit beside the guard's is left for you to decide."
  - **The install steps** (lane 2; see `board/briefs/atrio-20261214-2/lanes.md`, "Drafts"): the installer installs a
    numbered release and says which. Before the first tag, it installs from the checkout with a notice (`-2/cto/5`),
    so that sentence needs a clause until v2.3 is tagged.
- **Lane 1b merged** at `f5bf3ef` (head 6245c2a2; the CEO's go names a6676387, where `SKILL.md` last changed):
  `2891 passed, 3 skipped in 1358.08s`. Board commits that landed during the run were merged over (tested base
  64edc9b, merged onto 16da857).
  - **The first run was refused (exit 2):** the go records named the branch heads, but the tool binds a go to the
    last commit on the gated path. The CTO corrected them at 64edc9b.
  - **The Definition of Done of brief -1 is met:**
    - both parts merged on fresh verdicts;
    - the drill's refusals and the live run are pasted above;
    - the README wording is drafted;
    - the Architect has the docs lists.
  - **Still to do:** the "Establish your first Trio" text in `README.md`, approved by the CEO, as a docs-only branch
    under its own go after the `/atrio` window's release.
- **Spend at this merge** (since planning began at 00:30Z; all four fields, each message id once):

  | Part | Used | Central |
  |---|---|---|
  | Lane 1a | about 38M | 34M |
  | Lane 1b | 23.2M | 39M re-priced |
  | The TL window, all three briefs | 48.4M | 60M |

  - **All three briefs together:** 130.1M against the 176M grant.
