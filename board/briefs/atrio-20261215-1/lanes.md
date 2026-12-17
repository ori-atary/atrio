# Lanes of brief atrio-20261215-1 (the machine's forbidden command forms, refused by the guard)

**Challenge.** One lane, G2, high-assurance: the guard refuses the forbidden command forms that the installation profile lists. (Added at the close, in the v2.6 form; the plan below is the original.)

Written by the TL. High-assurance; one lane, beside brief `-8`, with no shared file. `-8`'s lanes touch
`atrio_check.py`, `atrio_adopt.py`, the templates and `SKILL.md`; this lane touches only the guard.

## The plan
- **Lane G2** (Opus worker, Fable reviewer):
  - the guard reads the forbidden forms from the private installation profile's values block, and refuses a Bash or
    PowerShell call whose text matches them, for every role and sub-agent, with its usual reason prefix;
  - no profile entry means nothing is refused, as today;
  - tests with a temporary profile, including planted near-misses: a word inside a path, a quoted string, `-` as an
    argument to another program, `--` options;
  - the byte-equal copy in `skills/atrio/tools/`.
- **The draft profile line,** in this lane file, for the CEO's `/atrio` window (a governing act).
- **The reviewer's independent evidence:** each forbidden form refused and each near-miss passed, run as the hook runs
  it, plus mutations.
- **Before the merge:** check each path's class in `.claude/atrio.json`. The guard is code-class, not CEO-gated, so no
  go is expected.

## The estimate, in tokens (all four usage fields, sub-agents included)
**Measured basis:** lane 1a of brief `-1` (the guard and the merge tool, Opus, two Fable reviews) cost about 38M. This
lane is one matching rule and its source, about a quarter of that build.

| Part | Central | Buffered (x1.5) | How |
|---|---|---|---|
| G2: build | 6M | 9M | Opus; the profile reader, the match and its tests |
| G2: folds | 5M | 7.5M | two rounds, from history |
| G2: reviews | 7M | 10.5M | Fable, first with independent evidence (5M), one delta (2M) |
| The TL window | 7M | 10.5M | about 15 requests at this window's current size |
| **Total** | **25M** | **37.5M** | |

## Lane states
- 2026-12-15: granted 25M central, 38M ceiling (`atrio-20261215-1/cto/2`). Lane G2 started: Opus worker in
  `.worktrees/atrio-20261215-1-guardforms`, branch `issue/atrio-20261215-1-guardforms`, from 5efe910. Its brief
  adds the profile key to `skills/atrio/LOCAL.example.md` (unclassed in `.claude/atrio.json`, not CEO-gated) beside
  the guard, its tests and the byte-equal copy. The draft profile line comes back in the worker's report and goes
  here.
- 2026-12-15, early: G2 built. The rebased work is on `issue/atrio-20261215-1-guardforms-r2` at `3962242d`, since a
  rebase of the pushed branch would need a force push; the old branch is superseded. Full suite: `3459 passed, 3
  skipped`. A Fable review with independent evidence is running.
- 2026-12-16: the delta review of 5d3d2da was cut off by the Fable weekly limit and died with the old TL window. By
  ruling `atrio-20261215-1/cto/3` (eb76fc7; the ceiling raised once, to 46M), a fresh Fable reviewer reads the delta
  0edcea7d..5d3d2dad with independent evidence. On a FAIL the lane stops (options to the CTO); on PASS or
  PASS-WITH-MINORS it merges. The v2.6.1 tag waits for items 86 and 88 and the CEO's go.
- 2026-12-17: **PASS-WITH-MINORS at 5d3d2dad** (`board/reviews/issue-atrio-20261215-1-guardforms-r2-5d3d2dad.md`), no
  Must-fix. The reviewer's suite: `3519 passed, 13 skipped`. By the stop rule, it merges and the minors are filed, not
  folded.
