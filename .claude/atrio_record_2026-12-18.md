# Record of the CEO's /atrio window, 2026-12-18 (each role's helper, items 105 and 109, the sub-projects)

Written by the window itself before it closes. The CTO's window gets this file's path in one line.

**The short version:** the seven writes are on `main` at `48914db`, and every check passed. **An open role window
cannot start its helper until it is reopened:** this window, opened before the helper files existed, was answered
"Agent type 'atrio-cto-helper' not found". The spawn lists bind at once, so until its window is reopened the CTO and
the Architect can start only the two docs agents. The window cost about 16M tokens against a figure of 4M.

## What the CEO asked for, in the CEO's words

He typed `/atrio` and nothing else. That loaded the installed release, v2.6, which knows no helper. The CTO had
prepared a text for him to paste instead (brief `atrio-20261216-2`, scope `/cto/36`); it was not pasted. The window
found that text in the CTO window's transcript and took it as the plan, not as his word: it worked from `main`'s v2.7
text, tried the plan in a scratch clone, showed him one page and asked. His answers, in this window:

> Yes, all seven (Recommended)

to "Shall this /atrio window write the seven changes ... then commit and push them to main?", and

> Yes, one small start (Recommended)

to "Right after the write, shall this window start one helper once (about 0.1M tokens) to see whether an
already-open window can use a new helper without being reopened ...?".

## What this window did

1. **Read** the installed standard (v2.6) and `main`'s (v2.7), the installation profile, the README and the vision,
   the board's page, the three decisions, backlog items 105, 109, 112 and 113, consult `atrio-20261217-7` with its
   addendum, the brief's rulings, the guard's page and code, and every file it then changed.
2. **Tried the seven writes in a scratch clone** outside the repository, with one script that asserts each anchor
   occurs once. The same script then wrote the main checkout, so what was tried is what landed, byte for byte.
3. **A fresh Opus reviewer,** never the writer, read the trial commit against the standard, the skill, the
   templates, the decisions and the guard's code: no must-fix; one should-fix, folded (below).
4. **Waited for the TL's merge run** of Lane Records (it ran 29 minutes) instead of pushing into it, then tried the writes
   again on the new `main`, since that lane changes the setup check.
5. **Wrote, committed and pushed** the ten files, and nothing else.

