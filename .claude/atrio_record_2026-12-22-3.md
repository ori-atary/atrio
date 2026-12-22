# Record of the CEO's /atrio window, 2026-12-22, third (the role texts for v2.8; no second Team Lead)

**What the CEO asked for,** in the CEO's words: "/atrio Follow (the prepared folder)/window-steps.md. No audit." The
steps put three questions to the CEO. The answer, at about 19:20 local:

> Yes to 1 and 3, and not now for 2, as the benchmark presented poor results that we need to stop for a second and not
> expand the current situation.

| Question | Answer |
|---|---|
| 1. Apply the role texts, commit and push | yes |
| 2. Open a second Team Lead named `plugin`, and change two settings files for it | not now |
| 3. Fix two out-of-date passages in the private profile | yes |

## What changed

Tracked, commit `d836ea3`, nine files, on top of `b4b296a`:
- the three role skills, `.claude/skills/atrio-{cto,architect,tl}/SKILL.md`: twelve short rules stand in each skill and
  the longer parts of the standard are read before the act they govern, not all at every boot; the guard's test is named
  exactly; one commit for each event; the Team Lead runs its brief alone and the CTO does not step in; at a boot the CTO
  reads only the backlog's opening lines and P0 rows;
- the three `-oldtonew` skills: a state file holds at most about 150 lines and 10,000 characters;
- `.claude/agents/atrio-worker.md` and `atrio-reviewer.md`: each lists what it assumed and what it did not check;
- `.claude/atrio/PROFILE.md`: the public check exists, `.github/` needs the CEO's go, one repeated sentence is gone.

Outside the repository: `~/.claude/atrio/LOCAL.md`, two passages (which tools read its values; the Team Lead's old
fallback). Backup: `~/.claude/atrio/LOCAL.md.bak-20261222`. A comparison with it showed those two places only.

**The way back:** `git revert d836ea3`; for the profile, copy the backup over the file if it was not changed since.

## Installed and verified

Nothing by a live observation in this window: no guard refusal was met or provoked here.

## Installed, unverified

- The new texts read exactly as prepared: the prepared folder's `check.py --part a --base b4b296a` ended `0 FAIL`.
  No role has booted on them yet. The next boot or re-boot of each role shows whether they work.
- The guard's hooks and settings are as they were: each role skill kept its frontmatter, and `settings.json`,
  `atrio.json` and `roleopt.json` are unchanged. The first boot test after this shows the refusal.
- Tests, with `<PY> -m pytest`, each a selection by name:
  - `tools/test_atrio_governing.py`: 18 passed, 380 deselected
  - `skills/compaction-roleopt/test_roleopt_named_seats.py`: 1 passed, 89 deselected
  - `tools/test_merge_config.py`: 1 passed, 37 deselected
  - `tools/test_atrio_check.py`: 1 passed, 170 deselected
- The public check on the push was not waited for.

**Unavailable:** branch protection was not looked at here. **Policy only:** spend, the permission mode, and every rule a
main window keeps by itself.

## What the watch list showed

The list of thirteen points is for the first real run of section 7 (a second Team Lead). That section's writes did not
run, so points 5 and 7 to 13 have no result.
- 1, no audit, study or arming: held.
- 2, the gauge is checked before any write: held; its hooks run this checkout's file, which holds `def seat_spec`.
- 3, one page, then a wait for the answer: held; every line of part B was shown.
- 4, only the prepared lines change: held for part A, nine files in one commit.
- 6, no state or seat file of the Team Lead moves: held; the window wrote none, and the seat still names the same session.

## Left undone

- The second Team Lead, on the CEO's word: neither settings file was changed, and the two Team Lead skills name no named
  seat. The prepared text for it stays in the prepared folder. It was built against today's files, so a later window
  checks it again before use.
- The full test suite was not run: no tool changed.

## What each role does next

- CTO: end the hold on `main`; file the CEO's answer to question 2 as a decision; keep brief `atrio-20261222-16`
  waiting, since its seat was not opened.
- TL: watch the public check on the push of `d836ea3`.
- Architect: nothing from this window. `docs/gauge-failures.md` stays true, since no setting here uses a named seat.
- All three: take the new texts at the next boot or re-boot.
