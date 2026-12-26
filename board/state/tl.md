# TL state

Written only by the Team Lead at seat `tl`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-26, the Architect's answer on T-29 (points 9 to 13, 1d282dea). T-32 is built, merged at 53e1435b, and waits for the CTO's acceptance. Seat generation 4.

## In work
- **T-29** (`board/tasks/TE-1/T-29.md`; the design `docs/consults/T-29.md`, points 9 to 13 are the newest), on `issue/T-29` in `.worktrees/T-29`, on `main` at bd8ebfa8, head a0c43b81, tree clean, **nothing pushed**. A worker built it whole (`a851a24ea13c40d42`, ended); I read all of its code and mended two gaps of my own finding (a0c43b81): a shown summary stands between lines `---`, and an epic wants a directive, not an answer alone. No agent runs. **Left, in this order:**
  1. The Architect's points 9, 10, 11 and 13, tests first, all in `tools/final_word.py`: with `--meeting` read `promptSuggestionEnabled` from the meeting's folder (`meeting_transcripts` finds it by its mark) and name that folder in the refusal; print on the screen, never in the record, every message the CEO typed after the word, with "read this before you go on"; an exclamation mark counts as a full stop at the end and after a small word, a question mark anywhere stays talk; in `docs/meeting.md` and `docs/tasks.md` the commands as `<python> -I tools/final_word.py ...`. `docs/meeting.md` ("The word from a meeting") and the named limits in `docs/tasks.md` then change too.
  2. Look at `git log`: docs under the last code commit. The whole run (twelve parts), `premerge.py private`, push, the public check.
  3. Two fresh readers, the second on `fable`, told only that it is the second. Their rules: the brief of T-32's readers was enough (machine rules, archive of the head, no Claude Code, nothing private).
  4. The result; merge with `--on-github`; `built`.
  - For the result, from the worker: no old test was changed; it broke 18 checks one at a time and a test caught each; `check` on a copy of the live board with the key at 2026-12-27: no fault. Files added to `area`: `skills/atrio/tools/atrio_tasks.py`, `docs/notes/final-word.md`.
  - **The lines for the CEO's `/atrio` window** (they go into the result):
    - `.claude/atrio.json`: `"final_word_from": "<day>"`, a day later than the `made:` of every ticket that has no `from:`, so the day after the window; and `"tools/final_word.py"` on the list `risky`.
    - `.claude/settings.json`, on the CEO's yes to CEO-68 only: `"promptSuggestionEnabled": false`.
    - The CTO's page, in "On a directive with its final word", in place of taking the summary into `board/decisions/`: run `<PY> -I tools/final_word.py directive <the summary's file>` (`--meeting` when the word was typed in the separate window); it writes the directive from what the CEO typed, and nobody writes one by hand. A summary begins `# Executive summary: <name>` and stands whole in the chat between lines `---`. When the program refuses, do what it says and ask at most once for the word. A clear answer that changes an epic's objective or key results, or that new work comes from: `<PY> -I tools/final_word.py answer "<your question>"`. A task without an epic names in `from:` that file, or `repair: <what was promised>`.
    - Section 7 of the standard, a row: "Where `final_word_from` is set, no directive, and no epic or task from one, enters without the CEO's own final word" | "`tools/final_word.py` writes the record from what the CEO typed; `tools/atrio_tasks.py` asks for it; the guard, for file tools, lets nobody write a directive by hand". And section 1, in place of "That is a rule, and no program holds it.": "A program holds that no directive, and no epic or task from one, enters without the final word (section 7); the rest is a rule."
  - For the result, not built: `atrio_meeting.py` must write the same key (a small task of its own, after the CEO's yes); a private epic would need a public record; `textAuthors` is not judged; `docs/architecture.md` does not list the program. A person must see in a panel window that the key stops the suggestions.
- NOBODY begins T-13, T-14, T-15, T-16, T-19: they left 2.10 (TE-1.md).
- Old work, not begun again without a word from the CTO; each needs a ticket first:
  - The old tests' list: name every changed old test, run none (`<private>/team-engine/larger-a-answer-2.md`, the CTO's yes `atrio-20261223-1/cto/51`).
  - Short piece 73: failed twice (6fda6445, 7e2886a9); a half-done mend lies uncommitted in `.worktrees/atrio-20261223-1-short73`. The rule that was missing: one table for all fields that the page's script reads, empty values not skipped, no browser for the altered-plan comparison.
  - PR 14's merge run; PR 11 at f0d628ba0821d570c7d432ee1c85d5b77359194e (its text must be corrected); PR 16's review (df53066f5f8c91589f523300e9b2285e11531d27); PR 13; MergeFast's page; "Left for the backlog" of brief `atrio-20261222-6`; v2.8's final spend was never told.
  - Retro 3bbb7036c0779073c25aa8f32b2b9eea02da6cc5: only with the CEO's go, after one run from an installed copy.

## Waiting for
- From the CEO, through the CTO: CEO-68, the key that switches suggested prompts off, in the project and in the meeting window (T-29).
- T-24's key result 1 on the real address needs the CEO's token.
- From the CEO, through the CTO: the go for Retro.

