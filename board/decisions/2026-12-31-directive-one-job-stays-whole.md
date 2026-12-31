---
date: 2026-12-31
by: final_word.py
kind: directive
word: "Ship it"
typed: 2026-12-31T17:39:57.436000Z
prompt: d3a377c3-7ba1-4a7e-92db-49009e2b2b6c
sha256: cda5e33e8670ffd9c0427084538045b522da3dbd55414198e6d3a33d32d6a9b3
---
# Executive summary: One job stays whole

## Background
ATRIO takes too long for a job that one session can build by itself. The job is cut into parts that wait for each other, each part is read several times, and questions are answered after the code is written. The road to 2.10 lets the two readers of risky work read at the same time. It changes none of these three.

This adds two tasks to the epic "ATRIO 2.10": the new words, and one comparison. The epic's aim and its key results stay.

## Principles
- No safeguard goes to win time. What changes is when we read and how often, not whether.
- What we change must help any task, not only a test.

## What
**Objective:** a job that one session can build whole goes through ATRIO in clearly less time, and what reaches `main` is as correct as before. (added by the CTO)

**What changes** (all four added by the CTO)
1. **A job stays one task if one session can build it whole,** even if it takes longer than a few hours. It is cut only for a reason that stands in the ticket: a part is useful by itself and can go in alone, the job is too large for one fresh worker, or one part is risky and the rest is not. This replaces today's rule that every large task is split.
2. **One full reading, at the end.** Risky work keeps its second reader and the comparison with a plain session. What all of them find is mended in one round, and the same readers check the mends. A large job that stays one task is still tried as a whole by a fresh reader, as an epic is today.
3. **After a reader has passed a change, nothing more is changed in it.** The small things that the reader still names go onto my list, and into the next task that touches the same place. Today they are often mended at once, and each mend needs a new reading. A sentence that is untrue still has to be put right before the merge.
4. **Questions are settled before the building starts.** The Team Lead reads the ticket and the code first and sends me all questions at once. If a later answer only adds a wish, it becomes a task of its own; I decide which it is, and tell you. Your "stop", safety, lost data and whatever you were already promised count at once, as today.

**Key results** (added by the CTO)
1. One private comparison with a plain session, with the new words: a fresh reader, who isn't told which is whose, finds no more faults in ATRIO's result than in the other, and no serious one that the plain session avoided. Yes or no.
2. In it ATRIO takes at most two and a half times as long as the plain session, from the same start to the finished and tested result, without the time it waits for you. I read both times from the records. Yes or no.
3. In the next three tasks that are merged after the change, no reading was started only for small things after a reader had passed. I read that from the reviews and the commits. Yes or no.

**Definition of done:** the new words stand in the standard, on the role pages and in what other projects get, with your yes to the finished words; the comparison has been run, and you have seen its result.

## So what
You wait less for each task, and your plan's weekly use lasts longer.

**What it costs:** a fault in one part is found at the end and not in between, so mending it can take longer. Small flaws stay a little longer.

**What it can't promise:** that ATRIO gets as fast as a plain session. It still talks with you first, reads, and keeps the records. Two and a half times is my guess, not a measurement.

**What it changes in the road to 2.10:** step 6 says that we compare on our own tasks and not in one more test. That stays the bar for the release. The one comparison here comes beside it. If its answer is "no", that doesn't hold back 2.10 by itself: I bring you the result, and you choose.

## Now what
- **When:** the new words come into the same `/atrio` window as those for the two readers, so you have one window and not two. The Architect writes them while T-42 is built. The comparison runs after that window, on a day when your PC is free for some hours. This can move the release by a day or two.
- **Your other projects** come to 2.10 after that window, so they get these words from the start.
- **You are needed for:** the final word now, and the yes to the finished words in that window.
- **Not now:** building several parts at the same time, and fewer readers for risky work.
- **Open:** nothing.
