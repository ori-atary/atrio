---
kind: ask
id: CEO-85
rev: 1
short: a merge outlives many board notes
type: decision
state: answered
request: none
blocks: no
private: no
asked: 2027-01-01 19:08
closed: 2027-01-01 21:07
---
# In ATRIO itself, may the tests that read the board run once more, and not before each new try (item 259)?

## Why it matters
Tonight T-66 had all its tests green at 17:30 and went in only at 18:03. Our own notes on the board kept moving `main`. After each move the tests that read the board ran again for a minute, and the next note came in that minute. After three tries the merge tool gave up, and half an hour of tests began anew.

## Options
- A: Yes. When the board has moved, these tests run once more. If only the board moves again after that, the change goes in at once, after all the other checks, and the tool tries up to ten times.
- B: No. These tests run again before each try, and the team holds its notes back by agreement, as tonight.

## Recommended
A: a note on the board goes in without any test anyway, so a note that breaks a test breaks it with or without the change. Against it: you said tonight that in ATRIO itself this condition stays as it is, and this loosens it. The tests have then not seen the very last notes.

## Waits for it
One small task in the merge tool, right after T-68.

## Goes on without it
All other work. Until then we hold our notes back while a change goes in.

## Answer
Choice: A, Yes. When the board has moved, these tests run once more. If only the board moves again after that, the change goes in at once, after all the other checks, and the tool tries up to ten times.
