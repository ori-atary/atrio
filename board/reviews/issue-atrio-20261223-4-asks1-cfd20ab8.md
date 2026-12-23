---
brief: atrio-20261223-4
branch: issue/atrio-20261223-4-asks1
head: cfd20ab88a476ecec972a09005527c1a9aedb1a4
stage: 2
verdict: FAIL
must_fix: ["M1: euro amounts that were stopped before now pass", "M2: when git gives no answer, a changed option is recorded in silence"]
ceo_only: []
---

**Verdict: FAIL** (two must-fixes, both small)
**Head read:** `cfd20ab88a476ecec972a09005527c1a9aedb1a4`. The branch and origin both stand there. The merge base with `main` is `0c20291f`.

M1 and M2 are gone as the first review wrote them. But the mend lets some euro amounts through that were stopped before. The new guard for changed options also switches itself off silently when git gives no answer.

## What this change does
- **Money:** `take` and `close` stop on more spellings of money.
- **Changed options:** `take` refuses an ask whose question or options changed without a new `rev`.
- **Overwriting:** neither command overwrites an ask that changed while it ran.
- **Answers file:** neither command accepts one that lies inside the project.
- **Small repairs:** "Private" in any case, hand-written notes on the board, digits of other scripts, and one docs line.

## Stage 1: pass
The mend stays inside the findings it was given. Class high is right.

## The first review's findings, run on both heads

