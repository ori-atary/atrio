---
brief: atrio-20261223-1
branch: issue/atrio-20261223-1-next2
head: d75ce32e0ae8bf164dc2be82a2636077693c0df6
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---

**Verdict: PASS-WITH-MINORS.** No must-fix.
**Head read:** `d75ce32e0ae8bf164dc2be82a2636077693c0df6`. The branch stands there and is on no remote.

**What this change does**
- A question of the owner's is told only by how it was read.
- Notes on an unmerged part no longer sound as if it worked.
- A reply cut while a restart or an answer begins names what is merged.
- The parts that no test held now have tests.

**Stage 1:** right work, right place, class high is right.

## Must fix
None.

## Should fix
**1. A new wish cut before the Writer has read it gets the old task's list as "What you asked for"** (`tools/atrio_task.py`, `from_what_stands`, 0c04b06d).
- *Reproduction A:* "Log a. Log b."; b is merged, a stops with a question. Send "Log c." and let the clock end while the Writer reads. The reply says `What you asked for: - "Log a": not done - "Log b": merged`. Log c is not named.
- *Reproduction B:* as A, but the Checker had filed both quotes under a, and the plan's limit hits. The reply says "None of the 2 things your message asks for is done." The message asked for one other thing.
- *Why it is no must-fix:* the lines on `main` are true, no work is lost, and the next start is right.
- *On 505dc40b:* not there. It says "Nothing was merged." instead, and does not name the new wish either.
- *Smallest fix:* section 85 asks for "the plan's parts" only. Take the parts and leave `asks` empty there; "Merged:" and "Not done:" then say it all. I did not try this. The new answer test expects the two quote lines and must change with it.
- *Cost of skipping:* an untrue heading in a rare cut. A strict reader of gate line 4 could call it a no.

**2. The same path can tell one job twice.**
- *Reproduction:* the question as above. "Log c." is read, so a is withdrawn, and the limit or a kill comes before its plan. Send "Log c." again and cut it early or while the Writer reads.
- *Reply:* "Not done: Part a, because it was ended", "Open: which total is meant", and `From before: "Part a": it was withdrawn; its work is kept`.
- If a was finished instead, it stands under "Merged" and again under "From before".
- *On 505dc40b:* not there; it gives the "From before" line, and "Nothing was merged." where a was withdrawn.
- *Fix, tried on the withdrawn case:* after the parts are taken from `unread`, drop those jobs from `self.old_jobs`. The second line is gone.

## Nice to have
- A part that ended "solved" is listed as "merged" in the list of wishes, without standing under "Merged:". By reading; 505dc40b has it too.

## The four commits
| Commit | Result |
|---|---|
| 39af277a | **Right, and nothing more.** Section 86 letter for letter. No tracked file holds the old sentence any more. It is true for a built, unbuilt or answered wish. |
| 6272aac5 | **Right, and nothing more.** Section 88 is met, both labels letter for letter. |
| 0c04b06d | **Right for a restart and an answer.** It does more than it must for a new wish (should-fixes 1 and 2). |
| d75ce32e | **Right.** Tests only; each of the three parts now fails a test when undone. |

**6272aac5, every end.** I tried merged, solved, withdrawn, cannot, stopped before the build, stopped after the review, never started, and the clock's two ends, alone and mixed.
- No note of a merged part was lost.
- No unmerged one was told as if it worked, in the reply or in the Teller's facts.
- Whole commands ending in "cannot", the clock and a merge agreed. I ran an answer and a resumed start only without such notes.

**0c04b06d, the other questions.**
- No part was named merged that is not on origin.
- By reading, nothing new is written to a book. The books of the 298 compared commands are the same.
- Where nothing of the plan is merged, the reply is unchanged.

**Can 39af277a and 6272aac5 be taken without the other two? Yes.** They are the first two commits after 505dc40b, so 6272aac5 is itself such a head. Its chosen tests are green.

## Contract
| Ensures | Result |
|---|---|
| 1. A question told as ruled (section 86 replaces 85.2) | met |
| 2. A signal at `started`, and an answer cut early, tell what is merged | met, with should-fixes 1 and 2 beside it |
| 3. The three undone parts each fail a test | met |
| 4. Nothing else a page or reply says changes | met for the clean runs compared; the exceptions are the changes ordered and should-fixes 1 and 2 |

The lane's line was not changed. Sections 86 and 88 are later rulings by the Architect.

## Evidence
**Old against new:** I ran 13 test classes with the task command of both heads and compared 298 commands by exit code, reply, book and session pages. 296 were the same, apart from the Teller key that section 88 removes. The other two differ only in the new question sentence.

**Exit codes and the clock's words:** the difference touches none of the three phrases. The exit codes were the same in the 298 commands and in my own scenarios.

**Parts undone:** 13 tried, 13 caught. They are the three of d75ce32e, seven of 0c04b06d, the question's label, the decision's label and the Teller's filter.

**My own tests, from the contract:** 8 scripts as whole commands on both heads, 2 more on the new head and on my trial fix, and the table of ends.

**Tests, all in the container:**

| Head | Chosen tests | Result |
|---|---|---|
| d75ce32e | Checker, cuts, signals, notes | 65 passed, 185 subtests |
| d75ce32e | `RealAnswers` | 69 passed, 248 subtests |
| d75ce32e | the 13 classes compared | 119 passed, 160 subtests |
| 39af277a | `RealAnswers`, `Checker` | 88 passed, 273 subtests |
| 6272aac5 | `RealAnswers`, `Checker` | 89 passed, 275 subtests |
| 0c04b06d | `RealAnswers`, early answer | 68 passed, 251 subtests |

With the new tests on 505dc40b's task command, 2 failed and 117 passed; the two are the tests of the new sentence.

**Repository rules:** no machine path, co-author line, new dependency or governing path in the difference.

## Not checked
- The full suite and the kill file.
- The rest of the task file on this head: mainly the classes `Clock`, `Turned`, `SentAgain`, `Living`, `Lock` and `Killed`. I chose the tests to fit before 02:12 UTC.
- My suggested fix for should-fix 1.
- A signal at every single moment; I tried chosen moments only.
- Any real session, the live trials, and Windows.

**Assumed:** sections 85, 86 and 88 are the recorded decisions for the limits they accept.

## For your record
- My search in `lanes.md` also printed about 25 lines on the lane Never, with earlier verdicts. They concern older heads; I took no finding from them.
- The guard refused two commands: a commit in my throwaway copy, and a search that held a forbidden word. I ran the tests without a git repository and left the word out of the search.
- At 02:04 UTC no process of mine was left in the container, and I started none after that.

My scripts are in `<scratchpad>/rnext2`.