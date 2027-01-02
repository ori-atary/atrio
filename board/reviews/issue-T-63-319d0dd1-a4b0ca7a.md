---
brief: T-63
branch: issue/T-63
head: 319d0dd1b47274c3a68d0a50adcaa50e667b5d13
round: 1
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: a4b0ca7a57ca0f6ad
began: 2027-01-02T13:32:25Z
ended: 2027-01-02T13:32:39Z
---

**What changed.** One sentence in section 1 of `skills/atrio/SKILL.md`, and the phrase in its test. The page now says when a project's move is finished, and no longer lists what is unfinished.

**Finding 7: gone, at its root.** I held the sentence against every place where `atrio_bring.py` writes the record. It knows five states:

| State in the record | Without `room` | With `room` |
|---|---|---|
| `open`, `moving`, `backing` | not finished, not asked | not finished, not asked |
| `in` | finished, asked | the way back has begun, not asked |
| `closed` | finished, asked | finished, asked |

- This is how the program itself judges it. `open_move` passes over `closed` whatever else the record holds, and `in` with `room` stops with "the way back is under way".
- The case I found is right now: a way back that ended well, with `room` still in the record, is asked again.
- Your way round is better than the words I proposed. A state that is unknown or can't be read now counts as not finished, which is the careful side.
- It agrees with the design ("Is the state `in` or `closed`, it is asked") and with `docs/adopting-existing-roles.md` ("is not finished").

**The test** holds the new phrase in full, so the old wording would turn it red. That is from reading; I saw no red run.

**New must-fix:** none. The mend broke nothing else that I could see.

**Still open, a should-fix:** 5, `docs/architecture.md`, line 239, "once T-63 is built". It goes to the Architect after the merge.

**Fit for the public:** the diff and both commit messages hold nothing personal, no machine path and no secret.

**Key results, by reading only.** 1: true as written. 2: true as written, with the exception the CTO agreed, a machine between two releases.

**Not checked.** I ran nothing. The suite was green at this head on Linux only. The live tries (a yes, a no, no network, between two releases, an open move) are still to come before the merge. I read only what changed since the last round.