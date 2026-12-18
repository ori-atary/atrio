# Record of the CEO's /atrio window, 2026-12-18, the second (smaller role windows: the setting 300,000)

Written by the window itself before it closes. The CTO's window gets this file's path in one line.

**The short version:** the gauge now counts each role window as 400,000 tokens with the setting 300,000 (warning
190k, hand-over 240k, compaction about 266k), and this project's local settings hold 300,000. No tracked file
changed but this record. **Two things the prepared text did not hold were added on the CEO's word, and one
consequence is new: the TL's fallback to 359,000 can no longer be a typed command** (finding 1).

## What the CEO asked for, in the CEO's words

He typed `/atrio` and nothing else. The CTO had prepared a text for him to paste (its two writes are below); it was
not pasted. The window read that text in the CTO window's transcript and took it as the plan, not as his word. His
word on the substance is recorded: `board/decisions/2026-12-18-smaller-role-windows-and-carry-on.md`, with its
addendum ("Why not all on 300"). The window checked the plan, found two gaps, and asked one question. His answer:

> Both writes, both fixes (Recommended)

## What this window did

1. **Read** the installed standard (v2.6), the installation profile, the README and the vision, the board's page,
   the decision, the two last records, the gauge's capacity rule, and the harness facts on the compaction setting.
2. **Checked the plan against the gauge's own rule** (`capacity` and `place_lines`, called by hand): 400,000 and
   300,000 give warning 190,000, hand-over 240,000, compaction 266,000, and the window is above the gauge's floor.
3. **Found two gaps** and asked:
   - **Gap A.** The user settings hold 650,000 per model for both seat models. The docs say a per-model value beats
     the plain key in the same file, and do not say which wins across two files. So the plan's plain key in the
     project's file might have done nothing.
   - **Gap B.** The installation profile's terminal launch lines said `--autocompact 650000`. A launch flag beats
     every settings file, so a role launched from a terminal would compact near 616k while the gauge counts to 400k.
4. **Asked the docs agent** how a per-model entry in two files is resolved (80k tokens). The answer changed fix A: the
   docs say Claude Code resolves it "one model at a time, together with effortLevel", and do not say that two files'
   entries merge. So the project's entries repeat the user settings' effort levels for those two models, unchanged,
   or a role could have fallen back to the general effort level.
5. **Wrote** the two files outside git, after a backup of each, and this record.

| File | Change | Where its backup is |
|---|---|---|
| `~/.claude/atrio/LOCAL.md` (outside the repository) | the `cto`, `architect` and `tl` seats: `context_window` 400000, `autocompact` 300000 (they were placeholders); the two terminal launch lines: 650000 to 300000 (fix B); a dated note, "Smaller role windows" | `backup-20261218-atrio-window-2/`, beside it |
| `.claude/settings.local.json` (ignored by git) | `autoCompactWindow` 300000; `modelSettings` for the two seat models: 300000 each, with their effort levels as the user settings hold them (fix A). Every other key unchanged, the four gauge hooks among them | `.claude/atrio_backup_2026-12-18-2/` |
| `.claude/atrio_record_2026-12-18-2.md` | this record | its own commit |

`.claude/roleopt.json` was not changed (finding 4). The way back: copy the two backups over the two files.

## The checks

- **The local settings** parse as JSON; compared with the backup as parsed JSON: two keys added, every old key equal.
- **The profile's values block** parses through the gauge's own reader; `python`, `forbidden_commands` and the three
  seat models are equal to the backup's.
- **The gauge, called by hand on the real files,** for each of the three roles: window 400000, source `profile`, no
  fault, no note, setting 300000, lines (190000, 240000, 266000), not below the floor. Before the write the same call
  gave source `legacy`, note "profile value not set", lines (529950, 579950, 594550).
- **The setup check,** `tools/atrio_check.py` with no option: exit 0 before and after, 33 lines, none failing.
- **The cap check:** four lines, all `ok`.
- **The tests marked `real_checkout`,** on the main checkout after the write: `34 passed, 5167 deselected`. The
  checkout was clean before and after.

**Not run:** the full suite, the merge tool, and any start of Claude Code.

## The report's four parts

- **Installed and verified:** nothing. No role window has compacted since the write, and no refusal was seen.
- **Installed, unverified:**
  - the gauge's new lines: the hand call shows the files are read as meant. Verified by each role's next prompt
    (its line in the gauge's event log) and the CTO's check of each window;
  - the project's 300,000 for a window opened from now on: verified by the first compaction of such a window near
    266k, in the event log. Whether the project's per-model entry beats the user's is not documented;
  - the running role windows: they move when the CEO types `/autocompact 300000` in each. The docs say
    `modelSettings` is read once, at a session's start, so the file alone does not reach them. Verified by each
    window's first compaction near 266k. The TL's window is past that line and compacts at its next request;
  - the effort levels: meant to be as before. Verified only by a role's own reading in a window opened from now on;
  - the setup check and the guards, as before: the run above exited 0.
- **Unavailable:** nothing new.
- **Policy only:** when the CTO applies the TL's fallback (the decision's four checks); spend (I7).

