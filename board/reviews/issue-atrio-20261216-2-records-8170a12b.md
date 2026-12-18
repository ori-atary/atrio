---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-records
head: 8170a12be3d7168c45ea6d43aa927c9e29287e5a
stage: 2
verdict: FAIL
must_fix: [1, 2, 3]
ceo_only: []
---
# Review: issue/atrio-20261216-2-records at 8170a12b

Lane Records of v2.7 (backlog items 111 and 112), round 1, code class. A fresh Opus reviewer read the head in a scratch
clone and wrote nothing in the repository. The worker ran on Sonnet. Recorded by the TL from the reviewer's report.

**What this change does.** `tools/atrio_check.py` (and its byte-equal copy under `skills/atrio/tools/`) gains a
`--board` mode printing one `STALE` line, with its owner, for each of three faults: `BOARD.md` refreshed before the
newest decision, go or grant; a brief dated 2026-12-18 or later with no `items:` list; a lane in a lane file's "## Lanes"
list with no state line. `--record` takes the last two as FAILs. `tools/merge.py` (and its copy) refuses a lane merge
when the lane's newest state line is older than the newest commit of the verdict it merges on, in `build()` and again in
`records_before_push`; it is silent with no verdict, no lane file, no "## Lanes" list or no entry naming the branch.
`skills/compaction-roleopt/roleopt_gauge.py` runs `--board` in a subprocess with a 15 s limit at a role's boot, on a
re-boot and at most every 30 minutes, printing up to five stale lines. `tools/test_release_payload_words.py` fails when
any tracked file under `skills/` names a word on its list, in its name or text, in any case.

**Read.** STANDARD §5, §6 and §13; `/cto/32`, `/cto/33`, `/cto/34`; the decision
`board/decisions/2026-12-18-tools-read-what-atrio-keeps.md`; the lane file on main; the full diff; the callers in
`merge.py`; the templates `brief.md`, `BOARD.md` and `lanes.md`; the gauge's hook wiring in
`skills/compaction-roleopt/SKILL.md`; `.claude/atrio.json`.

**Stage 1 (value and placement).** Pass. Every part serves `/cto/33` or `/cto/34`, each in the tool that owns the record,
with no new tool or dependency; code class is right; no CEO-gated or governing path; the copies are byte-equal.

## Must fix
1. **`--board` compares the page against the wrong decision when two share a day** (`tools/atrio_check.py:1259`, `:1272`):
   the newest decision is chosen by `(date, name)`, so on one day the alphabetically last wins, not the last committed
   (today's board has this shape). A fixture with decisions committed 04:20 and 04:51 and the page at 04:40 says none
   stale. On the same day the page's own `Refreshed:` time is never read, so a typo commit counts as a refresh. Fix: on
   the page's day, compare the page with the latest git stamp of every decision dated that day.
2. **The shipped check fails briefs written from the shipped template** (`ITEMS_FROM`, `tools/atrio_check.py:781`): the
   file ships to adopters, and `skills/atrio/templates/brief.md:1-8` has no `items:` key, so a filled template dated
   after the cutoff fails `--record` and is stale under `--board`, and the gauge would show it to every role of every
   adopting project. Fix: add `items:` to the brief template, or hold the rule to this project; a scope question for the
   CTO.
3. **`--board` cannot read the shipped BOARD template's refresh form** (`REFRESHED`, `:1197`, against
   `skills/atrio/templates/BOARD.md:17`'s `## Refresh time` heading): a page from the template is stale for ever. Fix:
   also read the first dated line under `## Refresh time`, with a test on the template.

## Should fix
4. **A rebase can make the merge tool refuse an honest merge** (`tools/merge.py:939` dates the verdict by `%ct`, which a
   rebase rewrites). Fix: `%at`.
5. **A slow board check can cost the gauge its own lines** (`BOARD_TIMEOUT_S = 15`, `roleopt_gauge.py:106`, equal to the
   hook's whole 15 s, while each git call may take 30 s): the harness kills the hook and the core line is lost. Fix:
   about 5 s (a normal run took 0.46 s).
6. **The merge tool is silent when the "## Lanes" list does not name the branch** (`merge.py:936-938`): a lane opened
   and left out of the list merges with no line. Silence without a list is sound; with a new-form list, refuse (or at
   least print a line) when the branch is not in it.

## Nice to have
7. The gauge's outer fault guard is untested (`roleopt_gauge.py:672`: `except ZeroDivisionError` passes all tests).
8. `skills/compaction-roleopt/test_roleopt_board.py:24`'s `REAL_TOOLS` breaks in an installed copy; use
   `parents[1] / 'atrio' / 'tools'`.
9. One minute of tolerance between a state line and a verdict committed together.
10. Docs made untrue, for the Architect at the merge: `docs/merge-tool.md` (its refusals), `docs/atrio-check.md` (the
    modes).

## Evidence
- Tests in a scratch clone at the head: the lane's three new files and `skills/compaction-roleopt`, 315 passed; the name
  check, skill copy, `test_atrio_check.py` and `test_merge_config.py`, 259 passed; `tools/test_merge.py`, 290 passed, 3
  skipped. The worker's earlier 16 failures do not recur.
- `--board` on a clone of main: none stale, exit 0, 0.46 s (right today). `--record` on main's lane file and brief: ok.
- The merge rule against main's lane file: K, S, T, Guard and Gauge pass; 83 and Records refuse until a newer line is
  written, as intended; 107 is never checked, its list entry naming no branch at the time. CRLF and a same-minute line
  pass; a project with no board or no git prints ok.
- Mutations: 19, 18 caught; the gauge's outer `except` survives (Nice to have 7).
- Privacy: no machine path, personal data or sub-project name under `skills/`; the words appear only in the test file.

**Not checked.** A live hook run of the gauge in a role window, the full suite, and the copies inside an installed
adopting project beyond the template fixtures.

**Verdict:** FAIL, at `8170a12be3d7168c45ea6d43aa927c9e29287e5a`.
