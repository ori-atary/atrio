# TL state

Written only by the Team Lead at seat `tl`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-26, the Architect: T-29's design is mended (516d1911). Handed over in place once at the short-step line; the window works on. Seat generation 4.

## In work
- **T-32** (`board/tasks/TE-1/T-32.md`; designs `docs/consults/T-18.md` part A and `docs/consults/atrio-20261222-22-3.md`, without its `--rules-only`), on `issue/T-32` in `.worktrees/T-32`, cut from `main` at 0594d260. **Three steps stand, last 86da4e43:** `copy`, `drift`, `profile`; the setup check's list and its line on the standard (its tests without "record" in the name were still running when it was committed: run `tools/test_atrio_check.py` whole again); the board's folder in `atrio_tasks.py`. Old tests changed: `test_the_folder_has_one_name`, `test_the_record_reads_a_release_folder_marker` (its fixture), and the profile's test on the standard, replaced. **Left:** the board's folder in `atrio_meeting.py` (and its copy), `tools/plugin_check.py` (210), the docs in the area, the ticket's proofs, the whole run. After this window's compaction the rest goes whole to one fresh `atrio-worker` (before it no new agent may start), with the ticket, the worktree, the machine's rules, how the tests run (below) and these findings:
  - The ticket's facts hold. `UNIT` has seven files in `skills/atrio/atrio_adopt.py` and five in `tools/atrio_check.py` (104). The four new programs also need their copies in `skills/atrio/tools/`, which `tools/test_skill_copy.py` holds equal.
  - `profile` writes the standard into the config folder through `standard_copy` (231). Two tests hold that: `skills/atrio/test_atrio_adopt.py` (434) and `tools/plugin_check.py` (210).
  - The board's folder is fixed text in `tools/atrio_tasks.py` (`FOLDER`, 47, and the help) and in `tools/atrio_meeting.py` (56, 86, 101, 993, 1025 to 1035). The reader for `records.path` is there: `atrio_paths.records_place`.
  - Untrue after the change: `docs/adopting.md` (148, in the area); `plugins/claude-code/README.md` (48) and `skills/atrio/SKILL.md` (46, 47), which are not: say it in the result, they belong to T-18.
  - Then: two readers, the second on the model that `LOCAL.md` names, and what each found that the other did not goes under `## Result` (the trial over five risky tasks).
- **T-29 can be taken up again once T-32 is built or waits** (`board/tasks/TE-1/T-29.md`; the mended design `docs/consults/T-29.md`, 516d1911). First try one thing live: does `"promptSuggestionEnabled": false` in a scratch project's settings stop the suggestions in the panel? That key waits for the CEO's yes, through the CTO; the rest can be built. On `issue/T-29` in `.worktrees/T-29` only the facts rows are committed (ce4f8350), not pushed. It changes `tools/atrio_tasks.py` too: whichever of the two comes second runs its tests on top of the first. Risky: two readers.
- NOBODY begins T-13, T-14, T-15, T-16, T-19: they left 2.10 (TE-1.md).
- Old work, not begun again without a word from the CTO; each needs a ticket first:
  - The old tests' list: name every changed old test, run none (`<private>/team-engine/larger-a-answer-2.md`, the CTO's yes `atrio-20261223-1/cto/51`).
  - Short piece 73: failed twice (6fda6445, 7e2886a9); a half-done mend lies uncommitted in `.worktrees/atrio-20261223-1-short73`. The rule that was missing: one table for all fields that the page's script reads, empty values not skipped, no browser for the altered-plan comparison.
  - PR 14's merge run; PR 11 at f0d628ba0821d570c7d432ee1c85d5b77359194e (its text must be corrected); PR 16's review (df53066f5f8c91589f523300e9b2285e11531d27); PR 13; MergeFast's page; "Left for the backlog" of brief `atrio-20261222-6`; v2.8's final spend was never told.
  - Retro 3bbb7036c0779073c25aa8f32b2b9eea02da6cc5: only with the CEO's go, after one run from an installed copy.

## Waiting for
- From the CEO, through the CTO: the key that switches suggested prompts off (T-29).
- T-24's key result 1 on the real address needs the CEO's token.
- From the CEO, through the CTO: the go for Retro.

## Decided, and where
- What 2.10 is and what left it: `board/decisions/2026-12-25-directive-use-2-10-first-complete-it-later.md`, `board/decisions/2026-12-25-directive-atrio-2-10.md`, `board/tasks/TE-1/TE-1.md`. ATRIO's own rules and releases need the CEO's second yes.
- T-1 to T-9, T-11, T-12, T-20 to T-22, T-24, T-25, T-27, T-31: built, heads and results in their tickets. T-9, T-21 and T-31 are accepted. T-8's live proof: `board/reviews/signing-words-2.10-linux-20261226-run2.md`; its limit is accepted, `T-8/cto/3`.
- Older lanes, contracts, minutes: `board/briefs/<brief>/lanes.md`. The ids of all messages handled before 2.10's words: this file at 339b9127.
- **Never pushed, for good:** every branch of the parked engine (There 0d3ecb9b, Never 505dc40b, Reply 44ea8c57 and 4c5d45ba, Owed 2298b6d1, Delivery 23a238a5; backup `<private>/team-engine/backup-20261224/`), request 1's older branches and records, GuardQuote28 (e68c2105), GuardGaps171 (8d5005af). No detail of a guard gap and no figure of the benchmark goes into anything pushed. Nothing starts on the engine, and none of its tests runs on Windows.
- **The bounds of the lab and the benchmark** (the CTO's and the bench TL's words): no lab run spends on the benchmark's key, only the CTO opens it, and no sign-in file is copied, moved or made. On the Linux machine only the folder of T-8's live run is ours; nobody lists, reads or starts anything else there. In the benchmark's repository I read only the one file named to me (`SIDE_C_NEEDS.md`). Nobody who builds, designs or reviews the engine sees a task or a result of the long test.
- The security program's settings are the CEO's alone: no role changes them, looks for a way round them, or asks an agent to.

## Known and written nowhere
- **How the tests run here:** with `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1` and `ATRIO_PUBLIC_CHECK=1`, in parts side by side: `-p tools.check_parts --part <i>/<n>` behind the profile's command. Six parts at once took 28 minutes on 2026-12-26 (20 cores, 9,276 passed, 57 skipped): take more parts, in the background.
- **Worktrees:** 15 older ones stay, each with its reason in the list in `board/tasks/single/T-21.md`; with them `T-29` and `T-32`. `T-31` is merged; this window's shell stands in it, so it goes with T-37, the next cleanup. No branch is deleted, the local `ceo-trio` ones neither, until the CTO says so. `t2-live`: the guard did not let me delete its probe, no other way is tried.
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
- An agent idle over five minutes with a long window is not woken for more than a small rest.
