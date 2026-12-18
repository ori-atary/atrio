# Record of the CEO's /atrio window, 2026-12-18, the third (role windows: the setting 400,000)

Written by the window itself before it is cleared. The CTO's window gets this file's path in one line.

**The short version:** the gauge now counts each role window as 550,000 tokens with the setting 400,000 (warning
280k, hand-over 330k, compaction about 366k), and this project's local settings hold 400,000. It replaces this
morning's 300,000 (`.claude/atrio_record_2026-12-18-2.md`). No tracked file changed but this record. **The
profile's own notes still describe 300,000** (finding 1): the CEO's text said "nothing else", so they were left.

## What the CEO asked for, in the CEO's words

He ran `/clear` in the open `/atrio` window and typed `/atrio`, and nothing else. His word on the substance is
recorded: `board/decisions/2026-12-18-smaller-role-windows-and-carry-on.md`, "Second addendum". The window read the
CTO's prepared text in the CTO window's transcript, checked it, and asked one question: write the plan, and also
correct the profile's notes? He answered by pasting the CTO's prepared text, which begins and ends:

> /atrio - one small change, nothing else. It replaces this morning's 300,000 with 400,000 [...]

> If anything you find disagrees with this text, stop and ask the CEO before writing.

Nothing the window found disagreed with a fact in that text, so it wrote the text's two changes and nothing else.

## What this window did

1. **Read** the installed standard (v2.6), the installation profile, the README and the vision, the board's page,
   the decision, the last record, the gauge's capacity rule and the harness-facts rows on the compaction setting.
2. **Checked the plan against the gauge's own rule** (`place_lines`, called by hand) before writing: 550,000 and
   400,000 give warning 280,000, hand-over 330,000, compaction 366,000, above the gauge's floor (353,334).