- **Spend:** this review measured 10.9M (from its transcript, all four fields), against 5M central and 8M buffered.
  The lane is about 49M with the roughly 38M before it, past the 46M raised once by `/cto/3`. Not counted: the delta
  review that died with the old window (its transcript was not read) and the TL window's share. Raised to the CTO at
  once. The merge goes ahead under `/cto/3`, since the rest costs about 1M.

- 2026-12-17: **The merge was refused (exit 2), and nothing merged.** The cause is not G2. The merge tool checks the text
  of every CEO-gated, governing and instruction file in the merge result, whether or not the branch touched it
  (`docs/merge-tool.md`, "Text outside the allowed set"). `README.md` and `docs/vision.md` became CEO-gated in the
  CEO's `/atrio` window (aa5c495). `README.md` holds 6 middle dots (U+00B7, lines 21 to 23), and `docs/vision.md`
  holds 72 box-drawing characters (U+2500 and U+251C, from line 585). Neither is in `allowed_text`. **Every merge on
  this road is refused until that changes**, v2.7's lanes included. **Blocked:** by the CEO's choice, through the CTO
  (`atrio-20261215-1/tl/2`). G2 stays at 5d3d2dad with its verdict, which holds until its head changes.
- **Finding for the backlog:** nothing checks a file's text when it is classed CEO-gated or governing. The class
  change in aa5c495 was made without the merge tool's text rule, and the first merge found it. An adopter that
  classes a typographic README the same way meets the same wall. A check in `atrio_check.py --before-arming`, or in
  the `/atrio` window's step that edits the classes, would catch it at the source.

- 2026-12-17: **merged at e212cc8** by the merge tool, after brief `atrio-20261217-1` made the suite green again
  (f975684). The base moved on the board only during the run, and the tool merged onto the new base. Its required
  check gave `3622 passed, 3 skipped in 1570.55s`.
- 2026-12-17: **the live check (`/cto/4`) passes.** A worker sub-agent of the TL window ran each form once, in a
  scratch folder holding harmless files, and the session hook judged each:
  - `py -3 x.py`: refused, "this command runs py, a program the machine's installation profile forbids";
  - `cat f | "<interp>" -`: refused, "with - as its script argument";
  - `"<interp>" <<'EOF'`: refused, "with no program, so it reads stdin as with -";
  - `"<interp>" -m pytest --version`: ran and printed `pytest 9.1.1`.

  The gauge in all three role windows read `OK ... no fault` after the merge: the TL's itself, the CTO's
  (`/cto/8`) and the Architect's (`/architect/2`). All three still count 967,000 tokens "from legacy (profile value
  not set)", which is item 54, not this lane.

## Findings outside the lane (G2's last review, for the CTO to rank)
1. **The glued brace (Should fix 1):** in PowerShell, a brace glued to a word ends a block, but the guard reads it as
   part of the word. So `try { & "<interp>"} catch {}`, `{ & "<interp>" -}` and `if ($a) {python x.py}` pass: 31 of
   56 such forms. It is no regression (the same count at 0edcea7d). The same commands with spaced braces are all
   refused. The fix is to pad each unquoted `{` and `}` (not `${name}`) with spaces before parsing, in PowerShell only,
   with tests. It covers the earlier review's Nice-to-have 2, which is not in the backlog either.
2. **Three untested here-string behaviours (Should fix 2):** a mutation of each leaves the 480 tests green. A quoted
   apostrophe before `$( )`, a second `$( )` and a nested `$( )`, each inside an `@"` here-string. The fix is three
   test lines at `tools/test_atrio_guard_forms.py:543`.
3. **New false refusals of item 83's kind (Should fix 3):** for example, `if ($a) { $env:DESK_PY }` and `$( 'python' )`
   inside an `@"` here-string are refused, though nothing runs. Add them to backlog item 83, whose fix covers them.
4. **Spaces after a here-string's opener (Nice to have 1):** the `[ \t]*` at `tools/atrio_guard.py:1106` has no test.
   The fix is one test line.

