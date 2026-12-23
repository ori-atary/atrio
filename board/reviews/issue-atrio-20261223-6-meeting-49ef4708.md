---
brief: atrio-20261223-6
branch: issue/atrio-20261223-6-meeting
head: 49ef4708ffe5bce161086cb839cfd2d260eb6a23
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---

**Verdict: PASS-WITH-MINORS**
**Head read:** `49ef4708ffe5bce161086cb839cfd2d260eb6a23`. The branch still stands there.

There are no must-fixes, two should-fixes and three nice-to-haves.

**What this change does:** it mends the eight minors from the review at 4fb382e0. Once he has picked "Leave it open" himself, typing no longer changes that choice. `check.py` now refuses blank texts, names the ask in a refusal, and gives two new warnings. An hours axis opened on a later day no longer says "Today".

**Stage 1: pass.** It is in the right place and class standard fits. The code is no larger than its task: one flag, one branch in the check, two warnings, one word in the axis and two sentences in `data.md`.

## Must fix
None.

## Should fix
1. **Space on "Leave it open", when it is already shown as chosen, is not taken as a pick** (`skills/roadmap-page/assets/roadmap.html:798`).
   - **Reproduction (headless Chrome, real key events):**
     - On an untouched CEO-4, put the focus on "Leave it open", press Space, then type one letter in the box.
     - The same happens after typing, erasing, pressing Space on it and typing again.
   - **Result:** the choice jumps to "My own words" and the count goes from 0 to 1. Chrome sends the page only `keydown` and `keyup` here, no `click` and no `change`.
   - **Control:** Space on a choice not yet chosen does send `click` and `change`, so the key simulation is sound.
   - **Why it is no must-fix:** the page shows exactly what it sends, and no words are lost. It is what remains of the earlier should-fix 1, for the keyboard only.
   - **Smallest fix:** on that radio, also set `x.left = true` on a `keyup` of Space. I tried a `keyup` handler that clicks the radio, and the choice then held. The comment at line 797 and the stand-in's `pick` (test line 486) describe the mouse only; a test needs a keyboard pick that sends no click.
   - **Cost of skipping:** a keyboard user closes a decision he had left open, and may miss it.
2. **No test holds the way back from "Leave it open"** (`skills/roadmap-page/assets/roadmap.html:799`; tests at `test_roadmap_page.py:843-854`).
   - **Reproduction:** I changed `x.left = !o.value` so that it never goes back to false. All 179 tests stayed green.
   - **What that hides:** pick "Leave it open", pick "My own words", type, erase, type "my answer", copy. The head copies `CEO-4 r2: words / > my answer`. The changed page copies nothing.
   - **Smallest fix:** add that sequence as one test.
   - **Cost of skipping:** the code is right today, but a later edit could stop his answer being sent with every test green.

## Nice to have
- **A timeline row can be called an ask** (`skills/roadmap-page/scripts/check.py:131`). A row may have the id `CEO-4`. If its `sub` is blank, the check says "ask CEO-4: timeline.lanes[0].rows[0].sub is a blank text". The path is right, the name is not. The fix is to name the ask only for the ask shape.
- **Invisible characters pass as text** (`skills/roadmap-page/scripts/check.py:147`). A text of only U+200B, U+2060 or U+FEFF is accepted in all 148 places where the example holds an accepted text.
- **An axis with its own label "Now" still says "Now" on a later day.** The legend beside it and the page's head say "As of". It is the writer's own word and `data.md:33` allows it; one sentence there could warn of it.

## The eight points
"Caught" means a test failed when I undid the mend in my own copy.

| Point | State | Undone |
|---|---|---|
| Should-fix 1: a key undoes "Leave it open" | **Partly**: mended for mouse, label and arrow keys, not for Space | Caught for the click and the typing rule; **not** for the way back |
| Should-fix 2: blank texts | Mended | Caught, 4 variants |
| Should-fix 3: hours axis says "Today" | Mended | Caught |
| Should-fix 4: the focus mend has no test | Mended | Caught, with and without the gap |
| Nice 1: right-to-left in the chart | Mended | Caught for all three selectors |
| Nice 2: `blocks`, and the ask's name | Mended; see the row finding | Both caught |
| Nice 3: `asOf` in the future | Mended | Caught, also when it warns on the day itself |
| Nice 4: `where` with only `remains` | Mended | Caught |

## The contract, where this round touches it
- **1, 2, 3 and 7:** not touched by this round. The example still passes with no error and no warning.
- **4, pick, count, copy: met.** What is shown, the count and the copied text agreed at every step; should-fix 1 is a remainder.
- **5, missing or old facts said: met.** A later hours page says "As of" in the tick and the legend.
- **6, `check.py` refuses: met.** Blank texts are now refused.
- **8, old examples as before: met.** 47 drawings were equal to main's.
- **Invariants:** held. Chrome requested only the page files and threw no exception.
- **Changes to the contract:** I saw none, but I did not compare its history.

## What I tried
- **"Leave it open" in Chrome:** I ran scripted sequences on a small ask and the big one, by mouse, label, arrow keys, Space, Enter and Tab. A walk of 260 random mouse and typing steps was compared with my own model of what he meant: 0 disagreements, and no typed words lost. Tabbing past "Leave it open" does not count as a pick, which is right.
- **The blank rule on right plans:** I tried 2,075 variants with a field left out, null or empty. The only new refusals are the ten empty texts inside a list, as documented. The example and the three old examples pass clean.
- **Other blanks:** space, tab, line breaks, no-break space and wide spaces are refused everywhere I put them.
- **Old plans:** I judged 3,927 variants with main's check and the head's. 33 differ, only in the error that lists the allowed shapes, which now includes "status".
- **Midnight:** a plan dated one day ahead of the checking machine gets one warning and still ends "ROADMAP CHECK: OK", never a refusal. That warning can be false when the writer's day is ahead. The page then says "As of" its own date, which is true.
- **The stand-in browser:** it did not become kinder to the old tests. The earlier 158 tests with their earlier stand-in pass on the head's code. The new test file on the earlier code fails 15 tests, all of them new. Its `pick` now sends `change` only when the choice changes, which is closer to a real mouse.
- **Repository rules:** I found no personal data, machine path, secret, new dependency or governing path in the diff. The commit message suits an outside reader.

## Tests
- **Head, on this PC:** `179 passed in 6.43s`, none skipped.
- **Public check, run 51451476836:** I read its web page myself. It names `49ef4708ffe5bce161086cb839cfd2d260eb6a23`, says Success, and shows "0 failed in all" three times.

## Assumed
- The three "0 failed in all" lines are the three systems; I did not match each line to its system.

## Not checked
- The public check's raw logs and its per-job list: GitHub's API refused me for its rate limit.
- Firefox, Safari, a real phone and a real screen reader. Whether they send a click for Space is unknown.
- The copied message through the real asks' program: this round does not touch its form, and the review before did it.
- The printed page.

**Two things to know:**
- My extract of the contract ran on into the lane states, which the brief told me not to read. I saw those lines, including the earlier verdicts. The findings above rest on my own runs.
- The guard refused one command of mine, a relative `rm` of scratch folders. I dropped the removal, which was not needed, and used full paths.

My scripts and pages are in `<scratchpad>/rev-meeting3`. I changed nothing in the repository.