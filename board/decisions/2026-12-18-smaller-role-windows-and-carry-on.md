---
date: 2026-12-18
kind: grant
---
# Smaller role windows; v2.7 carries on with the role windows counted

**The CEO's words** (2026-12-18, about 12:03 local, in the CTO's window), answering the CTO's two questions:
> yes to smaller windows, carry on

**The facts it answers** (the TL's helper, all sessions in this repository's transcript folder since 2026-12-16,
each message once, the four usage fields): about 1,390M tokens in all; less the first benchmark TL session (187M,
brief `atrio-20261217-9`), about 1.2B, nearly all v2.7. The three role windows are over half of each day's spend,
because every request re-sends the window's whole context (the TL's about 22M an hour at 550k). Every earlier v2.7
figure (465M to 613M) counted the TL's side only, and the 1B-a-week envelope was passed without news: the CTO's miss.

**What it decides:**
1. **Smaller role windows** (the Architect, `seat/architect/18` and `/19`): each role window is gauged as a
   400,000-token window that compacts at the setting 294,000: warning about 190,000, hand-over 240,000, compaction
   about 260,000. If the TL's first two cycles show its drain eating the hour, the TL alone moves to 500,000 (warning
   250,000, hand-over 300,000, compaction 325,000, setting 359,000) until Lane Cycle-Text lands. It starts after Lane
   Log merges, so each cycle is in the event log. The profile's seat values and this project's local settings change
   in a CEO `/atrio` window; the running windows take `/autocompact 294000`, typed by the CEO.
2. **v2.7 carries on to its tag.** Its grant is re-based to count the role windows: measured to date about 1.1B;
   forecast to the tag about 1.4B to 1.55B with the smaller windows. The CTO reports the measured total, windows
   included, at every merge.
3. **Fewer messages between roles:** only those that change a decision or carry a record.

**Addendum** (2026-12-18, about 13:45 local, the CEO in the CTO's window, after the CTO advised the TL at 500,000
until the signing run passes):
> Why tl is unique? Why not all on 300 (i rather rounding up)

All three role windows take the setting **300,000** in a 400,000 window, the TL included, from the start. The gauge's
lines (`place_lines`, gap 34,000): compaction about 266,000, hand-over 240,000, warning 190,000; the hand-over keeps
26,000 of room before the compaction (20,000 at 294,000). The TL's fallback in point 1 stays, should its first two
cycles show its drain eating the hour. Each running window takes `/autocompact 300000`.

**How the TL's fallback is decided** (the CTO, 2026-12-18, told the CEO): after the TL's first two cycles at 300,000
the CTO reads the event log and item 122's measure, with the Architect's advice, and moves the TL to 500,000 (setting
359,000) if any holds: (1) a hand-over cut a merge or a lane mid-step; (2) the stretch from warning to handed-off ate
much of the TL's working time; (3) the re-booted TL missed something its state file should have carried; (4) the cost
per merged lane is not below the big-window days. The CTO applies it and tells the CEO in one line, with the numbers.

**Correction** (the CTO, after `.claude/atrio_record_2026-12-18-2.md`, finding 1): the TL's fallback cannot be applied
by a typed command or by the CTO alone. The project's local settings now set the window per model, which outranks a
typed `/autocompact`, and the CTO and the TL share one model. Applying it takes a CEO `/atrio` window (the `tl` seat
values) and a TL window launched from a terminal with the setting as a flag. The CTO reads the four checks and brings
the result to the CEO.
