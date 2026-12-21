# Record of the CEO's /atrio window, 2026-12-22, second (a lighter start for every window here)

**What the CEO asked for,** in the CEO's words: "/atrio apply board/briefs/atrio-20261222-8.md". The brief says that
opening the window with this line is the CEO's go for its one decision (default: apply).

**The short version:** both points of the brief are written, and the guard still refuses a write under `.claude/`.
The denied agent types left a running window's list at once. How many tokens a start saves is not measured yet.

## What changed

Tracked, commit `bb3c2c5`:
- `.claude/atrio/PROFILE.md`, "Sub-projects": the two sub-project TLs may consult this repository's Architect
  directly and reach its TL through the CTO; the source line names the decision of 2026-12-22.

Ignored by git, backup in `.claude/atrio_backup_2026-12-22-2/` (with the profile as it was):
- `.claude/settings.local.json`, four new top-level keys. A comparison after the write found every earlier key
  unchanged.
  - `disableClaudeAiConnectors`: true
  - `disableBundledSkills`: true
  - `skillOverrides`: `off` for the two skills the brief names
  - `permissions.deny`: `PowerShell`, `Workflow`, `ScheduleWakeup`, `ReportFindings`, and `Agent(<name>)` for each of
    the seven agent definitions in the user's own agents folder

Outside the repository: nothing.

**The way back:** remove those four keys from `.claude/settings.local.json`. No other key depends on them. To undo one
part, remove its key or its line in the deny list. Do not copy the backup over the file if it was changed since.

## Installed and verified

- **The guard,** live, after the settings change: a sub-agent's Write under `.claude/` was refused with "atrio guard:
  (session) general-purpose may not write the governing path .claude/atrio_guard_probe.txt (I3, I6)". No file was made.
- **The deny on agent types,** live: right after the write, the harness told this running window that the seven types
  are no longer available. So the deny hides them as well as blocking them, which the brief had as unverified. It was
  seen in a running window, not yet at a start.
- **Bash** still runs in this window.
- Both JSON settings files parse. `tools/atrio_check.py` with no option exited 0 before and after the change; the
  gauge's `hooks` command ended "all present".

## Installed, unverified

- The connectors, the shipped skills and the two skills set to `off`: the next start of any window here shows whether
  they are gone.
- The four denied tools: a sub-agent started after the change reported that it had none of them. What it would have
  had before was not recorded, so this is a sign and not a proof. The next start shows it.
- The saving, about 23,000 tokens a start (the brief's estimate): the first request of each role's next start.

**Unavailable:** branch protection was not looked at here. **Policy only:** spend, the permission mode, and every rule a
main window keeps by itself.

## Left undone

The test suite was not run: no tool changed. No live run was started, as the brief says. The profile's "Not read"
paragraph was left as it is, since the brief does not name it.

## What each role does next

- CTO: file the CEO's decision from this record; read the first request of each role's next start, and have a row that
  saved nothing taken out again.
- TL and Architect: nothing now. After the next start, use Bash where PowerShell was used; Bash can start PowerShell
  for the installer.
