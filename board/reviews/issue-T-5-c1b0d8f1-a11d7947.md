---
brief: T-5
branch: issue/T-5
head: c1b0d8f1d455c506014ac8ee3c489974f128c4df
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: a11d79479203e694a
---
**What this change does.** With the key set, one checkout git cannot read no longer switches off the whole turn-end check. Checkouts not yet asked about come first, and unusable `wrote` entries are dropped. My part: switched off, and faults. **Stage 1:** pass; right file, no more than the mend asked, class right.
**Must fix:** none.
**Should fix**
1. The fault text can hide what failed (`roleopt_gauge.py`, `gate1_words`). All unread checkouts go into one text cut at 200 characters. With two timing out, only the first was named, followed by the start of the git command; "timed out" and the second checkout were cut from the log too. It is said once a session, so the second may never be named to the role. Fix: list the folder names first, then a short reason without the command.

**Nice to have**
2. An `own_commit` time too large for a float (damaged state only) faults above 200,000 tokens at every stop, and open work is not asked for: five stops, five faults. A new own commit should replace it (by reading). Fix: pass it through `times`, as `wrote` is.
3. Docs, the Windows limit: a child of git that ends before the hook's 15 s is reported after all (6 s child in two checkouts: 12.7 s, fault said). The sentence holds for a longer child. A hook ended at 15 s also leaves its lock, and the next prompt said nothing.

**The seven mends:** 1 to 5 are answered, each with a test. 6: true, but for point 3. 7: listing the skip in `KNOWN` is right, because `needs_claude` means a signed-in program, which this test does not need; its docstring says when to move or drop it.
**The contract**
- KR1 (own work uncommitted): met within the ticket's named limits; a fourth open checkout is now asked about. KR2 (200,000): met, tests at 199,999, 200,000 and 200,001. KR3 (hand-over): met, its tests pass with the key set.
- A fault lets the turn end: met. The open boot or other open work may still block once, as the mend asked. Without the key all as today: met, no old gauge test changed. Each rule held by a test: met for the six mends I took out.

**My scenarios** (made-up projects, in <scratchpad>)
- No key, or a wrong value: base of main against head, 24 random stories of 45 steps with git faults, damaged states and compactions. No difference in any answer or written byte, apart from `status` naming a wrong value, as the ticket asks.
- Git faults in one, two and three of three checkouts, five stops each. Hanging: 3.2-3.4 s, 6.2-6.7 s, 9.3-10.9 s, all inside 15 s. Slow (2.5 s, under the limit): at most 8.5 s, no fault. Broken or missing: at most 1.2 s. Readable checkouts were still named, the boot reason came once, the fault was said once, no loop.
- 30 damaged state values: exit 0 at all 120 stops, never a loop; only the two bad `own_commit` times caused faults (point 2, and one that healed at the next stop).

**Mends taken out, one at a time:** catch per checkout (5 tests fail), order (2), `setdefault` (1), the filter in `times` (1), keeping unread files on the list (3), unread ones taking turns (1).
**Tests:** `turn_end` 61 of 61 in two runs, old-against-new included, not skipped; `gates` 35, `gate1_shell` 24, `state_writes` 62, `test_known_skips` 2, all passed. No machine path, session id or secret in the diff or commit messages; no governing path or new dependency.
**Linux and macOS, by reading only:** no fault found in letter case, `/private/var`, a name below a file, or time grain (the lists use the clock, not file times).
**Assumed:** the harness lets the turn end when it stops the hook at 15 s.
**Not checked:** a live window with the key (T-8); a real Linux or macOS run; the public check's result; the other gauge test files; the rules when switched on, beyond the above (the other reader's part).