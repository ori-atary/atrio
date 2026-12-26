---
brief: T-8
branch: issue/T-8
head: 4b3c43fe5d80b7502c73c440cc4e194dc0d76834
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: a738146c79b4db5bc
---
**What this change does:** in the played window, each turn's first event now waits 1.1 s after its message. One test helper and its docstring change, nothing else. **Stage 1:** passes: right place, class normal is right.
**Is the explanation the true cause? Yes, by elimination and by reproduction.** The test asserts that turn 5's hold happened, so W7 and W8 together can only lose it by its time. I moved only message 5's time into its hold's second: exactly W7 and W8 failed ("held turn 5 ... 0 times", "no fault of gate 1 in turn 5").
**Is it the whole of it? The cure is; the message is not.** Two more places had the same fault, and the same wait closes both:
- **W2:** the state file's write and commit in turn 3, in message 3's second, count as written before turn 2 ended: "the state file is not older than the sent message". Turn 3 reaches that write sooner than turn 5 its stop (1.7 s of work against 4.9 s here), so W2 should have failed at least as often as W7.
- **W1:** its hold, in message 1's second. This needs a still quicker machine.
**Any place left? None found.** I played the test once, then judged its records as 1 to 1000 times quicker machines would have written them, at 20 places within a second. With the new wait all 160 cases passed; without it W1, W2, W7 and W8 failed. Commit times, the state file's time and the turns' ends are covered. The marks do not read the ends in `turns.jsonl` as times.
**Could a mark lie in a live session? Not in practice.** A hold needs new work, so a tool call and a second answer. In 18 messages of earlier signing runs the second answer came after 3.58 s at the soonest, the first after 0.96 s. A queued message mostly carries an earlier time than the entry before it (11 of 12). That can only pull an older hold into its turn, which fails a mark and never passes one falsely.
**Must fix:** none. **Should fix:** none.
**Nice to have**
1. `tools/signing/test_signing_words.py:486`: say that W1 and W2 rest on this wait too. Else a later W2 failure looks like a new fault.
2. No test holds the wait on a slow PC: without it, my play at this PC's speed passed at all 20 places. A made-up case with an event in its message's second would hold the rule.
**The rest of the branch:** I read the marks and the runner's main loop, and saw nothing to refuse. A search of the added lines and messages since 9ea6db97 found no machine path or private text.
**Tests (Windows):** `test_signing_words.py`: "98 passed in 106.01s". My own check: "1 passed in 59.59s".
**Assumed:** W7 and W8 failed together on GitHub, as the message says; I did not see those runs. If W2 never failed there, that is odd but does not change the cause.
**Assumed:** in the quicker-machine check the gauge's own decisions stay the same; I scaled its records, not the gauge.
**Not checked:** Linux and macOS by running; the public run of this head; the live run (part B).
**Not checked:** the other signing test files at this head. The guard refused one command of mine (moving my own export in scratch); I did without it. A text search I started for a saved log of the failed runs had not finished; nothing here rests on it.