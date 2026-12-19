---
date: 2026-12-19
kind: decision
brief: atrio-20261219-1
---
# The CEO's choice on GuardFix after its third review failure: merge, then GuardQuote in v2.7.2

**The CEO's words** (2026-12-19, 20:31 local, in the CTO's window, after the CTO set out options A, B and C under
`atrio-20261219-1/cto/7` and recommended A): "A".

**What it means:**
- GuardFix merges at 9a9cd50 (`issue/atrio-20261219-1-guardfix`), through the TL's merge road and tests. It is
  strictly better than `main`: every drive-root form in the earlier records is refused for the TL, workers and
  helpers, line continuation is right, and finding 4's tests pass. The branch touches no CEO-gated path.
- The forms still open are in the third review record
  (`board/reviews/issue-atrio-20261219-1-guardfix-9a9cd501.md`): Bash's unquoted backslash escapes, quoted
  `GIT_` names for a helper, and PowerShell's backtick-escaped quote. v2.7.1's release note names them as known and
  open, to be fixed in v2.7.2. It does not call them limits of the design.
- Lane GuardQuote goes in v2.7.2: one shell-quoting reader (Bash quote removal with `\X` and double-quote rules;
  PowerShell backtick escapes), applied to path words and to the `GIT_` name match, with probe-table tests. Opus
  worker, Opus review. About 25M central, 38M buffered, inside the grant `2026-12-19-request-v2-7-1.md`.
