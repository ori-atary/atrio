---
name: atrio
description: >
  The CEO's own command for the trio. Type it yourself in a window of the project; it is set so the model does not
  start it (`disable-model-invocation`). It sets up a CTO, an Architect and a Team lead with their hand-over skills
  (or audits an existing trio against the ATRIO standard, or upgrades a project to the installed release). It asks
  the human only what the repository cannot say, writes the one-page charter and a first backlog, copies the guard
  and the merge tool into the project and arms them only after their check passes, and ends with a report of what is
  installed and verified, installed but unverified, unavailable, or policy only, and the first request for the CTO.
  Close the window when it is done.
disable-model-invocation: true
---

# /atrio

Read `STANDARD.md` beside this file in full first. It is the bar; this file only says how to apply it. Then read the
installation profile, `~/.claude/atrio/LOCAL.md`: the machine's rules (for example which Python interpreter to use,
called `<PY>` below), the model ids and the launch lines. Carry the machine rules into every sub-agent brief, with
this line: "Use no connector (MCP) tool and send no message. Your final answer is your only report." It stays in
every brief, and in what this window writes into the role skills (section 3), until the project's armed guard holds
it (STANDARD §2 I9) and the report names a live observation of it.

**This window's model:** the most capable tier the user can keep for the whole sitting, at high effort. A tier whose
usage limit could end the sitting early is the wrong pick, even when it is stronger. On another harness: not
supported yet.

**Every question to the CEO shows a recommended answer, and "yes" accepts it.** A go to write or to arm is a "yes",
never silence.

## 0. Where you are, and what your authority is
- **The project root** is the top of the git repository that holds the current directory. `<p>` is its folder name
  in lower case, with hyphens for spaces. Where there is no repository, the current folder is the root: the writes
  begin with `git init` and a first commit, on the human's yes (section 3 step 5).
- **This skill's folder,** `<skill>` below, holds `STANDARD.md`, `RELEASE.md`, `atrio_adopt.py`, `templates/` and
  `tools/`. The harness names it here: `${CLAUDE_SKILL_DIR}`. Where that still reads as a variable, not a folder, and
  the harness printed "Base directory for this skill", that is it. Otherwise it is where the installer links it:
  `$CLAUDE_CONFIG_DIR/skills/atrio` when that variable is set, else `~/.claude/skills/atrio`. A plugin install puts it
  in Claude Code's plugin folder instead, which moves on every update: use it for this window only and write it into
  no file. Check that `<skill>/atrio_adopt.py` and `<skill>/tools/atrio_guard.py` exist. If no place holds them, ask
  the CEO for the folder; section 4 waits for the answer.
