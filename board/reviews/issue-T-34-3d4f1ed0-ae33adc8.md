---
brief: T-34
branch: issue/T-34
head: 3d4f1ed00f85a0c4bfe8211e3a8a4f98b9e06c24
round: 2
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: ae33adc83a3eaae9d
---

The mend commit closes both of my must-fixes and all five should-fixes at their root, and breaks nothing I could find. In my copy of this head the changed test files, `test_words_210.py` and `tools/test_skill_copy.py` pass, 624 in all.

## What is gone
1. **The harmless neighbour of the new refusal** is tested now, for both old titles and both kinds of header. With the charter's title looked at first, the lane file's title first, or the lane file's title before the decision, the new test turns red.
2. **`docs/architecture.md`:** the row names the forms that the record mode reads now.
3. **The test that stood twice** stands once; no file of the repository defines a test twice.
4. **Faults before warnings:** the sort is not back, but a test now holds an ask's fault before a log's warning. With the two blocks swapped it turns red.
5. **The gauge's wording:** `docs/atrio-check.md` says again that the gauge still calls every warning "a brief with no items: line". The find for the gauge itself is promised for the result; I could not see it yet.
6. **The comment in `tools/atrio_check.py`** and its copy says what is so; the two files are equal byte for byte.
7. **The gauge reads the real check's warning** in a test again. With the closing line's form changed in the check, it turns red.

## What is new in the commit
- **Three more tests** (not from my findings): a review's part ends at the next heading; a go or a waiver is known by its kind even with an `id`; the older consult shows a departure by the sign alone. Each turns red when its rule is taken out.
- **`BEFORE_210` is out of `standard_version.py`:** nothing uses it any more.
- **One old test changed:** `test_record_a_consult_on_a_departure_states_one_of_three` lost the word "departure", so it now holds the sign alone. The ticket's decision 3 asks for that.

## Seen red
Fifteen breaks, one at a time, each caught by the test meant for it:
- the nine named above (the three orders of the titles, the swapped blocks, the closing line, the review's heading, the go after the `id`, the departure's sign, the departure's word);
- an old form that passes;
- a request for a consult read past its first part;
- a charter counted again by `--caps`;
- a seventh state in the gauge's `CYCLE`;
- a seventh state in a pair only;
- a state left in no pair.

## The commit messages
All five were read in full. They are fit for the public: no machine path, nothing personal beyond the usual no-reply author, no co-author line. What they claim is true as far as I tried it, including "turns red for both" in the first.

## Minors
1. **One test went beyond the ticket's lists:** `test_no_date_logic_remains_for_items` in `tools/test_atrio_check_board.py`. It only held that the name `ITEMS_FROM` is absent, and the rule it belonged to is gone; the name stands nowhere. I read key result 1 as asking for it, so it is no must-fix. The count is then 45, 55, 16 and one, not "exactly" the three of the proof: the result names it with its reason.
2. **The gauge's line** still words every warning the old way, at each boot here. It needs its find, as promised.
3. **The ticket's `area` grew** after the task was taken, with no dated line in the ticket saying why. All eight files of the mend lie inside it now.

## The count for this head
9914 cases, against 10055 at 384da192: 182 gone, 41 new. The 182 are:
- the 172 cases of the three lists;
- the 7 "stay" tests under new names;
- the brief and lane-file cases of `test_record_a_good_record_of_each_form_passes`;
- the one of minor 1.

## Not checked
- The whole suite, and anything on Linux or macOS.
- The records' run over the board was not repeated for this head: the check's code differs from the head I read first by one comment only.
- `/atrio`'s text, the intake and `docs/manual.md`, which the ticket leaves to T-18.
- Any live session.
- The first reader's record: not opened.