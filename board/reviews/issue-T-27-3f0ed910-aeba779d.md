---
brief: T-27
branch: issue/T-27
head: 3f0ed91012666b833bd2282614820a0c56a47fd6
stage: 2
verdict: FAIL
must_fix: [1]
ceo_only: []
reader: aeba779d2268728a8
---
**What this change does:** a refusal by gate 4 or 5 carries a line that is due. The mend corrects the docs and two comments and adds two tests. Stage 1: PASS. Code, tests and commit messages have no must-fix. The one must-fix is a docs sentence that stood at adbad43f and that neither earlier review names. It harms no window, but your brief makes a false docs statement a must-fix.

**Must fix**
1. `docs/gauge-failures.md`, "What stays open": "An estimate more than 6,000 tokens too low, at a refused call: the hook does not wait, and the line comes at a later call." What counts is how far the estimate lies under the line, not how wrong it is. Tried: too low by 7,000 with the real size 2,000 over the line, 6,500 with 3,000, and 9,000 with 3,500. Each waited 2 pauses and gave the line with the refusal. Only 7,000 with 500 over did as the sentence says. It also contradicts the exact rule under "After a refusal". Fix: "An estimate more than 6,000 tokens under the line while the real size is over it, at a refused call: ...". If skipped, the page names a wider limit than there is.

**Should fix**
2. Same page, the case where another hook refuses too: it says how the hand-over line returns, not that the short-step line never does. Tried in a gated boot: it came with the refused spawn, then at none of three later tool hooks (2,000 to 40,000 over the line) nor at a prompt. Add that.
3. Same page, "After a refusal": the line "is logged". In a gated boot it is said but not logged until `booted` (log: `boot`, `refused`). "The gates" on that page says so; add "(while booting, after `booted`)".

**Earlier must-fixes: all closed**
- Rules 18 and 19: true. Two waits, one bound. A real process whose entry never came took 1.13 s, and a sub-agent's call did not wait.
- "The next tool hook": true. It was silent, a prompt said the line, and the repeat came at 10,000 more, not at 9,999.
- "The reading had no fault": true. A broken output count changed the state and logged one fault; without fault, wait or line the files were byte-equal.
- The short-step line when the wait runs out: true (20 pauses, one `reading late`, the short-step line only).

**Other changed sentences:** true by trial: a spawn refused one call earlier, and an earlier real reading that brings a line. True by reading: "a fault line", both comments, the consult's forward line, both commit messages.
**New tests, each without what it holds:** the post-tool hook also waiting under a line: only its new test fails. Any text counted as a line: all 3 new checker cases fail; queued messages only: 1; user texts only: 2.
**The choice beyond the ticket:** right. It is a real reading, and the page now says so.
**Contract:** line with the refusal: met. Said once: met. No old test asks less: met (`test_signing_marks.py` and `test_roleopt_late_reading.py` only gain tests in the mend). Docs true: **not met** (1). Kept run: lens B. New live run: the Team Lead's.

**Sample of what the earlier readers left open**
- "An unsaved line is said" (lens A's timed-out edit): 1 test fails, so it is held.
- Random hook sequences, base against head, compared up to each one's first difference: 500 with the key, 500 without. 2,398 refusals, 304 gained a line. None was lost, no line came twice or under its size. With the key, every first difference was at a refusal. Without it, 5 were not: in 4 the wait after one refused read let the next hook see the exact size, and it still refused; the fifth I did not trace.

**Tests (Windows):** `test_roleopt_late_reading.py` 90 passed; `test_signing_words.py` with `test_docs_release_true.py` 102 passed; `test_roleopt_differential.py` with `test_roleopt_hand_over.py` 23 passed, 21 skipped (reasons not read); `test_roleopt_gates_phase2.py`, a selection, 21 passed. `test_signing_marks.py` ran only in the edited copies: every test but the new ones passed.
**Guard:** it refused one command, whose text search named the start program. I dropped that search and ran the rest.
**Assumed:** the harness shows a refusal's whole text to the role.
**Not checked:** the kept run; Linux and macOS; the gauge's other test files; what the harness shows when two hooks refuse; that the text of rules 18 and 19 is the Architect's own; any live session.