3. **Read the state of the running windows** (the gauge's state files, at 14:49 local): the CTO at 163k, the
   Architect at 205k, the TL at 98k; no compaction since the morning's write. The user settings still hold 650,000
   per model for both seat models, so `/autocompact 300000` was never typed in a role window.
4. **Wrote** the two files outside git, after a backup of each, and this record.

| File | Change | Where its backup is |
|---|---|---|
| `~/.claude/atrio/LOCAL.md` (outside the repository) | the `cto`, `architect` and `tl` seats: `context_window` 550000, `autocompact` 400000 (they were 400000 and 300000); the two terminal launch lines: 300000 to 400000. Five lines changed, no other | `backup-20261218-atrio-window-3/`, beside it |
| `.claude/settings.local.json` (ignored by git) | `autoCompactWindow` 400000; the two per-model entries 400000 (all three were 300000). Effort levels, the `env` block and the four gauge hooks unchanged | `.claude/atrio_backup_2026-12-18-3/` |
| `.claude/atrio_record_2026-12-18-3.md` | this record | its own commit |

The way back: copy the two backups over the two files.

## The checks

- **The local settings** parse as JSON; compared with the backup as parsed JSON: the same keys, three values changed.
- **The profile:** the same number of lines as the backup, lines 32, 33, 143, 144 and 145 changed. Its values block
  parses through the gauge's own reader; `python`, `forbidden_commands` and the three seat models equal the backup's.
- **The gauge, called by hand on the real files,** for each of the three roles: window 550000, source `profile`, no
  fault, no note, setting 400000, lines (280000, 330000, 366000), not below the floor.
- **The setup check,** `tools/atrio_check.py` with no option: exit 0 before and after, 33 lines, the same output.
- **The cap check:** four lines, all `ok`.

**Not run:** the test suite (the tests marked `real_checkout` among them), the merge tool, any start of Claude Code.

## The report's four parts

- **Installed and verified:** nothing. No role window has compacted since the write, and no refusal was seen.
- **Installed, unverified:**
  - the gauge's new lines: the hand call shows the files are read as meant. Verified by each role's next prompt
    (the `lines` in its state file) and the CTO's check of each window;
  - the project's 400,000 for a window opened from now on: verified by that window's first compaction, in the
    event log;
  - the running role windows: they move when the CEO types `/autocompact 400000` in each. Verified by each
    window's first compaction (finding 3 says where to expect it);
  - the effort levels: not touched. Verified only by a role's own reading in a window opened from now on;
  - the setup check and the guards, as before: the run above exited 0.
- **Unavailable:** nothing new.
- **Policy only:** tightening the size later (the CEO's call, on the measured cost per merged lane); spend (I7).

## Left undone, and why

- **The profile's notes** (finding 1): the text said "nothing else".
- **`.claude/roleopt.json`** keeps `usable_tokens` 967000 and `compacts_at` 65: not in the text (finding 4).
- **The agent definitions** keep 684000, and nothing was done for named context lines: both by the text.
- **Nothing was started live.** A live test is the TL's alone.

## Findings, for the CTO to rank

1. **The installation profile now says two things.** Its values block and launch lines say 400,000. Its prose still
   says 300,000 in three places: "so near 266k at 300,000" under the launch lines; the note "Smaller role windows"
   (a 400,000 window with the setting 300,000, the lines 190k, 240k and 266k, and "holds 300000 as well" for this
   project's settings); and the sentence "Since 2026-12-18 both hold the CEO's values" under "Values the tools
   read". The tools read only the block, so nothing breaks. A role that reads the profile at its boot reads both.
   No role can write that file: it is a line for a later `/atrio` window, on the CEO's word.
2. **The TL's fallback has no numbers that make sense now.** The decision's point 1 and the profile's note give it
   as 500,000 with the setting 359,000, which is now smaller than the standing size. The second addendum does not
   say whether a fallback still stands. The CTO records what does.
3. **Between this write and the CEO's typed command, the gauge and the harness may disagree in a running window.**
   The gauge reads the profile at every hook run, so all three running windows moved to the new lines at once.
   Each window's harness still compacts where its own setting says. If a running window took the project's 300,000
   from this morning's file, it compacts near 266k, below the gauge's new warning (280k): a compaction with no
   hand-over. The Architect's window is the nearest (205k). The docs sentence of record `-18-2`, finding 1, also
   stands: with the project's settings holding a window, a typed `/autocompact` saves its number and the session
   keeps the project's. Both say 400,000 now, so the two roads agree unless a session holds an older reading of the
   file. Expect each window's first compaction between 366k (the gauge's gap, 34,000) and 383k
   (`docs/harness-facts.md`: at a setting of 400,000 the harness fired 17k to 21k below, once measured).
4. **The board's line on `.claude/roleopt.json` names the old numbers.** "400000 and 75" matched 300,000. For the
   new size, `usable_tokens` 550000 and `compacts_at` 72 give warning 280,000, hand-over 330,000 and compaction
   362,000 (by the rule, not run). Until a window writes it, a profile block that fails to parse sends the gauge
   back to 967,000 at 65 %, lines at 530k and 580k, while the harness compacts near 366k.
5. **A sub-agent under the project's plain key is still not seen** (record `-18-2`, finding 3). If the plain key
   won for a worker's model, a worker would now compact between 366k and 383k, still under the measured worker
   peak (389k). The event log of the TL's next lane shows it.
6. **The prepared text worked.** It named the files, the numbers, the checks and what to leave, and it matched what
   the window found. The one gap was finding 1. Most of this window's context was the standard, the README and the
   vision, read in full as the skill and `CLAUDE.md` tell every window to.

## What the record measures

- **The case:** mode A, an existing trio; no audit, because the text named two writes and nothing else.
- **Questions asked:** 1, with its recommended answer shown; answered with the CTO's prepared text.
- **The CEO's part:** he typed two commands and answered one dialog.
- **Tokens,** from the transcript, four usage fields per message id: 2.3M in 17 requests when the checks were done;
  about 3.5M with this record, the commit and the message. No sub-agent was started. The morning's window, for the
  same kind of change, measured about 14M.

## What each role does next

- **The CEO:** type `/autocompact 400000` in the CTO's window, then the Architect's, then the TL's, as the CTO
  said, and soon (finding 3). Then run `/clear` in this window, as his decision's second addendum says, or close
  it: its authority for this job ends there.
- **CTO:** check each window's new lines after the CEO's command; rank the findings; record what stands of the
  TL's fallback (finding 2); correct the board's line on `.claude/roleopt.json` (finding 4).
- **Architect:** the first compaction of a role window at the setting 400,000 is a new measurement for the gap's
  row in `docs/harness-facts.md` (finding 3).
- **TL:** nothing to do for this change. Your lines are now 280k, 330k and 366k.
