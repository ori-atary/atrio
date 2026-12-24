# Lanes of brief atrio-20261224-3

Written by the Team lead. The design is in the installation's private folder; this file names lanes and states only. The engine's branches stay local.

## Lanes
In this order; class high; each its own head and its own fresh review. Contracts are written before each worker starts.

| Lane | What | State |
|---|---|---|
| Reply | the closing reply in a new shape: each wish once, done, not done or open, held against `main` by one fresh reader | contract below; starts when lane There's last head has passed its review and suite (`atrio-20261223-1/cto/35`); before Plan |
| Plan | less planning time for a small task: section 47 B alone | contract below; not started |
| Nobody | a task with nobody to ask (section 90 C) | contract to write |
| Clock | a hard limit of time (section 90 B); after Nobody, since both change the same function | contract to write |
| NoTests | a project without tests (section 90 A) | contract to write |
| Adapter | a thin start of the engine inside a Harbor task | waits for part A of brief `atrio-20261224-2` |

**In every contract:** no check is dropped to save time; a reply that is true goes before one that is fast; nothing names a benchmark but the adapter.

## Contract: lane Reply
- **Branch** issue/atrio-20261224-3-reply, LOCAL, from the last head of lane There, once that has passed its review and suite. If its free chain finds a must-fix, the lane moves onto the mended head.
- **Touches:** tools/atrio_task.py and its test file only. Cards, stops, merges, the engine's file and the Checker's pages stay.
- **Requires:** the Architect's design of the new reply (private; `atrio-20261224-3/architect/3`); before the build, everybody who reads replies by their old lines is told (the bench's runner, the chain's readers, the vscode Team Lead).
- **Ensures, a commit each:** 1. The books keep facts only; no sentence is stored to be told later. 2. The reply is one list: each wish of the talk once, in the owner's words, done, not done or open, with one sentence worked out when it is written; the same on every road, a cut one too, from the records alone. 3. One fresh reader, the Judge, holds each wish against `main` in the Teller's place, without being told what our records claim; the program checks each of its words; in doubt "not done". Without the Judge the records speak, and the reply says so. 4. Beside each decision told stands why, in one sentence written down by whoever decided, when it was decided; a missing reason is said and costs no second try. 5. An owner has at most 18 lines to read beside the question; what does not fit follows whole under `The rest:`, nothing twice and nothing left out. The decisions told come from the whole book of the talk, those of a first course that broke too (4 and 5: `atrio-20261224-3/architect/6`; they belong to the first two commits).
- **Invariants:** exit codes and the `ended` line stay; an older book still reads; a wrong shape of the Judge never costs the list; no message ends with nothing.
- **Measured before it counts:** on a set made by someone who never sees the Judge's page, a quarter to write the page with, then the page is frozen. The bar, fixed by the CTO before any count (`/cto/6`): of 45 held-back wishes on each side at most 1 falsely "done" and at most 3 falsely "not done"; wrong in either of two runs counts as wrong; after a miss, new wishes. The set holds 55 not done, and the bar does not grow with it: at most 1 falsely "done" of all 55 and none of the kind "taken out"; at most 3 falsely "not done" of the 45 (`atrio-20261224-3/architect/5`, before the first count).
- **Tests:** stand-in agents, whole commands, in parts under four minutes; the seven untrue sentences found up to now, each as a whole talk; one test over all replies: no wish twice, no other word, the first line agrees with the list. Then a fresh review.

## Contract: lane Plan
- **Branch** issue/atrio-20261224-3-plan, LOCAL, from the last head of lane There (brief atrio-20261223-1), after its free chain.
- **Touches:** tools/atrio_task.py, its page texts, and their tests. No engine file; if the design needs one, the worker stops there and says so.
- **Requires:** section 47 B of the engine's contract, read against the sections after it; the minutes by role on that head, on small tasks of our own, taken from the engine's books before the build.
- **Ensures:** 1. At a card's completion the Team Lead's answer holds only the ids of the lines it takes and its own parts; the program lays the card together. 2. A line of the owner's or the CTO's cannot be changed by that answer, nor lost without a word: each ask still ends on a card or is told. 3. After the Architect's lines only the new "Done when" lines are asked for. 4. The finished card has the same parts as before, so builder, reviewer and Checker read the same form. 5. The same small tasks are measured again: minutes by role, before and after, this cut alone.
- **Invariants:** no session that checks is dropped; the reply is as true as before; books of an older version still read.
- **Tests:** stand-in agents, whole commands, in parts under four minutes each. Then a fresh review.
- **Fails if** the measured time does not fall: then the numbers go to the Architect, and the cut is not kept for its own sake.

