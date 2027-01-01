# Record of the CEO's /atrio window, 2027-01-01 (one job stays whole, and less waiting: T-60)

**What the CEO asked for,** in the CEO's words: "Follow <the private page of this window>. No audit." None was made. The
page is the CTO's; it is private, so its path is left out here.

**What the CEO answered.** The ten changes, what stays and the price were shown in this window, then three questions, each
with a recommendation. The CEO chose "Yes" three times:
1. the new words come into force;
2. the list of risky places is made more exact;
3. `merged.tar` is deleted (the CEO's yes of 2026-12-23 to CEO-6, asked once more because it cannot be undone).

## What changed

- **`6d0e6e81`, six files:** the standard, the pages of the CTO, the Architect and the Team Lead, and those of the worker and
  the reader. The words are those of `docs/consults/T-51-T-52-words.md`. The patch applied without a change.
- **`d212cdf6`, one file:** the list `risky` in `.claude/atrio.json`. Off it: `tools/signing/` but for `sign_turns.py`, and
  the shipped copies of `atrio_asks`, `atrio_check`, `atrio_log`, `atrio_spend` and `atrio_tasks`. On it:
  `skills/atrio/atrio_bring.py` and `tools/check_parts.py`. The gauge stays on it.
- **Outside git:** `merged.tar` in the root of the main checkout is deleted. It was untracked. Before the question, each of
  its 734 files was compared with git, line endings aside: all are there.
- No hook, model, list of tools, machine setting or installation profile was changed.

## The report

**Installed and verified:** nothing by a live observation. No guard refusal was met here.

**Installed, unverified:**
- `test_words_210.py`, `test_role_templates.py` and `test_atrio_governing.py`: 488 passed and six failed. The six are those
  that the page names beforehand: five of `test_a_filled_template_equals_our_page_but_for_the_named_lines` and
  `test_one_word_changed_in_a_page_or_in_a_template_is_seen`. They compare the templates with these pages, and the merge of
  T-60 brings the templates. **Until then the public check on `main` is red for these six.**
- The whole suite did not run here. The slow tests with the new list are the CTO's run (610 passed); this window did not
  repeat them.
- `tools/premerge.py private` over both commits: no hit.
- What will verify the rest: the merge of T-60 with the public check after it, each role's next start from its new page, and
  the first risky task whose two readers start together.

**Unavailable:** branch protection was not looked at. **Policy only:** nearly all of the new words. No program holds that
questions come before the building, that a change that has passed is left alone, or that the same fault gets no third try.

## Left undone

Nothing of the page's part 3 but its end: this window stays open until the CTO says that T-60 is in. If that merge fails for
good, `6d0e6e81` is taken back here.

**The way back:** `git revert 6d0e6e81` or `git revert d212cdf6`, and push. Each stands alone.

## What each role does next

- CEO: nothing. Close this window when it says that T-60 is in.
- CTO: has the third Team Lead merge T-60 at once and holds the others until it is in; reads the public check on `main`;
  tells every role to read its page anew.
- Architect, Team Leads: read your page anew when the CTO says so. An open window works by its old page until then.

## The end of the window (added the same day)

- **T-60 is in:** `05ff0755`. The three test files were run here again on `main`: 494 passed, none failed, the six among them.
  The CTO reports all tests green on all three systems on the joined code; this window did not read that run itself.
  `6d0e6e81` stays.
- **The CEO asked** whether the docs on GitHub show the same rules. The standard, the role pages, and the worker's and the
  reader's do. Behind were the templates and `docs/tasks.md` (T-60 brought them), two rows of `docs/INDEX.md` (with the
  Architect), the first lines of `docs/consults/T-51-T-52-words.md`, and the links of the README and `docs/vision.md`, which
  name v2.8 and open the standard of 2.10.
- **The CEO's words on the last two:** "yes, pass both to the CTO". Done: the README's links are T-75, the line in the page of
  words is with the Architect. The README and the vision still need the CEO's go for the finished change.
