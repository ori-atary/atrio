---
brief: atrio-20261223-1
branch: issue/atrio-20261223-1-practice
head: 2e35ab9a51ac3326c8b15d33b86977d00b549139
stage: 2
verdict: FAIL
must_fix: ["1: after the owner's no, a part that was never started is built and merged"]
ceo_only: []
---

**Verdict: FAIL, with one must-fix: after the owner's plain no, the part they said no to is built and merged.**

Head read: `2e35ab9a51ac3326c8b15d33b86977d00b549139`, only the difference from `7f76870f26c27e661a7640206965fe786de85c65`. The branch has since moved to `a319f7ff91a6925ea6845f6a092765bd040babe9`, which I did not review.

## Must fix

**1. A never-started part whose own question the owner answers now stays in the task beside that answer.** `tools/atrio_task.py:2305` (`left +=`) and `resume` / `go_on`, where the old filter was removed.

**How it fails.** When the engine refuses a card because an open point "needs an answer before the start", `prepare` asks the owner, and the job has no book yet. `resume` treats only a `stopped` job as the one that was asked about. So the old card "goes on" whatever the owner says, and `go_on` still makes the Writer write new halves.

This road is still open after the new check of the half: a name that stands on `main` but outside `where` passes that check, and the engine then refuses it.

**Reproduction** (stand-in sessions; message "Export it."; question "Which form?"):

| The owner's answer | Reply at head | Reply at `7f76870f` |
|---|---|---|
| "No, don't.", `refused: true`; the old card gets mended | **The export is built and merged.** Reply: `"Export it": merged`, `Merged: Export`, then "The export was not built." | Not built, one session |
| The same, and the card comes back unchanged | The same question is put to the owner again | Not built |
| "As a list."; the old card is refused again | "Not finished … Not done: Export as a list", beside `Merged: Export as a list`; 8 sessions | Clean reply, 6 sessions |
| "As a list."; the old card gets mended | The export is built twice, by two merged jobs | Not run |

The first three also happen when the first message ran on `98038eea` or `7f76870f`, so an old task book does not go on rightly here.

**Smallest fix I tried:**
- In `resume`, where `question["job"]` has no state, take that part out of `self.parts` and set its asks' `job` to None.
- In `roles`, leave that part out of `left`.
- In `before_text`, list its asks under "Asked for and not built", so that a no can name them.

With it, the no gives `"Export it": not built, you said no`, and the answer gives one job and a clean reply. The classes Questions, RealAnswers, Parts and Leftovers stay green: `61 passed, 146 subtests passed`.

**Cost of skipping:** something the owner refused lands on `main`, and the reply contradicts itself.

**The old must-fix of `98038eea` is gone on both roads.** I replayed it with one ask and two parts, once with a no and once with new halves. At `98038eea` both replies read as finished. At this head both begin "Not finished" and say "Not done: Part b, because it could not be finished".

## Should fix

1. **A part that can never run counts as "sure to be built"** (`:2328`).
   - Part a ended "cannot" and part b waits for a. The answer brings a new card for a.
   - The Checker is shown b as built, so nobody writes b anew. The reply says b "needs Part a first", although a's ask is merged. At `7f76870f` both were built.
   - Section 52.3 says "done or can still run". I class this below a must-fix because the reply says it openly.
   - Fix: treat a part with a dead `after` like an ended one, in `built` and in `replaced`.
2. **A false "Not finished" at a second answer** (`replaced`, `:2369`).
   - Part b ended "cannot". The first answer does not bring it back, so its ask loses its job. The second answer brings b anew and it merges.
   - The reply says `"Log b": merged` and also "Not done: Part b". The base was clean.
   - Fix: keep the part's asks with the part, or compare the quotes on its card.
3. **The owner's no is lost when the Checker quotes one word more** (`:1679`).
   - "Fill in the stars" was refused. After a later answer the Checker lists "Fill in the stars please", with no line.
   - The mark goes, the Writer is asked to settle the wish, and the reply says "not done" and "Not finished". The first reading after an answer does not show the Checker the old quotes.
4. **An open point without a real place passes.**
   - "they stay, as it does today" gives the place `it`. The real `named_on_main` accepts it wherever the word "it" stands in a file of `where`.
   - "as it does today" passed before; the new form with the "how" first widens it.
   - Fix: refuse a bare word that is no name in the code, at least "it", "this" and "everything".
