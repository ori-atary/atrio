# The CEO's next `/atrio` window: plan (brief `atrio-20261216-2`, scope `/cto/72`)

One window, so the gates and the `booted` step go live together in this repository's role windows before the signing
run. The TL prepared it and trialled it on a scratch copy of `.claude/` (last section). The CTO turns it into the
prompt the CEO pastes after `/clear` (`/cto/72` point 4).

**It opens only when all three hold** (`/cto/72` point 1, `/cto/68`):
1. Lane Lines is merged (its head was `35928d7` when this was written). The `roleopt.json` below uses Lines' keys:
   the gauge on `main` before Lines reads no `autocompact`.
2. Backlog item 128 (the gate fixes) is merged.
3. The TL's live boot with `boot_gate` on, in a fixture, has passed and is recorded in the lane file.

`<PY>` below is the interpreter the installation profile names. `<GAUGE>` is the absolute path of the main checkout's
`skills/compaction-roleopt/roleopt_gauge.py`, written exactly as in the four gauge entries already in
`.claude/settings.local.json`. Neither is written into a tracked file.

## 1. The files, their changes and the records they rest on

### 1.1 `.claude/settings.local.json` (ignored by git): the seven gauge entries

**Where:** the local file, not `.claude/settings.json`. `/compaction-roleopt` §2 step 2 puts the entries there
because it may hold the machine's paths. The profile's "The gauge" says this repository's gauge entries run the
main checkout's gauge, never through the skills link. The brief named `settings.json`; see open question 1.
`.claude/settings.json` keeps its one guard entry (`PreToolUse`, matcher `*`, `atrio_guard.py session`) exactly as it
is. The gauge's `hooks` verify reads both files (`hooks_cmd` at `35928d7`).

**What exists now:** four gauge entries, `UserPromptSubmit` `prompt`, `PostToolUse` `*` `post-tool`, `PreCompact`
`pre-compact` and `SessionStart` `compact|resume` `session-start`. Each has `"shell": "bash"` and `"timeout": 15`.
The `env`, `autoCompactWindow` and `modelSettings` keys stay as they are.