## Dated lines
- 2026-12-24 18:01 UTC Lane Reply: commit 1 is done at 5f8b93b0 (the first worker: 223k tokens, 48 minutes, ended at the Team lead's hand-over); commit 2 is in work at 38793eed5a05f7eb96bda1ad6dcf4868639088ea, its code written, its tests still to rewrite. A fresh worker goes on from there, then a third for the small commit and the Judge. New in the book, for the vscode Team Lead when it is done: the line unasked; answers in place of told in decided; why in a part; missed, left, objected, there and facts in planned.
- 2026-12-24 17:47 UTC Lane Reply also takes the findings of the review of 0d3ecb9b (board/reviews/issue-atrio-20261223-1-there-0d3ecb9b.md): what a first course decided counts for its second (must-fix 1), no "not done" of a question answered since (must-fix 2, both roads), a stop by hand between two courses ends the old message (should-fix 1). They join the small commit after commit 2.
- 2026-12-24 17:19 UTC Lane Reply takes one small commit more, after commit 2 and before the Judge (atrio-20261222-22/architect/165): after a question of the Writer's its page shows the message the question was about, and its question beside requests is asked, not told as not settled. It goes to the second builder; the words follow from the Architect.
- 2026-12-24 17:14 UTC The bench has one reader that goes by the clock's words in the reply. Owed to it when lane Reply's commit 2 stands: the first line after a cut by the clock, and one wish not done for lack of time, copied from real output (tl/10).
- 2026-12-24 17:13 UTC The vscode Team Lead reads none of the old reply lines, but its parked branch reads the engine's journal: when lane Reply is built, tell it each new kind of line in the book (planned: unasked, differs, a reason beside a decision).
- 2026-12-24 17:13 UTC Lane Reply is being built since 17:14 UTC: a613850c21b6ecb48 (Opus), commits 1 and 2, on lane There's head 0d3ecb9b41e702d9af024eb16d2cde9dd2dfef45, branch issue/atrio-20261224-3-reply, LOCAL. Everybody who reads the old reply lines is told (the bench, the vscode Team Lead, the Architect for the gate list). Guess: built, reviewed and measured about 03:00 local, safe 25 December 15:00.
- 2026-12-24 15:34 UTC Lane Reply may start on lane There's mended head as soon as that head's own tests are green, beside its review and suite (atrio-20261223-1/cto/36).
- 2026-12-24 15:28 UTC Lane Reply: two additions of the Architect's are in the contract before its first builder starts (atrio-20261224-3/architect/6): a reason beside each decision, and at most 18 lines to read. The Judge's page, the frozen set and the bar stay.
- 2026-12-24 14:54 UTC Lane Reply starts as soon as b91fb3b2 has passed its review and suite, without waiting for the free chain (atrio-20261223-1/cto/35); a must-fix from the chain moves it onto the mended head. Built by two fresh workers, one after the other: commits 1 and 2 (the list from the records), then commit 3 (the Judge). Opus for the first, since the same functions took lane There five rounds.
- 2026-12-24 12:06 UTC Lane Reply: the measuring set is FIT FOR USE by the checker's second look, and frozen: 604 files, sha256 b9691dac2ddba2e884ceefd92988d07b6a25d2efd3e56973a587f6c1110b2d2e (every path and content but the git folders and the maker's work folders). Small known traces stand in its README.
- 2026-12-24 12:02 UTC Lane Reply, the set repaired (146k tokens, 8 minutes): 142 items; held back 45 done and 55 not done, 32 of them nearly, 32 different wishes on each side, 7 left off. Two disputed items are out, the others were made plain. The checker looks once more at the changed parts.
- 2026-12-24 11:54 UTC Lane Reply, the fresh check of the set (119k tokens, 9 minutes): all 144 commands agree with the record; seven truths can be disputed, one state breaks its own done wish, one command shows too little, five places show what was taken out. A fresh worker repairs them (adf47732206b75be9): the maker stands at 234k, over the 200k of the working habit. No session has run on the set.
- 2026-12-24 11:44 UTC Lane Reply, the set extended (the maker 234k tokens in all): 144 items; held back 45 done (31 different wishes) and 56 not done (33 different), 7 left off; to write with 11, 22 and 3. Out: nine surplus, none as disputed. Moved by me before any session had run on it: two left-off items onto the list, by a rule written in its README, since 43 done were there. A fresh check runs: a286758c60e1726d6, which has not seen the design.
- 2026-12-24 11:38 UTC Lane Reply, the set's edges (atrio-20261224-3/architect/4): at most two items of one wish on a side of the held part, the number of different wishes told beside the result; an item goes out only where its truth can be disputed, counted and named before any session has run on it; who checks the set does not see the reader's page.
- 2026-12-24 11:38 UTC Lane Reply: the measuring set's first form: 41 done, 33 taken out, 51 nearly, 12 left off (173k tokens, 50 minutes). Held back it has 30 done and the bar needs 45: the same maker adds from the two earlier practice chains, into the held part alone; vague items go out; then a fresh check of wording and traces.
- 2026-12-24 10:48 UTC Lane Reply: the measuring set is being made by ae64c1fbc36dabd64 since 10:50 UTC; the maker has not seen the design.
- 2026-12-24 10:39 UTC Lane Reply: contract written. Its measuring set can be made beside the mends; the maker's brief is ready and names no word of the Judge's page. The guess told to the CTO: in the engine's head on 25 December, about 01:00 local, safe 14:00.
- 2026-12-24 10:36 UTC A new first lane, Reply (`atrio-20261224-3/cto/5`, on the Architect's advice). Contract when the design stands. It changes what a reply is made of, so Plan starts from its head.
- 2026-12-24 10:05 UTC No planning cut after section 47 B for now (`atrio-20261223-1/cto/33`).
- 2026-12-24 08:16 UTC Lane Plan: its contract is written.
- 2026-12-24 08:15 UTC Point 3 of the Definition of Done asks for a measurement of each cut alone; its numbers stay as the goal (`atrio-20261224-3/cto/4`, ruling `/cto/3` in the brief).
- 2026-12-24 08:15 UTC Lane Plan is section 47 B alone (`atrio-20261224-3/architect/2`), with the minutes by role measured before and after on the same small tasks; the Architect designs the next cut from them. The cuts designed so far do not reach the third that point 3 of the Definition of Done asks: the CTO knows.
- 2026-12-24 08:15 UTC Brief read and acked. No worker starts before the last head of lane There (brief atrio-20261223-1) is at its free chain. The "before" of the time saved is measured on that head, on small tasks of our own.
