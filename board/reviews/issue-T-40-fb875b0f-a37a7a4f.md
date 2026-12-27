---
brief: T-40
branch: issue/T-40
head: fb875b0f4f50bada967758033958ce27a136d983
round: 2
stage: 2
verdict: FAIL
must_fix: [1, 2, 3, 4, 5]
ceo_only: []
reader: a37a7a4f1ff63756b
---

The change makes `atrio_adopt.py board` fill nine pages and two folders of a new project from `.claude/atrio/roles.json`, and stop where the gauge has the words from before 2.10. It should be there, it stays inside `area`, and nothing under `not` is touched. It fails on five must-fixes, all small; none is about security or lost data.

**What I ran.** In a copy of the head (`git archive`): the place's tests, 411 passed and 41 skipped, and the neighbours (role templates, words 2.10, signing, known skips, gauge gates), 462 passed. My own made-up projects, with the steps in right and wrong order. The written pages read back by the gauge's own functions, by `atrio_asks.py`, and by `atrio_check.py --board`. Twenty-three pieces of the change taken away one at a time.

## Key results
1. **True, but for one page.** After `copy`, `roles`, `board`, my own count of every backticked path on the eleven pages finds each one there, or an address, or something made while working. The exception is `.claude/atrio/PROFILE.md` (finding 5).
2. **True.** With `roles`' `roleopt.json` the gauge's `wanted_headings` lacks nothing in the three state files, and `section` finds "Next for the CEO". The board check is stale without a time and clean with one; the new test shows this, and I did not try it apart.

## Definition of done
- **`docs/gauge.md` and the upper glossary equal to ours by a test:** true, and one changed word turns it red. There are five gaps, not the ticket's two; the other three are right (two pages that no project gets, and this repository's name in `/atrio-tl-oldtonew`). The ticket's line needs the CTO's count.
- **No page asks for an estimate:** true for the nine pages, by my own search. The step still writes the forms `brief.md` and `lanes.md`, which do ask; the ticket leaves them to T-34.

## Must fix
1. **`board` writes into another folder than the one the values name, and says nothing.** `skills/atrio/atrio_adopt.py`, `board()`.
   - *Before `roles`:* with `"board": "journal"` in `roles.json` and no `atrio.json` yet, the pages land in `board/`, exit 0. `roles` then names `journal/` in every page and in `roleopt.json`, where no state file is; a second `board` makes a second board.
   - *With `--board ledger` after `roles`:* the same, exit 0.
   - The design asks that "the next one checks that the one before is there" (`docs/consults/T-18.md`), as `roles` does for `copy`.
   - *Smallest mend:* stop where the folder to be written is not the `board` of `roles.json`, naming both; one test and its neighbour. That also drops the assertion "whatever the values say" in `test_board_step_follows_the_records_path_and_the_board_option`.
2. **The delivered `docs/gauge.md` is untrue wherever the setting is not 400,000.** `skills/atrio/templates/gauge.md`.
   - With `"autocompact": 650000`, `roleopt.json` gets 650000 and the page still says 280,000, 330,000, about 366,000 and 400,000. The role pages hold no numbers and send the role to this page.
   - It also says "committed on `main`" in a project whose branch is `trunk`.
   - The ticket's reading saw neither, and the equality test cannot see a place that should be a gap.
   - *Smallest mend:* gaps for the four numbers and the branch; or the CTO's dated line in the ticket that allows it until a named task. Gaps from `roles.json` are still wrong where the machine's profile gives a seat another setting.
3. **Two forms are not read back by their readers** (`docs/trust.md`, part 1, third line). `test_the_ceos_page_has_what_the_programs_read` and `test_state_file_is_born_with_the_five_parts_the_gauge_asks_for` use the test's own `headings()` and literal words. If `_HEADING` in `atrio_asks.py` changes, new projects get a page the asks cannot write on, with exit 0 and only a note, and no test turns red. All readers pass today in my run.
   - *Smallest mend:* in those two tests call `atrio_asks.sync_page` on the template, the gauge's `section(..., NEXT_HEADING)`, and `wanted_headings` with its heading rule.
4. **Three new templates are held by no test** (`docs/architecture.md`, conventions, 14). Each of these stayed green:
   - `PROJECT.md`: "What the code does not show" renamed, though `templates/roles/tl.md` names that part; "So what" taken out.
   - `trust.md`: the second heading renamed; an example added, though the ticket says none.
   - `glossary.md`: the project's empty table taken out.
   - *Smallest mend:* one test with the three headings of `trust.md`, the headings of `PROJECT.md` including the part `tl.md` names, and the table.
5. **`.claude/atrio/PROFILE.md` is read at every role's start and no step writes it.** Only the test's `NOT_WRITTEN` list says so, and `docs/notes/project-copy.md` lost its sentence on what no project gets yet.
   - *Smallest mend:* that sentence back for this one page, and the CTO's dated line under key result 1.

## Should fix
6. **A broken `roleopt.json` is called "the old words".** `refuse_old_words` answers a trailing comma with "this project has the old words ... its pages are moved over as a whole". It refuses rightly, but the sentence sends the reader to a move. *Mend:* a sentence of its own for a file that is no JSON object, as `board_folder` has for `atrio.json`.
7. **A wrong upstream address passes.** With `seat_files_page` pointing at a page that is not there, or `/atrio-tl-oldtonew` left unfilled in the gauge template, every test is green. *Mend:* one assertion on a made-up project's `docs/gauge.md`, as there is for `merge_tool_page`.

## Old tests
Removed, each because the ticket replaces its page:
- `test_state_file_asks_for_each_running_sub_agent_by_id_branch_and_phase`
- `test_backlog_header_points_to_the_profile_and_repeats_no_level_meaning`
- `test_backlog_items_carry_the_kits_fields`

Changed:
- `test_the_default_headings_match_the_templates` is renamed and held against the list in the test file, as the ticket's point 4 says.
- `test_state_file_keeps_inside_its_cap_and_names_the_role` follows the gap's new form.
- `make_project` gets a values file.
- `template_page` in `tools/test_atrio_check_board.py` now builds the old form by hand.
- The hand-made order file is gone from one test and from `tools/plugin_check.py`.

None is switched off. `area` was widened twice after the task was taken; the key results and the definition of done were not changed.

## Not findings
- **For the list of finds** (all under `not` or outside `area`): the comment at `STATE_HEADINGS` in `roleopt_gauge.py` and two in `atrio_check.py` still speak of the shipped template's old headings; `docs/architecture.md` names `roles` as the only reader of `roles.json`.
- **A line for `docs/trust.md`, part 2:** "A page that goes into a project is true there, not only here: what is ours alone is a gap."
- The refusals hold: three variants taken out, each red. An unknown gap in a template writes nothing. A second run keeps all 21. Commits and diff hold nothing private.

## Not checked
- Linux and macOS.
- `tools/plugin_check.py` itself: I did not run it, so as not to start the Claude program.
- A live `/atrio`.
- `atrio_tasks.py new` in my own project: it had no commit, because the guard refused my staging line. The builder's test covers it and was green.
- The load: one run per project, so I judged none.