**The change, by key** (`<CMD>` is `p="<PY>"; [ -x "$p" ] || { echo "roleopt: interpreter $p not found" >&2; exit 1; }; "$p" -I "<GAUGE>"`, the
existing entries' own prefix):

| # | Key | Matcher | Command | Change | What it does |
|---|---|---|---|---|---|
| 1 | `hooks.UserPromptSubmit` | none | `<CMD> prompt \|\| exit 1` | kept | readings, seat claim, boot line |
| 2 | `hooks.PostToolUse` | `*` | `<CMD> post-tool \|\| exit 1` | kept (synchronous, no `async`) | readings; gate 1's records; gate 6's boot steps |
| 3 | `hooks.PreCompact` | none | `<CMD> pre-compact --may-hold; c=$?; [ $c -eq 75 ] && exit 2; [ $c -eq 0 ] \|\| exit 1` | **changed**: was `<CMD> pre-compact \|\| exit 1` | gate 2: holds a compaction past the short-step line until `handed-off` |
| 4 | `hooks.SessionStart` | `compact\|resume` | `<CMD> session-start \|\| exit 1` | kept | the re-boot text: boot line, "Next for the CEO", state file head, `booted` command |
| 5 | `hooks.Stop` | none | `<CMD> stop \|\| exit 1` | **new** | gate 1, the turn's end; with `boot_gate`, the boot's end |
| 6 | `hooks.PreToolUse` | `Agent` | `<CMD> pre-tool \|\| exit 1` | **new** | gate 4, the spawn |
| 7 | `hooks.PreToolUse` | `Read` | `<CMD> pre-tool \|\| exit 1` | **new** | gate 5, the big read |

Each new entry is `{"matcher": ..., "hooks": [{"type": "command", "shell": "bash", "timeout": 15, "command": ...}]}`,
with no `matcher` key for `Stop`. The local file has no `PreToolUse` key today, so entries 6 and 7 make a new array
with two groups. The guard's `PreToolUse` entry lives in the other file and is not touched.

**The records:**
- The events, modes, matchers, the `|| exit 1` form and the PreCompact exit map: `/compaction-roleopt` §2 step 2;
  `HOOK_ENTRIES`, `GAUGE_CMD`, `HOLD_FLAG` and `HOLD_EXIT` in `roleopt_gauge.py` at `35928d7`; STANDARD §8, "The gates".
- `docs/harness-facts.md` at `b0517c4`, the rows that open with:
  - "An asynchronous PostToolUse hook's output can arrive a turn late" (line 60): entry 2 stays synchronous.
  - "Exit code 2 from a UserPromptSubmit hook rejects the prompt" (86): failures leave as exit 1.
  - "A PreCompact hook that exits with code 2 holds an automatic compaction during a turn" (106) and "A PreCompact
    block holds an automatic compaction as often as it is given" (107): entry 3. The gauge bounds it at ten holds.
  - "A PreToolUse hook's deny ... stops a spawn when its matcher is `Agent` ... A deny on matcher `Read` stops a
    Read" (109): entries 6 and 7.
  - "A Stop hook that exits with code 2, or returns a block decision, keeps the turn going" (114): entry 5.
  - "A SessionStart hook's matcher takes the list form" (182): entry 4.
  - "A hook's `shell` is `bash`" (69) and "A command hook may run 600 seconds by default" (87): `shell` and
    `timeout`.
  - "In the VS Code panel, the hooks of the project's local settings file fire" (220) and "the local settings file's
    PreCompact and SessionStart hooks fired" (190): the local file is read in both kinds of window.
  - "An edit to a settings file, hooks included, takes effect in a running session with no restart" (142), and "A
    change to a PreToolUse hook's command ... took effect in three other sessions that were already running" (185).
    So the new entries act in the running role windows at once (section 2, step 6).
  - "Inside a sub-agent, PreToolUse input carries `agent_type` ... and `agent_id`" (39). The gauge returns at once
    on a hook with `agent_id` (`run`, at `35928d7`), so the gates never act on a sub-agent.

### 1.2 `.claude/roleopt.json`: the keys after Lines

```diff
--- a/.claude/roleopt.json
+++ b/.claude/roleopt.json
@@ -1,9 +1,8 @@
 {
-  "usable_tokens": 967000,
-  "compacts_at": 65,
+  "autocompact": 400000,
   "roles": {
-    "atrio-cto": {"hand_off_at": 60, "oldtonew": "atrio-cto-oldtonew"},
-    "atrio-architect": {"hand_off_at": 60, "oldtonew": "atrio-architect-oldtonew"},
-    "atrio-tl": {"hand_off_at": 60, "oldtonew": "atrio-tl-oldtonew"}
+    "atrio-cto": {"state_file": "board/state/cto.md", "boot_gate": true, "front_page": "board/BOARD.md"},
+    "atrio-architect": {"state_file": "board/state/architect.md", "boot_gate": true},
+    "atrio-tl": {"state_file": "board/state/tl.md", "boot_gate": true}
   }
 }
```

| Key | Value | Why |
|---|---|---|
| `autocompact` | 400000 | The setting the gauge falls back to where a seat in the profile has none (`capacity` at `35928d7`). It is the seats' own number: 400,000 in a 550,000 window, from the second addendum of `board/decisions/2026-12-18-smaller-role-windows-and-carry-on.md` and the record `.claude/atrio_record_2026-12-18-3.md`. With the profile the lines are the short-step line 280,000, the hand-over line 330,000 and the compaction point 366,000 (`place_lines`, trial 2b). |
| `usable_tokens`, `compacts_at` | removed | The old percent keys. `/compaction-roleopt` §2 says "write no percent key"; the gauge reads them for one release only. |
| `hand_off_at` | removed from all three roles | After Lines, the gauge tells each role window once per boot to delete it (`HAND_OFF_AT_NOTE`). The record is Lines' delta review, `board/reviews/issue-atrio-20261216-2-lines-35928d70.md`. |
| `oldtonew` | removed | The gauge's default is `<role>-oldtonew` (`_run_core` at `35928d7`), the same names. §2's template does not write it. |
| `state_file` | `board/state/<role>.md` for each role | Gate 3, and through it gates 1, 2, 4 and 5 and the state file's head in the session-start text (STANDARD §8, "The gates"; §2 step 1). The paths are the project profile's "Board" paragraph. |
| `state_headings` | not written | The gauge's default `STATE_HEADINGS` matches the headings of all three state files: none is missing (trial 2d). |
| `state_cap_lines` | not written | The default of 150 is the template's "about 150 lines" (STANDARD §8 step 3). Gate 3 refuses only past 225. The files have 143, 144 and 150 lines today. |
| `boot_gate` | `true` for each role | Gate 6. It is written in the same change as the skills' `booted` step (`/cto/72` point 2, §2 step 1), after item 128 and the TL's live boot (`/cto/68`). |
| `front_page` | `board/BOARD.md`, CTO only | Its "Next for the CEO" section goes into the CTO's re-boot text (§2 step 1; trial 2g shows the text fits under the gauge's limit). |
| The TL's fallback | not written | The 500,000 / 359,000 fallback of the decision's point 1 is void: the CTO's note after the second addendum says "No fallback size stands". The fallback in this file is `autocompact` alone. See open question 2. |

### 1.3 The three role skills and their three old-to-new skills

The skill changes follow the vocabulary of STANDARD §8 as merged by Lane Cycle-Text, and `/compaction-roleopt` §3 for
the `booted` step and the re-boot. "Change only these parts": the guard text, the role's repository section and the
front matter stay as they are, except the old-to-new descriptions' "60 % line".
- **Role skills:**
  - Boot step 2 reads the installation profile and step 3 the state file "with the Read tool", the latter "to its
    end". Gate 6 counts only Read calls (`boot_step`, `boot_missing` at `35928d7`).
  - Step 6 asks for one message to each other role, because the gate counts recipients.
  - A new step 7 runs `booted` through the main checkout's gauge by its repository path, the same form the
    old-to-new skills already use for `handed-off`. It is never a machine path (profile, "The gauge"; §3).
  - The re-boot paragraph adds "read the state file on from the line the text names" and "then run `booted`"
    (STANDARD §8, "The boot", steps 2 to 4).
- **Old-to-new skills:**
  - "60 % line" becomes "hand-over line".
  - The line to the other roles becomes STANDARD §8 step 2's "<role> handed over in place; working on".
  - A refusal of `handed-off` is fixed and the command run again (step 4).
  - After `handed-off` the role works on in steps no longer than the step limit and does not wait for the compaction
    (STANDARD §8, "The step rule"; `/compaction-roleopt` §3).

This repository has no charter (§13 rule 8, "where the project has one"), so the boot cites none. Sizes after the
change: role skills 89, 97 and 88 lines; old-to-new skills 31, 32 and 32 lines.

