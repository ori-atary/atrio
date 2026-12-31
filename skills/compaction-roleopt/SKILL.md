---
name: compaction-roleopt
description: >
  Compaction role optimisation: sets up, or verifies, the in-place hand-over cycle for a project's role windows (CTO,
  Architect, Team lead). At the hand-over line the role runs its old-to-new in place and ends it with `handed-off`,
  Claude Code compacts the window at the compaction point into a pointer-only summary, and the window boots again as
  the same role from its state file and ends its boot with `booted`, with no window closed. Use when the CEO runs
  /compaction-roleopt, as a step of /atrio, or when asked to make a project's roles "hand over by themselves",
  "cycle in place" or "survive the night".
---

# /compaction-roleopt

The rules are in the project's `docs/gauge.md`, which `/atrio` writes: the lines, the cycle and what the gauge holds.
Read it first (with none there: the same page of the ATRIO repository). This skill installs them. Read `~/.claude/atrio/LOCAL.md` for the machine's interpreter (`<PY>` below) and launch lines.
Work from the project's main checkout; `<p>` is the name the role commands begin with: `name` in
`.claude/atrio/roles.json`, else the project's folder name in lower case.

## 1. Find the roles
- List `.claude/skills/<p>-cto`, `<p>-architect`, `<p>-tl` and their `-oldtonew` folders.
- A role without its skill is not set up: run `/atrio` first.

## 2. The gauge: one per project, never two
- **Where the project has a context gauge of its own, it does not stay:** it writes no seat files, and without them no
  task can be taken. `/atrio` brings such a project over (its section "A project with roles of its own"): there each of
  the old gauge's hook lines goes, on the CEO's word, before the shared gauge comes. Outside that move, add nothing
  beside it and say so to the CEO.
