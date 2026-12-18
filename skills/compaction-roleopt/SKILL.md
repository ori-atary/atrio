---
name: compaction-roleopt
description: >
  Compaction role optimisation: sets up, or verifies, the in-place hand-over cycle for a project's role windows (CTO,
  Architect, Team lead). At 60 % of context the role runs its old-to-new in place, Claude Code compacts it near 65 %
  into a pointer-only summary, and the window boots again as the same role from its state file, with no window
  closed. Use when the CEO runs /compaction-roleopt, when /atrio finishes, or when asked to make a project's roles
  "hand over by themselves", "cycle in place" or "survive the night".
---

# /compaction-roleopt

The rules are in `../atrio/STANDARD.md` §8; read it first. This skill installs them. Read
`~/.claude/atrio/LOCAL.md` for the machine's interpreter (`<PY>` below) and launch lines. Work from the project's
main checkout; `<p>` is its folder name in lower case.

## 1. Find the roles
- List `.claude/skills/<p>-cto`, `<p>-architect`, `<p>-tl` and their `-oldtonew` folders.
- A role without its skill is not set up: run `/atrio` first.

## 2. The gauge: one per project, never two
- **The project already has its own context gauge** with in-place support (an `in_place_roles` style config):
  - put each role in it with a hand-off line of 60;
  - check that its PreCompact hook is installed;
  - make the change through the project's own PR road.
- **Otherwise, install the shared gauge** (`roleopt_gauge.py` beside this file):
  1. Write `.claude/roleopt.json`:
     ```json
     {"usable_tokens": <the seats' context window>, "compacts_at": 65,
      "roles": {"<p>-cto": {"hand_off_at": 60}, "<p>-architect": {"hand_off_at": 60}, "<p>-tl": {"hand_off_at": 60}}}
     ```
     `usable_tokens` is the window in tokens that the gauge falls back to where a seat in the profile has no valid
     `context_window` (use the seats' own number). The setting is section 3's, not this file's.
  2. Add seven hook entries to the project's `.claude/settings.local.json`. It is machine-local, so it may hold the
     machine's paths.
     - **The events:**
       - `UserPromptSubmit`, mode `prompt`;
       - `PostToolUse`, matcher `*`, mode `post-tool`. It must be synchronous, never `"async"`, or a line read
         before a compaction lands after it.
       - `PreCompact`, mode `pre-compact --may-hold`, with the command below that maps its hold to exit 2 (gate 2);
       - `SessionStart`, matcher `compact|resume`, mode `session-start`. It fires on a compaction and on a resume; a
         resume drops the role skill's own hooks, so the gauge's line on it tells the window to boot again.
       - `Stop`, mode `stop` (gate 1, the turn's end);
       - `PreToolUse`, matcher `Agent`, mode `pre-tool` (gate 4, the spawn);
       - `PreToolUse`, matcher `Read`, mode `pre-tool` (gate 5, the big read). These two tools only, never `*`.
     - **Each entry** has `"shell": "bash"`, `"timeout": 15`, and this command:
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
Each role skill gets:
- **a launch line:** the role's line from LOCAL.md (`--model` and `--autocompact`), then `/<p>-<role>`. The setting
  is the seat's `autocompact`: 65 % of the seat's `context_window` plus 34,000 tokens, the largest gap measured between
  a setting and the compaction below it (STANDARD §8). This skill holds no setting of its own. The gauge keeps
  that gap fixed; it learns none. Show the CEO the value, and write it to the seat's entry only on his word;
- **an in-place re-boot in its boot:**
  - the gauge says this window was compacted or resumed, so run the boot again;
  - this window and its running sub-agents are its own;
  - the state file and reality win over the summary;
  - check in with one line to each other role.

Each `-oldtonew` skill gets:
- the in-place steps of STANDARD §8, ending with the `handed-off` command its gauge line gives;
- the new-window steps, with `--retire`, for when the CEO or the CTO asks.

Change only these parts. Keep everything else in the skill as it is.

## 4. Verify, then report
1. Run the gauge's tests: `"<PY>" -m pytest <this folder>/test_roleopt_gauge.py -q -p no:cacheprovider`. For a
   project's own gauge, run its own suite instead.
2. Run `"<PY>" -I "<gauge>" hooks "<project folder>"`: it lists the seven entries and exits 0 when each is present
   and right. Then feed each hook one sample JSON on stdin and check its effect. Set each sample's `"cwd"` to a scratch folder that holds
   only a copy of `.claude/roleopt.json`, leave `CLAUDE_PROJECT_DIR` unset and set `ROLEOPT_STATE_DIR` to a scratch
   folder: a `prompt` sample fed in the project claims the project's real seat file and locks the live role out.
   - `prompt` with `"prompt": "/<p>-tl"` records the role in the gauge's state;
   - `pre-compact` without a hand-over prints nothing;
   - `session-start` with `"source": "resume"`, for a window that holds a role, prints a line that says to boot again;
   - `"<PY>" -I "<gauge>" status`, run without those settings from a role window's own shell, prints one line and exits 0
     when healthy.
3. Tell the CEO, in plain words, the three launch commands, the 60 % line, and that the cycle runs by itself.

The cycle's facts, measured on 2026-12-10 with Claude Code 2.1.340:
- PreCompact's plain stdout becomes the summary's instructions;
- SessionStart(compact) fires after an automatic compaction, and the session continues on its own;
- SessionStart with matcher `compact|resume` fires on a resume and not on a fresh start (2.1.346, 2026-12-13).

Measure again before relying on them with a later Claude Code version.

The gap: by the harness's own count (`preTokens`) against a setting, compaction fired 12k to 33k below it in the runs
of 2026-12-17 at small settings (the Claude Code version is not recorded), and 32k to 34k below it in the role
windows at 650,000 (2.1.345 and 2.1.346). 34,000 is the largest gap measured.
