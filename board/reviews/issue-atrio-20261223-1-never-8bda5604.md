---
brief: atrio-20261223-1
branch: issue/atrio-20261223-1-never
head: 8bda5604d50d0bcaaa81894671b6bc1429fd9a5a
stage: 2
verdict: FAIL
must_fix: ["1: a refusal repeated in the same words after several pauses is not read when the owner changed their mind in between, and the refused work is built"]
ceo_only: []
---

**Verdict: FAIL, with one narrow must-fix. After several pauses in a row, an owner's "Leave b." is taken for the same words sent earlier. It is not read, and b is built and merged.**

This follows section 68 point 1 as written, and the base does the same. I call it a must-fix only because your bar names "builds what was refused". Everything you asked to have mended is mended. If you accept this case, it needs a recorded waiver; I found no other must-fix.

Head read: `8bda5604d50d0bcaaa81894671b6bc1429fd9a5a`, only the difference from `d47833db` and the code it connects to. The branch still stands there.

## Must fix

**1. A refusal repeated in the same words is not read if the owner changed their mind in between.** `tools/atrio_task.py:1313` compares the new message with every start in the chain of pauses, not only the latest.

Reproduction, with stand-in sessions and engine; part a met a refused login in each of the first three starts:

| Sent | Result |
|---|---|
| "Log a. Log b." | plan filed, paused |
| "Leave b." | read, b leaves the task, paused |
| "Log b after all." | read, b is back, paused |
| "Leave b." | **No Writer runs; b is built and merged**, exit 0, clean reply |

- **Two pauses are enough** when the first message holds the refusal: "Log a. Leave b.", then "Log b too.", then the first message again. b is merged. This one can also be read as an ordinary resend.
- **A wish is lost the same way:** "Log c.", "Leave c.", "Log c." The last one is not read. The reply does say `"Log c": not done`.
- **How likely:** rare. It needs two or three pauses in a row and the exact same words.
- **Smallest fix I tried:** an older message counts as the same only where no start after it asked for, withdrew or answered anything.
  - "Leave b." and "Log c." then reach the Writer and go right. The two-pause message reaches the Writer too.
  - `SentAgain` and `Turned` stay green: `33 passed, 175 deselected, 42 subtests passed`.
  - It is `fixb` in `fixes.py`. Section 68 point 1 needs the same change.

## Should fix

1. **The same answer to a second question is not read the first time.** "Yes." answers question 1, then the start pauses with question 2 open. A second "Yes." is taken as a resend, and question 2 is asked again. The next "Yes." is read. Nothing wrong is built.
2. **The exit code of the second writer has no real test.** Two undo checks stay green: `out` returning the caller's own code, and the backstop ending with its own code. The code itself is right in my runs.
3. **Other undo checks that stay green:**
   - never dropping a taken-up job's question on a resend
   - never joining a start that was not joined, which only books from `db7c8a6c` need
   - comparing with `sent` alone
   - passing over a `broke` with no pause after it

## The base's findings

| Finding | Now |
|---|---|
| Must-fix: "Cancel", "no", "Stop" | Gone: the Writer reads each, nothing is merged |
| Must-fix: the answer "all of them" | Gone: read, both parts merged |
| Should-fix 1, "Nothing was merged." | Gone: the reply names Part a as merged |
| Should-fix 3, the lost plan | Gone: the plan is kept and the page names what is merged. A stand-in Writer that ignores the page and writes both again still gets both built twice |
| Should-fix 4, the clock | Gone, see below |

## Your questions

- **Refusal, answer, new wish, same message:**
  - *Before a plan:* I sent a refusal, a new wish and the same message after a cut at the Writer, the Checker and the Team Lead.
  - *After a plan:* I sent the same three after a limit and after a refused login.
  - *An answer:* I tried it after a plan only; the branch's own tests cover it before one.
  - All were read rightly, except as in must-fix 1 and should-fix 1.
- **Untrue words about `main`:** I found none.
- **Can the second writer hang?** No. It waits five seconds at most.
  - *Race:* 128 starts around the backstop. The head always gave a whole reply, matching standard output and the right code. The base went wrong in 36 of 128.
  - *A write that takes 8 seconds:* the second writer gives up, and the owner gets the placeholder and nothing on standard output. That is the limit section 67 (a) accepts.
- **Older task books:** right for `db7c8a6c` and `d47833db`, paused after a plan and before one. With a `d47833db` book, "go on" sent again is joined twice, which did no harm.

## What this change does

Only a whole message sent before counts as a resend, and the second writer of the reply waits. After a pause the reply knows what is merged, and a broken start no longer hides the plan.

**Stage 1:** pass. Value, place and class (high) are right.

## Section 68

| Point | Result |
|---|---|
| 1, a whole message; `sent` is kept | Met as written; the rule itself causes must-fix 1 |
| 2, one rule in both places | Met in effect: the question is dropped only where nothing new was said |
| 3, a broken course is passed over | Met |
| 4, `parts` and `asks` set early | Met |
| 5, 67 (a) and (c) | Met |
| The tests it lists | All present |

**Repository rules:** no private text, machine path, new dependency, governing path or co-author line in the difference or the commit messages.

## Tests

Linux container, `/work/reviewsame`, not restarted, at most two processes.
- `SentAgain`, `Turned` and `Clock`: `39 passed, 169 deselected, 47 subtests passed in 233.09s`.
- `test_a_job_that_hangs`: 10 of 10.
- Undo checks: 16, of which 10 made a test fail. Each of the four mends has at least one red test.

My scripts are in `<scratchpad>\reviewsame\in\reviewsame\checks`: `p.py`, `q.py` (must-fix 1), `race.py`, `mut.py` and `fixes.py`.

## Assumed

- The stand-in sessions and engine behave as the real ones do at these points.

## Not checked

- Any live session, including whether a real Writer follows the page.
- The whole `test_atrio_task.py`, the full suite, and any run on Windows.
- The trial fix against anything beyond `SentAgain`, `Turned` and my own probes.
- A stop signal that arrives while the reply is being written; I only read that code.

Team lead: no compaction in the reviewer's transcript. Mended, not waived.
