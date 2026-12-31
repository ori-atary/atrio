---
brief: T-41
branch: issue/T-41
head: 2b1cc3a51f3f50def33c3f35ce4ebf92881c3025
round: 2
stage: 2
verdict: FAIL
must_fix: [1, 2, 3]
ceo_only: [2]
reader: a1e3897be4fcd3248
---

**What it does.** `drift` now says in its first three lines which kind a project is and which words the machine has. A new `own` lists a project's pages, settings and what stands in the way of a move. A new `keep`, with `copy --replace [--drop-own]`, records a CEO's own change to the project's standard so that a release does not take it away unseen. `/atrio`, the release note and five doc pages follow.

It should be there: it is what the ticket and both later parts of the design ask, all eleven files are in `area`, and none is under `not`. Called risky, and read so. The three findings are narrow, each seen on a made-up project. A true way out is printed in finding 1, and nothing is lost in any of them.

**Key results**
1. **True.** I built made-up projects of all five kinds and saw each named with its reason in the first line, including the neighbours:
   - a set-up that broke off before `roles` (without a trio);
   - a config with no role page, a damaged values file, and a 2.10 project with a command of its own named like a role (each a mix);
   - ATRIO's own repository (a mix, told that nothing is set up or moved).

   The machine's words come from the standard's first line. For `/atrio` I read the text only; no live window.
2. **True, but for findings 2 and 3.**
   - **Nothing is written:** I compared every file, git's own folder included, before and after `own` and `drift` on a project with all six obstacles and a stale index. Nothing changed.
   - **The secret:** a made-up secret in about 120 forms of hook command, in odd shapes of settings and in 20 forms of frontmatter appeared only where it was the command's first word, or as in finding 2.
   - **Point 2:** it names the same files as the merge tool's own check, also for a lower-case `claude.md`, a nested `.claude/`, a binary file and `.mcp.json`.

**Definition of done.** A project that cannot be brought over is told so with the reason: true. The release note says first that a project on 2.8 stays, what happens if not, and how to go back: true. The CEO's go is not mine.

**Findings**

1. **Must fix: a stop names a way out that is refused.** `skills/atrio/atrio_adopt.py`, `_standard_to_keep`.
   - **Input:** the project's `upstream.json` is missing, is not JSON (conflict marks, for instance) or has no `rules`, and the project's standard differs from the skill's. That is so at any upgrade whose release changed the standard, also where the project never touched it.
   - **What goes wrong:** `copy --replace` stops with "was changed and nobody ran `keep` ... Commit it and run `keep`". `keep` then stops with "Run `copy` first", and `copy` with "run again with --replace". The first half of the sentence may be false and its first way out leads in a circle.
   - **What still works:** `--replace --drop-own`, which the same sentence names; I tried it.
   - **What changed:** before this change `copy --replace` mended a damaged record.
   - **Smallest mend:** a stop of its own where the record does not vouch for the standard. It says that the record cannot be read, and the two ways: put it back from git, or `--replace --drop-own`. A test for the sentence.

2. **Must fix: a nested `command:` key is read as a hook.** `_hooks_of_front`, same file.
   - **Input:** frontmatter of an agent, skill or command with one hook of `type: mcp_tool` and under its `input:` a key `command: WORD`.
   - **What goes wrong:** `own` prints two hooks for one. The second reads "another's, program WORD", and point 3 names the file twice. So a value that is no hook's command is shown as a program's name, against the design's "the name is never a guess", and the numbers that T-42 is to ask by shift.
   - **Neighbour:** the same shape in `settings.json` shows one hook and no word.
   - **Smallest mend:** take `command` only at the depth of the entry's own keys, or pass over the lines under a key that has no value. A test with the made-up secret as that value.

3. **Must fix: point 3 says "arm stops there" where `arm` does not stop.** `_in_the_way`, same file.
   - **Input:** a set-up project with a hook in `.claude/agents/team/x.md`.
   - **What goes wrong:** `own` says "3. hook 4, in .claude/agents/team/x.md: arm stops there". The project's check `--before-arming` exits 0 with "a hook in any other skill or agent under .claude/: absent", because it reads `agents/*.md` only.
   - **Why it matters:** the rule of what stops `arm` now stands in two places and no test holds them equal. Point 2 is held against the merge tool, point 3 against nothing.
   - **Smallest mend:** a test that holds each case of point 3 against the check's exit, and `own` reads the agents as the check does.
   - **For the CTO, outside this ticket's area:** whether the check should look into sub-folders. No harness fact says whether Claude Code loads agents from there.

**Old tests.** One was changed: `test_no_change_of_the_ceos_stays_uncommitted_or_is_lost_unread` in `skills/atrio/test_atrio_charter.py`. The ticket asks for it (the CTO's point from T-18 on the changed standard). None was taken out or switched off; `test_atrio_adopt.py` only grows.

**Testable.** In a second copy I took ten checks out one at a time: seven of the stops and shows, and three of the rules for the kind, the gauge and the settings' names. Each turned a named test red. The builder's tests that I picked by name (the proofs of the six obstacles with the merge, the secret, `keep`, the kinds, the charter and the release docs) are green in my copy on Windows.

**`skills/atrio/SKILL.md`, sentence by sentence.** Each changed sentence is true against the program. That covers the three lines of `drift`, the folder without git, the three roads by kind, `own` after `git init`, section 6 on the project's own standard, section 8 with `keep`, and the record that git ignores. One half-sentence goes beyond the CTO's decision in the ticket: "put that rule into `this_project.tl`". It is no finding, but the CEO's go covers it.

**Docs.** `docs/adopting-existing-roles.md`, `docs/releases.md`, `docs/adopting.md`, `docs/architecture.md`, `docs/INDEX.md` and `skills/atrio/RELEASE.md` say what the program does.

**Load.** `own` on a repository of 50,000 files took 2.5 seconds.

**Public.** Nothing personal, no machine path and no secret in the added lines or the 19 commit messages.

**To name.**
- The ticket's `area` grew three times on the day the task was taken, with no dated reason in the ticket. The key results and the definition of done did not change after that.
- A line for `docs/trust.md`, no finding: "What a program shows of a project's settings is the name, never the value, and a program's name is never a guess. *`_names` and `_program` in `atrio_adopt.py`, T-41.*"

**Not checked.**
- The public check for this head: I could not see its result, and I ran nothing on Linux or macOS.
- The whole suite, and `test_atrio_adopt.py` as a whole file.
- A live `/atrio` window, and any real project.
- The decisions in `board/decisions/` beyond those the ticket carries.
- The first reader's record.