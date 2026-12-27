# TL state

Written only by the Team Lead at seat `tl`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-27, T-36's proof 5 is tried. Seat generation 4.

## In work
- **T-36** (`board/tasks/TE-1/T-36.md`, 1 x 2, risky, two readers; design: its own part "Decided by the Architect", `docs/consults/T-18.md`, part E and the last part) is taken on the CTO's word, 27 December. Worktree `.worktrees/T-36`, branch `issue/T-36` from cb1947c6, nothing committed in it yet.
  - *Proof 5, tried* (`<scratch>/t36/try5.py`, a made-up project with the guard's own function): a role window with its seat may `git push origin origin/main:refs/heads/work`, `git merge --ff-only origin/main` and `git pull --ff-only origin main`. So the Team Lead moves `work` forward, no person is needed. The guard does not stop a role's own push to `main` or a forced one either: only the remote refuses, and the page says so.
  - *The places:* the message is in `board_only_move`, `tools/merge.py` near line 1940 (and its copy in `skills/atrio/tools/`); `no_push_to` in `role_settings`, `skills/atrio/atrio_adopt.py` near line 533; `VALUE_KEYS` there asks for every key today, `protected_branch` may be left out; `docs/merge-tool.md` near line 933 and `docs/atrio-check.md` line 69 speak of `no_push_to`.
  - ***The ticket is wrong in one point*** (read, `tools/merge.py` near lines 1973 to 1990): the refusal is not in one place. Where `tested.settings.check != DEFAULT_CHECK`, which is every other project, the function returns with "not merged again on a new base: the required check is the project's own command" BEFORE it looks whether the base moved. So the new sentence must come there too: fetch first, and where the base did not move say so with the way out, in both cases; exit 3 stays. Key result 2 needs a test with a project's own check as well. For the result: say it departs from "in one place", and why.
  - *For the tests:* `Fixture` in `tools/test_merge.py` takes `base="work"`; line 1844 there has a remote whose `pre-receive` hook refuses every push. For T-36 the hook refuses `refs/heads/main` only (an `update` hook, as in `test_merge_github.py` line 682).
  - *Next:* the tests first (proofs 1 to 4, with a real remote that has a hook), then the code, then the way on `docs/merge-tool.md` and `docs/adopting.md`.
- T-34 is on `main` at 95257eb0 (from 3d4f1ed0), built; its result names every test that went and what is left. **From now until T-18 no project is set up from this checkout.**
- T-40 is on `main` at 2fdd7695 (from 2b5324f5), built; its result says what it left for T-18, T-34, the Architect and the list of finds.
- **The CTO's order, 27 December:** build T-36; no further merge before the CTO's word: the CEO's `/atrio` window comes first, then the VS Code extension. A push of `board/` alone needs no asking: look at `git status` first, and hold it while `.claude/atrio.json`, `.claude/skills/atrio-cto/SKILL.md`, `skills/atrio/STANDARD.md` or `skills/atrio/test_role_templates.py` shows as changed. After that window: `skills/atrio/test_words_210.py` on `main`.
- T-33 is built: on `main` at d12ab6f0. What it left for T-18 stands in its result ("For T-18") and in `docs/notes/project-copy.md`. T-46 is passed over: not full, and the extension's.
- T-17 is built and waits for the CEO's one use on the phone, at the CTO's acceptance. T-43 (f8e3adc0) is switched on nowhere; its result holds the lines for the window.
- T-29 (8aa80402) is switched on nowhere either.
- NOBODY begins T-13, T-14, T-15, T-16, T-19: they left 2.10 (TE-1.md).
- Old work, not begun again without a word from the CTO; each needs a ticket first:
  - The old tests' list: name every changed old test, run none (`<private>/team-engine/larger-a-answer-2.md`, the CTO's yes `atrio-20261223-1/cto/51`).
  - Short piece 73: failed twice (6fda6445, 7e2886a9); a half-done mend lies uncommitted in `.worktrees/atrio-20261223-1-short73`. The rule that was missing: one table for all fields that the page's script reads, empty values not skipped, no browser for the altered-plan comparison.
  - PR 14's merge run; PR 11 at f0d628ba0821d570c7d432ee1c85d5b77359194e (its text must be corrected); PR 16's review (df53066f5f8c91589f523300e9b2285e11531d27); PR 13; MergeFast's page; "Left for the backlog" of brief `atrio-20261222-6`; v2.8's final spend was never told.
  - Retro 3bbb7036c0779073c25aa8f32b2b9eea02da6cc5: only with the CEO's go, after one run from an installed copy.

## Waiting for
- From the CTO: the word for T-36's merge.
- From the CEO, through the CTO: the go for Retro.