```diff
--- a/.claude/skills/atrio-cto/SKILL.md
+++ b/.claude/skills/atrio-cto/SKILL.md
@@ -35,20 +35,24 @@
    that governing path. A "no seat file" refusal is not a pass (type the role command, then test again). Nor is a
    refusal that says a seat file cannot be read: it names the file and the way back, which is that seat's holder
    typing its role command. If the write is not refused at all, work read-only and tell the CEO (STANDARD §8).
-2. **Machine rules.** Read `~/.claude/atrio/LOCAL.md`. Carry its machine rules into every sub-agent brief, and
-   copy nothing from it into the repo. `<PY>` below is its interpreter.
-3. **State.** Read `board/state/cto.md`.
+2. **Machine rules.** Read `~/.claude/atrio/LOCAL.md` with the Read tool. Carry its machine rules into every
+   sub-agent brief, and copy nothing from it into the repo. `<PY>` below is its interpreter.
+3. **State.** Read `board/state/cto.md` to its end with the Read tool, in parts if it is long.
 4. **Reconcile** (STANDARD §7): `git log`, branches and worktrees, `board/BACKLOG.md`, `board/briefs/`,
    `board/reviews/`, `board/decisions/`. Reality wins over the state file.
 5. **Seat.** `.claude/atrio/seats/cto.json` names your session (`$CLAUDE_CODE_SESSION_ID` in Bash). The gauge's prompt
    hook writes it when your role command is submitted, so typing `/atrio-cto` is the claim. With no seat file the
    `role` hook refuses your writes, spawns, messages, merges and pushes: type the role command again, and say so in
    your check-in. The `session` hook finds your seat by the same file.
-6. **Check in** with one line to the Architect and the TL.
+6. **Check in** with one line to the Architect and the TL, one message each.
+7. **Booted.** Last, from the repo root, in Bash:
+   `"<PY>" -I skills/compaction-roleopt/roleopt_gauge.py booted <first 8 of $CLAUDE_CODE_SESSION_ID>`. It ends the
+   boot (STANDARD §8, gate 6). On a refusal, do what it names and run it again.
 
-**In-place re-boot.** When the gauge says this window was compacted or resumed, run the boot again (the docs say
-a resume drops a skill's own hooks, so invoke this skill again). This window and its running
-sub-agents are your own. The state file and reality win over the summary. Check in with one line to each other role.
+**In-place re-boot.** When the gauge's session-start text says this window was compacted or resumed, run the boot
+again (the docs say a resume drops a skill's own hooks, so invoke this skill again). This window and its running
+sub-agents are your own. The state file and reality win over the summary: read the state file on from the line the
+text names. Check in with one line to each other role, then run `booted` (step 7).
 
 **Fencing.** Before a brief, a ruling or a go to merge, check that your seat file names your session. If it names
 another, stop and tell the CEO. The guard refuses a replaced holder's consequential calls itself.
--- a/.claude/skills/atrio-cto-oldtonew/SKILL.md
+++ b/.claude/skills/atrio-cto-oldtonew/SKILL.md
@@ -1,9 +1,9 @@
 ---
 name: atrio-cto-oldtonew
 description: >
-  Hands the CTO seat of the ATRIO repository over: in place at the gauge's 60 % line, so the same window boots again
-  as /atrio-cto after the compaction; or to a new window, only when the CEO or the CTO asks. Use when the gauge says
-  to run /atrio-cto-oldtonew, when the CEO runs it, or when the CEO asks to hand the CTO over.
+  Hands the CTO seat of the ATRIO repository over: in place at the gauge's hand-over line, so the same window works on
+  and boots again as /atrio-cto after the compaction; or to a new window, only when the CEO or the CTO asks. Use when
+  the gauge says to run /atrio-cto-oldtonew, when the CEO runs it, or when the CEO asks to hand the CTO over.
 ---
 
 # /atrio-cto-oldtonew
@@ -12,14 +12,16 @@
 
 ## In place (the default)
 1. Reach a safe step: no merge cleared and half-done, no brief unacknowledged.
-2. Tell the Architect and the TL, in one line: "CTO handing over in place; back after the compaction".
+2. Tell the Architect and the TL, in one line: "CTO handed over in place; working on".
 3. Rewrite `board/state/cto.md` in place, under its headings, at most about 150 lines. Never append; history
    goes to git. Write pointers (brief ids, agent task ids, paths, commits), not copies. The file is public: name a
    file outside the repo by a placeholder, never a machine path.
-4. Run the `handed-off` command that the gauge's 60 % line gives. If no line gave one, run from the repo root, in
-   Bash: `"<PY>" -I skills/compaction-roleopt/roleopt_gauge.py handed-off <first 8 of $CLAUDE_CODE_SESSION_ID>`.
+4. Run the `handed-off` command that the gauge's hand-over line gives. If no line gave one, run from the repo root, in
+   Bash: `"<PY>" -I skills/compaction-roleopt/roleopt_gauge.py handed-off <first 8 of $CLAUDE_CODE_SESSION_ID>`. On a
+   refusal, fix what it names and run it again.
 
-The compaction follows, and this window boots again as `/atrio-cto`.
+Then work on from the state file in steps no longer than the step limit, keep it current, and do not wait
+for the compaction. When it comes, this window boots again as `/atrio-cto`.
 
 ## To a new window (only when the CEO or the CTO asks)
 1. Stop your own sub-agents and verify their work is pushed: they die with this window.
--- a/.claude/skills/atrio-tl/SKILL.md
+++ b/.claude/skills/atrio-tl/SKILL.md
@@ -36,9 +36,9 @@
    that governing path. A "no seat file" refusal is not a pass (type the role command, then test again). Nor is a
    refusal that says a seat file cannot be read: it names the file and the way back, which is that seat's holder
    typing its role command. If the write is not refused at all, work read-only and tell the CTO (STANDARD §8).
-2. **Machine rules.** Read `~/.claude/atrio/LOCAL.md`. Carry its machine rules into every sub-agent brief, and
-   copy nothing from it into the repo. `<PY>` below is its interpreter.
-3. **State.** Read `board/state/tl.md`.
+2. **Machine rules.** Read `~/.claude/atrio/LOCAL.md` with the Read tool. Carry its machine rules into every
+   sub-agent brief, and copy nothing from it into the repo. `<PY>` below is its interpreter.
+3. **State.** Read `board/state/tl.md` to its end with the Read tool, in parts if it is long.
 4. **Reconcile** (STANDARD §7): `git log`, `git worktree list`, the `issue/*` branches here and on `origin`,
    `board/briefs/`, `board/reviews/`, your running sub-agents. Re-check an interrupted merge, never assume it.
    Reality wins over the state file.
@@ -46,11 +46,15 @@
    hook writes it when your role command is submitted, so typing `/atrio-tl` is the claim. With no seat file the
    `role` hook refuses your writes, spawns, messages, merges and pushes: type the role command again, and say so in
    your check-in. The `session` hook finds your seat by the same file.
-6. **Check in** with one line to the CTO and the Architect.
+6. **Check in** with one line to the CTO and the Architect, one message each.
+7. **Booted.** Last, from the repo root, in Bash:
+   `"<PY>" -I skills/compaction-roleopt/roleopt_gauge.py booted <first 8 of $CLAUDE_CODE_SESSION_ID>`. It ends the
+   boot (STANDARD §8, gate 6). On a refusal, do what it names and run it again.
 
-**In-place re-boot.** When the gauge says this window was compacted or resumed, run the boot again (the docs say
-a resume drops a skill's own hooks, so invoke this skill again). This window and its running
-sub-agents are your own. The state file and reality win over the summary. Check in with one line to each other role.
+**In-place re-boot.** When the gauge's session-start text says this window was compacted or resumed, run the boot
+again (the docs say a resume drops a skill's own hooks, so invoke this skill again). This window and its running
+sub-agents are your own. The state file and reality win over the summary: read the state file on from the line the
+text names. Check in with one line to each other role, then run `booted` (step 7).
 
 **Fencing.** Before a merge or a spawn, check that your seat file names your session. If it names another, stop and
 tell the CTO. The guard refuses a replaced holder's consequential calls itself.
--- a/.claude/skills/atrio-tl-oldtonew/SKILL.md
+++ b/.claude/skills/atrio-tl-oldtonew/SKILL.md
@@ -1,9 +1,10 @@
 ---
 name: atrio-tl-oldtonew
 description: >
-  Hands the Team lead seat of the ATRIO repository over: in place at the gauge's 60 % line, so the same window
-  boots again as /atrio-tl after the compaction; or to a new window, only when the CEO or the CTO asks. Use when the
-  gauge says to run /atrio-tl-oldtonew, when the CEO runs it, or when the CEO or the CTO asks to hand the TL over.
+  Hands the Team lead seat of the ATRIO repository over: in place at the gauge's hand-over line, so the same window
+  works on and boots again as /atrio-tl after the compaction; or to a new window, only when the CEO or the CTO asks.
+  Use when the gauge says to run /atrio-tl-oldtonew, when the CEO runs it, or when the CEO or the CTO asks to hand the
+  TL over.
 ---
 
 # /atrio-tl-oldtonew
@@ -12,14 +13,16 @@
 
 ## In place (the default)
 1. Reach a safe step: no merge half-done, no brief unacknowledged, no review verdict unrecorded.
-2. Tell the CTO and the Architect, in one line: "TL handing over in place; back after the compaction".
+2. Tell the CTO and the Architect, in one line: "TL handed over in place; working on".
 3. Rewrite `board/state/tl.md` in place, under its headings, at most about 150 lines. Never append; history
    goes to git. Write pointers (brief ids, agent task ids, branches, worktrees, heads), not copies. The file is
    public: name a file outside the repo by a placeholder, never a machine path.
-4. Run the `handed-off` command that the gauge's 60 % line gives. If no line gave one, run from the repo root, in
-   Bash: `"<PY>" -I skills/compaction-roleopt/roleopt_gauge.py handed-off <first 8 of $CLAUDE_CODE_SESSION_ID>`.
+4. Run the `handed-off` command that the gauge's hand-over line gives. If no line gave one, run from the repo root, in
+   Bash: `"<PY>" -I skills/compaction-roleopt/roleopt_gauge.py handed-off <first 8 of $CLAUDE_CODE_SESSION_ID>`. On a
+   refusal, fix what it names and run it again.
 
-The compaction follows, and this window boots again as `/atrio-tl`. Your sub-agents keep running through it.
+Then work on from the state file in steps no longer than the step limit, keep it current, and do not wait
+for the compaction. When it comes, this window boots again as `/atrio-tl`. Your sub-agents keep running through it.
 
 ## To a new window (only when the CEO or the CTO asks)
 1. Stop your own sub-agents and verify each one's branch is pushed: they die with this window.
--- a/.claude/skills/atrio-architect/SKILL.md
+++ b/.claude/skills/atrio-architect/SKILL.md
@@ -36,20 +36,24 @@
    that governing path. A "no seat file" refusal is not a pass (type the role command, then test again). Nor is a
    refusal that says a seat file cannot be read: it names the file and the way back, which is that seat's holder
    typing its role command. If the write is not refused at all, work read-only and tell the CTO (STANDARD §8).
-2. **Machine rules.** Read `~/.claude/atrio/LOCAL.md`. Carry its machine rules into every sub-agent brief, and
-   copy nothing from it into the repo. `<PY>` below is its interpreter.
-3. **State.** Read `board/state/architect.md`.
+2. **Machine rules.** Read `~/.claude/atrio/LOCAL.md` with the Read tool. Carry its machine rules into every
+   sub-agent brief, and copy nothing from it into the repo. `<PY>` below is its interpreter.
+3. **State.** Read `board/state/architect.md` to its end with the Read tool, in parts if it is long.
 4. **Reconcile** (STANDARD §7): `git log` since your last session, what merged, and which docs it made untrue.
    Reality wins over the state file.
 5. **Seat.** `.claude/atrio/seats/architect.json` names your session (`$CLAUDE_CODE_SESSION_ID` in Bash). The gauge's
    prompt hook writes it when your role command is submitted, so typing `/atrio-architect` is the claim. With no seat
    file the `role` hook refuses your writes, spawns, messages, merges and pushes: type the role command again, and say
    so in your check-in. The `session` hook finds your seat by the same file.
-6. **Check in** with one line to the CTO and the TL.
+6. **Check in** with one line to the CTO and the TL, one message each.
+7. **Booted.** Last, from the repo root, in Bash:
+   `"<PY>" -I skills/compaction-roleopt/roleopt_gauge.py booted <first 8 of $CLAUDE_CODE_SESSION_ID>`. It ends the
+   boot (STANDARD §8, gate 6). On a refusal, do what it names and run it again.
 
-**In-place re-boot.** When the gauge says this window was compacted or resumed, run the boot again (the docs say
-a resume drops a skill's own hooks, so invoke this skill again). This window and its running
-sub-agents are your own. The state file and reality win over the summary. Check in with one line to each other role.
+**In-place re-boot.** When the gauge's session-start text says this window was compacted or resumed, run the boot
+again (the docs say a resume drops a skill's own hooks, so invoke this skill again). This window and its running
+sub-agents are your own. The state file and reality win over the summary: read the state file on from the line the
+text names. Check in with one line to each other role, then run `booted` (step 7).
 
 **Fencing.** Before advice that a lane will build on, check that your seat file names your session. If it names
 another, stop and tell the CTO. The guard refuses a replaced holder's consequential calls itself.
--- a/.claude/skills/atrio-architect-oldtonew/SKILL.md
+++ b/.claude/skills/atrio-architect-oldtonew/SKILL.md
@@ -1,10 +1,10 @@
 ---
 name: atrio-architect-oldtonew
 description: >
-  Hands the Architect seat of the ATRIO repository over: in place at the gauge's 60 % line, so the same window boots
-  again as /atrio-architect after the compaction; or to a new window, only when the CEO or the CTO asks. Use when
-  the gauge says to run /atrio-architect-oldtonew, when the CEO runs it, or when the CEO or the CTO asks to hand the
-  Architect over.
+  Hands the Architect seat of the ATRIO repository over: in place at the gauge's hand-over line, so the same window
+  works on and boots again as /atrio-architect after the compaction; or to a new window, only when the CEO or the CTO
+  asks. Use when the gauge says to run /atrio-architect-oldtonew, when the CEO runs it, or when the CEO or the CTO
+  asks to hand the Architect over.
 ---
 
 # /atrio-architect-oldtonew
@@ -13,14 +13,16 @@
 
 ## In place (the default)
 1. Reach a safe step: no docs change half-written, no advice owed to a lane left unsent.
-2. Tell the CTO and the TL, in one line: "Architect handing over in place; back after the compaction".
+2. Tell the CTO and the TL, in one line: "Architect handed over in place; working on".
 3. Rewrite `board/state/architect.md` in place, under its headings, at most about 150 lines. Never append;
    history goes to git. Write pointers (agent task ids, paths, commits), not copies. The file is public: name a file
    outside the repo by a placeholder, never a machine path.
-4. Run the `handed-off` command that the gauge's 60 % line gives. If no line gave one, run from the repo root, in
-   Bash: `"<PY>" -I skills/compaction-roleopt/roleopt_gauge.py handed-off <first 8 of $CLAUDE_CODE_SESSION_ID>`.
+4. Run the `handed-off` command that the gauge's hand-over line gives. If no line gave one, run from the repo root, in
+   Bash: `"<PY>" -I skills/compaction-roleopt/roleopt_gauge.py handed-off <first 8 of $CLAUDE_CODE_SESSION_ID>`. On a
+   refusal, fix what it names and run it again.
 
-The compaction follows, and this window boots again as `/atrio-architect`.
+Then work on from the state file in steps no longer than the step limit, keep it current, and do not wait
+for the compaction. When it comes, this window boots again as `/atrio-architect`.
 
 ## To a new window (only when the CEO or the CTO asks)
 1. Stop your own sub-agents and verify their work is saved: they die with this window.
```

### 1.4 The agent definitions (`.claude/agents/*.md`): no change

- No definition uses a percent line, "warning" or any other word that Cycle-Text renamed (searched at `b0517c4`).
- No gate acts on a sub-agent: the gauge returns on `agent_id` (harness-facts line 39; `run` at `35928d7`).
- The worker's stop order (push, end the turn, report the commit) is the drain's line already (STANDARD §8, "The
  TL's drain").
- `autoCompactWindow: 684000` stays. Neither the vocabulary nor the gates require a change, and the record
  `.claude/atrio_record_2026-12-18-3.md` left it by its text. See open question 5.

### 1.5 The project profile (`.claude/atrio/PROFILE.md`) and the installation profile

**The project profile:**
- "The gauge" said four entries, kept "as they are". It now says seven, all pointing to the main checkout, and names
  `handed-off` and `booted`. This follows from 1.1, though `/cto/72` did not list it.
- "Token envelope": STANDARD §10 now carries the standing envelope ("A standing envelope"), so the last sentence's
  "Until §10 carries the general rule" is untrue. This is `/cto/56` point 4, finding 5 of
  `.claude/atrio_record_2026-12-18.md`.
- "Not read": it names the paragraphs added since the audit. `<the window's date>` is filled in by the window.

```diff
--- a/.claude/atrio/PROFILE.md
+++ b/.claude/atrio/PROFILE.md
@@ -23,11 +23,12 @@
   tool refuses to run unless the config on `origin/main` lists its seven required patterns (they are in
   `.claude/atrio.json`, since `393f487`).
 
-**The gauge:** this repository's four gauge hooks in `.claude/settings.local.json` run
+**The gauge:** this repository's seven gauge hooks in `.claude/settings.local.json` (`/compaction-roleopt` §2) run
 `skills/compaction-roleopt/roleopt_gauge.py` from the main checkout, never through the skills link (backlog item 66,
-`.claude/atrio_record_2026-12-14.md`). A run of `/compaction-roleopt` here keeps those four commands as they are and
-writes no second gauge hook. Written through the link, they would run a release's gauge while the hand-over command
-runs `main`'s: two versions of one program on the same state files.
+`.claude/atrio_record_2026-12-14.md`), and the role skills run its `handed-off` and `booted` commands from the same
+path. A run of `/compaction-roleopt` here keeps those seven commands pointing there and writes no second gauge hook.
+Written through the link, they would run a release's gauge while the hand-over command runs `main`'s: two versions of
+one program on the same state files.
 
 **Paths.** The lists are in `.claude/atrio.json` (`paths` and `main_only`), their one home; `docs/path-classes.md`
 says how a path gets its class. What each class means here:
@@ -63,7 +64,8 @@
 **Token envelope:** the CEO lets the CTO grant and raise tokens without asking, inside a standing envelope with one
 limit per item and one per week. The current figures, how they step down, what still needs the CEO's word, and the
 weekly line to the CEO are in `board/decisions/2026-12-17-standing-token-envelope.md`, their one home; no figure is
-copied here. Until STANDARD §10 carries the general rule, this rests on that decision.
+copied here. STANDARD §10 ("A standing envelope") carries the general rule; this paragraph names the envelope and
+where its figures live, as that rule asks.
 
 **Hard rules:**
 - Public repository: no personal data, machine paths, secrets or other projects' internals in tracked files or
@@ -76,8 +78,10 @@
 sub-agents at once.
 
 **Not read:** this profile was last checked on 2026-12-12, in the milestone M1 audit, against the tree's paths,
-commands and board. The code of the tools and the gauge was not re-read for it. The gauge note, the README's class
-and the P0 to P3 meanings were added on 2026-12-16 by the CEO's `/atrio` window.
+commands and board. The code of the tools and the gauge was not re-read for it. Added since, and not checked against
+the tree: the gauge note, the README's class and the P0 to P3 meanings (2026-12-16, the CEO's `/atrio` window); the
+"Token envelope" paragraph (2026-12-17); the "Sub-projects" paragraph (2026-12-18); the gauge note's seven hooks and
+the "Token envelope" paragraph's last sentence (<the window's date>, the CEO's `/atrio` window).
 
 ## What P0 to P3 mean
 
```

**The installation profile's 300,000 notes** (`~/.claude/atrio/LOCAL.md`, outside the repository). This is finding 1
of `.claude/atrio_record_2026-12-18-3.md`. Its values block and launch lines already say 400,000; three prose places
still say 300,000. Only the changed lines are shown, since the file is private. The TL fallback line rests on the
CTO's note after the decision's second addendum.

```diff
--- a/<installation profile>
+++ b/<installation profile>
@@
-in the ATRIO repository's `docs/harness-facts.md`), so near 266k at 300,000.
+in the ATRIO repository's `docs/harness-facts.md`), so near 366k at 400,000.
@@
-- Each role window still runs a model with a 1,000,000-token window. The gauge counts it as a 400,000-token window
-  with the setting 300,000: warning 190k, hand-over 240k, compaction about 266k.
+- Each role window still runs a model with a 1,000,000-token window. Since the decision's second addendum the gauge
+  counts it as a 550,000-token window with the setting 400,000: the short-step line 280k, the hand-over line 330k, the
+  compaction point about 366k.
@@
-- The TL's fallback, only if the CTO applies it by that decision's four checks: 500,000 with the setting 359,000.
+- The TL's fallback of 500,000 with the setting 359,000 is void since that second addendum, being below the
+  standing size: no fallback size stands. A larger range for the TL needs its own evidence and a CEO `/atrio` window.
@@
-  `.claude/settings.local.json` holds 300000 as well, as the plain key and per seat model. Its per-model entries
+  `.claude/settings.local.json` holds 400000 as well, as the plain key and per seat model. Its per-model entries
@@
-  - **Since 2026-12-18 both hold the CEO's values** ("Smaller role windows", above): `context_window` 400000 is the
-    size the gauge counts a role window as, not the model's own window, and `autocompact` 300000 is the setting. They
-    are a decision, not yet a measurement: the first compaction of each role window near 266k confirms them.
+  - **Since 2026-12-18 both hold the CEO's values** ("Smaller role windows", above): `context_window` 550000 is the
+    size the gauge counts a role window as, not the model's own window, and `autocompact` 400000 is the setting. They
+    are a decision, not yet a measurement: the first compaction of each role window near 366k confirms them.
```

### 1.6 `CLAUDE.md` (CEO-gated): only on the CEO's go (`/cto/73` point 3)

Its "The main checkout is live" bullet says that a run of `/compaction-roleopt` here keeps the gauge hooks "as they
are". After this window, three entries are new and one has changed, so the sentence would be false. The change, one
sentence:

```diff
-  This repository's role windows run the gauge from the main checkout itself, not through the link, and a run of
-  `/compaction-roleopt` here keeps those hooks as they are (the profile, "The gauge", says why). Keep it on
+  This repository's role windows run the gauge from the main checkout itself, not through the link, and a run of
+  `/compaction-roleopt` here keeps every gauge entry on that path (the profile, "The gauge", says why). Keep it on
```

**The record:** 1.1 (every entry, old and new, runs the main checkout's gauge, `<GAUGE>`), and the profile's "The
gauge". The window commits it with the other tracked paths in step 8, and only if the CEO's go came with the prompt.

## 2. The window: order and hours

1. **Prompt and reads** (about 15 minutes). The CEO runs `/clear` in the open `/atrio` window and pastes the CTO's
   prompt (the second addendum, point 2). The window reads:
   - this plan;
   - STANDARD §8 alone, not the whole standard (record `-18`, finding 6);
   - `/compaction-roleopt` §2 and §3;
   - the two profiles.
2. **Back up** `.claude/` to `.claude/atrio_backup_<date>/` and the installation profile beside its own earlier
   backups.
3. **The six skills** (1.3), first, so the `booted` step exists before the gate that asks for it.
4. **The hook entries** (1.1). They act in every running session at once. While `roleopt.json` has no `state_file`
   and no `boot_gate`, the gates in them stay off.
5. **`roleopt.json`** (1.2). This one write switches gates 1 to 6 on.
6. **Verify** (about 15 minutes), as `/compaction-roleopt` §4 says:
   - `"<PY>" -I "<GAUGE>" hooks "<project folder>"` must end "all present";
   - each JSON file parses;
   - the gauge's tests pass at `main`;
   - the sample hooks run in a scratch folder with `ROLEOPT_STATE_DIR` set, never in the project.
7. **The profiles** (1.5): the project profile and the installation profile.
8. **Record, commit, push:**
   - the record is `.claude/atrio_record_<date>.md`;
   - commit only the tracked paths: the six `SKILL.md`, `.claude/roleopt.json`, `.claude/atrio/PROFILE.md`, the
     record, and `CLAUDE.md` only on the CEO's go (1.6);
   - `settings.local.json` and the installation profile are not tracked.
9. **The running role windows** (about 10 minutes of the CEO's time). From step 5 on, gates 1, 2, 4 and 5 act on the
   three running windows at once.
   - Gate 6 also acts on any window whose gauge state is still `booting`. Before Lines' gauge has `boot_gate`, a boot
     ends only by "boot implied" at the short-step line, so a window that has stayed under 280,000 since its last
     boot is still `booting`.
   - In such a window, gate 1 blocks each turn's end once and gate 4 refuses every spawn until that window runs
     `booted`. Its earlier boot reads were not logged, since the gauge logs boot steps only while the gate is on.
   - So the record tells the CEO: at each role's safe step, type its role command again in its window (the TL's
     last). The new skill's boot then reads, checks in and ends with `booted`.
   - `status` in each window shows its state first. A window already `working` needs nothing.

**Hours:** about 1 to 1.5 hours from the paste to the pushed record, plus the CEO's ten minutes in step 9. The
hours before the window (Lines' merge, item 128, the TL's live boot) are the TL's to state in its next report
(`/cto/72` point 1).

## 3. Tokens

The window is priced as calls × the context each call carries, against its setting of 300,000, whose compaction point
is near 266,000.

| Part | Calls | Average context | Tokens |
|---|---|---|---|
| Start and reads (the `/atrio` skill, `CLAUDE.md`'s session reads, STANDARD §8, this plan, two profiles, six skills) | about 22 | about 110k (60k at the first reply, harness-facts "A role window's context, measured", rising to about 170k) | about 2.4M |
| Backup, edits (about 24 skill edits, 2 settings, 1 roleopt, 3 project profile, 5 installation profile), verify, record, commit, push | about 58 | about 175k | about 10.2M |
| **The window** | **about 80** | | **about 12M central, 18M buffered** (1.5x, STANDARD §10's alarm) |
| After it: re-boots in step 9, only for windows still `booting` | about 20 each | about 100k | about 2M each; up to 5M central, 8M buffered for three |

- The peak stays near 200,000, under the compaction point, as long as the window reads STANDARD §8 alone and not the
  whole standard (about 20,000 tokens more) or the whole `/atrio` flow of a new adoption.
- Two earlier windows of this kind cost about 14M for two small writes (record `-18-2`) and four times their figure
  (record `-18`, finding 6). The buffered figure is the one to grant.
- Applying the tracked changes as one patch would take about 30 fewer calls, about 7M central (open question 4).

## 4. The questions, settled by `/cto/73`

The CTO's ruling `atrio-20261216-2/cto/73` (in the brief at be1698d) answers the seven questions this plan raised:

1. **The settings file:** the gauge entries go in `.claude/settings.local.json`, as 1.1 says. `.claude/settings.json`
   keeps its one guard entry.
2. **The TL fallback:** none is written.
3. **`CLAUDE.md`:** the window changes it only on the CEO's go, which the CTO asks with the prompt. The exact change is
   in 1.6. Without that go, the window leaves `CLAUDE.md` as it is.
4. **How:** Edit by Edit, from this plan's diffs. No `git apply`.
5. **The agent definitions' `autoCompactWindow` 684000** stays as a backstop, so 1.4 stands: no change.
6. **The four added lines** in each role skill are fine.
7. **The window sends no message.** The CTO sends the re-boot lines to the roles after the window's record is
   pushed (step 9).

## 5. The trial

**Setup:**
- `.claude/` was copied to `<OUT>/claude-copy/`, without `atrio_backup_*`, `atrio_record_*` and `atrio_audit_*`.
- The changes were applied by three small scripts. Each replacement had to match exactly once, and line endings were
  kept.
- The fixture is `<OUT>/fixture/proj/`. It holds the changed copy as its `.claude/`, plus copies of the three state
  files and `BOARD.md`.
- The installation profile copy, with 1.5's notes, is under `<OUT>/fixture/cfg/atrio/`.
- The gauge is `roleopt_gauge.py` from `git show 35928d7:skills/compaction-roleopt/roleopt_gauge.py`.
- Every run had `CLAUDE_PROJECT_DIR` unset, `CLAUDE_CONFIG_DIR` set to the fixture's folder and `ROLEOPT_STATE_DIR`
  set to `<OUT>/state`, so the project's own `.claude/` and state were never touched (`git status --short .claude`:
  empty).

```
$ "$DESK_PY" -I trial.py <OUT> <main checkout>        # trial.py beside this plan's scratch copy
PASS 1 JSON: 7 files parse
PASS 2a capacity per role from the profile copy | (550000, 400000, 'profile', None, None)
PASS 2b lines at 400,000 | (280000, 330000, 366000)
PASS 2c no profile: the project autocompact applies | (967000, 400000, 'project', None, None)
PASS 2d default state_headings match the three state files | cto: 0 lacking, tl: 0 lacking, architect: 0 lacking
PASS 2e gauge hooks <fixture>: exit 0 | roleopt hooks: all present
PASS 2f prompt /atrio-tl: exit 0
PASS 2g session-start resume: exit 0, 8409 chars, names the state file and booted | [roleopt atrio-tl] this window was just resumed: boot again in place now, since a resume drops the skill's hoo
PASS 2h booted with boot_gate on: exit 1, refused as expected | roleopt: booted refused (gate 6): the boot is not done, and this window is booting until it is. the state file board/state/tl.md has not been read to its end from lin
PASS 2h2 post-tool with a 101,000-token reading: exit 0
PASS 2i status: exit 0 | roleopt status: OK | session trial000 role atrio-tl | state booting | hooks post-tool 0s ago, prompt 0s ago, session-start 0s ago | last reading 101000 tokens 0s ago | window 550000 tokens, setting from pr
PASS 2j check: exit 0 | roleopt check: session trial000 (tl seat), 3 events
 / roleopt check: the cycle in progress: no compaction yet
 /    1 the boot                 present 2026-12-18T21:23:47Z no reading yet (boot); booted not
PASS 3 hook settings.json PreToolUse '*': tools/atrio_guard.py at main+35928d7
PASS 3 hook settings.local.json UserPromptSubmit '': skills/compaction-roleopt/roleopt_gauge.py at main+35928d7, runs prompt: exit 0
PASS 3 hook settings.local.json PostToolUse '*': skills/compaction-roleopt/roleopt_gauge.py at main+35928d7, runs post-tool: exit 0
PASS 3 hook settings.local.json PreCompact '': skills/compaction-roleopt/roleopt_gauge.py at main+35928d7, runs pre-compact: exit 0
PASS 3 hook settings.local.json SessionStart 'compact|resume': skills/compaction-roleopt/roleopt_gauge.py at main+35928d7, runs session-start: exit 0
PASS 3 hook settings.local.json Stop '': skills/compaction-roleopt/roleopt_gauge.py at main+35928d7, runs stop: exit 0
PASS 3 hook settings.local.json PreToolUse 'Agent': skills/compaction-roleopt/roleopt_gauge.py at main+35928d7, runs pre-tool: exit 0
PASS 3 hook settings.local.json PreToolUse 'Read': skills/compaction-roleopt/roleopt_gauge.py at main+35928d7, runs pre-tool: exit 0
PASS 4 front matter agents/atrio-architect-helper.md | unchanged
PASS 4 front matter agents/atrio-cto-helper.md | unchanged
PASS 4 front matter agents/atrio-reviewer.md | unchanged
PASS 4 front matter agents/atrio-tl-helper.md | unchanged
PASS 4 front matter agents/atrio-worker.md | unchanged
PASS 4 front matter skills/atrio-architect-oldtonew/SKILL.md | only the description changed
PASS 4 front matter skills/atrio-architect/SKILL.md | unchanged
PASS 4 front matter skills/atrio-cto-oldtonew/SKILL.md | only the description changed
PASS 4 front matter skills/atrio-cto/SKILL.md | unchanged
PASS 4 front matter skills/atrio-tl-oldtonew/SKILL.md | only the description changed
PASS 4 front matter skills/atrio-tl/SKILL.md | unchanged
TRIAL: PASS
$ for c in 0 75 2 1 3; do bash -c "c=$c; [ \$c -eq 75 ] && exit 2; [ \$c -eq 0 ] || exit 1"; done   # the PreCompact exit map
$ git -C <main checkout> status --short .claude                  # the project's own .claude/ untouched
(empty)
```

**Not checked in the trial:**
- No `claude` was started, so it is not shown that the harness fires the new `Stop` and `PreToolUse` entries in a
  role window. That is the TL's live boot before the window and the signing run's marks (`/cto/68`).
- The gauge's own test suite was not run at Lines' head.
- The installation profile's other text was not re-read for further stale numbers.
