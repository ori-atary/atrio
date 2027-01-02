---
brief: T-63
branch: issue/T-63
head: 319d0dd1b47274c3a68d0a50adcaa50e667b5d13
round: 2
stage: 2
verdict: PASS
must_fix: []
ceo_only: []
reader: a84ad9ab04198229b
began: 2027-01-02T13:32:27Z
ended: 2027-01-02T13:33:07Z
---

Finding 7 is gone at its root, and the mend broke nothing new. I read only `git diff 5743ecef..319d0dd1`, one sentence in `skills/atrio/SKILL.md` and its held string in `skills/atrio/test_atrio_charter.py`, and held it against `skills/atrio/atrio_bring.py`. Nothing was run.

**Finding 7: gone**

The page now says a move "is finished only with the state `closed`, or with `in` and no `room`", and withholds the question for any other record that names the project. Against every state the program writes:

| Record | Program | Page |
|---|---|---|
| `open` | written by `start`; `back` closes it | not finished |
| `moving` | `in` began and is not through | not finished |
| `in`, no `room` | set after the last thing that can fail | finished, asked, as the design says |
| `in` with `room` | a way back that broke off early; `in` refuses and `_stands` reads it as backing | not finished |
| `backing` | the way back is under way | not finished |
| `closed`, with or without `room` | `open_move` passes over it | finished, asked |

- `room` is set in one place and never taken out, so naming the finished cases is the right way round. A closed record that still carries the mark no longer keeps the offer away.
- `room` can also stand beside `moving`, when `back` is run on a move that broke off; the page counts that as not finished, which is right.
- With several records for one project, one unfinished record keeps the question away, as `open_move` does.
- The sentence in `docs/adopting-existing-roles.md` ("while the project's move to ATRIO, or its way back, is not finished") agrees with it.
- The test holds the new phrase in full, inside the part that begins at "It is not asked".

**Key results**
1. True by reading; the gap from finding 7 is closed. Not seen live.
2. True by reading, with the CTO's exception for a machine between two releases. Not seen live.

**Still open, none of it a finding at this head**
- `docs/architecture.md` (the row on `atrio_fetch.py`) and `docs/INDEX.md` (the rows for T-18 and T-38) are the Architect's, after the merge.
- The status row in `docs/adopting.md` says the question "has not been seen live"; it must change with the live tries, before the merge.

**What I did not check**
- Any run: I did not see the new phrase red, and the green suite at this head is taken from the coordinator's message, on Linux only.
- The live tries.
- Windows and macOS.
- What the harness does to a call at its time limit.
- A `move.json` that cannot be read. The program stops there and the page has no word for it; that was so before this round.
- Anything under `board/reviews/`, and what the other reader found.