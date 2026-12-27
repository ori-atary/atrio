---
brief: T-18
branch: issue/T-18
head: f15ce88cac2a53413a33677746920a1c85d3db94
round: 2
stage: 2
verdict: FAIL
must_fix: [1, 2, 3, 4, 5]
ceo_only: []
reader: ac0af5e99feaff462
---

The change writes `/atrio`'s text anew for a project with no roles, lets `roles` write the project's profile and take a root front page over, and brings the intake, `/compaction-roleopt`, the example profile and the adopter's page along. It should be there: it is what the ticket and the design ask, all 13 files lie in `area`, none under `not`. It fails on five must-fixes, each a small mend.

## Key results

1. **Not seen: it needs the live setup.** Without a model, I followed section 4 by hand in two made-up projects: a plain one, and one with its own `BOARD.md` at the root and the board in `journal`.
   - `copy`, `roles`, `board`, the gauge's eight hooks as its page gives them (the gauge's `hooks` check: all present) and `arm` all exit 0, ending in `installed`.
   - The boot's commands run from the project's copy: `atrio_tasks.py queue` and `check`, `atrio_check.py --caps`, and the check after arming.
   - Section 6's three commands on the armed project say `unchanged` or `kept` throughout.
   - Not tried: a commit, a ticket made, a merge. My own guard refuses a commit, in scratch too.
2. **True in the plain project, by my own count.** With the real eight hooks, `git status --porcelain --ignored --untracked-files=all` equals the page's block, less the record. Not true on a plugin install's first run (finding 4).

Definition of done:
- **Both pages name every file:** yes. The test that holds them turns red without the change.
- **A further Team Lead:** the three values are in what `roles` writes (`named`, the `{seat}` state file, the allowlist entry not first), and the gauge has `def seat_spec`. Not tried live.
- **The profile is written and `NOT_WRITTEN` no longer names it:** yes.

## Must fix

1. **The record and the filled profile can stop every merge.**
   - Where: `skills/atrio/SKILL.md`, section 5 (the record under `.claude/`, "in their words") and section 4 step 6 (the window fills `.claude/atrio/PROFILE.md` by hand, after `roles` checked it).
   - Mechanism: the project's merge tool refuses a merge while any tracked file under `.claude/` holds a character outside printable ASCII and four signs (`check_invisible_text` in `skills/atrio/tools/merge.py`). A new project's `atrio.json` has no `allowed_text`.
   - Tried: a record with curly quotes, a long dash and an accented letter, asked of the made-up project's own copy. It is classed governing, with six refused characters. I ran no whole merge.
   - Nothing in the setup says so; the first merge refuses. `roles` already holds its own pages to this rule.
   - Smallest mend: one sentence in both places. What this window writes under `.claude/` holds only the merge tool's allowed text, and another sign is written out in words.

2. **The CEO's window for changing a rule has no road.**
   - Where: section 1 step 1. In a project it set up: "section 6 or 7". In any other project with roles: "stop. Nothing is written. (Section 7 alone may still be asked for.)"
   - Who sends the CEO there: STANDARD section 9, the Architect's page (the list `risky`), the guard's refusal, `LOCAL.example.md`, and this change's own `templates/profile.md` ("It changes only in an `/atrio` window").
   - What goes wrong: this repository has roles, the words of 2.10 and no `roles.json`. Its own `/atrio` windows, the last on 2026-12-26, would be told to stop once this text is released.
   - Smallest mend: one sentence in step 1 and in the description. A change to a rule's own file on the CEO's word is done in any project: each line as it is and as it will be, the yes, the record, and where a page has a template or a value in `roles.json`, that too.

3. **Three new refusals in `roles` have no test** (`docs/trust.md`, part 1).
   - The three: git ignores the profile; the profile would hold a refused character; `templates/profile.md` is missing.
   - I took each out in a copy and `skills/atrio/test_atrio_adopt.py` stayed green (173, 155 and 155 passed).
   - All three work by hand. The second is the only thing that catches an escaped sign in a word of `required_check` (`"t\u00e9st"`).
   - Smallest mend: one more parameter in `test_roles_refuses_a_file_git_ignores`, two in `test_roles_stops_on_what_it_cannot_read_or_fill`, and the profile in `test_the_filled_pages_hold_only_what_the_merge_tool_takes`.

