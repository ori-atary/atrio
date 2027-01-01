---
kind: ask
id: CEO-86
rev: 1
short: a check before each push
type: decision
state: answered
request: none
blocks: no
private: no
asked: 2027-01-01 20:53
closed: 2027-01-01 21:07
---
# May a small program check each push to `main`, and stop it when it holds more than notes (item 264)?

## Why it matters
This evening a finished change came onto `main` past the merge tool, by a mistake. Both readers had passed it, but its tests were still running. You were promised that only the merge tool brings code in. Today that is a rule that each of us keeps, and no program holds it.

## Options
- A: Yes. Before each push to `main` the program looks at what really goes out. Notes and docs pass, code is stopped. The merge tool and your own `/atrio` windows get a way through.
- B: No. The rule stays as it is, and only the small repair of tonight's cause goes in (T-78).

## Recommended
A: it holds the promise whatever the cause is. Held against the 1,206 direct entries since 25 December, it would have stopped nine: tonight's, and eight of your own `/atrio` windows, which pass from then on. Against it: if the program itself has a fault, nobody can push notes until it is mended. It is switched on in your next `/atrio` window.

## Waits for it
The lasting guard, one task.

## Goes on without it
All other work, and T-78.

## Answer
Choice: A, Yes. Before each push to `main` the program looks at what really goes out. Notes and docs pass, code is stopped. The merge tool and your own `/atrio` windows get a way through.
