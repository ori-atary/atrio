---
brief: T-43
branch: issue/T-43
head: 81df2d3ea644db15c89fd541198c0155a4340907
round: 2
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: a4c9fc06422ced478
---

**What it does.** `tools/final_word.py` now asks only who sent the word, not how it came into the field. A tapped suggestion and the three "not typed" marks count and go into the record as `marked: not typed (...)`. A link mark, another author, and anything not marked as a person's are still refused. The setting and its reader are gone.

It should be there: it is CEO-68 B, it stays inside the ticket's `area`, touches nothing under `not`, is smaller than before (96 lines in, 115 out), and merges cleanly with today's `main`.

**Key results**
1. **True in made-up transcripts, not seen live.** `ship it` is written with `suggestion_accepted`, with each of the three marks and with all of them, and in the panel with no mark and no setting. The same holds with `--meeting` and with `--private`. The `marked:` line names exactly the message's marks, and the record still reads as a directive through `atrio_tasks.record_of`.
2. **True.** `promptSuggestionEnabled` stands in no program. Outside the board it remains only as a fact about Claude Code in `docs/harness-facts.md`, as a test value that changes nothing, and in the two design consults (`docs/consults/T-29.md` with its point 19, `docs/consults/T-43.md`). Settings missing, broken, `true` or `false` gave one result in all 2,363 groups of my grid.
3. **True.** A peer, an agent's report, no origin, a scheduled or meta entry, a side chain and a clicked answer were all refused, also when they called themselves a tap. With the link mark taken out of the program 4 tests went red; with the author mark taken out, 4.

**Finding**
1. **Should fix: `docs/harness-facts.md` is silent on what time a terminal tap carries.**
   - **Where:** the rows on typing time and on suggestions. The page gives the rule "no `sentAtMs`" only for terminal prompts with `promptSource` `typed`. Of the two `suggestion_accepted` cases it says nothing.
   - **Mechanism:** `tools/final_word.py` line 136 reads a tap without `sentAtMs` by the record's own time, and the new `test_a_tap_in_the_terminal_needs_no_sentatms` holds that form. On `main` only an answer rested on this; now a directive does.
   - **Input:** a terminal tap without `sentAtMs`, recorded 2 seconds after the summary was finished. It is written with the record's time as `typed:`. If such a record's time is its delivery and not its sending, a word sent earlier passes.
   - **Why it counts:** `docs/trust.md` asks that what Claude Code does is not guessed.
   - **Smallest mend:** one clause in that row, saying whether the two taps carried `sentAtMs`, or that this was not looked at.

**Remarks, no findings**
- The refusal still says "no message marked as typed by a person" while the docstring now says "marked as a person's". The ticket keeps that test as it is, so it stands.
- That the three marks count is the Architect's decision in the ticket, wider than the words of CEO-68, and what sets `hostSaysNotTyped` is untried. The page names the limit; the result should say it to the CEO.
- The standard's "No approval by one button" still stands, out of scope by the ticket.
- The definition-of-done line on the window's lines, and the naming of the changed tests, belong to the result, which is not on the branch. The commit messages name no test.

**Old tests** (222 on `main`, 244 at the head; all covered by Proof 4)

Gone:
- `test_each_mark_of_a_message_not_typed`: four of its five cases now count. Its link case lives on, stricter, as `test_a_word_that_may_come_from_a_link_is_refused`, so Proof 3's "stays as it is" holds in substance, not by name.
- `test_the_panel_without_the_setting_cannot_tell`
- `test_a_message_that_waited_in_the_terminal_cannot_tell`
- `test_in_the_meeting_its_own_folders_setting_counts`
- `test_a_queued_message_is_typed_only_when_its_own_mark_says_so`
- `test_the_terminal_names_a_suggestion_and_needs_no_setting`: its case is now one of `test_no_setting_is_asked_for`.

Changed in place:
- `test_a_mark_that_says_typed_passes` (stricter)
- `test_the_meetings_folder_by_default` and `test_an_answer_that_was_not_typed_counts_and_says_so` (the setting helper is gone)
- one case of `test_no_refusal_of_a_private_summary_prints_a_word_of_it` (`mayNotBeTyped` became `mayBeFromLink`)
- the `World` and `meeting` fixtures no longer set the key.

The tests for another session, an agent, no mark, a click and another author are untouched.

**What I ran**, on copies made with `git archive`, with made-up transcripts only:
- **The three test files at the head:** 1,169 passed, 2 skipped. `tools/test_final_word.py` again on a fresh copy: 244 passed.
- **The change taken away** (main's program under the head's tests): 127 of 244 red, among them all seven new tests. 19 of their 23 cases were red; the other four are `test_no_setting_is_asked_for` with the typed terminal prompt, which `main` passes too.
- **Three more breaks of my own:**

  | Break | Red |
  |---|---|
  | the `marked:` line not passed on | 14 |
  | the tap's time rule out | 1 |
  | the refusal naming every mark | 2 |

- **A grid of 9,142 cases, `main` against the head.** It crossed 16 message forms, every subset of the four marks, with and without another author, four states of the settings, and the plain, meeting, private and answer commands. The window check is unchanged, so I left it out in both copies.
  - Nothing crashed.
  - No case with a link or another author was written.
  - All 768 answer cases were identical to `main`.
  - All 111 cases that `main` wrote, the head wrote byte for byte.
  - The head newly writes 1,849 cases: in 1,730 `main` had refused marks that now count, in 119 it had asked for the setting.
- **27 single cases:** a tap before the summary, with more than the word, with a picture, `do it` after another answer, the same record twice, and a tap after a link-marked word. All behaved as the page says.

My first copy went into two scratch folders that already held an older copy with one stray ticket file, so I repeated the final-word run in a fresh folder.

**Not checked**
- The whole suite and the public check on three systems.
- Any real transcript.
- A live tap in the panel, the terminal or the meeting window.
- The Architect's count of 694, 28, 26 and 2.
- The first reader's findings: `board/reviews/` and `board/state/` were not opened.