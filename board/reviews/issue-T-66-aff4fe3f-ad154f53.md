---
brief: T-66
branch: issue/T-66
head: aff4fe3fdeee7471844d1be581e3dbabc52aa1b4
round: 4
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: ad154f537a5c8d054
---

Both must-fixes are gone at their root and the mends broke nothing new; only should-fix 6 stays open, on the CTO's list as you said.

I read only `git diff bd771173 aff4fe3f`: four files, all in the ticket's `area`, none under `not`.

## The two must-fixes

**10. Gone.** `_named_ways` in `skills/atrio/atrio_adopt.py` counts the files and makes only the shown names single.
- My input (four `CLAUDE.md`, two `ship.md`, `x.yml` and `x.yaml`) now reads "2 commands (ship), 4 pages of instructions, 2 checks at GitHub (x)", which is what the program's own lists hold.
- Eight commands under four names read "8 commands (one, run, three and more)".
- A small-letter `claude.md` at the root is counted once on this machine.
- Two pages at the root that git ignores are still found.

**11. Gone.** `_set_up_here` goes by the project's standard or its values file only; the page's list of marks and the docstring say the same.
- **Input a** (a team under other names with the gauge's file) is told "There is no ATRIO here, and I found no team by the usual names" again. The page's look for `.claude/roleopt.json` is unchanged in this diff and still follows that answer.
- **Input b** (the usual names with the same file) is told "I can't say yet how this project stands: some signs of ATRIO are here, and others are missing." I accept that: `project_kind` calls it a mix, the answer claims nothing that the program does not know, and nothing is written before the CEO has seen the place.
- **A side effect I looked for:** a set-up project that lost both its values and its standard is now told "I can't say yet" instead of "a piece is missing". With one of the two gone it is still "a piece is missing". That is honest, and the page names the place.

## What I ran

- **Mends taken away:** each of the three (the count, the words mark, the small-letter name) turns a test red in my copy. The small-letter one can only be red on a system that does not tell capital letters apart; it was on this machine.
- **Regression:** my 34 made-up projects give word for word the same first answers as on bd771173, and the files are the same before and after in all of them.
- **Tests of the place:** 14 passed on the unchanged copy.

## The three changed sentences

- `skills/atrio/RELEASE.md`: "offers to tell you how to go back" matches what the program now says.
- `skills/atrio/SKILL.md`, the marks of a broken-off setup: matches the program.
- `skills/atrio/SKILL.md`, the older gauge "goes by the old words and does not fit its state files": this fits the gauge's own note on the `words` key, which I read. I did not try it with an older gauge.

## Key results

1. **True.** Same tries, same answers as last round.
2. **True** for every row of the guide's table that I tried, now also for the inputs of 10 and 11.
3. I read each answer as someone who sees nothing else; each can be said in one sentence. I used no fresh agent.

## Open should-fix

**6.** The number shown is still "release 2.8" for a project on 2.10's words, as described in my first answer.

## Not checked

- The whole test run and the other two systems.
- A live window.
- The other reader's findings.
- The CEO's go for `skills/atrio/SKILL.md`, which comes after the readings.