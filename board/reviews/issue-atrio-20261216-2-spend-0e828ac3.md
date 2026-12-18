---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-spend
head: 0e828ac3bf86a956c08fa658c22be022fff97097
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261216-2-spend at 0e828ac3

Lane Spend of v2.7 (backlog item 122; scopes `/cto/60` point 3, `/cto/62` point 2), class code: one full Opus review
(`/cto/65`), base c493c9e. Recorded by the TL from the reviewer's own result.

**Verdict: PASS-WITH-MINORS.** No must-fix, two should-fix, seven nices.

**What it does:** `tools/atrio_spend.py` with three views over a project's transcript folder: `spend` (the four usage
fields since a date, each message once by id with the largest value per field, split by seat, their sub-agents and
other sessions), `agents` (one row per sub-agent), `measures` (the Architect's script brought in: boot load,
hand-over cost, step sizes, growth per request, the cost model, its weights named once). Standard library only;
tests on made-up data.

**Stage 1: pass.** It is the measure the retro needs, one tool in `tools/`. On the real folder since 2026-12-16 an
independent count written from the requirements gave exactly the tool's total: 9,388 messages, 1,610,742,370 tokens,
over 401 files; sub-agents attributed to their parent; the seat split right (7 sessions from the seat files, 3 from
the state files; the 6 "other" sessions carry no role command); the folder-name rule matches Claude Code's. No
governing path, no machine path or session id in tracked text.

**Should fix**
1. One odd record stops a whole run, against the docstring's rule 3 (`tools/atrio_spend.py:117`, `:138`; `:360`,
   `:371-374`, `:387`): a valid JSON line with a field of the wrong type (`"message": "x"`, a usage value `"5"`)
   raises. Fix: `isinstance` checks as `scan_file` (`:142-152`) has, and one test.
2. The default state folder ignores the gauge's `ROLEOPT_STATE_DIR` (`:645`, help `:620`;
   `skills/compaction-roleopt/roleopt_gauge.py:182-183`): on a machine that sets it, seat sessions found only in
   the state files fall into "other". Fix: read the variable first, and one test.

**Nice**
- `measures` takes a role's first and last time in file-name order (`:447-448`): use min and max.
- The compaction's output, 23,000 tokens, is an unnamed assumption in the cost model (`:585`): a named constant.
- The state-file count includes other projects' sessions (`:250-251`, `:294-295`).
- `--cutoff` is compared as a raw string (`:479`, `:623`); `--since` is ignored by `measures`.
- Dead code: `times` (`:134`, `:164`).
- The docstring's reading order (`:19`) is not the code's; totals unaffected.
- `spend --json` lists full session ids, and `agents` prints a session prefix and each prompt's first line: say in
  the docstring that only the `spend` text view is meant to be pasted into a tracked file.

**Evidence the reviewer ran:** 18 passed on an export; the independent count above; the two crashes, the date order
and the ignored variable reproduced on made-up data; an id shared between a main file and its sub-agent counted
once. Not checked: very long project folder names, the measures against the Architect's original output, the full
suite.
