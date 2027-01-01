---
kind: ask
id: CEO-82
rev: 1
short: tests that read the board
type: decision
state: answered
request: none
blocks: yes
private: no
asked: 2027-01-01 17:30
closed: 2027-01-01 19:08
---
# In your other projects, may a change go in when only the board moved meanwhile, without running the tests a second time (T-68)?

## Why it matters
While a change goes in, its tests run, often for a long time. Meanwhile the roles write on the board all day: tickets, notes, decisions. Today, in a project with tests of its own, each such note sends the change back to the start, and it may never get in. On 12 December you decided that a move of the board alone does not stop a change, on one condition: tests that read the board run once more. ATRIO knows which of its own tests do that. In another project it cannot know.

## Options
- A: Yes. The tests run once, and the message of the change says openly that tests which read the board did not run again. In ATRIO itself the condition stays as it is.
- B: No. All tests of the project run again each time the board has moved.

## Recommended
A: a note on the board goes in without any test anyway, so if it breaks a test, it breaks it with or without the change. Against it: one look is lost, and a test that reads the board could turn red only after the change is in.

## Waits for it
T-68, and behind it your two other projects (T-53) and the smallest tasks with one reader (T-71).

## Goes on without it
All other work.

## Answer
Choice: A, Yes. The tests run once, and the message of the change says openly that tests which read the board did not run again. In ATRIO itself the condition stays as it is.
