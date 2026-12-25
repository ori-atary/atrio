---
brief: T-7
branch: issue/T-7
head: b4c355ec8cc6626b42f911593ef425e09715337d
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: aa8810d267e283aa5
---
**What this change does.** With `"words": "2.10"`, the hand-over line names the state file and its headings, and gate 3 takes the five parts or all of today's headings. The drain asks for a commit, and a boot ends without check-ins. Two T-5 gaps are closed. Without the key I found no difference.

**Stage 1:** pass. It is in the right files, only the ticket's four, and does no more than asked. Class risky is right.

**Must fix:** none.

**Should fix**
1. `docs/gauge-failures.md`, "A fault", known limit: "the hook's own time limit does, and nothing is said" is not true in every case. With a `core.fsmonitor` program of 7 s, the stop hook ended after 7.4 s and the fault was said at the next prompt. The sentence is older than this commit, and it is T-5's third open point, which T-7's definition of done does not name; so I do not hold it as a must-fix. Fix: "a child that ends within the hook's 15 seconds is reported; one that holds on longer is not". If skipped, a reader takes a reported fault for one that cannot be reported.
2. `roleopt_gauge.py`, `gate1_words`, `open_unread_said`: a checkout is never dropped from this table. I broke a worktree, mended it, committed, and broke it anew: nothing was said, and only the log held it. The base was silent here too, and "said once for each checkout" stays true. Fix: drop a checkout from the table once git has read it, and add a test.

**Nice to have**
3. With the key, no test now asserts that gate 3's refusal has no percent. One assertion in `test_the_other_reasons_stand_beside_the_five` restores it.

**The two old tests taken out of the second run:** right by point 3. They expect today's missing headings by name, and with the key the five are named. They still run unchanged without the key. The new file holds the missing names (4 cases) and all four reasons in one refusal; only the percent assertion is lost (3).

**Key results and definition of done**
- The line names the five parts: met. A boot ends without check-ins: met.
- Commit, not push, for running agents: met, at both lines.
- Today's headings still pass: met; half of each is refused, naming the missing of the five.
- Without the key all as today, today's tests unchanged: met (scenario 1). `test_roleopt_turn_end.py` changed only its import list and gained tests.
- The two T-5 points: met. A second unreadable checkout is named, folders first. Ten damaged forms of the commit's time or record gave no fault at any stop.

**My scenarios (made-up projects)**
1. Old and new gauge side by side, 23 settings, 124 answers and files each, three seats from boot to next boot, only clock times and commit ids masked: 0 differences. Settings: no key; 9 wrong keys (other text, number, null, true, list, object, trailing space, letter case, key inside a role); own, empty and malformed `state_headings`; no state file; boot gate off; unnamed seat; and a settings file that turns broken, BOM-led, empty, a list, too deep or with bad roles in mid-session.
2. Sessions crossing gauges with the key: a boot refused by the old for check-ins ended under the new; hand-overs begun on one ended on the other, both ways. An unreadable checkout said by the old is said once more by the new, then not again. With the key removed in mid-session, today's headings are asked for again.
3. Forced errors in `wanted_headings`, `what_to_write`, `own_commit`, `words_on` and `times`: every hook exited 0, the hand-over line was still said, no turn stood still, and `booted` and `handed-off` passed.
4. Median time per hook, old/new: without the key 111/112 ms (prompt), 107/116 ms (stop); with it 106/109 and 112/111. No real cost.

**Rules taken out:** 16 of 16 made a test fail: unfilled seat, no headings, old form whole, half of the old form, check-in, drain, own headings, all five named, damaged commit (2 places), memory of what was said, unsaid first, room in the line, fault catch, no state file, the switch.

**Live test's markers:** the new sentence follows today's whole line and changes no marker; `test_signing_tables.py` and `test_signing_marks.py`: 146 passed.

**Tests on Windows, by name, no failures:** hand_over 23 and turn_end 66, plus one old-against-new test in each, which passed where the history was present; gates 35; named_seats and gates_fold 112; phase2 84 in three parts; cycle, health and seat_state 113; gate1_shell, differential and lines 84; seats 60; the other seven gauge files 197. One earlier joint run of gates, named_seats and gates_fold hit my time limit on a loaded PC; split, all passed.

**Linux and macOS, by reading:** no path, clock or git assumption found that holds only on Windows. The CI test job fetches full history, so the comparison is not skipped there.

**Public text:** no machine path, user name or session id in the commit or its message; no new dependency; no governing path.

**Assumed:** the base gauge equals the one at the test's `BASE` commit (checked: no difference in that folder).

**Not checked:**
- The public CI run of this head.
- Any live window; that is T-8.
- The Architect's private design.
- Lens A's near misses of headings.