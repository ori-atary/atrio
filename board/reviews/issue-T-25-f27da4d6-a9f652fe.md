---
brief: T-25
branch: issue/T-25
head: f27da4d6a01aa13a0adeb372c49e8a93904d6c16
stage: 2
verdict: FAIL
must_fix: [1]
ceo_only: []
reader: a9f652fec2b15664b
---
**What the mend does:** it ties each number in the gauge page to its own constant, pins the six pairs, holds the guard's trial and the manual's two numbers, and lists four skips by name. **Stage 1:** pass. The old must-fix is closed. What blocks is one false sentence; the brief makes that a must-fix.

**Must fix**
1. `skills/atrio/test_words_210.py:3-6` says the tests "quote no sentence, so a sentence can change without them". That is false, and the mend made it more so. I made true, harmless changes to the gauge page, one at a time. Ten that were green at 81bcc35e are now red:
   - the most holds as "up to ten" or "no more than ten"; "a window" for "windows"; the plain count "two" dropped before "lines", or reworded at "hand-overs"
   - a true "three lines"; a sentence with "two agents"; the right hand-over line or setting repeated; a Claude Code version named (versions are no longer stripped)
   - Smallest fix: say that a clause with a number keeps its word from `stated()`, and that a new number needs an entry there. Skipped, T-9's writer gets red tests the file says cannot happen.

**Should fix**
2. `stated()`, line 173: "lines" and "hand-overs" are plain counts, not the gauge's amounts, yet the page must hold them. Check them only where they stand, and strip versions such as 2.1.354 again.
3. `clauses()`, line 135, cuts at each line end. The page wrapped at 80, 100, 116, 118 or 120 columns is red, at 110 green; before the mend only 80 and 100 were red. Join a paragraph's lines first.
4. A number in code that also holds a letter is not read: a new line with `--autocompact 650000` stays green. The docstring says so; the mend's report ("numbers in code marks" are read) does not. No such place is in the page today. Read `--autocompact <n>` too.
5. `tools/test_atrio_governing.py:398`: "must not be refused", with the path named, is green, and so is a path named outside the reason. True rewordings (active voice, two sentences, "has to be") are red. At least refuse "must not".
6. `test_words_210.py:121`: "sections 3, 4, and 19" is green (comma before "and"); without that comma it is red. The commit says each number in a list is held.

**Nice to have**
7. New amounts as "half", "the third time" or "one minute" stay green; only "one" and "once" are declared.

**The brief's questions**
- *Must-fix of 81bcc35e closed at each place:* yes. 24 wrong numbers of my own at the places the page has, table and text: 24 red. They include two values swapped, a second hand-over row, a second number in a row, "once" for ten, hours for minutes, and a number put into the setting's code.
- *Pairs:* one added, one turned round: red. *Guard's trial:* duty, reason or whole sentence taken out: red; see 5. *Manual:* 60 and 55 changed, and the check's cap and the gauge's drain: red. 55 changed to 41 is green, as the report says.
- *Skip list:* a fifth case switched off, with or without an id, and an id changed: red. *Commands:* made-up ones in a fenced block and in the profile: red; the control is green.
- *Tests of today:* all 708 cases collected from the touched files at the base are still there at the head, and the mend changes no old assertion.
- *Both skipped at once:* never. Eight first lines (2.8, 2.9, 2.10, 2.11, empty, damaged, byte-order mark, CRLF): either 45 old or 13 new skipped. The mend's three tests outside `test_words_210.py` always run.
- *Programs:* the mend touches none. Over the whole branch the eight program files have equal syntax trees but for texts.

**Tests,** ten files on Windows, in scratch clones: today's words `726 passed, 13 skipped`; new words `694 passed, 45 skipped`. The head joins `main` at af7b8bdb without conflict; six files on that tree: `153 passed, 13 skipped`. I found no path, session id or private sentence in the diff or messages.
**Assumed:** the private words I was given are the ones that will come into force.
**Not checked:** Linux and macOS; the whole suite; `test_merge_two_readers.py`; the 45 old tests one by one (lens B); the copy with T-9's two settings.