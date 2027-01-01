---
kind: ask
id: CEO-83
rev: 1
short: the go for a faster check
type: decision
state: answered
request: none
blocks: no
private: no
asked: 2027-01-01 17:31
closed: 2027-01-01 19:08
---
# May the faster test run at GitHub go in (T-70)?

## Why it matters
Before a change goes in, all tests run at GitHub on Linux, Windows and macOS. Today that took 22 to 32 minutes each time, and much of it was waiting for a free computer, because our other runs took them. The whole team stood behind that one door. In two trials it took 18 and 16 minutes.

## Options
- A: Yes. While we work, the tests run on Linux alone, and two parts share one computer. Before a change goes in by GitHub's road, they all run on all three systems, as today.
- B: No. Everything stays as it is, and each change goes on taking about half an hour.

## Recommended
A: every test still stands between a change and `main`, and a red one still stops it. Against it: a fault that shows only on Windows or macOS is found a little later, just before a change goes in and not while it is built. Three more trials run before it goes in; if they ask for another version of the file, I ask you again.

## Waits for it
T-70.

## Goes on without it
All other work, and the three trials.

## Answer
Choice: A, Yes. While we work, the tests run on Linux alone, and two parts share one computer. Before a change goes in by GitHub's road, they all run on all three systems, as today.