| File | Change | Commit |
|---|---|---|
| `.claude/agents/atrio-cto-helper.md`, `atrio-architect-helper.md`, `atrio-tl-helper.md` | new: `model: sonnet`; tools Read, Grep, Glob, Bash (the Architect's also WebFetch, WebSearch); `autoCompactWindow: 684000`; the body is `skills/atrio/templates/helper.md`, the core and the fitted part, word for word | `48914db` |
| `.claude/atrio.json` | `spawn_agent_types` for `cto`, `architect` and `tl`; a `sub_agents` entry per helper (`tools`, `write_only_outside_repo`, `no_merge`, `no_commit_or_push`); `board/CHARTER.md` on the CTO's write list (item 105). `readonly_agent_types` stays, and the guard no longer reads it | `48914db` |
| `.claude/agents/atrio-worker.md`, `atrio-reviewer.md` | `autoCompactWindow: 684000` after `model:` (item 109) | `48914db` |
| `.claude/skills/atrio-{cto,architect,tl}/SKILL.md` | one last bullet, "Your helper" (the helper note's first two sentences and `/cto/36` point 4's third). Frontmatter and hooks untouched | `48914db` |
| `.claude/atrio/PROFILE.md` | a "Sub-projects" paragraph after "Board" | `48914db` |
| `.claude/atrio_record_2026-12-18.md` | this record | its own commit, the next on `main` |

Nothing outside the repository was changed, so there is no backup. The way back is a revert of `48914db`.

**One edit to the plan's words.** The plan's paragraph said "backlog item 112's test holds that gate". When the page
was shown that test was not merged, so the reviewer called the sentence untrue. It was written as "The gate for that
is backlog item 112: a test on what ATRIO ships", which is true before and after that lane's merge.

## The checks

- **The guard, called by hand on the new config** (the `session` entry, hook inputs from files): a helper's Write,
  SendMessage, connector call and, for the CTO's helper, WebFetch are refused, each reason beginning `atrio guard:
  (session)` and naming I9; a helper's `git commit` is refused ("no commit (I9)"); its Read passes, and the
  Architect's helper's WebFetch passes. With probe seat files in the clone: each role starts its own helper and the
  two docs agents; another role's helper, Explore, Plan, a general agent, a fork and a call with no type are
  refused, naming `spawn_agent_types.<kind>` and I1; the TL also starts the worker and the reviewer.
- **The setup check,** `tools/atrio_check.py` with no option, on the main checkout after the write: exit 0, 32 lines,
  every one `ok`. It names `atrio-reviewer` as the reviewer (item 113's fix arrived with Lane Records).
- **Tests, in the scratch clone at the first trial** (`main` at `1b6662a`):
  - `test_atrio_governing.py`, `test_atrio_check.py`, `test_atrio_guard_helpers.py`: `1538 passed`;
  - the tests marked `real_checkout`: `32 passed, 4690 deselected`;
  - `tools/rename`: `333 passed`;
  - `test_atrio_guard.py`, `test_atrio_paths.py`, `test_merge_config.py` and `skills/atrio`: `1587 passed`.
- **Tests, in the clone again after Lane Records merged:** the marked tests `34 passed, 5078 deselected`; the first
  three files `1645 passed`.
- **Tests, on the main checkout after the commit:** the marked tests `34 passed, 5078 deselected`;
  `test_atrio_governing.py` `397 passed`. The cap check: four lines, all `ok`.

**Not run:** the full suite, the merge tool itself, and any start of Claude Code.

## The live check

One Agent call from this window, type `atrio-cto-helper`, after the push. The harness answered:

> Agent type 'atrio-cto-helper' not found. Available agents: atrio-reviewer, atrio-worker, ...

So a window that was open before a definition existed does not learn of it. Not seen: whether a compaction, a
resume or the agents menu makes an open window learn of it, and anything about a started helper (its tools, its
model, its window). Those are the TL's second pass (L4 and L1 in the real windows).

## The report's four parts

- **Installed and verified:** nothing new. No helper has run here, and no refusal was seen in a live window. The
  hand probes call the guard's own entry with made inputs: they show the config is read as meant, not that a
  window is held.
- **Installed, unverified:**
  - the spawn lists (I1, I2): the setup check exited 0 on this run; verified by a role's first refused spawn of a
    type off its list;
  - the helpers' entries (I9): verified by the TL's second pass of L4 and L1;
  - the three definitions: verified by a role's first helper start in a reopened window;
  - `autoCompactWindow: 684000`: seen to take effect in a definition only at 100,000, in print-mode runs
    (`docs/harness-facts.md`); verified when a sub-agent of this repository compacts near 650,000, which the
    measured peaks say is rare;
  - the CTO's charter path: verified by the CTO's first write of `board/CHARTER.md`.
- **Unavailable:** a helper, in every role window opened before `48914db`, until that window is reopened.
- **Policy only:** when to use a helper (the role's judgment); a helper's shell beyond the forms the guard reads
  (a drift guard, never "enforced"); spend (I7).

## What the record measures

- **The case:** mode A, an existing trio; no audit was run and no audit file written, because the plan named seven
  writes and "nothing else".
- **Questions asked:** 2, in one dialog, each with its recommended answer shown; both answered with the
  recommendation. No intake question: the project's charter is not this window's.
- **The CEO's minutes:** he typed one command and answered one dialog. The dialog waited about 85 minutes.
- **Tokens,** from the transcripts, four usage fields per message id, at 10:02 local: this window 11.2M in 46
  requests, the reviewer 4.7M, so about 15.9M, and about 17M with this record. The plan's figure was 4M central,
  6M buffered: four times over. Cause: a window of this kind re-reads its whole context on each request (about
  240k), and it read the standard twice, the consult and the brief's rulings in full.

## Left undone, and why

- **A helper's own live run** (its tools, that it holds no message tool): this window cannot start one.
- **The test that ties the three helper texts to the template** (consult `-17-7`, A5 puts it in this window): it
  is code, and code goes by a branch and a review. The reviewer compared the three by script and found them equal.
- **The machine's side of v2.7:** the launch value stays 650,000 and the installation profile still says the
  compaction comes 15k to 20k below it (measured since: 32k to 34k). Both wait for the v2.7 tag and the window that
  moves this machine to it.

## Findings, for the CTO to rank

1. **An open window does not learn of a new agent definition.** Every adopter meets it at an upgrade that adds the
   helpers: `/atrio`'s report should tell the human to reopen the role windows, and `docs/harness-facts.md` has no
   row for it.
2. **Every helper loads `CLAUDE.md`,** which tells every session to read the standard's first sections, the README
   and the vision at its start. A helper may pay for those reads each time, against consult `-17-7` A3 ("it reads
   what its brief names"). Item 107 measures the same load.
3. **The Architect's ask** (consult `-17-7`, forward line, "nice 6"): a helper's definition should say it writes
   only by a full path outside the repository. The shipped template does not, and the definitions follow the
   template. A template change through a lane, then a later window.
4. **The role skills are over "about 80 lines":** 85, 84 and 93 now (82, 81 and 90 before). None cites the charter
   or carries v2.7's compaction text by citation; they predate both.
5. **The profile's "Token envelope" paragraph** ends with a sentence that turns untrue at the v2.7 tag, and its
   "Not read" paragraph does not name the paragraphs added on 2026-12-17 and today.
6. **This window ran four times over its figure.** A window that only applies a prepared plan could be briefed to
   read less, or the trial and its review could be the TL's before the window opens.

## What each role does next

- **The CEO:** close this window. Then reopen each role window when its role says it is at a safe step (below);
  the TL's last, since its running sub-agents end with its window.
- **CTO:** backlog items 105 and 109 are done at `48914db`; rank the findings; refresh the board's "Next for the
  CEO". Until your window is reopened you can start only `claude-code-guide` and `web-fetch`. Ask the CEO for the
  reopening at a safe step, as a hand-over to a new window (STANDARD section 8).
- **Architect:** the same limit until your window is reopened. Docs made untrue: `docs/atrio-guard.md` (the lines
  saying this repository's config has no `spawn_agent_types` and names no helper, and the limit that speaks of
  Explore and Plan here), `docs/adopting.md` (the guard row's "names no helper yet"), and a harness-facts row for
  finding 1.
- **TL:** you keep `atrio-worker` and `atrio-reviewer`; a general agent, Explore and a fork are refused from now.
  Your helper needs a reopened window: hand over to a new one when your lanes are at rest and your sub-agents'
  work is pushed. Then the second pass: L4 and L1 in the real windows, and the guard's hand checks.
