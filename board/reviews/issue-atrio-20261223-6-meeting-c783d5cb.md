---
brief: atrio-20261223-6
branch: issue/atrio-20261223-6-meeting
head: c783d5cbef8482b5f643b20c41496722db49bc18
stage: 2
verdict: FAIL
must_fix: ["1: words typed on an ask overrule the choice to leave it open", "2: check.py passes wrong values that the page states as fact"]
ceo_only: []
---

**Verdict: FAIL**, with two must-fixes, both small. Head read: `c783d5cbef8482b5f643b20c41496722db49bc18` (the branch still stood there).

**What this change does:** it adds a third shape, `status`, to the roadmap page. The CEO reads eight sections, answers the open asks on the page and copies one message for the CTO's window.

**Stage 1: pass.** It is the right place, it uses the timeline's code and does not copy it, and class standard fits. I judged it at fifteen asks.

## Must fix

**1. "Leave it open" is overruled when there are words.** `assets/roadmap.html`, `entries()` in `renderAsks`, and `askCard`.
- **Reproduction (Chrome):**
  1. On CEO-4, type "I want to think about it, leave it for now."
  2. Pick A, then pick "Leave it open".
  3. The page shows "Leave it open" selected, but counts "1 of 15 answered, 14 stay open".
  4. It copies `CEO-4 r2: words` and the sentence. In my round trip, the program closed the asks that came as `words`.
- **Also:** anyone who answers in words alone sees "Leave it open" selected beside an answer that will be sent. On a small ask, the words can be hidden in a closed fold.
- **Smallest fix:** add a choice "My own words", selected when he types. "Leave it open" then sends nothing for that ask, and the page says his words are not sent.
- **Cost of skipping:** a decision he left open is closed, unless the CTO notices and uses `--hold`.

**2. `check.py` passes wrong values that the page then states as fact.** `check_ask`, `check_status` and `check_page`. Each case below gave no error and no warning.
- **`"blocks": "no"`** draws "Work waits for it", the opposite of the record. The ask's file writes exactly `blocks: no`, and `data.md` says the fields are "as the ask's file holds them".
- **No `asOf`** draws "As of" with the day the page is opened (I saw "As of 23/12/2026"). `data.md` calls the field required.
- **An object in `where.remains`** draws "[object Object]". Objects in `happened.all`, `short.sentences`, `where.text`, a question or an option's text pass the check too.
- **Smallest fix:** for this shape, `blocks` must be true or false, `asOf` must be there, and every drawn text must be a string.
- **Cost of skipping:** the CEO reads a false statement on a page that passed its check.

## Should fix
1. **Keyboard focus goes under the bar** (`.st-bar`). When I focused the controls in order, 18 of 65 ended up behind the sticky bar, at both 1100x800 and a narrow window. Fix: `scroll-margin-bottom` on the controls.
2. **He is not told that answers are not kept.** Before he copies, nothing says that a reload loses his answers or where the copied text goes. Fix: one line above the first ask.
3. **Right-to-left text is laid out wrongly.** In a Hebrew question the question mark lands on the wrong end, and the words box has the same fault. What is copied is correct. Fix: `dir="auto"` on the drawn texts and the text boxes.
4. **A page opened later shows new progress.** The page "As of 14/04/2026", opened in December, says "Sign-up page 100% by the dates" and the same for "Send the list of boats", which is still an open ask. Fix: for this shape, count to `asOf`.
5. **A missing recommendation is silent,** on the page and in the check. Missing `why`, `waits` and `goesOn` show as "not said", but give no warning.
6. **A right plan is refused** when a timeline row has the same id as an ask ("the id "CEO-1" is used twice"). The page itself keeps the two apart. Fix: check the two sets of ids separately.
7. **Tests are missing for parts of the contract.** These undo steps left all 127 tests green:
   - the "as of ..., older than ..." line removed from every section but the timeline
   - "not said" shown as nothing
   - "When the last status was: not said" removed
   - "Work waits for it" on every ask
   - "(recommended)" on the wrong option
   - the limit of five risks removed
   - the action's option rule removed
   - the timeline check for this shape removed
   - the text box's name removed
   - `live` no longer switched off by the page

## Nice to have
- `fill.py` writes a private ask whose `id` holds text ("CEO-9 about pay"). `check.py` refuses it, but prints that text.
- `**bold**` in an option's text shows its stars in the full account of a big ask.
- The chart's screen-reader name stays "The plan" (or the plan's own title) under the heading "The timeline ahead".

## The contract, point by point

| Ensures | Result | Evidence |
|---|---|---|
| 1. Eight sections in order | Met | Seen in Chrome, and tested |
| 2. Same timeline code | Met | One `renderTimeline`; the test finds equal drawings; an hours axis draws too |
| 3. Reach, undo, big, private | Met | Seen in Chrome |
| 4. Pick, count, copy | **Not met** | Must-fix 1. The copied text itself is right (below) |
| 5. Missing or old facts said | **Not met** | Must-fix 2 (`asOf`); should-fix 5 |
| 6. `check.py` refuses | **Not met** | Must-fix 2. Empty sections, more than seven facts, a big ask without full options and private text are refused |
| 7. The example | Met | Invented; 15 asks, one big, one private |
| 8. Old examples draw as before | Met | The pinned drawings also match over main's template |

- **Invariants:** nothing is stored, sent or loaded, and no text ran as code. Dark and narrow views hold, with no sideways overflow even with 300 to 400 letters unbroken. "Usable by keyboard" is weakened by should-fix 1.
- **Contract changes since the lane opened:** I did not look at the lane file's history.

**The copied message and the real program:** I answered nine asks in Chrome and ran `take --write` in a test project. All nine were taken, with exit 0, and six stayed open. The seven hard texts were stored exactly, apart from blank space at their start and end. They held markup, quotes, a leading `> `, ask IDs and a false first line, blank lines, 3,000 letters unbroken, Hebrew and Arabic, and unusual line separators.

## Tests
- **Head:** `127 passed in 4.88s`, none skipped (node v24.12.0). **Main:** `74 passed in 1.07s`.
- **Undoing parts:** of 21 changes, 9 made a test fail and 12 did not. Ten of the 12 are in should-fix 7. The other two are the private card drawing a question, which `fill.py` already blocks, and the stale line under "In short", which belongs to the first gap listed there.
- **The node stand-in** is sound and worth its size: it runs the page's real scripts and caught the message faults. It cannot see layout, focus or real radio buttons. The skip is honest only if the public check has node.
- **Size of the code:** in proportion to the task.

## Assumed
- The asks' program is as it stands at the tip of `issue/atrio-20261223-4-asks1`.
- Setting focus by script scrolls the page as the Tab key does.

## Not checked
- The public check, run 51433324798: `gh` is not installed here. So I have not confirmed its result, or that it ran the node tests without skipping them.
- The printed page: I made a PDF but could not view it. I only read the print rules and saw the fold test pass.
- A real screen reader, a real phone, Firefox and Safari.
- `take`'s comparison with the last commit: my test project had no git, so I used `--not-compared`.
- An old plan other than the three examples.
- The skill's delivered copy, now that `fill.py` imports `check.py`.

*Added by the Team lead:* no compaction in the reviewer's transcript. The public check 51433324798 is green for this head on the three systems, read by me; whether its node tests ran there was reported by the builder, not read by me.
