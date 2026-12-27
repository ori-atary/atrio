---
brief: T-33
branch: issue/T-33
head: 7a65cf3a943a34b3ee9ba24e19debaebafd4e68f
round: 2
stage: 2
verdict: FAIL
must_fix: [6]
ceo_only: []
reader: a782ff75bead3a304
---

All five findings of round 1 are mended at their root, and the mends broke nothing. One of them brought one new untrue line, which is a must-fix of one line (6).

**The mends, by my numbers**
1. **Mended.** `test_roles_stops_on_what_it_cannot_read_or_fill` has the five cases, each with the tree as before. I broke the four refusals again in a copy of the new head: each now turns its case red. The fifth, the missing template, has its case and it passes.
2. **Mended.** `our_models` reads the three ids from our agents, and no model id stands under `skills/` any more. A gap put into the wrong agent is still seen, by the made-up project's test (`model-w`, `model-r`, `model-h`).
3. **Mended.** The reason begins with `board` and keeps the first reason in brackets. `"board": ""` is now a case of its own. The other refusals of `role_values` still pass through the second `try` unchanged.
4. **Mended, but for finding 6.** The ten keys and their shapes stand in the head; the other nine lines say what the code does.
5. **Mended.** The note names the board's `PROJECT.md`.

The corrected reason in `NAMED_KEYS` is true: I read in `tools/merge.py` that the default check is this repository's suite and that `--on-github` is refused where a project names its own.

**Must fix**

6. **`skills/atrio/atrio_adopt.py`, the head, the line on `autocompact`:** it says "the tokens at which a role window is compacted". That is not so. The key is the auto-compact setting, and Claude Code compacts one harness gap under it (`skills/atrio/LOCAL.example.md` says exactly this; near 366,000 at 400,000). Rule 16 of `docs/architecture.md` asks every tracked text to use that name, and T-18 writes the window's text from this head. Mend, one line: "the auto-compact setting, in tokens; the window is compacted one harness gap under it".

**What I ran**
- In a copy of the new head: `skills/atrio/test_role_templates.py` whole, and from `skills/atrio/test_atrio_adopt.py` the new test, the malformed values and the unreadable values file. 63 passed.
- The four refusals broken again, against the new test only.

**Not checked**
- The rest of the two test files and the whole suite at this head: the Team Lead's run has them.
- The public check for this head, Linux and macOS, as in round 1.
- The templates and `tools/plugin_check.py` did not change since `18aff18e`, so I did not read them again.