## Decided, and where
- What 2.10 is and what left it: `board/decisions/2026-12-25-directive-use-2-10-first-complete-it-later.md`, `board/decisions/2026-12-25-directive-atrio-2-10.md`, `board/tasks/TE-1/TE-1.md`. ATRIO's own rules and releases need the CEO's second yes.
- T-1 to T-9, T-11, T-12, T-20 to T-22, T-24, T-25, T-27, T-31, T-32: built, heads and results in their tickets. T-9, T-21 and T-31 are accepted. T-8's live proof: `board/reviews/signing-words-2.10-linux-20261226-run2.md`; its limit is accepted, `T-8/cto/3`.
- Older lanes, contracts, minutes: `board/briefs/<brief>/lanes.md`. The ids of all messages handled before 2.10's words: this file at 339b9127.
- **Never pushed, for good:** every branch of the parked engine (There 0d3ecb9b, Never 505dc40b, Reply 44ea8c57 and 4c5d45ba, Owed 2298b6d1, Delivery 23a238a5; backup `<private>/team-engine/backup-20261224/`), request 1's older branches and records, GuardQuote28 (e68c2105), GuardGaps171 (8d5005af). No detail of a guard gap and no figure of the benchmark goes into anything pushed. Nothing starts on the engine, and none of its tests runs on Windows.
- **The bounds of the lab and the benchmark** (the CTO's and the bench TL's words): no lab run spends on the benchmark's key, only the CTO opens it, and no sign-in file is copied, moved or made. On the Linux machine only the folder of T-8's live run is ours; nobody lists, reads or starts anything else there. In the benchmark's repository I read only the one file named to me (`SIDE_C_NEEDS.md`). Nobody who builds, designs or reviews the engine sees a task or a result of the long test.
- The security program's settings are the CEO's alone: no role changes them, looks for a way round them, or asks an agent to.

## Known and written nowhere
- **How the tests run here:** with `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1` and `ATRIO_PUBLIC_CHECK=1`, in parts side by side: `-p tools.check_parts --part <i>/<n>` behind the profile's command. Twelve parts at once took 14 minutes on 2026-12-26 (20 cores, 9,354 passed, 57 skipped), ten took 28 while the machine was busy: twelve, in the background.
- **Worktrees:** 15 older ones stay, each with its reason in the list in `board/tasks/single/T-21.md`; with them `T-29`. `T-31` is merged; this window stood in it until 2026-12-26, so it goes with T-37, the next cleanup. No branch is deleted, the local `ceo-trio` ones neither, until the CTO says so. `t2-live`: the guard did not let me delete its probe, no other way is tried.
- `tools/atrio_tasks.py` runs from a worktree with `--project <main checkout>` behind the command, not before it.
- **Untracked files in the main checkout are not mine and are never committed as they are:** decision files (private: neither their names nor their numbers go anywhere), brief `atrio-20261222-24`, `docs/consults/atrio-20261222-20.md`, `merged.tar`, `.claude/settings.local.json.bak-*`.
- **Outside the repository, keep and never publish:** `<scratch>/step0` (UNTOUCHED), `<scratch>/atrio-t8-live-20261226` and `-run2`, `atrio-guardquote28-private/`, `gg171-*`, `gq28-*`, `atrio-linux-*`, `atrio-signing-v272-*`, `atrio-named-*`, `atrio-meeting-proof/`, `atrio-guard-live/`.
- The private-text list and the read token in the installation's folder are opened by no worker and no reader.
- Whether an agent was compacted: `tools/atrio_spend.py compacted <id>`.
- GitHub's API: only the merge tool asks it often; one call for a list of runs is fine.

## Lessons
- Write each new order into this file when it comes, not at the turn's end.
- Never put a write and the step that rests on it into one batch.
- No shell command here may start or merely name the Claude program without need, nor run the interpreter with `-`: the guard refuses the whole call, and nothing in it runs (twice on 2026-12-26).
- A search for a text inside another finds too much ("yes" in a long message): match whole texts or ids before a number is told.
- Read the branch's own public run before a reader starts: T-8's was red twice, unseen.
- A docs commit goes under the code, never on top: the merge tool wants the verdict at the last code commit.
- A new skip in a test needs its line in `tools/test_known_skips.py`; a worker is told so.
- Never cut or join a branch by a merge commit: the merge tool wants a straight line on `main`.
- Two branches that do not conflict in git can still break each other: run the later one's tests on top of the earlier one before a row of merges.
- While a merge run puts a commit on the newest base, do not push `main`, not even the board.
- A branch that may not go to GitHub is tested on Windows alone: run it on Linux first, and tell the CTO that price.
- After a second FAIL on one place: a stricter rule, not one more case.
- After a guard's refusal never the same end by another command, not even for a plain mistake.
- `[skip ci]` only on pushes that change `board/` alone. Name the head that a search or a reader read, always.
- After a hand-over work on at once: an idle window does not compact by itself.
- A worker's own list of what it did not build is where the holes are: of T-29's, one was a wrong yes. Read it against the ticket before any reader starts.
- An agent idle over five minutes with a long window is not woken for more than a small rest.