- **Otherwise, install the shared gauge** (`roleopt_gauge.py` beside this file):
  1. `.claude/roleopt.json`. Where it is there and says `"words": "2.10"`, `atrio_adopt.py roles` wrote it: leave it
     as it is and go to step 2. Else:
     Write `.claude/roleopt.json`:
     ```json
     {"words": "2.10",
      "autocompact": <the seats' auto-compact setting, in tokens>,
      "roles": {"<p>-cto": {"state_file": "<board>/state/cto.md", "boot_gate": true},
                "<p>-architect": {"state_file": "<board>/state/architect.md", "boot_gate": true},
                "<p>-tl": {"state_file": "<board>/state/tl.md", "boot_gate": true}}}
     ```
     - `words` says which parts a state file has. `"2.10"` means the five of `docs/gauge.md`. Leave the key out where
       the state files of this project still have the headings from before.
     - `autocompact` is the setting the gauge falls back to where a seat in the profile has none (use the seats' own
       number). The setting is section 3's, not this file's. `<board>` is the project's board folder.
     - `state_file` is the role's state file. It turns on gate 3, the hand-over, and puts the file's head into the
       session-start text.
     - `boot_gate` turns on gate 6, the boot. Write it only together with the role skill whose boot ends with
       `booted` (section 3).
     - `front_page`, for the CTO only, where the project's front page has a "Next for the CEO" section: its path.
       That section goes into the CTO's session-start text.
     - Gates 1, 2, 4 and 5 act only where the role has `state_file`: they have no key of their own. During a boot,
       gates 1 and 4 hold with `boot_gate` alone (gate 6).
     - Write no percent key: `usable_tokens`, `compacts_at` and `hand_off_at` are the old keys, read for one release.
  2. Add eight hook entries to the project's `.claude/settings.local.json`. It is machine-local, so it may hold the
     machine's paths.
     - **The gauge's path,** `<absolute path of roleopt_gauge.py>` below: on an `install.py` install, the one beside
       this file. On a plugin install (this folder is in Claude Code's plugin folder), this folder moves on every plugin update, so first run
       `"<PY>" -I "<this folder>/roleopt_gauge.py" stable-copy`: it copies the gauge to
       `atrio/gauge/roleopt_gauge.py` in the config folder and prints that path. Use the printed path. A later run of
       this skill refreshes the copy after a plugin update; the hooks keep their path.
     - **The events:**
       - `UserPromptSubmit`, mode `prompt`;
       - `PostToolUse`, matcher `*`, mode `post-tool`. It must be synchronous, never `"async"`, or a line read
         before a compaction lands after it.
       - `PreCompact`, mode `pre-compact --may-hold`, with the command below that maps its hold to exit 2 (gate 2);
       - `SessionStart`, matcher `compact|resume`, mode `session-start`. It fires on a compaction and on a resume; a
         resume drops the role skill's own hooks, so the gauge's line on it tells the window to boot again.
       - `Stop`, mode `stop` (gate 1, the turn's end);
       - `PreToolUse`, matcher `Agent`, mode `pre-tool` (gate 4, the spawn);
       - `PreToolUse`, matcher `Read`, mode `pre-tool` (gate 5, the big read);
       - `PreToolUse`, matcher `Bash|PowerShell`, mode `pre-tool` (gate 1, a commit made in a shell). These tools only, never `*`.
     - **Each entry** has `"shell": "bash"` and `"timeout": 15`. **Each but `PreCompact`** has this command:
       ```
       p="<PY>"; [ -x "$p" ] || { echo "roleopt: interpreter $p not found" >&2; exit 1; }; "$p" -I "<absolute path of roleopt_gauge.py>" <mode> || exit 1
       ```
       A failure leaves as exit 1, never 2 (an exit 2 from `UserPromptSubmit` rejects the prompt), so the harness shows
       its own hook-failed notice and the work goes on. The gauge itself says a caught fault in the window
       (`docs/gauge-failures.md`).
     - **The `PreCompact` entry's command** maps the gauge's hold (exit 75, a number no interpreter, runtime or shell
       exits with on its own) to the harness's block (exit 2), and every other failure to exit 1, so nothing but the
       gate can hold a compaction:
       ```
       p="<PY>"; [ -x "$p" ] || { echo "roleopt: interpreter $p not found" >&2; exit 1; }; "$p" -I "<absolute path of roleopt_gauge.py>" pre-compact --may-hold; c=$?; [ $c -eq 75 ] && exit 2; [ $c -eq 0 ] || exit 1
       ```
     - Merge them into the hooks already there; never replace any. A project set up before keeps its entries as they
       are until it is set up again.
  3. Confirm with `git check-ignore` that `settings.local.json` is ignored by git. If it is not, tell the CEO before
     writing.

## 3. The skills
Pages that `atrio_adopt.py roles` wrote need none of this (their launch lines stand in `LOCAL.md`): change nothing in
them, and go to section 4.
A role skill written by hand gets, by citation of `docs/gauge.md` and never a copy of it:
- **a launch line:** the role's line from LOCAL.md (`--model` and `--autocompact`), then `/<p>-<role>`. The setting
  is the seat's `autocompact`: the effective range the CEO chose for the seat's model, plus the hand-over room, the
  reserve and the harness gap of 34,000 tokens (`docs/gauge.md`). This skill holds no setting of its own, and the gauge
  learns no gap. Show the CEO the value, and write it to the seat's entry only on his word.
  A new project's starting point is 400,000, this repository's reference measurement on a
  1,000,000-token model, which puts the hand-over line at 330,000 (`docs/gauge.md`);
- **an in-place re-boot in its boot:**
  - the gauge's session-start text says this window was compacted or resumed, so run the boot again;
  - this window and its running sub-agents are its own;
  - the state file and reality win over the summary: read the file on from the line the text names;
  - last, run the gauge's `booted` command: `"<PY>" -I <the gauge> booted <first 8 of $CLAUDE_CODE_SESSION_ID>`,
    in Bash, where `<the gauge>` is the shared gauge from the home folder,
    `~/.claude/skills/compaction-roleopt/roleopt_gauge.py` (on a plugin install,
    `${CLAUDE_CONFIG_DIR:-$HOME/.claude}/atrio/gauge/roleopt_gauge.py`, the path the hooks name), or a project's own
    gauge by its path in the project, and never a machine path. On a refusal, do what it names and run it again.

Each `-oldtonew` skill, under about 30 lines, gets:
- the in-place steps, as in `templates/roles/tl-oldtonew.md` of the `atrio` skill beside this one, ending with the `handed-off` command its gauge line gives. On a refusal, fix
  what it names and run it again;
- after `handed-off`: work on from the state file in steps no longer than the step limit, and do not wait for the
  compaction;
- the new-window steps, with `--retire`, for when the CEO or the CTO asks.

Change only these parts. Keep everything else in the skill as it is.

## 4. Verify, then report
1. Run the gauge's tests: `"<PY>" -m pytest <this folder>/test_roleopt_gauge.py -q -p no:cacheprovider`. For a
   project's own gauge, run its own suite instead.
2. Run `"<PY>" -I "<gauge>" hooks "<project folder>"`: it lists the eight entries and exits 0 when each is present
   and right. Then feed each hook one sample JSON on stdin and check its effect. Set each sample's `"cwd"` to a scratch folder that holds
   only a copy of `.claude/roleopt.json`, leave `CLAUDE_PROJECT_DIR` unset and set `ROLEOPT_STATE_DIR` to a scratch
   folder: a `prompt` sample fed in the project claims the project's real seat file and locks the live role out.
   - `prompt` with `"prompt": "/<p>-tl"` records the role in the gauge's state;
   - `pre-compact` without a hand-over prints nothing;
   - `session-start` with `"source": "resume"`, for a window that holds a role, prints a line that says to boot again;
   - each gate's entry is present in `settings.local.json` with its mode, and each role has `state_file` and `boot_gate`;
   - `"<PY>" -I "<gauge>" status`, run without those settings from a role window's own shell, prints one line and exits 0
     when healthy.
3. Tell the CEO, in plain words, the three launch commands, where each role's hand-over line and short-step line fall
   in tokens, and that the cycle runs by itself.

The cycle's facts, measured on 2026-12-10 with Claude Code 2.1.340:
- PreCompact's plain stdout becomes the summary's instructions;
- SessionStart(compact) fires after an automatic compaction, and the session continues on its own;
- SessionStart with matcher `compact|resume` fires on a resume and not on a fresh start (2.1.346, 2026-12-13).

Measure again before relying on them with a later Claude Code version.

The harness gap: by the harness's own count (`preTokens`) against a setting, compaction fired 12k to 33k below it in
the runs of 2026-12-17 at small settings (the Claude Code version is not recorded), and 32k to 34k below it in the
role windows at 650,000 (2.1.345 and 2.1.346). 34,000 is the largest gap measured in role windows.
