---
brief: atrio-20261223-6
branch: issue/atrio-20261223-6-meeting
head: 4fb382e08ad5385e4814ad48a9e124173aeb5ec5
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---

**Verdict: PASS-WITH-MINORS.** There are no must-fixes, four should-fixes and four nice-to-haves.
Head read: `4fb382e08ad5385e4814ad48a9e124173aeb5ec5`. The branch still stands there.

**What this change does:** it adds a third shape, `status`, to the roadmap page. The CEO reads eight sections, answers the open asks and copies one message for the CTO's window. This round makes only a visible choice send anything. It also makes `check.py` hold every value of a status plan to its kind.

**Stage 1: pass.** It is the right place, it reuses the timeline's code, and class standard fits. I judged it at fifteen asks. The code is no larger than its task: one table of kinds covers every value.

## Must fix
None.

## Should fix
1. **One more key in the box undoes "Leave it open"** (`assets/roadmap.html:785`).
   - **Reproduction (Chrome):** on CEO-1, type "only a note" and pick "Leave it open". The page says "Your words are not sent". Then type one full stop in the box.
   - **Result:** the choice jumps to "My own words", the line disappears, and the count goes from 0 to 1.
   - **Why it is no must-fix:** the page shows exactly what it sends, and `data.md` says typing chooses for him.
   - **Smallest fix:** once he has picked "Leave it open" himself, typing no longer changes the choice.
   - **Cost of skipping:** he corrects a note, misses the jump, and a decision he left open is closed.
2. **Blank texts pass the check as if they were filled** (`scripts/check.py:139`).
   - **Reproduction:** each of these gives no error and no warning:
     - `"where": {"remains": [""]}`, `"happened": {"all": [""]}` or three empty sentences in `short`
     - a question of two spaces
     - `"costs": " "` on the big ask, which the page draws as "Costs:" with nothing after it
   - **Smallest fix:** in `wrong_values`, refuse a text of only blanks and an empty text inside a list.
   - **Cost of skipping:** an empty section, or a big ask without its full account, gets through (part of ensures 6).
3. **On an hours axis, a page opened later still says "Today"** (`assets/roadmap.html:447`).
   - **Reproduction:** a status plan with `mode: "units"` and no `nowLabel`, opened on another day. The tick says "Today" and the legend says "As of".
   - **Smallest fix:** `AX.nowLabel || NOW_WORD`.
   - **Cost of skipping:** an old page calls its own day today.
4. **The focus mend has no test** (`assets/roadmap.html:741`).
   - I removed it and all 158 tests stayed green.
   - **Smallest fix:** give the stand-in a `ResizeObserver` and check that the padding is set.
   - **Cost of skipping:** the fault can return unseen.

## Nice to have
- **Right-to-left in the chart:** the test at `test_roadmap_page.py:933` only looks for `unicode-bidi:plaintext` anywhere in the file. Removing the chart's selectors from that rule left the tests green.
- **`blocks`:** `data.md:119` says the fields are "as the ask's file holds them", but the file writes `yes` or `no` and the plan needs `true` or `false`. One line should say so. The refusal could also name the ask, since it now says `status.asks.items[0].blocks`.
- **`asOf` in the future** passes without a warning, and progress is then counted to that day.
- **`where` with only `remains`** draws "not said" for its text, and the check does not warn.

## The earlier findings, one by one
I undid each mend in my own copy. "Caught" means a test failed.