## Left undone, and why

- **`.claude/roleopt.json`** keeps `usable_tokens` 967000 and `compacts_at` 65: not in the plan (finding 4).
- **`docs/harness-facts.md`:** the three doc sentences read today are the Architect's to record (below).
- **Nothing was started live.** A live test is the TL's alone.

## Findings, for the CTO to rank

1. **The TL's fallback is no longer a typed command.** The docs (model configuration, "Set the auto-compact
   window", read today through the docs agent, so paraphrased): when a higher scope than the user settings sets a
   window "for that model or for every model", `/autocompact` saves the number but the session keeps that scope's
   window. This project's local settings are such a scope now, and the plan's own plain key already was. The CTO
   and the TL also share one model, so a per-model value cannot tell them apart. The fallback therefore needs a CEO
   `/atrio` window (the `tl` seat values in the installation profile, which no role can write) and a TL window
   launched from a terminal with the flag, which beats every file. The decision says "The CTO applies it".
2. **`/autocompact` is saved for the machine, per model.** Once the CEO types it in the role windows, every project
   on the machine compacts near 266k on those two models, not only this one. The way back for the other projects
   is the same command with the old number, typed in one of them; this project then rests on its own entries.
3. **A sub-agent under the project's plain key is not seen.** The definitions carry their own 684,000, and a
   definition's value was seen to take effect once, in print-mode runs. If the project's plain key won for a
   worker's model, a worker would compact near 266k, below the measured worker peak (389k). The event log of the
   TL's next lane shows it: a sub-agent's compaction is one line there.
4. **The project's fallback numbers are the old ones.** If the profile's block ever fails to parse, the gauge goes
   back to 967,000 at 65 %, lines at 530k and 580k, while the harness compacts near 266k: a compaction with no
   hand-over. `usable_tokens` 400000 and `compacts_at` 75 would give the same three lines. A later window's write.
5. **The prepared text was wrong in two places** (gaps A and B) and the CTO told the CEO "the launch lines stay as
   they are". The plan for a window that changes harness settings should cite the harness-facts rows it rests on.
6. **This window cost about 14M tokens** for two small writes, against no figure. Its context grew past 300k,
   mostly from reading the standard, the vision and two records in full, as the skill tells every window to.

## What the record measures

- **The case:** mode A, an existing trio; no audit, because the plan named two writes and nothing else.
- **Questions asked:** 1, with its recommended answer shown; answered with the recommendation after 19 minutes.
- **The CEO's minutes:** he typed one command and answered one dialog.
- **Tokens,** from the transcript, four usage fields per message id: 12.8M in 51 requests when this record was
  written, the docs agent 0.08M; about 14M with the record, the commit and the message.

## What each role does next

- **The CEO:** type `/autocompact 300000` in the CTO's window, then the Architect's, then the TL's, as the CTO
  said. Then close this window.
- **CTO:** check each window's new lines; rank the findings; correct the decision's "The CTO applies it" by
  finding 1 before the TL's two cycles are read; refresh the board's "Next for the CEO".
- **Architect:** `docs/harness-facts.md` gains three rows from today's docs reading: the higher-scope sentence of
  finding 1; `effortLevel` and `modelSettings` are read once, at a session's start; a per-model entry is resolved
  "one model at a time, together with effortLevel". `docs/gauge-failures.md` if finding 4 changes the fallback.
- **TL:** your window compacts at its next request after the CEO's command; your state file is the one from your
  safe step. Then item 120, Gates and item 122, as planned.

## After the report: the CEO pasted the prepared text, and kept what was written

After the report, the CEO pasted the CTO's prepared text into this window. It names the two writes of the plan, says
"What not to change: ... The launch lines and the models", and ends:

> If this text and what you find disagree, stop and tell me before writing anything.

They disagreed, so the window wrote nothing and told him where: the launch lines already say 300000 (fix B), the
local settings hold the per-model entries beside the plain key (fix A), and this record was already pushed. It also
named the two claims of the text it could not confirm (findings 1 and 3). It gave three choices: keep it, match the
text exactly, or undo everything from the backups. His answer:

> Keep it as it is

So the two files stay as the table above says, and nothing else was written. The prepared text's "the launch lines
stay" is superseded by this answer, for the terminal lines of the installation profile only; the models are as they
were.
