---
brief: atrio-20261223-1
branch: issue/atrio-20261223-1-practice
head: 7f76870f26c27e661a7640206965fe786de85c65
stage: 2
verdict: FAIL
must_fix: ["1: an ask that the second Writer settled is told as not done, though it is merged"]
ceo_only: []
---

**Verdict: FAIL. There is one must-fix: finished work is told to the owner as "Not finished".**

Head read: `7f76870f26c27e661a7640206965fe786de85c65`, only the difference from `98038eeaa8ed767b36d4aaac904e0a230129510c`. The branch has since moved on (last seen at `2e35ab9a`). I did not review anything after `7f76870f`.

## Must fix

**1. An ask that the second Writer settled is told as "not done", and the reply begins "Not finished", though the work is built and merged.** `tools/atrio_task.py:961-970` (`tied`) and `:1610` (`follow`).

**How it fails.** The Checker says no line holds an ask, and the Writer then settles it. The program ties the ask only if exactly one new line quotes its words. If it finds none or several, the ask stays without a card. `follow` then does not call for the second reading, because its condition `a["job"] in old` is never true for an ask that had no line before.

**Reproduction** (stand-in sessions, message "Count every value. Log it."). The Checker returns "Log it" with line "none". The second Writer then does one of these:

| The second Writer's half | Reply at head | Reply at base, with a truthful second reader |
|---|---|---|
| Two Ensures lines, both `(report: "Log it")` | "Not finished", "Log it": not done | "Log it": merged |
| One Ensures line and one failure line, both `(report: "Log it")` | "Not finished", not done | not run |
| T1 reworded to "counted and logged", its quote kept | "Not finished", not done | "Log it": merged |
| A line whose quote only overlaps the ask ("it to a file" against "Log it to") | "Not finished", not done | not run |

- `words.refusals` has no objection to the two-line card.
- The base read a second time here, so the first and third rows are regressions of this change.
- It also costs work. Call 2 is shown "Log it: no card", and its page says to answer `mend`. When I had it do so, there was one more round and the reply was still "Not finished".

**Smallest fix I tried.** In `follow`, read once more wherever an ask still has no line and is not set aside or refused, still at most twice:
`if not gone and not any(b["job"] is None and not b.get("aside") and not b.get("refused") for b in now_at):`
- With a truthful second reader, the two-line and reworded cases become "merged", for one more short session in those cases only.
- In the task tests I selected for it, one test changed: `test_a_line_the_checker_read_never_holds_what_it_said_no_line_holds`. It fixes the number of readings at one.

**This needs the Architect's word.** Section 47 A.3 says "the one line", and allows a second reading only for an ask that had a line. The code follows that text, so the gap is in the contract too.

**Cost of skipping:** an untrue reply, and often a wasted mend, on an ordinary course.

## Should fix

1. **An ask can be told as "merged" where the card refuses it** (`:968-969`).
   - Ask "mail it to me", no line. The second Writer adds under Must not change `Nothing is mailed. (report: "mail it to me")`. The reply says "mail it to me": merged. The base, with a truthful second reader, said "not done".
   - In the same way, "Log it and mail it to me" is told as merged when the only new line quotes "Log it".
   - Section 47 A.3 allows both ties, and call 2 does see the line's number.
   - Fix: do not tie an ask that had no line to a Must not change line, nor to a line that quotes only a piece of it. Leave those to the second reading of must-fix 1. My trial fix alone does not cure this.
2. **Part of an ask can vanish silently at the second reading** (`:1579`).
   - "Count every value and log it" had no line. The second reading listed only "Count every value", with a line. The longer ask disappeared, and the reply was clean, with no word of "log it".
   - The Checker broke its page's "word for word" there, but nothing catches it. Section 51.1(c) allows it ("or lies in it").
   - Fix: an old ask without a job stays unless a new quote equals it or holds it.
