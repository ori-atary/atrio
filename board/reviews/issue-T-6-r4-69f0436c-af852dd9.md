---
brief: T-6
branch: issue/T-6-r4
head: 69f0436c24c679ea432a992b558edd0f7f157665
stage: 2
verdict: FAIL
must_fix: [1]
ceo_only: []
reader: af852dd90d5556c46
---
**What this change does.** A FAIL at X, the commit both readers read, now blocks like a later one, and refusals name more ways out. Part A, the rule. **Stage 1:** passes: right files, no more than asked, class risky is right. The branch is at this head.

**The code is right: I found no merge over an unanswered FAIL from X on. The one must-fix is a docs sentence.**

**Must fix**
1. **`docs/merge-tool.md` lines 882-883, changed by this mend, are false:** "A FAIL that was answered is among them, with the pass or the waivers that answered it." Three made-up runs merged without naming the answered FAIL:
   - A and B both fail the first commit, then both pass the mend: the message names only the two passes.
   - C fails at X, then passes the last head beside B: only `b2.md` and `c2.md` are named, not C's FAIL.
   - B fails a commit between X and the last head, then passes the last head: that FAIL is not named.
   - Cost: someone reading a public merge message concludes that nobody failed the change. The old "A later FAIL" was narrower, but also wrong when the same reader's pass is at the last head.
   - Smallest fix, docs only: "Where the second reader's pass is at an earlier commit, another reader's answered FAIL from there on is among them, with the pass or the waivers that answered it. After two passes at the last head no earlier FAIL is named, nor is B's own FAIL after that commit."

**Should fix:** none.

**Nice to have**
2. `second_reader`: when B's own first answer at X lacks `reader:`, the refusal says B "has no stage-2 verdict on record" and that A must read again. Adding the line to B's record was enough in my run. A's record without the line is now named; B's is not.
3. No test holds two conditions of the new hint: that B has read that commit, and that the unnamed verdict passes. With either taken out, the 5 and 6 related tests I ran still passed. Only the hint's text depends on them, never a merge.

**Earlier findings**
- A1 (must-fix): closed in every form: C's stage-2 and stage-1 FAIL, one without a reader, A's own under another brief, and one arriving during the `--on-github` wait (records on main or apart).
- A2: answered under "Known limits", and true. A3: answered; the refusal names three ways out, and each one merged in a run. A4: answered for A's record (see 2). A5, A6: answered, each held by a test.
- B1: closed with A1. B2: answered. B3: the commit message now names both texts; I did not compare them with the old ones (part B).

**The contract:** two readers for a risky change: met. Rule 5, never outvoted, with the Architect's ruling on X: met. Rule 1 (new listed name): met, unchanged. Each refusal says what, for whom, at which head: met. Docs true: not met (1).

**My scenarios** (13, made-up repositories, <scratchpad>/rev-t6r4-a), besides those above
- Refused, rightly: C's FAIL at X with a `ceo_only` finding waived by the CTO; C passing only a docs commit after the last head; D's FAIL at a newer X; `agent-agent-` with no id, or before A's id.
- Merged, rightly: the same FAIL with the CEO's waiver; A's own FAIL at X waived, with the waiver named once; A passing the last head after D's FAIL.

**Tests:** `test_merge_two_readers.py`: 24 of 67 run, those on the mend and the later-FAIL rules, all passed. Eight rules taken out one at a time: six made a test fail (X itself, repeated prefix, pass beside the FAIL, the hint, waiver named once, the ways out); two did not (3). The shipped copy is byte-equal. A search of the diff and commit message for user paths, private names and key prefixes found nothing.

**Assumed:** A's own FAIL at X under another brief should block, as the docs say, though the ruling speaks of readers other than A and B.
**Not checked:** the other 43 tests of that file, the other test files, the tool without a list, and T-24's docs part (part B).
**Not checked:** Linux, macOS, and a real run against GitHub.