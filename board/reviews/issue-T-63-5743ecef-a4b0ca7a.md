---
brief: T-63
branch: issue/T-63
head: 5743ecef8e23e4ab903bc0aa10594d037bbd65bd
round: 1
stage: 2
verdict: FAIL
must_fix: [7]
ceo_only: []
reader: a4b0ca7a57ca0f6ad
began: 2027-01-02T13:20:49Z
ended: 2027-01-02T13:21:24Z
---

**What changed.** The mends of the first reading: four files, all under `area` as the ticket has it now. Both earlier must-fixes are gone. One mend brought a new fault, and my own wording caused it. It takes a few words on the page and in one test.

**The earlier must-fixes**
- **1, the page that said the contrary: gone.** `docs/adopting-existing-roles.md` now says that `/atrio` looks for a newer release and asks first, and when it does not. That fits the page of `/atrio`.
- **2, rules without a test: gone.** Each rule I named now stands in a `holds(...)` call, with a phrase long enough that deleting the rule turns the test red. That is from reading; no red run was made of them.

**The earlier should-fixes**
- **3: gone.** "I could not find out ..." is no longer said where the question would not be asked, or where the window ends with the first answer.
- **4: the gap is closed, but the mend goes too far:** see 7.
- **5:** goes to the Architect after the merge, as you say.
- **6: gone.** The release note now names the machine between two releases, the checkout and the plugin.

**Must fix**

7. **After a finished way back, the newest release may never be offered in that project again.** *Broken by a mend; not there before.* I had proposed the words "or with `room`" myself, and they were wrong.
   - **Where:** `skills/atrio/SKILL.md`, section 1, "It is not asked": "with the state `open`, `moving` or `backing`, or with `room`".
   - **Mechanism:** `atrio_bring.py back` sets `room` to true when a file that git ignores is in the way. Nothing ever takes it out again. When `back` has finished, it saves the state `closed`, and `room` is still true. The program is not misled, because `open_move` passes over every closed record. The page has no such exception.
   - **What goes wrong:** a project was moved and taken back, and an ignored file was in the way. By the page's words its closed record still counts as an open move. `/atrio` then says nothing of a newer release, in this and every later window, and gives no reason. Key result 1 is not true there. It also goes against the design ("Is the state `in` or `closed`, it is asked") and against the new sentence in `docs/adopting-existing-roles.md` ("is not finished").
   - **Mend:** "with the state `open`, `moving` or `backing`, or `in` with `room`", and the same phrase in `test_when_the_newest_release_is_not_offered`. `open` and `moving` are named already, so `in` is the only state that needs `room`.

**The other mends, no finding**
- **Between two releases:** the special closing sentence now comes only when the failed line's last words still say so. That fits the program: `main` prints the state of the links last, at every stop.
- **The folder of the private questions,** `atrio/private/asks/<project>/` in the config folder, is where `atrio_asks.py` writes them.
- **In a public project only the place where a rule stands:** the same as question 4 of the intake.
- **"Renews each agent whole but for its hook lines"** now agrees with section 8.
- **The new test that holds the page and the program to the same words** on the other projects reads the program's own text, so a change on either side shows.
- **Old tests:** none from before this task was changed. In this task's own tests, phrases were only added or made longer.
- **Fit for the public:** the diff and the three commit messages hold nothing personal, no machine path and no secret.

**Key results, by reading only.** 1: true as written, but for the case in 7. 2: true as written, with the exception the CTO agreed. Neither has been seen live.

**Not checked.** I ran nothing. The suite was green at this head on Linux only. The live tries are still to come. I did not search the whole anew.