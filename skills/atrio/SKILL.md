---
name: atrio
description: >
  The CEO's own command for the trio. Type it yourself in a window of the project; it is set so the model does not
  start it (`disable-model-invocation`). It sets up a CTO, an Architect and a Team lead with their hand-over skills
  (or audits an existing trio against the ATRIO standard, or upgrades a project to the installed release), copies
  the guard and the merge tool into the project and arms them only after their check passes, and ends with a
  report of what is installed and verified, installed but unverified, unavailable, or policy only. Close the
  window when it is done.
disable-model-invocation: true
---

# /atrio

Read `STANDARD.md` beside this file in full first. It is the bar; this file only says how to apply it. Then read the
installation profile, `~/.claude/atrio/LOCAL.md`: the machine's rules (for example which Python interpreter to use,
called `<PY>` below), the model ids and the launch lines. Carry the machine rules into every sub-agent brief.

## 0. Where you are, and what your authority is
- **The project root** is the top of the git repository that holds the current directory. `<p>` is its folder name
  in lower case, with hyphens for spaces.
- **This skill's folder,** `<skill>` below, holds `STANDARD.md`, `RELEASE.md`, `atrio_adopt.py`, `templates/` and
  `tools/`. If the harness
  printed "Base directory for this skill", that is it. Otherwise it is where the installer links it:
  `$CLAUDE_CONFIG_DIR/skills/atrio` when that variable is set, else `~/.claude/skills/atrio`. Check that
  `<skill>/atrio_adopt.py` and `<skill>/tools/atrio_guard.py` exist. If neither place holds them, ask the CEO for
  the folder; section 4 waits for the answer.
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

## 1. Inventory, read-only
List, with paths:
- **role skills:**
  - the standard names (`.claude/skills/<p>-{cto,architect,tl}` and their `-oldtonew`);
  - any other skill whose description makes it a CTO, orchestrator, architect or team lead (read the frontmatter of
    every `.claude/skills/*/SKILL.md`).
- **sub-agent definitions** in `.claude/agents/`, with their `model:` and `tools:` lines.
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

**No role skill and no board of its own (a front page, queue, briefs or reviews):** mode B. **Otherwise:** mode A. **A project with an upstream record** whose `version` is
older than `<skill>/RELEASE.md`'s: mode A, with section 5.

## 2. Mode A: audit an existing trio
1. **Check** the project against every section of STANDARD.md, with one Opus sub-agent per role for a large project.
   Each gets the standard, the role's files, and the instruction to return findings as text, never edits.
2. **Write** the deviations to `.claude/atrio_audit_<YYYY-MM-DD>.md`, in this window.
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
     write a second front door (`atrio_adopt.py board` writes none beside a root page, and the check's cap reads only
     `<board>/BOARD.md`); list its gaps against §13 rule 6.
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
6. **Show the CEO one page:** the counts per group, the five most important items, the mapping table,
   the imports, and the path to the full list. Wait for the go; the CEO may exclude items by number.
7. **On go, this window applies, in this order,** skipping every name step 3 holds back:
   1. renames and their sweep;
   2. sub-agent `model:` and `tools:` lines;
   3. the profile, `.claude/atrio/PROFILE.md`, written as mode B step 1 writes it, from this audit's findings and
      `<skill>/templates/profile-section.md`; a profile already there is kept and only its missing sections are
      appended. Its P0 to P3 section and its architecture line are read from the project's board, or the CEO is
      asked, and written on the CEO's word;
   4. `.claude/atrio.json`, as mode B step 2 describes it;
   5. each role skill written where absent, or rewritten small (mode B step 2), and the worker and reviewer
      definitions written where absent (one already there is never replaced), keeping every hook line any of them
      already holds, unchanged, and adding none;
   6. the `-oldtonew` skills;
   7. the board's missing files (the four forms in `<board>/templates/` among them) and the seat files' ignore rule:
      `"<PY>" -I "<skill>/atrio_adopt.py" board` writes only what is absent, and never replaces a file. Run it only
      after the mapping table is approved, then fill the new `BACKLOG.md` from the project's queue with its own ids,
      so the project never holds two backlogs; the old queue file stays, with one line saying where its items went;
   8. nothing else: section 4 copies and arms the guard, on the CEO's go for it.

   Before editing ignored `.claude/` files in place, copy them to `.claude/atrio_backup_<date>/`. Tracked files go
   by the project's own road: governing files (everything under `.claude/`) by its road for those, and where the
   merge tool is that road, this window commits them itself, since the tool refuses every governing path on a
   branch; other files through the project's own branch and PR road.
8. **A fresh Opus reviewer,** never the writer, reads the result against STANDARD.md file by file and returns
   findings. Fold them, then section 4, then report (section 6).

## 3. Mode B: set up a new trio
1. **Study the project** with one Sonnet sub-agent, read-only. It maps the project before judging it:
   - the README and the docs;
   - the build, deploy and release config;
   - the dependencies, the entry points, the tests and how to run them, CI;
   - the conventions in practice and the expected load;
   - any board or issue folder;
   - the hard rules: secrets, production, licences.

   It returns its findings, at most about 120 lines, saying what it did not read. This window writes them to
   `.claude/atrio/PROFILE.md`, and then appends `<skill>/templates/profile-section.md` to it:
   - **What P0 to P3 mean:** the study proposes, from the project's issue labels, its risks and its release rhythm,
     what puts an item at each level in this project; the window writes the proposal in, marked as a proposal, and
     the CEO confirms or changes it on the setup's one page (step 4);
   - **Standing rules:** one line naming `docs/architecture.md` as the home of the project's standing rules.