## The draft profile line (for the CEO's `/atrio` window; a governing act)
Corrected after G2's review: a values block holding only this key makes the gauge report "no values for the tl
seat" in every role window. So the window writes the **whole section** from `skills/atrio/LOCAL.example.md`, "Values
the tools read" (heading, text and json fence, with the `python` and `seats` entries as the example gives them), and
adds this key to its json. Every variable is named in both spellings, including any variable this machine's own rules use to hold the interpreter (add it beside `$PY`), and the interpreter is the profile's own
`python` value:

```json
"forbidden_commands": [
  {"program": ["py", "python", "python3"]},
  {"program": ["<interpreter path from this profile>", "$PY", "$env:PY", "$ATRIO_PY", "$env:ATRIO_PY"], "script": "-"}
]
```

With G2's fold, a `"script": "-"` form also refuses the interpreter given no program (stdin through a here-document or
a pipe). A malformed block refuses every shell call in every armed project on the machine, until it is mended in
any editor outside the repositories. The live check after it is written: a worker's `py -3 x.py`,
`cat f | "<interp>" -` and `"<interp>" <<'EOF'` are refused, and `"<interp>" -m pytest` passes; every role window still
shows its gauge.
## Report
- **Definition of Done:** met.
  - The guard refuses the profile's forbidden forms for every role and sub-agent: the review at 5d3d2dad, and the
    live check above.
  - A well-formed values block passes and a malformed one refuses: in the review's evidence.
  - The draft profile line went to the CEO's `/atrio` window, which wrote it on 2026-12-16.
- **Merged:** e212cc8, the lane at 5d3d2dad.
- **Cost:** about 52M, against 25M central, the 46M raise (`/cto/3`) and the CEO's 56M (`/cto/6`).
  - Before the fresh review: about 38M (the build, two Fable reviews and the fold).
  - The fresh Fable delta review: 10.9M.
  - The live-check worker: 0.24M.
  - The TL window's share of the merge road: about 2M (the refused run, the retry and the records), estimated from
    an even split of the window's spend.
  - Not counted: the delta review that died with the old window.
- **Docs made untrue:** for the Architect, the guard's page (`docs/atrio-guard.md`) for the forbidden-forms entry. Also
  the profile docs that say nothing reads `forbidden_commands` yet: it is read now, from the main checkout, in this
  repository's role windows.
- **Findings outside the lanes:** the four minors are in item 83, P1 (above). The text check on a class change goes to
  item 92.
- **Not done:** nothing in the DoD.

## The release cut 2.6.1 (scope `/cto/9`, 2026-12-17)
- **Lane:** `skills/atrio/RELEASE.md` alone: `version: 2.6.1`, and a section "Release 2.6.1" on top that describes
  G2 only. A Sonnet worker, and three fresh Opus reviews:
  - **round 1, FAIL at 9ade590c:** two untrue statements. It said every PowerShell form is refused, but the
    glued-brace forms of item 83 pass. It said a fresh install never writes the profile, but the example now holds
    the entry with placeholder forms;
  - **round 2, PASS-WITH-MINORS at 2a06cafd;**
  - **round 3, PASS-WITH-MINORS at 6c97c166:** a delta review. Its two Nice-to-haves err on the safe side and are
    left.
- **Merged at 20219d8,** through the merge tool. The required check: 3622 passed, 3 skipped in 25:22. Under `skills/`,
  the release holds G2 (e212cc8) and the note, nothing else.
- **The tag** is the CTO's, on 20219d8, on the CEO's go (`board/decisions/2026-12-17-go-v2-6-1-tag.md`).
- **Spend, measured:**
  - the worker, 2.54M;
  - the reviews, 2.03M, 2.48M and 0.22M;
  - the TL window's share, about 2M;
  - about **9.3M** in all, against 12M central.
- **Docs made untrue:** none found. The note's claims were checked against `docs/atrio-guard.md` and the code.
