---
brief: atrio-20261223-1
branch: issue/atrio-20261223-1-short73
head: 6fda644518a143969380dff68bd3599ff34f5821
stage: 2
verdict: FAIL
must_fix: ["some wrong-shaped plans still get OK, and the page then breaks or loses a part"]
ceo_only: []
---
**Verdict: FAIL** (one must-fix). Full head: `6fda644518a143969380dff68bd3599ff34f5821`; the branch still points at it.

**What this change does:** the check names wrong-shaped parts of a plan, it catches three more remote forms, the spend ceiling gets its own look, and the unused editing mode is removed. Stage 1: PASS. It is worth doing, in the right place, no more than was asked, and class standard is right.

**Must fix**
1. **Some wrong-shaped plans still get "OK" and no sentence** (`skills/roadmap-page/scripts/check.py`, `check_page` and `check_train`; line 1 of the request). I changed one value in an example, then ran fill and check. Each case gave 0 errors and 0 warnings:
   - `train.stations[0].items = "x"`: the browser stops with `s.items.forEach is not a function`. The train and everything after it are missing from the page.
   - `notes[0] = null`: a script error, and the closing notes are missing.
   - `checklist.items = 5`: the owner's "Your list" section disappears with no error.
   - `title` as a number in `today[0]`, `stops[0]` or `train.stations[0]`: accepted. Only the plan's own title is checked.
   - **Smallest fix:** use `objects()` / `as_object()` for `notes` and `checklist`, a list check for both `items`, and a text check for the other titles, with a test for each.
   - **This rests on reading line 1 as written** ("a plan with a wrong shape gets a plain sentence"). If only the old tracebacks were meant, this is a should-fix and the verdict is PASS-WITH-MINORS. The request's writer would have to say so.

**Should fix**
2. **`image-set()` can still slip through** (`check.py`, `network_references`). Edge fetched the image from a local test server in all three cases, and the check let them pass:
   - two levels of parentheses: `image-set("a.png" calc(2x * (1 + 1)), "<remote>" 1x)`
   - a comment holding `)`
   - a comment holding an apostrophe

**Nice to have**
3. `style="background:image-set(&quot;<remote>&quot; 1x)"` is fetched but not refused. The older `url(&quot;...)` form has the same gap, so this is not new.
4. `timeline.axis.max` with a 400-digit number still ends in an `OverflowError` traceback.
5. Not from this change: in the dark theme the legend says "Darker part: spent so far", but that part is drawn lighter.

**The request, line by line**
1. Wrong shape gets a sentence: **not met** (finding 1). The tracebacks are gone except finding 4: 6,783 altered plans gave 203 kinds of traceback on main and 1 on the head.
2. Three remote forms refused: **met** for the plain forms, quoted, unquoted, upper case and prefixed; finding 2 is the edge.
3. Ceiling looks different from an owner's step: **met**. It is a thin grey line with an upright stop, against a dashed amber box. I looked at it in both themes.
4. Editing mode gone: **met**. A search of the head outside `board/` finds no user of it, and no leftover code or style. The commit message gives the reason.
5. Already mended, and said which: nothing was. All the listed faults are still in main's code. The commit message does not say so, and I did not see the worker's report.

**Must stay: met**
- The three examples are unchanged, pass the check, and print the same report as on main.
- The dates pages are pixel-identical. The train pages differ in 7 and 14 pixels by at most 2 colour steps, which is not visible. The hours pages differ only in the spend rows.
- 5,040 altered plans, all with `live: true`: none that passed on main is refused on the head.
- The commit message and doc statements I checked are true. I found no machine path, secret or governing file in the diff, and no new dependency.

**Tests:** `skills/roadmap-page` at the head: `100 passed in 4.13s`. With the change undone and its tests kept: `26 failed, 74 passed in 4.78s`.

**Assumed:** forcing the theme with `data-theme` draws the same as the system's dark setting.

**Not checked**
- Any browser other than headless Edge, narrow screens, and print.
- `tools/` tests that name this skill (`test_build_plugin.py`, `test_git_env.py`), and the full suite.
- The worker's own report.

My scripts and pictures are in `<scratchpad>/review73/`.
