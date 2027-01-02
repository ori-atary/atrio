---
brief: T-63
branch: issue/T-63
head: a293c33d9dc42e2a3b32f52d67391e3f8a4e7f07
round: 1
stage: 2
verdict: FAIL
must_fix: [1, 2]
ceo_only: []
reader: a4b0ca7a57ca0f6ad
began: 2027-01-02T12:41:46Z
ended: 2027-01-02T12:44:50Z
---

**What it does.** `/atrio` now looks for a newer ATRIO release beside its first answer. It asks one question before it fetches one, and ends the window after any fetch. A renewal (section 6) now asks what the organisation demands, and the Unknown about that has one home.

**Should it be there?** Yes. It follows CEO-64, the last part of the design and the CTO's answers. It is in the right place and no larger than asked. All four changes the Architect wanted are in at this head. Only files under `area` were changed.

**Key results, by reading only**
1. *Names the newest release and what is new, and fetches only on a yes:* true as the page is written. I held its words against every exit of `look` and `get` in `atrio_fetch.py`. `look` prints the number, the note's sections and the install line, and installs nothing. Not seen live.
2. *No network, or a no: says so and goes on:* true as written, with the one exception the CTO agreed, a machine between two releases. Not seen live.

**Must fix**

1. **A page that the change makes untrue was not reached:** `docs/adopting-existing-roles.md`, line 34.
   - It describes `main`'s `/atrio` and says: "It says nothing of a newer release on the internet: it knows only the one on this machine." This change makes `/atrio` do exactly that.
   - `docs/trust.md`, part 1, asks for this search of the pages before the first reading.
   - The file is outside `area`, so the ticket needs it added.
   - *Mend:* replace the sentence with what is so now: `/atrio` also looks for a newer release and asks before it fetches one, but not for an old ATRIO, a mix, or a project where a piece is missing or that can't be judged yet.

2. **Several new rules on the page are held by no test.** The design asks for "a test on the page for each of these sentences, red without it", and `docs/trust.md`, part 1, wants each new rule broken once. I searched all test files for these. Each can be deleted from `SKILL.md` and the suite stays green:
   - "Where the newest release is offered, this waits, and comes with `drift`'s question after a no" (what is new is said once);
   - "newer here" and "does not say which release it is": the offer comes first;
   - the offer to bring back a missing skill, or to finish a change, comes "before any other question"; after a no to a missing skill, go on;
   - exit 3: "say nothing of it";
   - "Once something is put right, run `drift` again: the question may come then";
   - after a `get`: "Do nothing else in this window".

   *Mend:* add these phrases to the `holds(...)` calls that are there already, and see each turn red once.

**Should fix**

3. **"I go on with the one on this computer" is said where the window does not go on.** The paragraph "It is not asked" silences only the offer, not the sentence for "not reached".
   - With no network, a project on an old ATRIO hears it right beside "this machine needs the release that the project was set up with".
   - A mix, and a team under other names, hear it although the window ends there.
   - *Mend:* where the question would not be asked, or the window ends anyway, leave this sentence out.

4. **A half-finished way back can be taken for a finished move.** `atrio_bring.py back` saves `"room": true` and begins to remove files while `state` still says `in`. It writes `backing` only afterwards. The program itself counts `room` as `backing` (`_stands`, and the check in `in`).
   - The page names only `open`, `moving` and `backing`. So after a break at that point it offers a new release in the middle of the way back, which is what this rule is there to prevent.
   - The design has the same gap.
   - *Mend:* add "or with `room`" to the list.

5. **`docs/architecture.md`, line 239,** still says "`/atrio` once T-63 is built". After the merge it should say "`/atrio`, section 1". It is the Architect's page and outside `area`.

6. **`RELEASE.md`, the new point, promises more than the page does.** "A no is always fine, and so is no network: it goes on with the release that is there" is not so between two releases, where the window ends. The point also doesn't say that an ATRIO from a plugin or a checkout is never offered a release. *Mend:* half a sentence for each.

**Old tests:** none was changed, taken out or switched off; the test file only gained lines. By the start message, the nine new tests were red without the page's change.

**Fit for the public:** the diff and the eight commit messages hold nothing personal, no machine path and no secret.

**Load:** I judged by one person and one window on one machine. `look` is one call, with a limit of 60 seconds.

**No finding, for the Team Lead:** `docs/consults/T-54.md`, part 6, hands T-63 one more line. Section 6 of `/atrio` says that `roles` "renews each agent whole", while section 8 says that an agent's hook lines stay. The ticket does not name it, so it is still open.

**Not checked**
- I ran nothing: no test, no program, and I did not take the change away in a copy. That deleted sentences leave the suite green is from searching the tests, not from a run.
- The live tries (yes, no, no network, between two releases, an open move) are still to come.
- Windows and macOS: the suite was green at this head on Linux only.
- Whether a window really follows a page this dense, above all the order of the questions when several cases meet, only a live try can show.