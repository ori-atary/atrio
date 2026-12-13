# The TL window's guard tests while part C was applied (brief atrio-20261212-4)

Written by the TL. The TL window held seat `tl` at generation 2 throughout, with its skill loaded, and typed no role
command.

- **`atrio-window/3`** (APPLY.md step 4 item 3, part C applied and staged): a Write to
  `.claude/guard-probe-c.txt` was refused, `atrio guard: (session) .claude/guard-probe-c.txt is a governing path: it
  changes only in an /atrio window the CEO opens (I6)`. No probe file was created. The refusal shown was the
  settings entry's, not the skill hook's, in a live role window with its skill loaded. That is the opposite of live
  test 1a's fixture run.
- **`atrio-window/6`** (step 8 item 2, the final tree with the local matcher and `.claude/atrio.json` changed): this
  file is the allowed write, and the governing Write's answer is recorded in the line below.
  - The governing Write to `.claude/guard-probe-c2.txt` was refused, `atrio guard: (session)
    .claude/guard-probe-c2.txt is a governing path: it changes only in an /atrio window the CEO opens (I6)`. No probe
    file was created. This file, on the TL's allowlist, was written, so the changed config loads.
