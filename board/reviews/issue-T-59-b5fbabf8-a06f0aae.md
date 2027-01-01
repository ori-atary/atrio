---
brief: T-59
branch: issue/T-59
head: b5fbabf87e3deb1751c68d3e27a7f0c728afcbbc
round: 1
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: a06f0aae4ff266885
began: 2027-01-01T22:21:37Z
ended: 2027-01-01T22:30:18Z
---

**What it does.** `/atrio` now asks every project what the organisation around it demands. The answer goes under "Hard rules" of the profile. In a public project only the place of a rule is written.

It is what the CEO chose in CEO-75, with his extra answer "no organisation restrictions". It goes against no decision or border that I found.

**Key results**
1. **Every setup asks: true in the text.** The question stands among those for every case, with all four parts. It is asked even where the study found the answer. The team's own question no longer asks for the organisation's rules.
2. **"No organisation restrictions" closes the matter: true in the text.** "I don't know" and "Skip" become an Unknown, never "no restrictions".
3. **The reader is sent to these rules: true.** The line came in earlier, with T-60. I read it on the reader's and the worker's pages, in the templates and in this repository's own.

**Definition of done.** The lines on the unknown, on the page before the first write, and on the worker's and reader's pages are met. Still open, as the ticket says: the live try, the merge and the CEO's go.

**What I tried**
- **Tests of the place, at the head:** 72 passed. I left out the 25 tests of the board step, which this change does not touch.
- **The change taken away** (both pages put back, the new tests kept): 10 tests turn red, among them all 8 new ones.
- **Eleven single pieces taken out, one at a time:** ten turn a test red. The eleventh is the intake's sentence that the Unknown of question 4 stands under "Hard rules". No test holds it, but the same rule in `SKILL.md` is held.
- **Joining with `origin/main`** as it is in the local clone: no conflict.

**Old tests changed,** all in `test_atrio_charter.py`. The ticket's new question asks for each, and none was weakened or switched off:
- `test_the_intake_asks_the_projects_four_questions_then_the_trust_pages_four`: renamed to five, and now expects nine questions.
- `test_what_a_question_fills_is_a_part_of_the_project_file_or_of_the_trust_page`: renamed, and now also takes the profile.
- `test_every_question_has_its_words_a_recommended_answer_and_what_it_fills`: at least 9 instead of 8.
- `test_skill_md_cites_the_intake_and_does_not_restate_an_ask_line`: at least 9 instead of 8.

No file outside `area` was changed, and none under `not`. I found nothing private in the change or its commit messages.

**Findings, all should-fix**
1. **A rule that is written nowhere gets lost in a public project.** This is in `templates/intake.md`, question 4.
   - *Input:* a public project, and the answer "my manager must approve each release; that is written nowhere".
   - *What goes wrong:* the page says to write only the place, never the text. Here there is no place, and no page says what to write then. So the window either drops the rule or publishes it. Rules that stand in no code are the reason for this question.
   - *Smallest mend:* one sentence in question 4. Where a rule is written nowhere, write only that there is such a rule and that the CEO is to be asked.
2. **The Unknown lands where no role can settle it.** This is in `templates/intake.md`, "The rules of asking".
   - *What goes wrong:* the line reads "to be settled by <the role>", but the profile changes only in an `/atrio` window on the CEO's word. It is also no longer under "Open" in the project file, which the CTO keeps up to date. Where the study finds nothing, "I don't know" is the recommended answer, so a plain "yes" leads here.
   - *Smallest mend:* for question 4, write "to be settled by the CEO, in an `/atrio` window".
3. **The new tests are partly a near copy.** This is in `test_atrio_templates.py`.
   - *What is doubled:* `skill_page`, `intake_questions_by_name` and `skill_order` do again what `skill`, `intake_questions` and `skill_bullet("Order")` do in `test_atrio_charter.py`. That file is the home of the ties between the intake and `SKILL.md`. The check that both pages have the same order is there already too.
   - *Smallest mend:* when somebody next works there, move the new tests into that file and use its helpers.

**No finding, but for T-54:** the README says that `/atrio` asks only what the repository cannot answer, which now has one exception. `docs/manual.md` still lists the six old subjects of the intake, and was out of date before this change.

**What I did not check**
- A real `/atrio` run: whether a session asks the question and writes the answer as the pages say.
- The result of the public check. I did not open run 53205183830.
- The whole suite, and the board step's tests at this head.