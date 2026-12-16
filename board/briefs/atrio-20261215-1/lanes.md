# Lanes of brief atrio-20261215-1 (the machine's forbidden command forms, refused by the guard)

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

## Lane state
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