4. **Two untrue sentences on pages the change wrote.**
   - `skills/atrio/SKILL.md`, section 3: "on a plugin install, the one file outside the project: the gauge's stable copy". Section 0 writes `atrio/LOCAL.md` in the config folder on such an install with no profile, before the page. Mend: name both.
   - `docs/adopting.md`, "What a project gets": the page says it is for `v2.8` unless a line speaks of `main`. This list does not, and `v2.8` writes other files. Mend: "On `main`:" at its head.

5. **Three sentences outside `area` are untrue through this change.**
   - `docs/adopting-existing-roles.md`, lines 13 to 14: "still names templates that are gone ... until it is written anew".
   - `docs/architecture.md`, line 222: "`/atrio` (`roles` not yet)".
   - `plugins/claude-code/README.md`, line 29: "audits an existing one, or upgrades it".
   - Each is one line. Either `area` grows, or the CTO leaves them to T-41 with a dated line.

## Should fix

6. **The meeting does not see a root front page.** `atrio_meeting.py` reads `<board>/BOARD.md` only, so in such a project it says the CEO's page is not there. The note in `docs/notes/project-copy.md` names it; no ticket allows it. The mend lies under `not`, so it needs a line on the list of finds before a project with a root page is set up.
7. **A condition got lost in `skills/compaction-roleopt/SKILL.md`, section 2.** "A project whose roles are not `/atrio`'s has its own context gauge" now reads as a statement. A project with hand-written role pages and no gauge is sent to "put each role in it". Mend: "Where a project ... has".
8. **A broken sentence in the head of `skills/atrio/atrio_adopt.py`.** Under `roles`, the inserted clause makes it read as if `roles` writes "the values in `roles.json`". `/atrio` sends the window to this head.
9. **One old check was loosened too far.** In `test_roles_writes_the_pages_and_settings_of_a_made_up_project` the exception for "under `tools/`" covers all fourteen files. Narrow it to the profile.
10. **An older `LOCAL.md` has no "Models of the agents".** Step 2 says "from `LOCAL.md`", and the installer never edits a profile that exists. Mend: "where it names none, ask".

## Old tests

The ticket names both text test files as holding sentences of the old text, and its definition of done asks for the `NOT_WRITTEN` change, so none of these is a must-fix.

- **Taken out of `test_atrio_charter.py`, seven:**
  - `test_the_spawn_lists_are_keyed_by_seat_kind`
  - `test_every_sub_agent_kind_gets_the_declared_backstop_and_each_measured_peak_plus_the_gap_is_under_it`
  - `test_the_text_says_how_workers_are_selected`
  - `test_the_cap_clause_is_the_harness_cap_at_the_window_not_the_window_less_the_gap`
  - `test_the_adopt_text_gives_the_cto_the_charter_in_its_write_allowlist`
  - `test_the_drain_bound_in_skill_md_is_the_gauges`
  - `test_the_role_skill_template_ends_the_boot_with_booted_and_cites_the_charter_and_section_8`
- **Still held elsewhere:** the settings they described are held equal to this repository's by `test_role_templates.py`, and the drain bound by `test_words_210.py`.
- **Changed in `test_atrio_charter.py`:** the intake's questions (six to eight), what a question fills, the order, the budgets (Mode A out), the words of an Unknown line (two tests), and one assertion on the charter's fields.
- **Changed in `test_atrio_startload.py`:** the start-load tie, the pinned words (the two on the backup went with mode A), and the numbered steps.
- **Changed in `test_atrio_adopt.py`:** the profile added in two tests (finding 9 is in one of them), and `NOT_WRITTEN`.
- **`test_atrio_templates.py`:** stricter, since the intake no longer has old words.

## Checks of my own

- **Taking the change away:** with the old `atrio_adopt.py` and no profile template, nine new tests turn red.
- **The root front page:** I asked the made-up project's own guard. The CTO may write the root `BOARD.md`; `journal/BOARD.md`, the Architect and the Team Lead are refused. No test reads this back through the guard.
- **Tests in my copy:** `skills/atrio` gives 359 passed, 1 skipped. The other tests that read the changed pages give 662 passed.

A line for `docs/trust.md`, part 2, if wanted: "Text that lands in a file the merge tool checks is checked where it is written. *T-44; `_refuse_characters`.*"

## Not checked

- Anything live: a role's boot, the guard in a window, `/compaction-roleopt` run by a model.
- A commit, a push, a ticket made or a merge in the made-up projects.
- The trial "beside a remote that takes no push" that `docs/status-record.md` names.
- Linux and macOS.
- Twelve tests failed and nine errored in my copy, all in `tools/rename` and two in `tools/test_release_payload_words.py`. I put it down to the copy not being a git checkout, but did not confirm that; the whole run in a checkout must show them green.