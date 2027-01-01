---
brief: T-59
branch: issue/T-59
head: 1aeee0bda42c407b5e10062808370df27601ee3f
round: 2
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: a80103061efece9f6
began: 2027-01-01T23:08:52Z
ended: 2027-01-01T23:10:53Z
---

Both must-fixes are gone at the root, and no mend broke anything. I read only what changed since 2e3cd767: two commits, eight lines in `skills/atrio/templates/intake.md` and nine in `skills/atrio/test_atrio_templates.py`.

**The must-fixes**

1. **Gone.** The sentence at the head of a public project's "Hard rules" now reads "In the project's files and commits write only what follows for the work and the place". It names no list of places, so a ticket, a design, a review and a commit message are covered too.
2. **Gone.** A line about an offer now says "that it is on offer, and either that it is not demanded or that this is an Unknown under 'Hard rules'". The project file no longer states as fact what the profile calls unknown. A new check holds that "not demanded" stands only once on the page, so it cannot be said without its other case.

**The should-fixes**

3. **Still there, on the CTO's list.** In a public project the CEO's answer at the setup is kept nowhere, so the first decision that depends on a rule asks again. This is the one minor behind the verdict.
4. **Gone.** Where the session cannot tell whether the project is public, the profile begins "This project may be public" and no longer states it as a fact.

**What I tried**

- The three text test files give 100 passed at the new head.
- With the old page put back whole, both changed tests turn red.
- With only the "may be public" sentence taken out, its test turns red and the other stays green.
- With only the offer's other case taken out, its test turns red and the other stays green.
- The two commit messages say what the diff does, and hold no machine path and nothing personal.

**Nothing new found.** No old fault seen only now, and no file outside the two.

**Not checked**

- Any live session: whether a session writes these lines as the page says, and whether the next session finds what followed from a private answer.
- The full suite, the other two systems and the public run at this head.
- Anything outside the diff since 2e3cd767.