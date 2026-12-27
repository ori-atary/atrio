---
brief: T-40
branch: issue/T-40
head: fb875b0f4f50bada967758033958ce27a136d983
round: 1
stage: 2
verdict: FAIL
must_fix: [1, 2, 3]
ceo_only: []
reader: a0b8b5aa060578d17
---

The board step now fills a new project's pages from `roles.json`. It stops, and writes nothing, where the gauge has the old words. It belongs here, it is the right size, and every changed file is inside `area`. All three must-fixes are small.

**Key results and definition of done**
- **Key result 1: true today, but not held by a test (finding 1).** I ran `copy`, `roles` and `board` in a made-up project (board `journal`, branch `trunk`). I then listed the paths on its eleven role pages and agents by another way than the builder's, including paths inside commands.
  - What is absent is what the builder's list `NOT_WRITTEN` names, plus things that are not project pages, such as commands, branch names and paths in the home folder.
  - `.claude/atrio/PROFILE.md` is among the absent ones. `/atrio`'s window writes it.
- **Key result 2: true.** The gauge's own functions find all five parts in the three state files. The board's check says "none stale", and its new test passes with a time filled in.
- **`docs/gauge.md` and the upper glossary equal ours by a test: true, but there are more gaps than the ticket allows (finding 4).**
- **No page asks for an estimate: true for the new pages.** The old forms `brief.md` and `lanes.md` still do, and `board` still writes them. T-34 takes them out.

**Must fix**
1. **No test holds the gaps in the gauge's page, or their three addresses.** I broke each of these alone, and the tests of the board step and its templates stayed green each time (30 passed):
   - each address in `UPSTREAM_PAGES` (`skills/atrio/atrio_adopt.py`) changed to a file that does not exist;
   - `{{gauge}}`, `{{gauge_failures_page}}` or `{{name}}` in `templates/gauge.md` replaced by this repository's own value.

   The mechanism: `pages_apart` compares the filled template with our page, and a template without gaps is equal too. The made-up-project test reads only role pages and agents. So a project could get dead paths unseen, which is what this task is there to prevent.

   *Mend:* in the made-up project, also walk the backticked paths of the pages that `board` wrote. For each address under `UPSTREAM`, check that the part after `/blob/<ref>/` is a file here.

2. **`templates/gauge.md`, line 24, is untrue in a project whose branch is not `main`.** It says "if you committed on `main` since". The made-up project works on `trunk` and has no `main`. The gauge reads `HEAD` of the checkout and looks for no branch by that name.

   *Mend:* `{{branch}}`, which `role_gaps` already gives, and `"branch": "main"` in the test's `OURS`.

3. **A line of `docs/trust.md` on `origin/main` is not met:** "A form that another program reads is read back in a test, by that program's own reader." The line came to `main` after this branch began.
   - The state file and the CEO's page are compared only as lists of heading names, through the test's own `headings()`.
   - No test gives the shipped pages to the gauge's gate 3, to `atrio_asks.sync_page`, or to the status page's reader of "Blocked". `Refreshed:` and the order of the tasks are read back properly.
   - By hand, `sync_page` and the gauge's heading and section readers took the pages. So this is a missing test, not a fault seen.

   *Mend:* one test that passes the filled pages to those readers.

**Should fix**

4. **For the CTO, in the ticket:** the definition of done allows "the two gaps named below". There are five: the gauge, the consult, `gauge-failures.md`, `seat-files.md` and the project's name. Finding 2 adds a sixth. They are right, since without them the page names files that no project has. The line needs a dated reason before it is ticked.
5. **`refuse_old_words` gives the wrong reason for a broken file.** With `{broken` in `.claude/roleopt.json` it says "this project has the old words". It rightly refuses, but it sends the reader the wrong way.

   *Mend:* a sentence of its own for a file that cannot be read as a JSON object.
6. **With a front page at the project's root, `PROJECT.md` names a page that is not there.** `board` keeps the root `BOARD.md` and writes no second one, yet `PROJECT.md` says that what waits for the CEO "stands on `journal/BOARD.md`".

   *Mend:* fill that path with the page that was kept.
7. **Docs that are no longer true:**
   - `docs/adopting.md`, the row on the standard, still says that `/atrio`'s "templates do not know its words yet". The row on the board, changed here, says that they do.
   - `docs/adopting-existing-roles.md` (lines 124 to 139) still promises "eleven headings" and says the step stops "in one case". That page is outside this `area` and inside T-34's.
   - The comment above `STATE_HEADINGS` in `roleopt_gauge.py` still calls them the headings of `templates/state.md`. That file is under `not`, so it needs a line in the list of finds.

**Old tests**
- *Taken out, all in `test_atrio_templates.py`:*
  - `test_state_file_asks_for_each_running_sub_agent_by_id_branch_and_phase`
  - `test_backlog_header_points_to_the_profile_and_repeats_no_level_meaning`
  - `test_backlog_items_carry_the_kits_fields`
- *Changed:*
  - the gauge's test of its default headings, now held against the list in its own file
  - the state file's cap test (`{{role}}`)
  - the helper `template_page` in `test_atrio_check_board.py`
  - the made-up-project ticket test, which no longer writes the order by hand
  - the comment of one signing test

  Each follows from the ticket. The signing run's `state_before_210.md` is the old template, byte for byte.

**What I ran**
- The six test files of the place: 542 passed, 41 skipped as "words before 2.10".
- I took out or broke the stop on old words, the board's folder, the `docs/` folders, the state heading, the asks' heading, `Refreshed:`, and the rule against an example number. A test turned red each time.
- A second run of `board` changes nothing. Nothing private is in the diff.

**Not checked**
- The whole suite, Linux and macOS, `tools/plugin_check.py`, the signing run and its tests, and a live session.
- `handed-off` from end to end. The guard refuses a commit from a reader, in a scratch project too, so I called the gauge's functions directly.

**A slip of mine:** the scratch folder is shared with earlier sessions. Before I saw that, I unpacked over an older folder `head` there and overwrote an older script, `mut.py`. Neither is in the repository, and nothing in the worktree or the main checkout was changed. If somebody still needs those two, they must be made again.