---
brief: atrio-20261223-1
branch: issue/atrio-20261223-6-log2
head: de77755b716c10f7645eaa526cd3b2ebc5dda9b8
stage: 2
verdict: FAIL
must_fix: [1, 2]
ceo_only: []
reader: a59a3b5bccd1b98d1
---
**What this change does.** A new program, `atrio_log.py` (`find`, `write`, `check`), makes one log of all decisions. The board's check warns when the log is behind. Asks learn `reach`, `undo` and "The options in full". A decision template is added.
**Stage 1: Pass.** It is what the request asks for, in the right place, and class high is right.

**Must fix**
1. **The log says "stands" for decisions that a newer file says are replaced or withdrawn** (`tools/atrio_log.py`, `Entry` and `_replaced`). Only the `supersedes:` key is read, and one old file has it, as free text. So all 230 lines say `stands`, without brackets.
   - At least five are untrue: the grants of $220, $350 and $400 for `ceo-trio-20261211-4` (each next raise says "It supersedes the $... of `<file>`"), `2026-12-22-go-readme-and-manual-opening.md`, and `2026-12-22-go-readme-with-the-cost-lines.md`, whose own text says "Withdrawn". Several more are replaced in part.
   - Reproduce: `write` on a clone of main, then read the last column. `find --standing 8e521e0a` returns the withdrawn go, though its help says "only what no later decision replaced".
   - It breaks point 4 of the request and the design's "marked 'replaced by <file>' once a newer one says so". The docs do not mention it.
   - Smallest fix: a dash where no key settles it, or a bracketed guess where the text names the file. `--standing` and its help must follow.
2. **The log gives a false reason** (`_WHY`: `(?:The )?(?:\w+ )?questions?`). The line of `2026-12-25-direction-a-clean-repository-later.md` says "Why asked: [(the sign-in) was answered at once: one pass lasts 8 hours ...]". That is the answer to another question and has nothing to do with the new repository.
   - The pattern also takes "Open questions": on made-up data, "**Open questions:** who paints it?" became the reason.
   - The docs promise a dash where there is doubt. Smallest fix: accept only names that mean the question put to him, and add both cases as tests.

**Should fix**
3. `find` misses a phrase that has bold or code marks inside. `find "called the charter"` says "no decision found", but `2026-12-16-charter-design-and-grant-v2-7.md` holds "called **the charter**". `_loose` should drop the marks, as `_flat` does.
4. `write` takes the words from the working copy. An edit of a tracked file that was not staged went into the log, although the docs say "Only what git tracks or holds staged is written". Read the staged text, or refuse and name the file.
5. "The options in full" passes with only "nothing here" in it. The docs say it holds For, Against, Means and Costs for each option.

**Nice to have**
6. The line of `2026-12-19-go-claude-md-gauge-sentence.md` shows only the old sentence ("was: ...") as the first of 2 points, not the new one.
7. No test holds that a file naming itself in `supersedes` is passed over.
8. `docs/architecture.md` still calls the asks' program the fifth file of the copy. The commit leaves that page to the Architect.

**The request, line by line**
1. One command finds by word, request or date: met, but for 3. 131 of 230 lines have no request, shown as a dash, so `--request` cannot find those.
2. A month can be read without opening a file: not met, because of 1 and 2. Also, 207 of 230 lines show a dash as the reason. The Team lead's ruling allows that, but the CTO should know the number.
3. A program writes it, and a second run changes nothing: met.
4. Guesses marked, missing shown: not met (1, 2).
5. Nothing untracked is written, and the runner is told: met for files and names; for unstaged words see 4.
- Must stay: met. No old decision file changes. Without a log, the board's check prints the same on main's records as main's own check.
- Brief's points: 2 not met (untrue lines), though the count is right: 230 lines for 230 tracked files, no closed asks there. 3, 4 and 8 met.
- Rulings: a full date alone shows all, other searches stop at 20: met. Reason only from a named part: met in form, but see 2. No commit from main to the head adds a file under `board/`: met.

**The try.** Each of the five was found by a word, by its request and by its date: the bar for guard reviews (ruling, 11th), the charter and grant (grant, 16th), the GuardFix waiver (19th), the retro skill's go (23rd), the SlopCodeBench packages (decision, 24th). I chose files that have a request. A sixth, "Budgets go quiet", has none and was found by word and date only. I read more than 20 lines, from the 11th to the 25th, against their files: untrue are those in 1 and 2.
**My scenarios,** on made-up decisions, staged and not committed: a grant superseded in prose and a withdrawn go both "stands"; two false reasons; an unstaged edit written; an untracked file left out and named. A log made to differ gave one WARN and the same exit code.
**Tests, all passed:** `test_atrio_log` 72, `test_atrio_asks` 274, `test_atrio_check_board` 228, `test_atrio_templates` 85, `test_git_env` 74, `test_atrio_adopt` 38, `test_skill_copy` 8, and 90 selected of 171 in `test_atrio_check`. Eleven parts undone in a copy: ten made a test fail, the eleventh is 7.
**Assumed:** main's tracked records on the day of review are what the log will be written from.
**Not checked:** the whole of `test_atrio_check` (stopped at my time limit, no failure until then); the merge tool on a real merge (only its test); Linux and macOS; the public run; the worker's claim of twenty undone parts. The guard refused two of my commands (a commit in a scratch project, a removal by relative path). I did neither, and used staged files and a second clone.