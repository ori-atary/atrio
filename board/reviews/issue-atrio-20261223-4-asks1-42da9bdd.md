---
brief: atrio-20261223-4
branch: issue/atrio-20261223-4-asks1
head: 42da9bdd1ce82e1d2714e2716e0be6dd688fbe70
stage: 2
verdict: FAIL
must_fix: ["M1: amounts in common spellings pass the money stop", "M2: an answer is taken for an option whose text changed"]
ceo_only: []
---


**Verdict: FAIL** (two must-fixes, both small)
**Head read:** `42da9bdd1ce82e1d2714e2716e0be6dd688fbe70`. The branch still stands there. The merge base is `410fe3df`.

## What this change does
It adds `atrio_asks.py`, which keeps each thing that needs the CEO as a file with a permanent ID. The program prints the reminder, reads his pasted answers, closes asks and writes the board's bullets. The setup check learns two record forms (an ask, a request). `--board` also reports the asks' faults and prints one `asks` line. `/atrio` ships the program as a fifth file.

## Stage 1: pass
- **Value and place:** the need is real, the place is right, and class high is right.
- **Size:** 944 lines is large for five commands, but I found no part without a line of the design behind it.
- **`check --write` is needed.** `new` writes a skeleton that is then filled in by hand, and no other command would write the bullets after that.
- **`take --hold` is needed.** The form says words that go against their letter leave the ask open, and a program cannot judge that. Without the flag, the CTO would have to edit the CEO's message.
- Both are flags, not new commands. The Architect should add them to D1.

## Must fix

**M1. Common ways of writing an amount go into the public file with no stop** (`tools/atrio_asks.py:64-67`, `_MONEY` and `_MONEY_CODE`; ensures 4)
- **Reproduction:** one open ask, then `take --write` on:
  ```
  CEO answers (demo): 1 of 1 open
  CEO-1 r1: A
  > up to 500 usd
  ```
- **Result:** exit 0, and the public ask file holds `> up to 500 usd`.
- **Same result, run in full:** `500 nis`, `500USD`, and `500 דולר` (Hebrew for dollars).
- **Also missed by the detector (function test only):** `5k usd`, `500 eur`, `500 ils`, `500NIS`, `usd500`, `500 יורו`, `500 ש'ח`, `500 ש''ח`, `50 cents`, `CHF 40`, `20 quid`.
- **Cause:** currency codes match in capitals only and not directly after a digit. Hebrew has only the shekel.
- **Fix:** match the codes in any case when a number stands beside them, with or without a space. "The nis file" then still passes. Add the Hebrew words for dollar and euro and the apostrophe forms of the shekel, with a test for each.
- **If skipped:** his amounts are committed to a public repository. The program's own comment accepts only a bare number as a limit.

**M2. An answer is recorded for an option he never saw, although the program can tell** (`_judge_entry` and `cmd_take`; `_unrevised` is called only by `check`)
- **Reproduction:**
  1. Commit CEO-1 r1 with `- A: Publish today.`
  2. Change the line to `- A: Delete everything.` and leave `rev: 1`.
  3. `check` says FAIL: "changed since the last commit and rev did not".
  4. Run `take --write` on `CEO-1 r1: A`.
- **Result:** exit 0, and the file says `Choice: A, Delete everything.` No warning is printed.
- **It also hides the fault:** `check` then says "no fault", because closed asks are not compared.
- **Fix:** `take`, with and without `--write`, refuses an entry whose ask `_unrevised` names, and says to raise `rev` or commit the slip. Add a test.
- **If skipped:** an answer can authorise work he did not approve. A change committed without a new `rev` stays invisible either way; that limit is the design's.

## Should fix

**S1. An ask that changes while `take` runs is overwritten** (`_store`)
- The text is read when the entry is judged and written back later without a second look.
- I injected a rewrite to r2 between the two steps. `take` said "answered", wrote r1's text back, and r2 was lost.
- Six pairs of real processes at once did not hit the window; the second was refused each time.
- **Fix:** read the file again just before each write, and refuse if it differs.

**S2. `take` and `close` accept an answers file inside the repository** (D17)
- I ran `take` on a file in the board's folder and it was taken.
- D17 says a file in the repository is never his answer. Such a file, with the amount `--private` just moved out, is also one `git add` from being public.
- **Fix:** refuse a FILE inside the project.