| Finding | State | Undone |
|---|---|---|
| Must-fix 1: words overrule "Leave it open" | Mended; the remaining path is should-fix 1 | Caught, in 9 separate changes |
| Must-fix 2: wrong values pass | Mended | Caught, for the kinds, `asOf` and `blocks` |
| Should-fix 1: focus under the bar | Mended | **Not caught** |
| Should-fix 2: answers are not kept | Mended | Caught |
| Should-fix 3: right-to-left text | Mended | Texts and boxes caught; **the chart's rule not** |
| Should-fix 4: progress on a later day | Mended for a dates axis; partly for hours (should-fix 3) | Caught, on the page and in the check |
| Should-fix 5: silent missing parts | Mended | Caught |
| Should-fix 6: a shared ID refused | Mended | Caught |
| Should-fix 7: ten missing tests | Mended | All ten caught |
| Nice 1: text in a private ID | Mended | Caught |
| Nice 2: stars in an option's text | Mended | Caught |
| Nice 3: the chart's name | Mended | Caught |

## The contract, point by point

| Ensures | Result | Evidence |
|---|---|---|
| 1. Eight sections in order | Met | Seen in Chrome, light and dark |
| 2. Same timeline code | Met | One `renderTimeline`; a test finds equal drawings |
| 3. Reach, undo, big, private | Met | Seen in Chrome |
| 4. Pick, count, copy | Met | See "The answers" |
| 5. Missing or old facts said | Met | Tested in all eight sections; should-fix 3 is a remainder |
| 6. `check.py` refuses | Met, except blank texts | Should-fix 2 |
| 7. The example | Met | Invented; 15 asks, one big, one private |
| 8. Old examples draw as before | Met | See "Old plans" |

- **Invariants:** held. Chrome requested only the page file itself, no text ran as code, and nothing overflowed sideways. Every control I reached with Tab and Shift+Tab stayed clear of the bar, at three window sizes with all folds open.
- **Changes to the contract:** none since the lane opened. Its text is the same in all four commits that hold it.

## What I tried
- **The answers:** I went through 16 states in Chrome: typed, erased, typed again, a letter before and after words, left open, own words with an empty box, and an answer taken back. In each one the choice shown, the count and the copied text agreed.
- **The real program:** I answered ten asks at once, eight of them with hard texts. These held markup, quotes, `> ` and ask IDs at the start of a line, a false first line, blank lines, Hebrew and Arabic, and 3,000 letters unbroken. `take --write` took all ten with exit 0. The words matched letter for letter, apart from blank space at the two ends. CEO-11, left open with words in its box, was not sent and stayed open.
- **Wrong kinds:** I tried 11,372 wrong values over every field, on both axes. None crashed the check, and no wrong kind passed. A field set to null counts as left out. No private text was printed.
- **Right plans refused:** I found none.
- **`blocks` required:** the design does not ask for it by name. It is sound, because the asks' program already requires it in every ask file.
- **Private asks:** `fill.py` refuses any extra key and any ID that is not `CEO-<n>`, and tells no text of it.
- **Old plans:** I judged 2,502 variants of the three examples with main's check and the head's. 21 differed; the seven I printed differed only in the error that lists the allowed shapes, which now includes "status". 56 drawings were all equal.
- **The last commit:** sound and honest. Without node, 34 tests are skipped on an ordinary machine and the same 34 fail with `ATRIO_PUBLIC_CHECK` set. A green public check therefore means they ran.
- **Repository rules:** I found no personal data, machine path or new dependency in the diff, and no governing path.

## Tests
- **Head, on this PC:** `158 passed in 9.01s`, none skipped.
- **Public check, run 51442094749:** I read its web page myself. It ran on `4fb382e`, its status is Success, and I saw "0 failed in all" for Ubuntu and macOS. I did not see that line for Windows, but the run as a whole is green.

## Assumed
- The asks' program is as it stands at the tip of `issue/atrio-20261223-4-asks1`.

## Not checked
- The printed page: I made a PDF but could not view it.
- A real screen reader, a real phone, Firefox and Safari.
- `take`'s comparison with the last commit: I used `--not-compared`.
- The public check's raw logs.
- The skill's delivered copy, now that `fill.py` imports `check.py`.
- The skill's own text, which this lane may not touch.

My pages and scripts are in `<scratchpad>/rev-meeting2`. I changed nothing in the repository.