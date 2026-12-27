---
brief: T-18
branch: issue/T-18
head: f15ce88cac2a53413a33677746920a1c85d3db94
round: 1
stage: 2
verdict: FAIL
must_fix: [1, 2, 3]
ceo_only: []
reader: a5d864e9ecea118bc
---

**What it does.** `/atrio` is written anew for a project without roles. `roles` now also writes the project's profile and respects a `BOARD.md` at the project's root. Both file lists are held by a test.

**Should it be there?** Yes. It is what the ticket and the design ask for. Every changed file is in `area`, none is under `not`.

**Key results**
1. *One run brings everything, and a role boots:* true as far as the programs go. I ran `copy`, `roles` and `board` in a made-up project with another board folder, a protected branch, a root `BOARD.md` and an own `docs/architecture.md`.
   - All files came, and the project's own files stayed.
   - A second run before arming changed nothing.
   - The ticket program worked, and the check before arming failed only on the gauge hook that I had not written.
   - The boot is for the live run.
2. *The page names every file:* true for the project. I compared git's status with the list by hand, and the test does the same after arming. For a plugin install see 6.

**Must fix**

1. **`/atrio` no longer has a road for its most frequent use: the CEO changes a rule, a setting or a page.**
   - *Where:* `skills/atrio/SKILL.md`, section 1, step 1. A project that `/atrio` set up is sent to section 6 or 7 only. Every other project with roles gets "say so and stop. Nothing is written."
   - *What goes wrong:* this repository has no `.claude/atrio/roles.json`, so it falls under "stop". Yet the records of 2026-12-22, 12-25 and 12-26 under `.claude/` are all such windows ("/atrio apply ...", "Follow ... No audit").
   - The standard (line 130), the Architect's page (the list `risky`), the new profile ("changes only in an `/atrio` window") and the guard's refusals all send the CEO there. In a new project, "add this path to `risky`" has no section.
   - The CTO's note in T-41 moves the audit there, not this.
   - *Smallest mend:* one more case in step 1, for any project with roles. If the CEO names a change, show each line as it is and as it will be; on the yes write, commit, push and record. Have a test hold it.

2. **Three docs sentences become untrue with this merge.** "Docs true" can be met before it.
   - `docs/architecture.md`, line 103: "The text of `/atrio` still names the old place until ticket T-18."
   - `docs/architecture.md`, line 222: "`/atrio` (`roles` not yet)".
   - `docs/atrio-check.md`, line 111: a role skill that `/atrio` drafts calls `--caps` at its boot, "the skill's mode B step 2". That section is gone, and no role template calls it.
   - *Mend:* these three places. Both files lie outside `area`, so add them there. `docs/releases.md` and `docs/adopting-existing-roles.md` belong to T-41 by the CTO's note and are no finding.

3. **Three new refusals in `roles` have no test** (`docs/trust.md`, part 1). I took each out of `atrio_adopt.py`, and the 110 tests on roles, pages and profile stayed green. No other test names them.
   - The profile would hold a sign that the merge tool refuses. It can be reached: `\u2014` written as an escape in `required_check` passes the check of `roles.json`, and only this line stops it.
   - Git ignores `.claude/atrio/PROFILE.md`.
   - `templates/profile.md` is missing.
   - *Mend:* one case for each in the tests that hold the same refusals for the role pages.

**Should fix**

4. **A setup that breaks off after arming and before the commit has no way on.** The text covers only "before arming". Run again, `roles` stops because the hook lines make the pages differ, and `arm` stops at its gate. The setup stays uncommitted, and the merge tool refuses every merge. *Mend:* "after arming: go on at step 9". *Read in the code and in T-33's result, not run.*

5. **"`autocompact` and `models`: from `LOCAL.md`" fails with a profile that exists already.** The part "Models of the agents" is new in the example, and an existing profile is never edited, so an earlier installation lacks it. *Mend:* "where it names none, ask".

6. **On a plugin install the page is not whole.** It calls the gauge's copy "the one file outside the project". Section 0 may already have written `atrio/LOCAL.md`, without a question and before the page. *Mend:* name that file on the page too.

7. **For the CTO's list, outside this area:** with a `BOARD.md` at the root, `tools/atrio_meeting.py` (`waiting`) reads only the board folder's page. Each meeting then says that it cannot see what waits. Only the notes say so; no ticket does.

8. **A number lost its test.** `skills/compaction-roleopt/SKILL.md` still says "the harness gap of 34,000 tokens". The assertion that held this sentence went with the old sizing test. *Mend:* one line against `GAP_DEFAULT`.

**Old tests**
- *Taken out of `test_atrio_charter.py`:*
  - the spawn lists keyed by seat kind
  - the backstop and the measured peaks
  - how workers are selected
  - the cap clause
  - the charter in the CTO's write list
  - the drain bound
  - the role skill template
- *Changed in `test_atrio_charter.py`:*
  - the intake's order, its number of questions, what a question fills, and the words of an Unknown
  - the budgets, without mode A
  - the check that `SKILL.md` does not restate the charter's fields
- *Changed in `test_atrio_startload.py`:* the start-load text, the fold words, the numbered steps.
- *Changed in `test_atrio_templates.py`:* `intake.md` is no longer excused for old words.
- *Changed in `test_atrio_adopt.py`:* the profile among the written files, `NOT_WRITTEN`, one filter.

The texts they held are gone, as the ticket asks, except for 8.

**Do the new tests hold?** Nine other breaks in the new code each turned a test red: six on the root page, three on the profile.

**Runs**
- `skills/atrio`: 359 passed, 1 skipped.
- Installer, plugin build, skill copy, docs and two files of gauge tests: 224 passed. Two failed only because my copy was no git repository; their file passed in the worktree.

**Load:** one window and one project at a time. Nothing here grows.

**Not checked**
- Arming by my own hand: the guard refuses this seat the local settings file, so I rest on the project's tests.
- A commit, push or merge in the made-up project, for the same reason.
- `tools/plugin_check.py`, a live session, Linux and macOS, and the whole suite.