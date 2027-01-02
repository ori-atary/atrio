---
brief: T-63
branch: issue/T-63
head: 5743ecef8e23e4ab903bc0aa10594d037bbd65bd
round: 2
stage: 2
verdict: FAIL
must_fix: [7]
ceo_only: []
reader: a84ad9ab04198229b
began: 2027-01-02T13:20:52Z
ended: 2027-01-02T13:22:48Z
---

The round of mends removes my one must-fix and all five should-fixes, but one of the other mends in the diff widens a rule on the page past what the design allows. Everything here is by reading of `git diff a293c33d..5743ecef`; nothing was run.

**My must-fix from the first reading**

1. **Gone, at its root.** Each rule I named now has its string in a `holds` call of `skills/atrio/test_atrio_charter.py`, and each string stands on the page as the test writes it. That covers:
   - the condition for "It is also the newest release there is", and `Never "up to date"`;
   - "this waits", and "the offer of the newest release comes first";
   - "give the call 10 minutes" and "Do nothing else in this window";
   - the four lesser ones.

   I did not see any of them red; I take the text count from the coordinator's message.

**My should-fixes**

- **2, gone.** "Of all this, say nothing where the question would not be asked, or where this window ends with the first answer" also covers a team under other names without a network.
- **3, gone.** `skills/atrio/RELEASE.md` now names the installer's release, the machine whose change broke off, and the checkout and the plugin.
- **4, gone.** The place `atrio/private/asks/<project>/` agrees with `atrio_asks.py`, and the rule for a public project stands in section 6 itself.
- **5, gone.** The sentence on two releases is said after a failed line only where its last words still say so.
- **6, gone.** One test holds the page and `OTHERS` in `atrio_fetch.py` to the same four phrases.

**New must-fix, broken by a mend**

7. **`skills/atrio/SKILL.md`, "It is not asked": "with the state `open`, `moving` or `backing`, or with `room`".**
   - **Mechanism:** `atrio_bring.py` sets `room` when the way back moves an ignored file aside and never takes it out again. Its last step writes `"state": "closed"` into the same record, and `save` keeps every key. Its own reader, `open_move`, passes over a closed record before it looks at `room`.
   - **What goes wrong:** a project whose move was taken back that way keeps a closed `move.json` with `room` for good. The page's words fit that record, so `/atrio` never offers the newest release in that project and says nothing of it. The design says: "Is the state `in` or `closed`, it is asked."
   - **Smallest mend:** "or, while it is not `closed`, with `room`", and the same words in the held string of `test_when_the_newest_release_is_not_offered`, which now pins the wider phrase.
   - **Kind:** it came with the mend for a way back that broke off early, which is right for the state `in`. It is not of the same kind as finding 1.

**The other mends in the diff**

- **`docs/adopting-existing-roles.md`:** the sentence "It says nothing of a newer release on the internet" is replaced, and the new words are true. My own list missed this page the first time. The file stands in the ticket's `area` on `main` now; the ticket has no line saying when or why it was added.
- **Section 6, "renews each agent whole but for its hook lines":** true by section 8 of the same page, and now held by a test. The ticket did not ask for it; it is one clause in a paragraph that the change touches.

No test from before the task was changed or removed. No file under `not` was touched, and the three commit messages hold nothing personal and no machine path.

**Key results**
1. True by reading, except in the project state of finding 7. Not seen live.
2. True by reading, with the CTO's exception. Not seen live.

**What I did not check**
- Any run, and the new phrases red.
- The live tries.
- Windows and macOS.
- What the harness does to a call at its time limit.
- Anything under `board/reviews/`, and what the other reader found.