3. **Three protections have no test.** I undid each one and none of the tests I ran failed:
   - `:1331`, which removes a `consult:` the Writer made up. By reading, without it a core card with such a line would skip the Architect. At head it is asked (I ran that).
   - `:1582`, which keeps asks that were set aside or refused out of the Writer's points. Without it, a thing the owner said no to goes back to the Writer as "No line holds".
   - `:1664`, `advice_on`. Without it, a card written anew can get the consult of another card.

## Nice to have

- After an answer, a longer quote with only extra politeness ("Please count. Count every value", line "none") beside the merged "Count every value" gives a second Writer and a false "Not finished". It is a deliberate choice, with a comment and a test, and it needs a Checker that ignores its page.
- Four more undone pieces broke no test: the exact-quote tie (`:968`), the tie to an open point (`:969`), `keep_tail` in `ask_first` (`:1519`), and the mark kept through a reading (`:1574`). The tie after the Architect's lines in `roles` also broke none, but the line numbers do not change there.

## What this change does

- The Checker now reads the Writer's halves before the Team Lead and the Architect.
- All its points go to the Writer once, and the program then follows each ask to its line.
- Core, part-size, waiting and high cards always ask the Architect first.
- Small jobs get wider limits.
- After an answer, the Checker also sees what is already built.
- A plain no can close an ask that was not built.

**Stage 1:** pass. The value, the place and the class (high) are right.

## Contract

| Point | Result |
|---|---|
| 47 A.1, the order | Met. A plain message takes seven sessions, one with a point eight. |
| 47 A.3, ties and no second reading as a rule | Met to the letter. Its purpose is not met: must-fix 1. |
| 47 A.4, the asks tied to the cards, a half sent back | Met |
| 47 A.5, what the Checker no longer sees | Met |
| 48.1, the Architect before large or core work | Met |
| 49, the row for small jobs | Met |
| 50, every point to the Writer once, and the pages | Met |
| 51.1, merged work after an answer | Met for the listed cases |
| 51.2, the failure line stays covered | Met |
| 51.3, `took_back` | Met |

**Your questions**
- **Can an ask be lost silently?** Yes: should-fix 2.
- **Can an ask be tied to a line that does not hold it?** Yes: should-fix 1.
- **Can a false "Not finished" come?** Yes: must-fix 1. The longer-quote case is the first nice-to-have.
- **Can a large or core card start without the Architect?** I found no way. I tried a card that became core or part-size only after a refusal, a made-up consult, and a plan from the version before. A failing Architect ends the task (existing test).
- **Does an old task book go on rightly?** Yes, in both cases I ran: base for the first message, head for the answer.
- **Can the course loop, or run more sessions?** No loop found. The Checker reads at most twice in a course. My worst case broke and started a second course, as the base also allows, so the Checker read four times there.

**Repository rules:** I found no private text, machine path, new dependency, governing path or co-author line in the difference or the commit messages.

## Tests

Linux container, own folder `/work/reviewa2`, at most 3 test processes; the container was not restarted.
- `test_atrio_task.py`, whole file in two halves: `68 passed, 99 subtests passed` and `69 passed, 144 subtests passed`.
- `test_atrio_engine_words.py`, `test_atrio_engine_setup.py` and `test_atrio_engine_engine.py`: `575 passed, 2 warnings`.
- 28 undo checks: 20 made a test fail and 8 did not. Three of the 8 are should-fix 3, the other five are under Nice to have.
- 17 scenarios of my own at head, and 3 of them compared across base, head and the trial fix.


## Assumed

- The stand-in sessions answer in shapes a real session could give. How often a real Writer quotes the same words on two lines is not measured.
- The base's open findings, and section 52's filter of the parts, are left out as you asked.

## Not checked

- No live session was run. Whether real sessions follow the new pages is for the Team Lead's live test.
- The kill file, the full suite and any run on Windows.
- The undo checks ran a selection of the task tests, not the whole file. The timing, lock and kill-type tests were not run against the 8 that broke nothing.
- The trial fix ran against that same kind of selection only.
- Sections 52 and 53, and all commits after `7f76870f`.