2. **Draft the files of STANDARD §12** with one Opus sub-agent, from STANDARD.md, LOCAL.md and PROFILE.md. It
   returns the text; this window writes the files.
   - **Each role skill stays under about 80 lines**, in this order:
     1. frontmatter: `name:` and a folded `description: >` with its triggers, and nothing else. The guard's check
        holds a role skill's frontmatter to exactly that before arming, and section 4 adds the hook;
     2. one line on who the role serves, then "Your rules: STANDARD §0, §2, §3 <role>, and §n…": the sections it
        must read at boot, never copied;
     3. the launch line from LOCAL.md;
     4. the boot (STANDARD §8): test the guard, run the cap check, read the state section, reconcile, check in.
        Where no guard is recorded, it skips the test and says so in the check-in (STANDARD §8). The cap check is
        `"$ATRIO_PY" -I .claude/atrio/tools/atrio_check.py --caps`, run from the project folder after arming the
        guard, or at once where none is armed: it runs either way. It warns and never blocks. A WARN on the role's own
        state file: rewrite it at the next hand-over, or at once if idle, and say so in the check-in. A WARN on
        another role's file or on the CEO's page goes to its owner (the CTO owns the page). A `--` line (file not
        found) is normal before the board is written;
     5. the project profile the role needs: commands, paths, the merge tool, the project's hard rules.
   - **The worker and reviewer definitions** name `model:` and point to STANDARD §5. An agent file already in
     `.claude/agents/` is never replaced: list it for the CEO.
   - **`.claude/atrio.json`** holds:
     - the write allowlists per role, the read-only agent types, and the code, docs, CEO-gated and governing paths,
       with the seven patterns the merge tool requires: `**/.claude/**`, `**/.mcp.json`, `**/.worktreeinclude`
       and `**/.gitattributes` governing; `**/CLAUDE.md`, `**/CLAUDE.local.md` and `**/AGENTS.md` CEO-gated;
     - a worker entry under `sub_agents` with `no_write: governing`, `no_merge` and `no_push_to` naming the
       integration branch, and a reviewer entry with `no_merge`, `write_only_outside_repo` and `no_commit_or_push`;
     - the merge tool's three keys, each only where the project differs from its default: `required_check` (the
       command's words, `{python}` as the first word for the tool's own interpreter), `integration_branch` (else
       `main`), and `records` (`{"path": folder}` on the integration branch, else `board`; or
       `{"branch": name, "path": folder}`, and then that branch is in the worker's `no_push_to` too).
   - **The board** is written by `"<PY>" -I "<skill>/atrio_adopt.py" board` from `<skill>/templates/`, not by a
     sub-agent: `<board>/BACKLOG.md` (the four levels, an item's fields), `<board>/BOARD.md` (the CEO's page, STANDARD
     §13 rule 6), `<board>/briefs/`, `reviews/` and `decisions/`, `<board>/state/{cto,architect,tl}.md` (each born
     with §8's eleven headings), `<board>/templates/` (the four forms of the handoffs, STANDARD §15: `brief.md`,
     `lanes.md`, `consult.md` and `review.md`, kept out of `reviews/` and `decisions/` because the merge tool reads
     those), and `docs/architecture.md` (the five headings of the standing rules). No roadmap plan is seeded. `.claude/atrio/seats/`, and nothing wider under `.claude/`, is in `.gitignore`: the board step appends that rule
     when it is missing.
   - **No hook** in any role skill, and `.claude/settings.json` is not written here: section 4 does both.

   Fit every command, path and convention to PROFILE.md, never to another project.
3. **A fresh Opus reviewer** reads the files against STANDARD.md and PROFILE.md and returns findings. Fold them.
4. **Show the CEO** the list of files, the proposed meaning of P0 to P3, which the CEO confirms or changes (the window
   then writes those words into the profile), and the three launch commands. Then section 4.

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
- **The gauge's hooks** are the four that `/compaction-roleopt` writes to `.claude/settings.local.json`. They are
  not guard hooks and they stay.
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
  FAIL lines, the CEO's word, no skill folder found); branch protection where there is no host for it.
- **Policy only:** spend (I7), the permission-mode rule, and every rule a main window keeps by itself.

**The record, before the window closes.** Write `.claude/atrio_record_<YYYY-MM-DD>.md` (a later window of the same
day adds `-2`), in this window, and commit it by the road section 2 step 7 gives for governing files. It holds:
- what the CEO asked for, in the CEO's words;
- each file this window wrote or changed, with its commit, and each change outside the repository (machine settings,
  the installation profile) with where its backup is;
- the report's four parts;
- what was left undone, and why;
- what each role must do next, for example type its role command again.

Mode A's audit file lists deviations; the record says what the window did. Where a CTO window is running, send it
one line that names the record's path (STANDARD §7); no ack is awaited, and the commit is the fallback. The file is
the record, and the CEO relays nothing.

Then name the launch commands and the one decision left, if any. A command rule is a drift guard, never "enforced".
**End by telling the CEO to close this window:** its authority ends there.
