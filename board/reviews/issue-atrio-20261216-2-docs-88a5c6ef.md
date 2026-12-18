---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-docs
head: 88a5c6efb8eb411604670842296d72a69a21a255
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261216-2-docs at 88a5c6ef

Lane Docs' code part of v2.7 (`/cto/46`, `/cto/50`, `/cto/53`, `/cto/55`): four commits on main at 09775a2, code class.
A fresh Opus reviewer read the head from an export and a detached worktree (removed, `git worktree prune` run) and wrote
nothing in the repository. The worker ran on Sonnet. Recorded by the TL from the reviewer's report.

**What this change does.** The guard is not touched.
1. **Guard test row:** one new row in `test_a_hidden_merge_or_push_is_read`, an arithmetic expansion nested in a command
   substitution inside double quotes.
2. **Fold-words test:** "the backup aside, as a fault" required in mode A step 7, and "git diff" in mode B.
3. **`atrio_startload.py`:** `git ls-files` runs with every `GIT_*` variable removed from its environment, plus
   `LC_ALL=C`; tests pin `timeout=20`, `LC_ALL`, the removal and the case-insensitive `claude.local.md` rule.
4. **`atrio_check.py --board`, the refresh line:** the whole line is read; text after the date that is not a clock one
   space (or `T`) away gives a STALE line; a word of punctuation only ends the time and the next word is judged;
   `local <zone>` counts as a zone; an hour over 23, or minutes or seconds over 59, gives STALE "cannot be read"; a test
   pins the closing line `FAIL  board records: 1 stale (1 warning)`.
5. **`--board`, accepted briefs:** a brief with a `## Product acceptance (CTO)` heading whose first paragraph begins
   `**Accepted` is no longer warned about a missing `items:` line; sent back, or no such part, still warns.
The copy under `skills/atrio/tools/` equals `tools/`.

**Stage 1.** Pass: value and placement are the brief's own; the class is right.

**Read.** `git diff 09775a2..88a5c6e` in full; the four commit messages; STANDARD §5 and §6; `/cto/46`, `/cto/50`,
`/cto/53`, `/cto/55` and the Lane Docs lines; the findings fixed (`83-c2015133` S1; `107-fe2870af` S1; `107-b7fa5a2b` nice
4-6; `records-349bafda` S1, S2, nice 4); `skills/atrio/templates/brief.md:41-43` and `templates/BOARD.md`;
`docs/atrio-check.md:183-206`; the 9 briefs that still warn.

## Must fix
None.

## Should fix
1. **The `--board` help text no longer matches what the check does** (`tools/atrio_check.py:36-40`, and its copy): it
   still says every brief needs an `items:` line, and that only "a zone after it" makes a refresh time STALE. Smallest
   fix, both copies: "except a brief whose product acceptance is recorded", and "other text after the date, or a clock
   out of range, is a STALE line".

## Nice to have
2. **Two zone spellings still pass silently** (`_zone_in`, the `word.lower() == "local"` branch): `2026-12-18 08:30 local,
   UTC` and `… 08:30 local time UTC` give "ok, none stale" (reproduced on a page from the shipped template). The zone
   after `local` is looked for only when the word is exactly `local` and the zone is the very next word. Strip trailing
   punctuation from the `local` word, and skip one `time` word, before looking for the zone. Rare, and wrong only west of
   UTC in the evening.
3. **The docs are now wrong in three places** (`docs/atrio-check.md:184-186`, `:191-193`, `:206`): "Any other word there
   is read as a zone" (text after a date with no clock, and a clock out of range, now give "cannot be read"); the `items:`
   warning section and "A closed brief ... warns until someone edits it" need the accepted-brief exemption. Docs-class:
   Lane Docs' text part.
4. **Nine briefs still warn because their acceptance is in an older form** (not a fault: `/cto/55` and the template name
   the `## Product acceptance (CTO)` form): `## Acceptance` in `atrio-20261212-1`, `-3`, `-4`, `atrio-20261213-3`; a
   "(ruling, acceptance)" message in `atrio-20261213-1`, `-2`; other headings in `ceo-trio-20261211-1`, `-2`, `-3`. A
   ruling on the older forms, or an edit to those briefs.

## Not checked
The full suite; any live hook or gauge run in a role window; real time zones other than this machine's.

## Evidence
- Head: `git rev-parse origin/issue/atrio-20261216-2-docs` = `88a5c6efb8eb411604670842296d72a69a21a255`; merge base
  `09775a2`.
- Scope: six files; the diff limited to the guard (both copies), `*SKILL.md`, `*STANDARD.md`, `README.md`, `.claude` and
  `.mcp.json` is empty. `diff -rq tools skills/atrio/tools`: no shared file differs.
- Targeted tests (the seven named files): 1 failed, 1509 passed, 1 skipped in an export (the name check needs a
  checkout); `tools/rename/test_name_check.py` in a detached worktree: 53 passed. Together 1510 passed, 1 skipped.
- Mutations, each alone, each caught: G1 `:1497` back to `["arith", 1]` (1 failed); F1 "the backup aside," removed (1
  failed); F2 mode B's `git diff` removed (1 failed); S1 exact `!= "CLAUDE.local.md"` (1 failed); S2
  `env = dict(os.environ)` (2 failed); S3 no `timeout=20` (1 failed); S4 no `LC_ALL` (1 failed); B1 accepted briefs warned
  again (1 failed); B2 sent-back briefs exempt (1 failed); B3 the closing line without "(N warnings)" (1 failed); B4 no
  range check (8 failed); B5 unreadable text after the date as the date alone (10 failed); B6 `local UTC` as local (2
  failed); B7 no punctuation skip (2 failed).
- `--board` on the main checkout, read-only: the head's check 9 WARN, "ok    board records: none stale (9 warnings)",
  exit 0; the base's 24 warnings; `Refreshed: 2026-12-18 10:05 local.` passes; `git status --short` empty after.
- Pages from `templates/BOARD.md` (one decision dated 2026-12-17): `2026-12-18 08:30`, `… 08:30 local`,
  `- 2026-12-18 08:30 local, by the CTO`, `2026-12-18`, `2026-12-18T08:30` pass; the template's placeholder gives the
  existing "no Refreshed: line" STALE; `2026-12-18 (after the merge)` and `2026-12-18: after the merge` give STALE "cannot
  be read" (the new rule); `… 08:30 in local time` gives "names a zone", as before; `… 08:30 local, UTC` and
  `… local time UTC` pass silently (Nice 2).
- The template's unfilled acceptance line `**<Accepted or Sent back>,**` begins `**<`, so a brief copied from it does
  not count as accepted.
- No drive path, user folder or secret in the commit messages or added lines.

**Verdict:** PASS-WITH-MINORS, at `88a5c6efb8eb411604670842296d72a69a21a255`.