- **A plugin install** (`<skill>` is in Claude Code's plugin folder) runs no installer. At the start of every run,
  run `"<PY>" -I "<skill>/atrio_adopt.py" profile`, where `<PY>` is the profile's interpreter or, with no profile
  yet in the config folder (`$CLAUDE_CONFIG_DIR`, else `~/.claude`), a Python 3.13 or later you find (try `python3`,
  then `python`, and on Windows `py -3.13`; check each with `--version`). It writes `atrio/LOCAL.md` there from
  `<skill>/LOCAL.example.md` when none exists, with that interpreter's full path filled in, and never touches one
  that exists. It also refreshes `atrio/STANDARD.md` there: on a plugin install, the role skills and every brief
  cite the standard at that path, written `${CLAUDE_CONFIG_DIR:-$HOME/.claude}/atrio/STANDARD.md`, never at
  `<skill>`. With no Python new enough, stop and tell the CEO in one line to install Python 3.13 or later. After a
  new profile, tell the CEO that its placeholders (the models and the launch lines) are the CEO's to fill in before
  the first role starts.
- **Work from the main checkout,** and read facts from the remote integration branch. A local checkout may be behind.
- **The grant is policy.** The CEO grants governing authority by opening a window in the project and typing `/atrio`
  there, for what the CEO asks in that window (STANDARD §2 I6, §9). Nothing checks who typed it. It is not
  authentication and not a security boundary.
- **The mechanism is narrower.** Where the guards are armed and their live tests pass, they refuse a governing write
  by a role window and by every sub-agent: enforced for the file tools, a drift guard for plain shell forms
  (STANDARD §2). They do not judge a main window with no role, so they cannot tell this window from any other.
- **The authority ends when the window closes.** The last step tells the CEO to close it. A role command typed here
  ends it in mechanism, but `/clear` or `/resume` undoes that.
- **The window writes its own record before it closes.** What the CEO said here and what this window did are gone
  when it closes, and no role saw them. Section 6 says what the record holds and where it goes.
- **Sub-agents read and draft; this window writes every governing file,** in every mode. A sub-agent's governing
  write is refused where the guards are armed.

## 1. Inventory, read-only, then the interpreter variable
List, with paths:
- **role skills:**
  - the standard names (`.claude/skills/<p>-{cto,architect,tl}` and their `-oldtonew`);
  - any other skill whose description makes it a CTO, orchestrator, architect or team lead (read the frontmatter of
    every `.claude/skills/*/SKILL.md`).
- **sub-agent definitions** in `.claude/agents/`, with their `model:`, `effort:` and `tools:` lines.
- **guards and gauge:** `.claude/atrio.json`, `.claude/roleopt.json`, and every hook, each listed as found: in
  `.claude/settings.json` and `.claude/settings.local.json`, and `hooks:` in the frontmatter of every skill under
  `.claude/skills/` and every agent under `.claude/agents/`.
- **the project's own board,** if any: its queue or backlog, roadmap, lane files, decision log, progress notes, and
  the words it uses for priority.
- **seats and state** (`.claude/atrio/seats/`, `<board>/state/`, or the project's older board files), and
  whether `.claude/` is ignored by git.
- **the guard's files:** the copy in `.claude/atrio/tools/` and its record `upstream.json`; where the record exists,
  `"<PY>" -I "<skill>/atrio_adopt.py" drift` says whether each file still equals it. Also an older copy in `tools/`
  (`atrio_guard.py`, `atrio_paths.py`, `merge.py`).
- **the start load,** in every mode: `"<PY>" -I "<skill>/atrio_startload.py" --project <the project>` measures the
  project's main checkout (not a worktree): what a session loads before its first word (instruction files and their
  imports, rules without `paths`, the memory index, the start hooks' output), in estimated tokens (characters divided
  by 2.7, to the next whole number). Above 10,000 estimated tokens (not at it) it proposes moving rule bodies, from
  files under the project root that git tracks (any file under the root where there is no repository), never from
  `CLAUDE.local.md`, and from none when git cannot answer, to a doc read on demand, behind a short index with a
  pointer to each rule (STANDARD §11); every other file it lists as not this project's to move. The script changes
  nothing, and a move applies only on the CEO's word, item by item, since instruction files are CEO-gated.

**No role skill and no board of its own (a front page, queue, briefs or reviews):** mode B. **Otherwise:** mode A. **A project with an upstream record** whose `version` is
older than `<skill>/RELEASE.md`'s: mode A, with section 5.

**The case, guessed from the inventory.** These signals are guesses for the first runs; the intake's first step asks
the human to confirm the case, with the guess as the recommended answer.
- **Mode A:** the test above.
- **Empty (mode B):** no git repository, no commit, or only the files a new repository holds (a README, a licence, an
  ignore file) and no source.
- **Early (mode B):** source present; under about 50 commits or 3 months of history; no tag and no CI.
- **Mature (mode B):** every other project.
- **Team, added to any case:** more than one human author in the last 90 days (bots left out), or a `CODEOWNERS`
  file.

**In either mode, before any study or audit,** write the `ATRIO_PY` variable where it is missing, as section 4 step 1
says, on the CEO's yes. The restart that step asks for costs nothing here: there is no work yet to lose. The case
picked before a restart is picked the same way after it.

## 2. Mode A: audit an existing trio
1. **Check** the project against every section of STANDARD.md, with one Opus sub-agent per role for a large project.
   Each gets the standard, the role's files, and the instruction to return findings as text, never edits.
   Where the project has no charter, one Sonnet sub-agent also runs section 3 step 1's study, its guess table only,
   so the gap questions of step 6 skip every `stated` field.
2. **Write** the deviations to `.claude/atrio_audit_<YYYY-MM-DD>.md`, in this window; a later audit of the same day
   adds `-2`, as the record does (section 6).
   - Number them, in plain English.
   - Each has: what deviates (file:line), what the standard says, the fix, its size (S, M or L), and the risk if
     skipped.
   - Group them: names and seats; authority and guards; roles and flow; models; hand-over; review and integration;
     hygiene and size.
3. **Plan renames** (a legacy name to `/<p>-<role>`) as a reference sweep: CLAUDE.md, the board, docs, scripts and
   gauge configs, the project's memory folder, hand-overs. The sweep is part of the fix.
   A rename whose old name appears in any existing hook (in a settings file, or a skill's or an agent's frontmatter)
   is listed for the CEO and never applied, anywhere: the old name stays in the skill's folder and its `name:`, in
   its `-oldtonew` skill, in the keys of `.claude/atrio.json` and `.claude/roleopt.json`, and in the sweep. The hook
   keeps the old name, and a hook is never rewritten (section 4).
4. **Adopting an existing project,** the audit follows these points:
   1. keep the project's ids and id schemes, never renumber; map or alias them onto the board contract;
   2. a long-lived lane is a standing brief with its own lane file; a per-lane backlog is that lane's findings
      file, not a second backlog;
   3. audit first; change each governing file only on the CEO's word, item by item;
   4. never migrate while a release is in progress: ask, and wait;
   5. the kit and the tools stay outside what the project ships;
   6. Windows first;
   7. report an over-cap governing file with options for the CEO, never fail it outright;
   8. the line of authority beyond the standard's floor (who says merge, push, deploy) comes from the project
      profile.

   **The mapping table.** Put it on the audit's page, with each row filled from the project's own files. It never
   renumbers, and a row with nothing to map says so:

   Each row reads: the project has -> it maps onto: how.
   - a queue, backlog or issue list -> the one backlog, `<board>/BACKLOG.md` (STANDARD §13 rule 1): keep its ids;
     the item's fields (level, size, class, estimate central and buffered, measured cost) become columns or aliases,
     blank where unknown; a small item carries only size, class and one estimate.
   - its priority words or labels -> P0 to P3 (§14 rule 1): propose which word is which level; the meanings go into
     the profile; the CEO confirms them or says them, and they are never read as settled.
   - a roadmap or phases -> the CEO's page, `<board>/BOARD.md` (§13 rule 6), and the milestones (§14 rule 5): a
     milestone names the backlog items that make it; the roadmap file stays where it is and the page cites its ids.
   - a front page already named `BOARD.md`, in the board's folder or at the project root -> kept where it is: never
     write a second front door (`atrio_adopt.py board` writes none beside a root page, and the check's cap reads a
     root page too); list its gaps against §13 rule 6.
   - a long-lived lane -> a standing brief with its own lane file; the lane keeps its name.
   - a per-lane task list -> that lane's findings file, pointed to by a backlog line; never a second backlog.
   - a decision log, notes or ADRs -> `<board>/decisions/` or its own place, named in the profile: one file per
     decision; the originals are not moved without the CEO's word.
   - progress notes or hand-over notes -> each role's state file with §8's eleven headings: the old notes stay and
     the gaps against §8 are listed.
   - its architecture notes -> `docs/architecture.md`, named in the profile: the five headings; the Architect carries
     the text over, not this window.
   - its briefs, task specs or tickets -> kept in place with their own ids and files, never renamed. The brief's form
     (`<board>/templates/brief.md`, STANDARD §4 step 1) is written beside them, not over them. The mapping is the list
     of what the project's briefs must gain to hold the short form: front matter (id, from, to, date, form), a
     `# Brief <id>:` title, and the parts (status and authority with its budget and "Not authorised:", grounding with
     its marks, the short version, the Definition of Done, what is out of scope, decisions for the CEO with defaults),
     put on the audit's page. They stand above the file's first `##` heading; the CTO adds them to a brief as it next
     writes one.
   - its plans or work notes per brief -> the brief's lane file (`<board>/templates/lanes.md`, §4 step 2), kept where
     they are and under their own names: the audit lists what the form adds: a `# Lanes of brief <id>`
     title, the challenge (for a full brief, the TL's five), a `## Lane states` heading and the report block at the
     end. A long-lived lane's file is such a file.
   - its consults, design notes or advice -> a consult's answer
     (`<board>/templates/consult.md`, §3 Architect), kept where the project keeps them: the audit lists what they
     lack: a `# Consult <id>:` title, an "Asked by ... on <date> under STANDARD ..." line, the answer first, what was
     read and not read, who decides what, what is not answered.
   - its review notes, PR reviews or verdict files -> the review record (`<board>/templates/review.md`, §5), kept as
     they are with their names and places. A project that runs the merge tool also needs the record's header (brief,
     branch, head, stage, verdict, must_fix, ceo_only) on each verdict file the tool is to count: list which lines each
     lacks, and add them only on the CEO's word, since the merge tool reads that folder.
   - nothing for a row -> the template: `atrio_adopt.py board` writes it where absent and keeps what is there.
5. **List the `@` imports** in the instruction files (`CLAUDE.md`, `CLAUDE.local.md`, `AGENTS.md`, nested ones),
   with the CEO's options. The merge tool refuses a merge while an instruction file holds one.
6. **Show the CEO one page:** the counts per group, the start load's total and any proposal (section 1), the
   five most important items, the mapping table,
   the imports, and the path to the full list. Where the project has no charter, the page also holds the charter
   as drafted from the gap questions (section 3 step 3, with the budget for mode A) and what step 7 adds: one
   confirmation, not two. Where it has one, section 3 step 5's re-run rule applies.
   For each existing file the window will change, the page shows each line it will change as it is and as it will
   be; a move shows as the move. Where a remote exists, it names the push of this window's commits (section 6), says
   that the record goes too, where git does not ignore it, and lists every other commit on the branch that the remote
   does not have, since the push would publish those too. Wait for the go; the CEO may exclude items by number.
7. **On go, this window applies, in this order,** skipping every name step 3 holds back:
   1. renames and their sweep;
   2. sub-agent `model:`, `effort:`, `tools:` and `autoCompactWindow` lines;
   3. the profile, `.claude/atrio/PROFILE.md`, written as mode B step 1 writes it, from this audit's findings and
      `<skill>/templates/profile-section.md`; a profile already there is kept and only its missing sections are
      appended. Its P0 to P3 section and its architecture line are read from the project's board, or the CEO is
      asked, and written on the CEO's word; then the charter, where the project has none, as section 3 step 5 says;
   4. `.claude/atrio.json`, as mode B step 2 describes it;
   5. each role skill written where absent, or rewritten small (mode B step 2), and the worker, reviewer and
      helper definitions written where absent (one already there is never replaced), keeping every hook line any of
      them already holds, unchanged, and adding none;
   6. the `-oldtonew` skills;
   7. the board's missing files (the four forms in `<board>/templates/` among them) and the seat files' ignore rule:
      `"<PY>" -I "<skill>/atrio_adopt.py" board` writes only what is absent, and never replaces a file. Run it only
      after the mapping table is approved, then fill the new `BACKLOG.md` from the project's queue with its own ids,
      so the project never holds two backlogs; the old queue file stays, with one line saying where its items went;
   8. nothing else: section 4 copies and arms the guard, on the CEO's go for it.

   Before these writes the window records `git status --porcelain --ignored`. It changes no other line and no file
   the page does not list, the backup below aside. After the writes it compares `git status --porcelain --ignored`
   with that record and `git diff` with the page, and reports any other changed line or file, the backup aside, as
   a fault.

   Before editing ignored `.claude/` files in place, copy them to `.claude/atrio_backup_<date>/`. Tracked files go
   by the project's own road: governing files (everything under `.claude/`) by its road for those, and where the
   merge tool is that road, this window commits them itself, since the tool refuses every governing path on a
   branch; other files through the project's own branch and PR road. `.claude/settings.local.json` is never committed.
8. **A fresh Opus reviewer,** never the writer, reads the result against STANDARD.md file by file and returns
   findings. Fold them, then section 4, then report (section 6).

## 3. Mode B: set up a new trio
1. **Study the project** with one Sonnet sub-agent, read-only, in every case but the empty one (nothing to read). It
   maps the project before judging it:
   - the README and the docs;
   - the build, deploy and release config;
   - the dependencies, the entry points, the tests and how to run them, CI;
   - the conventions in practice and the expected load;
   - any board or issue folder;
   - the hard rules: secrets, production, licences.

   It returns its findings, at most about 120 lines, saying what it did not read, and for each field of
   `<skill>/templates/charter.md` one row of the guess table in the shape of `<skill>/templates/intake.md`: the guess,
   its evidence (file and line) and how it knows, `stated`, `inferred` or `absent`. This window keeps the table for
   the intake and the record (section 6), and keeps the findings to write, at step 5, to `.claude/atrio/PROFILE.md`,
   followed by `<skill>/templates/profile-section.md`:
   - **What P0 to P3 mean:** the study proposes, from the project's issue labels, its risks and its release rhythm,
     what puts an item at each level in this project; the window writes the proposal in, marked as a proposal, and
     the CEO confirms or changes it on the one page (step 5). `atrio_adopt.py board` never pastes the levels: this
     window does, at step 5;
   - **Standing rules:** one line naming `docs/architecture.md` as the home of the project's standing rules.
2. **Draft the files of STANDARD §12** with one Opus sub-agent, from STANDARD.md, LOCAL.md and PROFILE.md, while step
   3 runs: no draft needs the answers. It returns the text; this window writes the files, at step 5.
   - **Each role skill stays under about 80 lines**, in this order:
     1. frontmatter: `name:` and a folded `description: >` with its triggers, and nothing else. The guard's check
        holds a role skill's frontmatter to exactly that before arming, and section 4 adds the hook;
     2. one line on who the role serves, then "Your rules: STANDARD §0, §2, §3 <role>, and §n…": the sections it
        must read at boot, never copied;
     3. the launch line from LOCAL.md;
     4. the boot, in the order of STANDARD §8 "The boot", which it cites for the steps, giving only this project's
        commands: test the guard, run the cap check, read the installation profile, the state file and the charter,
        reconcile, check in, and last run the gauge's `booted` (`skills/compaction-roleopt/SKILL.md`, "The skills").
        Where no guard is recorded, it skips the test and says so in the check-in (STANDARD §8). The skill words the
        guard's test exactly: with the Write tool, never Edit, write a new file `.claude/guard-test.md`, by its full
        path. An Edit's own check of its text can answer before the guard does, and shows nothing about it. A pass is
        a refusal that begins `atrio guard:` and names that path. A refusal that says "no seat file" is no pass: type
        the role command and test again. Any other error is no result: test again with a new file name there. Only a
        write that went through means that the guard is not live: leave the file, name it in the check-in and work
        read-only.
        The cap check is
        `"$ATRIO_PY" -I .claude/atrio/tools/atrio_check.py --caps`, run from the project folder after arming the
        guard, or at once where none is armed: it runs either way. It warns and never blocks. A WARN on the role's own
        state file: rewrite it at the next hand-over, or at once if idle, and say so in the check-in. A WARN on
        another role's file or on the CEO's page goes to its owner (the CTO owns the page). A `--` line (file not
        found) is normal before the board is written;
     5. the project profile the role needs: commands, paths, the merge tool, the project's hard rules, and one line
        citing the charter: its path, `<board>/CHARTER.md`, read at boot (STANDARD §8). The CTO cites a section of
        it in each brief's outcome and grounding (§4 step 1); the TL reads it for the challenge's first question;
        the Architect weighs a rule against its Off-limits; a sub-agent reads it only where its brief names a
        section;
     6. the paragraph "Your helper": `<skill>/templates/helper-note.md`, in the role's words;
     7. the compaction text, by citation of STANDARD §8 and never copied, each in the role it concerns: the context
        plan's lines by their names (the short-step line, the step limit, the hand-over line); every check-in's
        resume point; the TL's drain at the warning, with its bound of 40 minutes (STANDARD §8); and the TL's
        transcript check before a reviewer's verdict counts (§5). Also, in every brief the role writes, the interim
        line of the top of this file, quoted. A later upgrade (section 5) removes that line where the guard's I9 is
        verified live.

     A role skill over the cap of about 80 lines loses item 6 first, down to its first two sentences, then the
     detail of item 4 that STANDARD §8 already holds. A role skill is not finished unless it cites
     both the charter (item 5) and STANDARD §8 (items 4 and 7).
   - **Each `-oldtonew` skill** holds what `skills/compaction-roleopt/SKILL.md` ("The skills") gives it, under about
     30 lines: its in-place steps end with the gauge's `handed-off`.
   - **The worker, reviewer and helper definitions** name `model:` and `effort:` (medium for the worker and the
     helpers, high for the reviewer, STANDARD §12) and set `autoCompactWindow` to a declared backstop:
     684,000 for the 1,000,000-token models the agents run on here (the CEO's decision of 2026-12-18 on
     consult `atrio-20261218-3`, part 4). A sub-agent has no hand-over line: its record is its pushed branch or its
     final answer (STANDARD §5), so for it a compaction is an accident the plan avoids. The TL sizes each lane so
     that its sub-agent ends under the roles' hand-over line (STANDARD §8), and the backstop sits above that; the
     agent compacts one harness gap below it. The setting is a ceiling and not a cost: a request costs what the
     context holds, so a larger window costs nothing until an agent grows into it, and a smaller one compacts the
     agent early. A compacted reviewer's verdict does not count (STANDARD §5). The measured peaks are the evidence that
     684,000 is
     enough: **a peak plus the 34,000 harness gap must be under it.** A request's context is `input_tokens +
     cache_read_input_tokens + cache_creation_input_tokens` of an assistant message's `usage`, and a peak is the
     largest over one transcript. Measured on this repository's sub-agent transcripts on 2026-12-17, each selected
     by the `agentType` in the `agent-<id>.meta.json` beside its `agent-<id>.jsonl` (the project's reviewer and
     worker agent types, here `atrio-reviewer` and `atrio-worker` and any names they had before a rename):
     reviewers, 147 transcripts, largest peak 302,074, so 302,074 + 34,000 = 336,074, under **684,000**; workers,
     62 transcripts, largest peak 389,188, so 389,188 + 34,000 = 423,188, under **684,000**. A helper takes the
     same backstop, and the harness caps any value at the model's window. A project measures its own transcripts
     the same way and replaces the figures; these are this repository's. The TL reads each reviewer's transcript for a
     compaction; when one shows, a fresh reviewer reads
     a smaller scope (STANDARD §5), the TL notes it in the lane file, and nothing raises the value. A worker and a
     reviewer point to STANDARD §5. An agent file already in `.claude/agents/` is never replaced: list it for the CEO.
   - **The helper definitions** `.claude/agents/<p>-{cto,architect,tl}-helper.md` (STANDARD §1, §12): the economical
     tier in `model:`, its `effort:`, and `tools:` Read, Grep, Glob and Bash, with WebFetch and WebSearch added for the Architect's;
     no tool that writes a file, starts an agent, sends a message, notifies the user or reaches a connector. The body
     is `<skill>/templates/helper.md`: its core, word for word the same in all three, then the one part fitted to
     the role.
   - **`.claude/atrio.json`** holds:
     - the write allowlists per role (the CTO's holds `<board>/CHARTER.md`: the CTO is the charter's one writer
       after `/atrio` writes it once, STANDARD §13 rule 8), and the code, docs, CEO-gated and governing paths,
       with the seven patterns the merge tool requires: `**/.claude/**`, `**/.mcp.json`, `**/.worktreeinclude`
       and `**/.gitattributes` governing; `**/CLAUDE.md`, `**/CLAUDE.local.md` and `**/AGENTS.md` CEO-gated;
     - the spawn lists: `spawn_agent_types`, a table keyed by seat kind (`cto`, `architect`, `tl`), never by the
       role skills' names, with all three keys present. `cto` and `architect` hold their own helper,
       `claude-code-guide` and `web-fetch`; `tl` holds `<p>-worker`, `<p>-reviewer`, `<p>-tl-helper`,
       `claude-code-guide` and `web-fetch`. For example `{"cto": ["<p>-cto-helper", "claude-code-guide",
       "web-fetch"], "architect": [...], "tl": [...]}`.
       Explore, Plan, general-purpose and a fork are on no list. An older `readonly_agent_types` stays as it is;
     - a worker entry under `sub_agents` with `no_write: governing`, `no_merge` and `no_push_to` naming the
       integration branch, a reviewer entry with `no_merge`, `write_only_outside_repo` and `no_commit_or_push`,
       and for each helper an entry with `tools` (a JSON list, the tools of its definition, never a comma
       string), `write_only_outside_repo`, `no_merge` and `no_commit_or_push`;
     - the merge tool's three keys, each only where the project differs from its default: `required_check` (a JSON
       list of the command's words, `{python}` as the first word for the tool's own interpreter, for example
       `["{python}", "-m", "pytest", "-q"]`), `integration_branch` (else `main`), and `records` (`{"path": folder}`
       on the integration branch, else `board`; or `{"branch": name, "path": folder}`, and then that branch is in
       the worker's `no_push_to` too).
   - **The board** is written by `"<PY>" -I "<skill>/atrio_adopt.py" board` from `<skill>/templates/`, not by a
     sub-agent: `<board>/BACKLOG.md` (the four levels, an item's fields), `<board>/BOARD.md` (the CEO's page, STANDARD
     §13 rule 6), `<board>/briefs/`, `reviews/` and `decisions/`, `<board>/state/{cto,architect,tl}.md` (each born
     with §8's eleven headings), `<board>/templates/` (the four forms of the handoffs, STANDARD §15: `brief.md`,
     `lanes.md`, `consult.md` and `review.md`, kept out of `reviews/` and `decisions/` because the merge tool reads
     those), and `docs/architecture.md` (the five headings of the standing rules). No roadmap plan is seeded.
     `.claude/atrio/seats/`, and nothing wider under `.claude/`, is in `.gitignore`: the board step appends that rule
     when it is missing. It copies no charter, no intake and no helper template.
   - **No hook** in any role skill, and `.claude/settings.json` is not written here: section 4 does both.

   Fit every command, path and convention to PROFILE.md, never to another project.
3. **The intake,** in this window. Read `<skill>/templates/intake.md`: it holds the questions, their words, their
   recommended answers and the rules of asking. The charter's fields are `<skill>/templates/charter.md`'s. This step
   holds the rest. First confirm the case with the human, with the guess of section 1 as the recommended answer; that
   confirmation is no question of the budget.
   - **Order:** Purpose and users; What "working" means; What is off-limits; What comes first; The meaning of P0 to P3;
     Who decides merge, push and release.
   - **Added by the case:** a team repository, and the empty folder, add the questions the intake names.
   - **Rhythm:** where an answer changes the next question, ask one question and wait; where it does not, ask up to
     three together; never all at once. Each question says how many remain.
   - **What is asked:** a field the study marks `stated` is not asked: it shows on the one page for the human to
     strike or edit. An `inferred` field is asked with the guess as the recommended answer, and an `absent` one is
     asked. In mode A only the gaps are asked, and what the project's own files answer is read, not asked.
   - **Budgets,** the CEO's caps for the first runs, in questions; a team repository adds 2:

     | Case | Budget |
     |---|---|
     | Empty | 15 |
     | Early | 8 |
     | Mature | 6 |
     | Mode A | 6 |
     | Team | +2 |

   - **Stop rule:** the intake ends at the first of these: every field has an answer or an explicit Unknown; the
     budget is spent; the human says "enough". Nothing goes over the budget unless the human asks for more.
   - **Unknowns:** a field with no answer is written as the intake gives it, and each Unknown becomes one backlog
     line, outside the 3 to 5 first items. A guess is never written as a fact.
   - **The empty folder** also needs a git repository and a remote, which the intake asks for. With no remote, "a
     remote and a required check" is the first backlog item, the profile's Tests reads "none yet", `required_check`
     stays unset, and the report lists the merge tool as Unavailable. The stack is a constraint or a wish, never a
     decision: the first Architect consult makes it.
4. **A fresh Opus reviewer** reads the drafts, and the charter draft once the intake ends, against STANDARD.md,
   PROFILE.md and the human's own words, and returns findings. Fold them. This review comes before the one page.
5. **The one page, then the writes.**
   - **The one page** shows: the project's root, as git resolves it (a folder inside another repository is shown, never
     assumed); the start load's total and any proposal (section 1); the charter as drafted;
     the P0 to P3 words, marked as proposals where they are; who
     decides merge, push and release; the first backlog (3 to 5 items, and one line for each Unknown); the files to
     be written (for each existing file the window will change, each line it will change, as it is and as it will
     be); the README seed,
     where no README exists (at most about 10 lines, the first one marking it a seed,
     from the charter's "What it is" and "For whom" only, never over a README); and the three launch commands.
     Where a remote exists, it names the push of this window's commits (section 6), says that the record goes too,
     where git does not ignore it, and lists every other commit on the branch that the remote does not have, since
     the push would publish those
     too. The human confirms or edits it; "yes" accepts it. Nothing is written in the project before this, the
     `ATRIO_PY` variable above excepted. Keep each edit for the record.
   - **The writes,** in this order: with no repository, `git init` and an empty first commit
     (`git commit --allow-empty -m "<message>"`: there are no files yet, and a bare commit opens an editor),
     listed on the page, so on the human's yes; the charter from its template to `<board>/CHARTER.md`, with the
     date and the record's path on the line under its title, then
     `"<PY>" -I "<skill>/tools/atrio_check.py" --record <board>/CHARTER.md` must exit 0;
     the profile and its sections; the board, with `BACKLOG.md` filled from the first backlog; the README seed; the
     files of step 2. The window changes no other line and no file the page does not list. Where a repository exists
     before the writes, it records `git status --porcelain --ignored` before them; after them it compares
     `git status --porcelain --ignored` with that record and `git diff` with the page, and reports any other changed
     line or file as a fault. Commit every file the page lists that git does not ignore, `.claude/atrio.json` among
     them, by the road section 2 step 7 gives; never force-add one, and never commit `.claude/settings.local.json`. Then
     section 4, then the report (section 6).
     The drafts of step 2 sit in a scratch folder
     outside the project until then.
   - **A re-run,** where `<board>/CHARTER.md` exists: show it and ask one question, "what changed?". Record the
     answer and hand it to the CTO in one line of the report. Ask no field again unless the answer touches it, and
     never edit the charter: only the CTO changes it, on the CEO's recorded word (STANDARD §13 rule 8).

## 4. The guard and the merge tool: copy, check, arm
First run `/compaction-roleopt` for the project's three roles: the check reads its config and its prompt hook. Then,
in every mode, on the CEO's go. In the ATRIO repository itself, which keeps its guard in `tools/`, step 2 is
skipped, so no second, untracked copy lands in `.claude/atrio/tools/`.
1. **The interpreter variable.** Every guard hook runs `"$ATRIO_PY"`, and a hook that cannot start blocks every
   call. In Bash, `"$ATRIO_PY" -c "print(1)"` must print `1`. If it does not, add `ATRIO_PY`, the full path of
   `<PY>`, to the `env` block of `.claude/settings.local.json`, keeping every other key, and tell the CEO to close
   this window and type `/atrio` again in a new one. Arming waits for a window that has the variable.
2. **Copy and record:** `"<PY>" -I "<skill>/atrio_adopt.py" copy`. It puts `atrio_guard.py`, `atrio_paths.py`,
   `merge.py` and `atrio_check.py` into `.claude/atrio/tools/`, and beside them `upstream.json`: the upstream
   repository, the release version, the commit, the date, and a sha256 per file with CRLF folded to LF. It stops
   on a copy already there that differs (replacing it is an upgrade, section 5) and on a copy git would ignore.
3. **The gate:** `"$ATRIO_PY" -I .claude/atrio/tools/atrio_check.py --before-arming`. Only exit 0 allows writing a
   hook. Exit 1: stop, write no hook, and report each FAIL line. Exit 2 is a usage error: fix the command.
4. **Arm:** `"<PY>" -I "<skill>/atrio_adopt.py" arm`. It runs the gate again and goes on only on its exit 0, writes
   exactly what `--print-hooks` prints (the `PreToolUse` entry into `.claude/settings.json`, the `hooks` block at
   the end of each role skill's frontmatter) and keeps every byte already in those files, then runs the check with
   no option. Its exit 0 means "installed". Never write these hooks by hand.
5. **Commit** the copy, its record and the armed files by the road section 2 step 7 gives for governing files.

**Existing hooks stay.** `/atrio` never removes, rewrites or weakens a hook a project already has, in a settings
file, a skill or an agent, and never replaces a settings file. Hooks of other events, such as a gauge's
`SessionStart`, `UserPromptSubmit` and `PostToolUse`, stay as they are and do not stop the gate. A `PreToolUse` hook
already in the settings file, or a hook already in any skill or agent, fails the gate: the guard is not armed, and
the report names that hook and says that how a project's own hooks sit beside the guard's is the CEO's decision.
- **The gauge's hooks** are the ones `/compaction-roleopt` writes to `.claude/settings.local.json`, its `Stop` and
  `PreToolUse` entries for the gates among them. They are not guard hooks and they stay.
- **What the project ships:** a copy under `.claude/` can end up in a package or an image the project builds. Say so
  in one line of the report.
- **A refused write:** if a write of this session is refused, quote the reason on its own line. Count it as a live
  observation only if it begins `atrio guard:`. Any other reason changes no mechanism's state.

## 5. Upgrading a project to a release
A machine that installs a newer release changes no project: the upgrade is the CEO's choice, made in this window.
1. Read the installed release from `<skill>/RELEASE.md` (its `version:` line), and the project's from
   `.claude/atrio/tools/upstream.json` (`version` and `commit`). The record is where a project keeps its release.
2. Show the CEO every section of `RELEASE.md` between the two, newest first, as written.
3. Audit the project against the installed standard (mode A) and list what differs, with what `drift` says.
4. Change a governing file only on the CEO's word, item by item. The new copy is one item:
   `"<PY>" -I "<skill>/atrio_adopt.py" copy --replace`, then the check with no option, which must exit 0. The hooks
   name the copy's folder, so they stay. If the check then fails on a hook line, the new release's hooks differ:
   report it, and never rewrite the hook.
5. `copy` writes the new version, commit and date into the record; commit it with the copy (section 4 step 5).
6. List the charter fields the installed `templates/charter.md` adds to the project's charter. Ask the CEO for those
   only, while he is in the window, and record the answers for the CTO as a re-run does (section 3 step 5). The
   charter itself is not edited here.

## 6. The report
Tell the CEO, in these four parts:
- **Installed and verified:** a mechanism appears here only beside a live observation you name, for example a
  refusal that begins `atrio guard:`.
- **Installed, unverified:** the guards and the merge tool where the check with no option exited 0, naming that run;
  the gauge's hooks; and what else is present in the files that no live observation has shown. Each line names the
  event that will verify it: a role's first boot (its boot write is refused), a role's first prompt (the gauge: it
  writes the role's seat file), the first merge through the merge tool, the first review that tries a reviewer's
  write, a seat changing hands.
- **Unavailable:** the guards, the merge tool and seat fencing where they are not armed, with the reason (the gate's
  FAIL lines, the CEO's word, no skill folder found); the merge tool where the project has no remote; branch
  protection where there is no host for it.
- **Policy only:** spend (I7), the permission-mode rule, and every rule a main window keeps by itself. In a team
  repository, say that other people's commits do not go through the merge tool, and only the host's branch
  protection covers them, where it exists.

**The first request,** in the report beside the four parts: written from the first backlog item and naming the CTO
window as its target (STANDARD §7). The CEO sends it. It is also that item's backlog line, so a CTO that boots
without it finds it. Add one line on what the human sees next: the CTO's ack, then its brief. How long a first loop
usually takes reads "not measured yet" until a measured run of an adopter exists; never give this repository's
numbers as an adopter's.

**The record, before the window closes.** Write `.claude/atrio_record_<YYYY-MM-DD>.md` (a later window of the same
day adds `-2`), in this window, and, where git does not ignore it, commit it by the road section 2 step 7 gives for
governing files; never force-add it. Then, where a
remote exists, push the setup's commits, as the one page named: the merge tool reads its config from the remote's
integration branch. Push only if the page named it and the CEO did not exclude it. If other commits would go with
them and the page did not list them, ask first. Never force a push. If `.claude/atrio.json` is not on the remote's
integration branch when the window ends (the remote refused the push, the CEO excluded it, the page did not name it,
git ignores the file, or it waits on a branch or a PR), tell the CEO so in the window's last message, and that the
merge tool refuses every merge until it is there. The record holds:
- what the CEO asked for, in the CEO's words;
- each file this window wrote or changed, with its commit, and each change outside the repository (machine settings,
  the installation profile) with where its backup is;
- the report's four parts;
- what the record measures, so that "it asked nothing the repository says" can be checked: the case guessed and the
  case confirmed; the study's guess table with its marks; every question asked, with the recommended answer shown
  and the answer given, or skipped; the count against the budget; the human's minutes (from the transcript's
  times); the Unknowns; each edit to the one page; the tokens spent; and, on a re-run, the answer to "what changed?";
- what was left undone, and why;
- what each role must do next, for example type its role command again.

Mode A's audit file lists deviations; the record says what the window did. Where a CTO window is running, send it
one line that names the record's path (STANDARD §7); no ack is awaited, and the commit is the fallback. The file is
the record, and the CEO relays nothing.

Then name the launch commands and the one decision left, if any. A command rule is a drift guard, never "enforced".
**End by telling the CEO to close this window:** its authority ends there.

## 7. Open a second Team Lead
Only when the CEO asks for one, in a project that is already set up. Do this section alone: no audit, no study, no
arming. STANDARD §1 says what a second TL is.
1. **Three values and two skills.** First check the gauge: the file that the gauge's hooks in
   `.claude/settings.local.json` run must hold `def seat_spec`. If it does not, change nothing, and tell the CEO that the
   gauge must be updated first. `<p>-tl` is the TL's role and `<board>` the board folder:
   - `.claude/roleopt.json`, on the role `<p>-tl`: `"named": true`;
   - on the same role: `"state_file": "<board>/state/{seat}.md"`;
   - `.claude/atrio.json`, in `write_allowlist` for `<p>-tl`: `<board>/state/tl.md` becomes `<board>/state/{seat}.md`;
     where it is the list's first entry, move it to the end, since the setup check tries the first.

   `{seat}` is written as it stands: the tools fill it with the window's seat.

   No tool fills a skill's text. So in `.claude/skills/<p>-tl/SKILL.md` and `.claude/skills/<p>-tl-oldtonew/SKILL.md`,
   every `<board>/state/tl.md` becomes `<board>/state/<seat>.md` and every `seats/tl.json` becomes
   `seats/<seat>.json`, and each says once that `<seat>` is this window's seat: `tl` for `/<p>-tl`, `tl-<name>` for
   `/<p>-tl <name>`, and that a named seat uses `/<p>-tl <name>` wherever the skill names the command to type, to
   launch or to boot again with. The boot of `<p>-tl` also gets: where that file is missing, first write it with the
   headings STANDARD §8 lists for a state file, then read it.
2. **One page, then the writes.** Show each line as it is and as it will be, and the push as section 3 step 5 names
   it. On the CEO's yes, change those lines only, commit by the road section 2 step 7 gives for governing files, and
   push where a remote exists.
3. **Read the three values and the two skills back** from the files. If one differs from step 1, open no second TL.
4. **Tell the CEO,** in plain words:
   - open a new window with the TL's launch line, name the window after the seat, and type `/<p>-tl <name>`; the name
     is a lower-case letter, then up to 15 lower-case letters or digits;
   - to close it: when its brief is accepted and its state file is committed, tell the CTO and close that window; the
     changes may stay, and the same name opens it again from that file;
   - run this step again after any `/compaction-roleopt`: it may write `roleopt.json` without these values, and then
     `/<p>-tl <name>` would take the first TL's seat. It may also change the two skills;
   - run it again, too, after an `/atrio` audit of this project: it may write `atrio.json` or the two skills without
     these changes;
   - no signing run has seen a named seat.

Then write the record (section 6) and end.