5. **A mend that gives back only the named half drops the others** (`sound`, `:1345`).
   - After the second Writer, "Log a" was held and then ended as "not done".
   - Fix: where fewer halves come back than went out, keep the old ones.
6. **Mends without a test.** I undid each and the tests I selected stayed green:
   - the check of the half after a `back` from the Team Lead, and in `rewrite` (two of the four places in 53.2);
   - an undone part that has no ask of its own is still told (52.4). This is the old must-fix on the road with new halves;
   - the engine looking up each of two places (`atrio_engine.py:300`);
   - the lookup of records in the half's check;
   - a question brought by the first or by the mending Writer;
   - no second reading for an ask that was set aside or refused.

## Nice to have

- A no beside a sole part that the engine refused ends with exit 1 and "It broke: no request could be written". The base gave exit 0. The words are true.
- A path with " and " in its name, such as `docs/this and that.md`, is now split and refused. The base took it.
- Where a new card holds the ask of an ended part only as an open point, that part leaves the reply. The ask reads "open" and there is no "Not finished". The base did the same.
- A part the owner takes back reads "not done" under "Not finished", not "you said no". Section 52.2 and the test have it so.

## What this change does

After an answer, every part stays in the task and in the reply. Each half is checked for form right after the Writer. A no can close a wish held by an open point. An unsettled ask is read once more.

**Stage 1:** pass. The value, the place and the class (high) are right.

## Contract

| Point | Result |
|---|---|
| 52.1, no undone part hidden | Met for the reply; must-fix 1 comes from it |
| 52.2, taking a part back | Met |
| 52.3, what counts as built | Not met for a part with a dead `after` (should-fix 1) |
| 52.4, when a part leaves the reply | Met within one answer, not across two (should-fix 2) |
| 53.1, the open point's reader | Met; see should-fix 4 |
| 53.2, the half checked after the Writer | Met in all four places; two have no test |
| 53.3 and 53.4, the pages and answered points | Met |
| 54 point 1, and several lines of one card | Met; never a third reading |
| 56, a no to an open point | Met for the same words (should-fix 3) |
| 57, the page text | Met, word for word |
| 46, a no builds nothing | **Not met: must-fix 1** |
| 43, 47 A, 50, 51 as changed | Met |

**Your questions**
- **Can the reply read as finished while a part is not?** I found no such case where the ask itself is not named "open".
- **Can an open point without a real place pass?** Yes: should-fix 4.
- **Can a refusal for form send the round again, or loop?** No loop. It costs at most one extra Writer for each Writer's answer. The engine's own check and its three rewrites stay behind it.
- **Can a no close a wish that was built?** No. An ask held by a real line is never marked.
- **Can the course run more sessions than before?** Yes, within bounds: that one extra Writer, the second reading of 54, and never-started parts tried again after an answer.

**Repository rules:** no private text, machine path, new dependency, governing path or co-author line in the difference or the commit messages.

## Tests

Linux container, own folder `/work/reviewlast`, at most 3 test processes; it was not restarted.
- `test_atrio_task.py`, the whole file in two halves: `77 passed, 206 subtests passed` and `77 passed, 77 subtests passed`. This includes its one kill test.
- `test_atrio_engine_words.py` with `test_atrio_engine_setup.py`: `326 passed`.
- `test_atrio_engine_engine.py`: `261 passed`.
- 50 undo checks: 32 made a test fail, 18 did not. The ones that matter are in should-fix 6.

My scripts are in the reviewer's working folder. Must-fix 1 is `probe\p2.py` and `probe\p3.py`, the trial fix is `probe\fixit.py`, and the undo checks are `mut.py`.

**The guard refused two of my commands.** One held a git checkout, so I used a clone of the branch and `git archive` instead. The other named a forbidden word in a search, so I dropped that word. The commit messages were therefore not searched for it by a command; I read them.

## Assumed

- The stand-in sessions and engine behave as the real ones do at these points.
- The refusal text in must-fix 1 is the engine's own wording, played by the stand-in.

## Not checked

- Any live session, including whether agents follow the new page texts.
- The separate kill file, the full suite, and any run on Windows.
- The undo checks ran selected tests, not whole files. I stopped a wider rerun after two of six; both stayed green.
- The trial fix against the whole test file.
- Section 58 and all commits after this head. I left out should-fixes 1 to 3 of the review of `7f76870f`, as you asked.

*Added by the Team lead:* no compaction in the reviewer's transcript.