| Finding | At `42da9bdd` | At `cfd20ab8` |
|---|---|---|
| M1, its 15 spellings | none stopped | all stopped; `500 usd` also run in full |
| M2, git working | recorded "Delete everything." | refused, with and without `--write` (the run without it by the lane's test) |
| S1 | r2 overwritten | r2 kept, "not written", exit 1; the other entry is taken |
| S2 | taken | refused, also with the path in capitals; a sibling folder `proj-other` still works |
| N1, N2, N3 | present | gone |
| N5 | present | gone in `docs/atrio-check.md` |

## Must fix

**M1. Euro amounts that were stopped before now go into the public file** (`tools/atrio_asks.py:60-70`, and the shipped copy; ensures 4)
- **Reproduction:** one open ask, then `take --write` on `CEO-1 r1: A` with the words `> Euro 500 at most`. The same happens with `> up to fifty euro`.
- **At `42da9bdd`:** exit 1, "the words look like an amount of money", and nothing is written.
- **At this head:** exit 0, and the public ask file holds `> Euro 500 at most`.
- **Also newly passing (function test):** `EURO 500`, `euro: 500`, `twenty euro`, `up to ten euro`, `a couple of euro`.
- **Cause:** "euro" was taken out of the words that always stop. It now counts only after a digit or a word such as "hundred", never before a number.
- **Smallest fix:** put `euros?` back in `_MONEY`, and drop "the euro sign in the page" from the sentences that must pass. That sentence then costs one `--plain`. Add tests for `Euro 500` and `fifty euro`.
- **If skipped:** his amounts can be committed to a public repository.

**M2. When git gives no answer, a changed option is recorded and nothing is said** (`_unrevised`, its `except Exception: pass` and its empty string for a failed git; used in `cmd_take`)
- **Reproduction:**
  1. Commit CEO-1 r1 with `- A: Publish today.`
  2. Change the line to `- A: Delete everything.` and leave `rev: 1`.
  3. Make git time out, be absent, or exit 128. I injected each of the three in `run_git`.
  4. Run `take --write` on `CEO-1 r1: A`.
- **Result, all three times:** exit 0, and the file says `Choice: A, Delete everything.` The run without `--write` says "would be answered" and gives no warning either.
- **How likely:** it needs a git failure and a missed `rev` together. A git slower than 10 seconds is possible on a loaded PC. A git that refuses the folder would switch the guard off for good.
- **Smallest fix:** let `_unrevised` tell "no difference" from "git did not answer". In the second case `take` prints that it could not compare the asks with the last commit, and `--write` refuses until the CTO confirms or git answers. A bare refusal would leave a project without git no way on. Add a test for a timeout and for a non-zero exit.
- **If skipped:** an answer can authorise something he did not see, with no sign of it.

## Should fix
- **S1. The mend opened a short window in `take`.** The git call runs between loading the asks and judging each entry. I changed option A just after git had answered: exit 0, `Choice: A, Delete everything.` **Fix:** judge the entries first, then call `_unrevised`; the new check before each write covers the rest.
- **S2. `close CEO-1 answered` does not look for a changed option.** With the option changed and `rev` not raised, it recorded `> Yes.` with exit 0. **Fix:** the same refusal as in `take`, for `answered` only.
- **S3. Other amounts still pass, as they did before the mend.**
  - English: `fifty usd`, `fifty quid`, `usd: 500`, `usd=500`, `70k$`, `500 us$`, `500,- eur`, `500 AUD`, `CAD 500`, `5 grand`.
  - Hebrew: the dollar word after a number word (fifty, a hundred, two thousand, five hundred), and the dollar or euro word before the number.
  - **Fix:** let the Hebrew dollar word always stop, allow `:`, `=` and `,-` between code and number, and add number words. No list will be complete, so the CTO's reading of the run without `--write` stays the real guard.

## Nice to have
- **N1.** If the private file of a later entry cannot be read, the earlier asks are already closed. The board's bullets are then not rewritten and the reminder is not printed. At `42da9bdd` nothing was written in this case. `check` names the difference and `check --write` mends it.
- **N2.** For an ask that changed meanwhile, `take` prints "CEO-1: answered" and later "CEO-1: not written". The second line is right.
- **N3.** `docs/atrio-check.md`, "The asks", does not mention the two new refusals.

## The brief's two questions
- **Does an honest sentence now stop?** Yes, a few: "my 2 cents: go", "the nis2 directive", "read page 3 nis folder", "5 eur-lex pages". Each has a way on with `--plain`, so none is a must-fix. A pure slip of the pen in an option is refused until it is committed; I committed one and `take` then went ahead. A change in "Why it matters" alone is not refused.
- **Can `take` go ahead where it cannot know?** Yes, and it does not say so (M2). An ask that was never committed is also taken without a word; git has nothing to compare it with, and a note there would be honest too.

## The contract part

| Line | Held? | Evidence |
|---|---|---|
| Ensures 1, five commands | Met | The parser is unchanged; its test passes |
| Ensures 2, answers message | **Not met** when git fails (M2); the rest is met | The runs above |
| Ensures 3, the whole proof | Met | Its test passes |
| Ensures 4, money waits | **Not met** | M1 |
| Ensures 5, board check | Met | `atrio_check.py` is unchanged since the first review; public check green |
| Ensures 6, subfolders | Met | Its test passes |
| Invariant: commits nothing, no background work | Held | Read |
| Invariant: never overwrites an ask | Held | The injected change was kept in `take`; the lane's test shows it for `close` |
| Invariant: rules in one place | Held | The two copies of the program are identical |
| Invariant: old records stay valid | Held | The record check is unchanged; its tests pass |

**Contract change since the first review:** none that I found. Ensures 5 was changed before it, and that review accepted the change.

The diff has no governing path, machine path, private text or new dependency, and the commit messages have no attribution line.

## Tests
- `tools/test_atrio_asks.py` and `tools/test_skill_copy.py`: **120 passed** in 369 s.
- `tools/test_atrio_check.py -k record`: **87 passed, 84 deselected** in 143 s.
- **Public check, run 51335710561:** it is for this head. Suite and plugins are green on Ubuntu, Windows and macOS.
- My reproductions ran outside the repository. The first run overlapped with the pytest run for a few minutes, against your "one process" rule.

## Assumed
- The three git failures I injected behave like real ones; I did not remove or slow the real git.
- The rest of `main...<head>` stands as the first review judged it.

## Not checked
- A live CTO window (a live test is the TL's).
- Linux and macOS by hand. On a Mac whose disk ignores letter case, a path typed in another case may get past the "inside the project" refusal.
- Records kept on a separate branch.
- An answers file elsewhere in the same repository when the project is a subfolder of it. From the code, it would be accepted.
- `test_atrio_adopt.py`, `test_atrio_check_board.py`, `test_merge_config.py` and the rest of `test_atrio_check.py` on this PC.
*Added by the Team lead:* no compaction in the reviewer's transcript.