## Nice to have
- **N1.** `new decision "Private"` with a capital P makes a public ask. Compare without case.
- **N2.** A hand-written line under "Decisions waiting" that begins `- CEO-3 and CEO-4 ...` is replaced by CEO-3's bullet, and the note is lost without a word.
- **N3.** `_ENTRY` accepts digits of other scripts: `CEO-1` followed by an Arabic zero closed CEO-10. Use `[0-9]`.
- **N4.** An ask file with mixed line ends becomes all CRLF, though `_close_text` says every other byte stays.
- **N5.** `docs/atrio-check.md` line 7 still says `/atrio` "copies the four". `skills/atrio/SKILL.md` names four as well; that file is CEO-gated and the builder reported it.
- **N6.** The asks' part of `--board` allows git 10 seconds, but the gauge stops the whole check at 5. A slow git therefore loses the whole board note. Asks2 should know this.

## The contract part

| Line | Held? | Evidence |
|---|---|---|
| Ensures 1, five commands | Held | The parser has exactly five, each with tests |
| Ensures 2, answers message | Held for the seven named refusals and for unchanged words; "nothing is guessed" fails in M2 | 20 odd messages tried by hand, below |
| Ensures 3, the whole proof | Held | The test passes; I read it against the design |
| Ensures 4, money waits | **Not held** | M1 |
| Ensures 5, board check | Held | By hand and by test: folder absent, program absent, program failing |
| Ensures 6, subfolders | Held | The test covers the merge tool and the board check |
| Invariant: commits nothing, no background work | Held | Read; git is only asked to diff and show |
| Invariant: never overwrites an ask | Held for `new`; S1 is the gap in `take` | Three `new` at once, 8 rounds: no file lost |
| Invariant: rules in one place | Held | The check calls the program and copies nothing |
| Invariant: old records stay valid | Held | All 6 old `kind: request` decisions give the same closing line on `main`'s check and this one |

**Contract change since the lane opened:** ensures 5 gained the `asks` line. It is dated in the lane file and rests on the Architect's ruling.

## Evidence by hand
- **Messages recorded with the words unchanged:** CRLF, a leading byte-order mark, Hebrew with quotes, quotes inside quotes, blank lines between quoted lines.
- **Messages refused:** text before or after, a code fence, an indented or fully quoted message, a lower-case letter or ID, words after the letter, two messages in one, old Mac line ends, UTF-16.
- **Crash at each of the five writes:** no words lost, and a second run finishes the rest. At worst the private file holds the same answer twice.
- **Private ask:** neither his choice nor his words reach the project.
- **Seat:** another session, or none, is refused; the CTO's own session writes.
- **Another project:** `/atrio`'s copy and board steps, with a different records folder and name, worked from `new` to a closed ask. The drift report was clean.
- **Speed:** loading the program costs about 9 ms. Without the folder nothing more runs; with it, one git call more.
- **Shipped lists:** the copy list, its tests and the docs name the program, apart from N5.
- **Public repository:** no governing path, new dependency, machine path or private text in the diff or the commit messages.

## Tests
- `test_atrio_asks.py`, `test_skill_copy.py` and the allowed-text test: **81 passed**.
- `test_atrio_check.py -k record`: **87 passed**, 84 deselected.
- `test_atrio_adopt.py` (38) and `test_atrio_check_board.py` (228): all passed. I then stopped that run 18 or more passes into `test_atrio_check.py`, because the PC was too loaded, so it has no closing line. No failure was seen.
- **Public check of this head:** the suite and the plugins are green on Ubuntu, Windows and macOS.

## Assumed
- The shell's session id is the one in the seat file.
- The CTO saves the pasted text faithfully; the program cannot see that.

## Not checked
- A live CTO window (a live test is the TL's).
- The move of the real asks, and any panel reading the bullets.
- Records kept on a separate branch.
- Linux and macOS by hand; only the public check covers them.
- The rest of `test_atrio_check.py` and `test_merge_config.py` on this PC.
- Speed on an idle PC.
- A message cut inside its last quoted words cannot be noticed; that is the form's limit.

**One guard refusal:** it stopped a shell command of mine that wrote a throwaway project's config under a relative name. I used the full scratch path its message names as allowed. Nothing in the repository was changed.
*Added by the Team lead:* no compaction in the reviewer's transcript.