## Decided, and where
- What 2.10 is and what left it: `board/decisions/2026-12-25-directive-use-2-10-first-complete-it-later.md`, `board/decisions/2026-12-25-directive-atrio-2-10.md`, `board/tasks/TE-1/TE-1.md`. ATRIO's own rules and releases need the CEO's second yes.
- T-1 to T-9, T-11, T-12, T-17, T-20 to T-22, T-24, T-25, T-27, T-29, T-31, T-32, T-33, T-34, T-39, T-40, T-43, T-44, T-45, T-48: built, heads and results in their tickets. T-9, T-21, T-31, T-39, T-44, T-45 and T-48 are accepted. T-8's live proof: `board/reviews/signing-words-2.10-linux-20261226-run2.md`; its limit is accepted, `T-8/cto/3`.
- Older lanes, contracts, minutes: `board/briefs/<brief>/lanes.md`. The ids of all messages handled before 2.10's words: this file at 339b9127.
- **Never pushed, for good:** every branch of the parked engine (There 0d3ecb9b, Never 505dc40b, Reply 44ea8c57 and 4c5d45ba, Owed 2298b6d1, Delivery 23a238a5; backup `<private>/team-engine/backup-20261224/`), request 1's older branches and records, GuardQuote28 (e68c2105), GuardGaps171 (8d5005af). No detail of a guard gap and no figure of the benchmark goes into anything pushed. Nothing starts on the engine, and none of its tests runs on Windows.
- **The bounds of the lab and the benchmark** (the CTO's and the bench TL's words): no lab run spends on the benchmark's key, only the CTO opens it, and no sign-in file is copied, moved or made. On the Linux machine only the folder of T-8's live run is ours; nobody lists, reads or starts anything else there. In the benchmark's repository I read only the one file named to me (`SIDE_C_NEEDS.md`). Nobody who builds, designs or reviews the engine sees a task or a result of the long test.
- The security program's settings are the CEO's alone: no role changes them, looks for a way round them, or asks an agent to.

## Known and written nowhere
- **How the tests run here:** with `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1` and `ATRIO_PUBLIC_CHECK=1`, in parts side by side: `-p tools.check_parts --part <i>/<n>` behind the profile's command. Twelve at once, in the background: 14 minutes, or 32 while another project's tests run (those are never ended).
- **Worktrees:** 15 older ones stay, each with its reason in the list in `board/tasks/single/T-21.md`. `T-31` is merged; this window stood in it until 2026-12-26, so it goes with T-37, the next cleanup. No branch is deleted, the local `ceo-trio` ones neither, until the CTO says so. `t2-live`: the guard did not let me delete its probe, no other way is tried.
- `tools/atrio_tasks.py` runs from a worktree with `--project <main checkout>` behind the command, not before it.
- **Untracked files in the main checkout are not mine and are never committed as they are:** decision files (private: neither their names nor their numbers go anywhere), brief `atrio-20261222-24`, `docs/consults/atrio-20261222-20.md`, `merged.tar`, `.claude/settings.local.json.bak-*`.
- **Outside the repository, keep and never publish:** `<scratch>/step0` (UNTOUCHED), `<scratch>/atrio-t8-live-20261226` and `-run2`, `atrio-guardquote28-private/`, `gg171-*`, `gq28-*`, `atrio-linux-*`, `atrio-signing-v272-*`, `atrio-named-*`, `atrio-meeting-proof/`, `atrio-guard-live/`.
- The private-text list and the read token in the installation's folder are opened by no worker and no reader.
- Whether an agent was compacted: `tools/atrio_spend.py compacted <id>`.
- GitHub's API: only the merge tool asks it often; one call for a list of runs is fine.

## Lessons
- Never put a write and the step that rests on it into one batch.
- No shell command here may start or merely name the Claude program without need, nor run the interpreter with `-`: the guard refuses the whole call, and nothing in it runs (twice on 2026-12-26).
- A search for a text inside another finds too much ("yes" in a long message): match whole texts or ids before a number is told.
- The merge tool wants the verdict at the last commit that changes code: a docs commit may lie on top, but a verdict on its head is not read.
- A new skip in a test needs its line in `tools/test_known_skips.py`; a worker is told so.
- Never cut or join a branch by a merge commit: the merge tool wants a straight line on `main`.
- While a merge run puts a commit on the newest base, do not push `main`, not even the board.
- A branch that may not go to GitHub is tested on Windows alone: run it on Linux first, and tell the CTO that price.
- After a second FAIL on one place: a stricter rule, not one more case.
- A private task's branch: neutral words from the first line on, in comments, test names, docs and commit messages; rewriting them later cost a round (T-39).
- A page about a rule says how the program judges, never what comes of single cases: that was untrue twice (T-39).
- Tell a reader in the brief: begin with the header itself, no code fence, no machine path; the recording program refused an answer for that (T-44).
- After a guard's refusal never the same end by another command, not even for a plain mistake.
- `[skip ci]` only on pushes that change `board/` alone. Name the head that a search or a reader read, always.
- A worker's own list of what it did not build is where the holes are: of T-29's, one was a wrong yes. Read it against the ticket before any reader starts.
- A guard on shell habits blocks a command that stages or commits and holds a search or a long text behind it: staging and committing in a command of its own, a long message from a file. What is blocked has done nothing, so nothing that rests on it goes into the same batch.
- A commit with `[skip ci]` that changes a page or a skill can turn `main` red unseen: after a window of the CEO's run `skills/atrio/test_words_210.py` on `main`.
- A value or a rule that another page defines is never described anew, only named with that page: one line in my own words on `autocompact` cost T-33 a failed round.
- Of two readers' findings on one head make one commit: each new head costs both readers and the whole run. A small should-fix after the last PASS goes into the result.
- A page that goes into a project is tried with other values than ours: another board, branch and setting. Both readers of T-40 found our own values left on one.
- Where tests are taken out by a list, ask of each what else it held: break the rules that stay and see a test turn red. Both readers of T-34 found five that nothing held any more.
- Start the whole run only when no mend is due any more, and after the last edit once.
