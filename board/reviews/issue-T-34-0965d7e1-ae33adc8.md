---
brief: T-34
branch: issue/T-34
head: 0965d7e196b18b5b06d8d11b4dd2078a82966a43
round: 2
stage: 2
verdict: FAIL
must_fix: [1, 2]
ceo_only: []
reader: ae33adc83a3eaae9d
---

The change takes the forms of brief, lane file and charter out of the templates, the record check, `--caps` and `--board`, with the tests that held them. Nothing was missed and nothing listed stayed behind, but two small things that the removed tests held are now held by nothing, hence the FAIL. I was called to answer before all checks were done; what is missing stands at the end.

**Stage 1, should it be there:** pass. It is what the ticket and part C of the design ask, in the right place, and the three traps are respected.

## Key results and definition of done
- **KR1, true.**
  - Templates: a search with a wider word list than the new test's finds only what the test allows (the intake, the glossary's "It replaces the brief", the header key `brief:`).
  - Check: run on this repository's board, `--board` no longer says anything of briefs or lane files (4 warnings before, 1 after, the log's), and `--caps` is unchanged.
  - The key `briefs:` of a request stays, as trap 3 asks.
- **KR2, half.** The ticket has no result yet, so "named with its reason" cannot be judged. The changed test files and `tools/test_skill_copy.py` are green in my copy of the head: 540 passed.
- **T-25's tests are out, with their lines:** true. All 41 names and the 4 cases of `test_manual_numbers.py` are gone, and so are their 45 lines in `tools/test_known_skips.py`.
- **The six-states test:** it is there, and by reading it turns red on a seventh state in `CYCLE`. I did not run that.
- **No template asks for an estimate:** true.

**My own count,** by the list of collected cases at 384da192 and at the head, and by the syntax tree for the ticket's line numbers at b8d7201a:
- 10055 cases before, 9908 after; 181 gone, 34 new.
- Every function on the three lists is gone: 41 + 4 cases, 55, 16, which is 172 cases with their parameters. No listed one remains.
- The other 9 that are gone are 7 of the 22 "stay" tests under new names, and the brief and lane-file cases of `test_record_a_good_record_of_each_form_passes`.

**All records,** 964 `.md` files under `board/` and `docs/` of the main checkout, through `--record` of both heads:
- No review (422), decision (250), consult (46), ask (4) or request for a consult (12) changed its exit code or a line.
- 28 briefs and 7 lane files that passed are now named as gone, with exit 1; 42 and 25 failed before and after.
- `PART_NAMES` is the same 30 names, and every surviving checker but `check_consult` is the same source.

**Old tests changed that are not among the ticket's 22:**
- `test_a_filled_review_record_holds_its_form` follows `<TID>` in the review form.
- `test_a_new_project_gets_this_repositorys_lines_as_its_starting_point_and_the_tl_sizes_its_lanes` lost its branch for the old words.
- `test_board_is_a_mode_of_the_check_and_documented_in_its_help` gained two assertions.

None loses what it held; the result should name them.

**Outside `area`:** `docs/notes/project-copy.md` was changed (two true lines; not under `not`).

## Must fix
1. **`tools/atrio_check.py`, `record_form`: the harmless neighbour of the new refusal has no test.**
   - The comment says the charter's title is looked at last, "so a record with id:, kind: or verdict: keeps its own form".
   - With that check moved to the top in my copy, 280 tests of the record and board modes still pass. A decision file or a review titled "# Charter: ..." would then be refused as a form no longer known.
   - Before, two tests held this (`test_atrio_charter.py` 136 and `test_atrio_check.py` 1391, both on the go-list). The same holds for "# Lanes of brief".
   - `docs/trust.md`, part 1, first line, is not met.
   - Smallest mend: one test that a `kind:` plus `date:` header and a `verdict:` header over each of the two titles give `decision` and `review`.
2. **`docs/architecture.md`, the interfaces table, is untrue after this change.** The row "A record's form: the header keys and the part names of a brief, a lane file, ..." is said to be read by "the setup check's record mode", which now reads neither. Smallest mend: take the two out of the row and name the request for a consult. The file is outside `area`, so the result names it.

## Should fix
3. **`tools/test_atrio_check_board.py` defines `test_board_is_a_mode_of_the_check_and_documented_in_its_help` twice,** at lines 445 and 503. The first is shadowed and never runs. Delete it.
4. **`board_faults` lost its one-line sort, which the ticket does not ask for.**
   - "Every fault stands before every warning" now rests on the order of two blocks.
   - With the log's block before the asks' in my copy, an ask's fault and a log warning come out as WARN, STALE, and 661 tests (board, asks, log) pass.
   - Put the sort back, or add a test with an ask's fault beside a log warning.
5. **The gauge's note still says "N board warnings (a brief with no items: line)".** After this change no warning is that; here it will say so of the log's warning at each boot. The gauge is under `not`, and find 162 knows only the area clash. `docs/atrio-check.md` lost the sentence that named this limit: put one back, and widen the find.
6. **`tools/atrio_check.py` near line 591, and its copy:** the comment "the test that ties the template to the standard ties these names too" was rewritten here and is not so. That test went with the 41.
7. **No test reads the real check's warnings back through the gauge any more.** `test_roleopt_board.py` 201 was the only one that ran the real check with warnings through the gauge's reader. The closing line "(N warnings)" is now held by literals on each side only. One test with a log warning would take its place.

## Not checked
- The bodies of the four commit messages; I saw only their subjects, which are clean. Fitness for the public is therefore checked for the diff I read and not for the messages.
- The whole suite, and anything on Linux or macOS.
- Each new test seen red: only the two changes above were run. The rest, the six-states test included, is by reading.
- `test_atrio_charter.py`: its two renamed tests were read at the head, not compared line by line with the base.
- `/atrio`'s text, the intake and `docs/manual.md`, which the ticket leaves to T-18.
- Any live session.
- The first reader's record: not opened.