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

## The draft profile line (for the CEO's `/atrio` window; a governing act)
Under "Values the tools read" in this machine's installation profile, in its json block. The interpreter placeholder
is filled in from the profile's own `python` value:

```json
"forbidden_commands": [
  {"program": ["py", "python", "python3"]},
  {"program": ["<interpreter path from this profile>", "$PY", "$ATRIO_PY", "$env:PY", "$env:ATRIO_PY"], "script": "-"}
]
```

The profile has no values block today, so the window writes the block too (heading, json fence, this key). A
malformed block refuses every shell call in every armed project on the machine, until it is mended in any editor
outside the repositories. The live check after it is written: a worker's `py -3 x.py` and `cat f | "<interp>" -` are
refused, and `"<interp>" -m pytest` passes.
