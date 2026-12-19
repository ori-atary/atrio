# CTO state

Written only by the CTO, rewritten in place (STANDARD §8, and whenever a piece of work ends); history is in git. This
file is public: name a file outside the repository by a placeholder, never a machine path, and never another
project's internals.

Last event covered: 2026-12-19 03:09 local. My autostash failed to re-apply: the TL's uncommitted lanes.md and tl.md edits are in stash@{0}; told the TL to pop or drop it (my miss; no autostash when others' edits are in the tree). Manual corrected after its cold read (783b1bf); the Architect backs /cto/77; A18 is item 134. Released. GaugeFU's merge REFUSED: main fails a governance test since c08b12a (the /atrio record's two pytest quotes); /cto/77 fixes the test (skip dated records), Architect challenges; then GaugeFU, docs-tie, HarnessFU merge. GaugeFU merging (hold on: commits local until 'released'). HarnessFU second FAIL (M1 false PASS in the panel; S1): option 1, /cto/76. Docs-Text: cold read FAILED on six manual claims, walk-through passed with stumbles; Architect folds. Told the CEO: tag more likely tomorrow morning. R6 is applied (a kept line). Docs-Text opened (8491787): docs-text branch (README R1-R6, vision V1-V6, pictures; CEO-gated, his go at its head) and docs-tie; 14M/21M. GaugeFU second FAIL: option 1 with a stop rule (/cto/75). README/vision wording page at 63aac2a (R1-R6, V1-V6, each strikeable); for the CEO's go say: the two lifecycle pictures still carry 55/60/65 % (the lane redraws them in the names), and the Architect recommends keeping 'attention, time and money' in vision (STANDARD §0's sentence). Manual first draft c8919cd; Docs' text part opens now (/cto/74): cold read, walk-through, tie test, README/vision from the Architect's wording page, both pictures; the CEO's one go at its head. HarnessFU FAILED review at 8d3a893 (3 must-fix that would have sunk the paid signing run); two-part Opus fix round, delta review; ~15M so far vs 6M/9M. GaugeFU fix in delta review. The manual starts now (-17-8/cto/4, the Architect, about 6M); item 133 (A17, gap 35,308). Re-booted in place after a resume (the desk's windows restarted about 01:59): guard pass, gate 6 refused `booted` once until LOCAL.md was read, then passed; checked in. The TL window shows offline: asked the CEO to reopen it with /atrio-tl if closed. Earlier: CTO handed over in place. GaugeFU FAILED its review at ec1c038 (check's held-compaction rule would pass a wrong setting); one-line fix round after the TL's boot. HarnessFU finishing its phase. The TL is handing over in place.

## Now
- **The CEO's `/atrio` window is DONE** at c08b12a (record `.claude/atrio_record_2026-12-19.md`): the gates live in all three role windows, about 4.0M against 12M/18M (retro), no retype needed; its findings are items 131 and 132. The TL is released. Gate 1 blocked this window's turn end once at 23:16 UTC (first live sighting, told the TL).
- **This window:** past the short-step line (285k at 01:16; hand-over line 330k). Hand over in place at the next quiet
  step with `/atrio-cto-oldtonew`.

## Work in flight

### v2.7 (brief `atrio-20261216-2`): the road to the tag
- **Merged on 12-18:** GitEnv 7c11ace (item 120), Spend 290fe6d (item 122), Harness 0a3f746, Gates 2bf5064 (go
  `2026-12-18-go-v2-7-gates-skill.md`), Cycle-Text 63beb2d (go `2026-12-18-go-v2-7-cycle-text.md`), Lines 6d5dff9,
  item 128 cca0ce9. Live: gates 1, 2, 4, 5 (`/cto/68`), boot_gate with a resume (item 128's lane line).
- **Running:** HarnessFU (signing files: review items, Lines' nice 4, gate tables, a mark for gate 1 in a real window,
  the harness version; 6M/9M) and GaugeFU (item 128's two tests, `check` on a held compaction; 2M/3M), one delta review
  each.
- **Then, in order:** Docs' text part and both pictures (about 15M/21M); the signing run in the real role windows, an
  idle hour included (50M/75M); drill 4's final run (10M/14M); the CEO's go on README, vision and manual; his go on the
  release note; the tag with a scratch-clone install. Told the CEO: tag this evening (12-19) if the signing run passes
  first time; a fail adds about half a day.
- **Spend:** 1,856.1M since 12-16, every window (`tools/atrio_spend.py`). Forecast at the tag about 2.05B to 2.1B, told
  the CEO. Per-lane figures and causes: `board/briefs/atrio-20261216-2/retro.md` (rows to 14).
- **Rulings:** last `-16-2/cto/73`; next `/cto/78`. Cost levers `/cto/65` (workers near 150k, Sonnet for fixes, one
  full suite at merge, one review per lane but Gates) and `/cto/71` (reviewers held to the same cap).
- **The 400k lines, live:** TL two clean cycles (warning 280,433 / 286,535; handed-off 312k / 308k; compaction "at the
  line" 365,897 / 366,283; re-boot). Architect: warning 280,129, handed-off 309k. Four idle compactions re-booted.

### Benchmark (item 42)
- Brief `atrio-20261218-5` ACCEPTED (26.6M): the plan for the next brief, the configurations, ChainSWE's runbook, the
  environment script (83 PASS on a clean run). Grant raise `2026-12-18-grant-raise-atrio-20261218-5.md`.
- Next benchmark brief about 145M central, 216M buffered, plus the smoke run 110M/165M: to the CEO at the tag. It
  waits on item 48 (ATRIO on Linux, size L, not yet estimated): bring its estimate right after the tag.
- To the CEO later: ICAE-Bench's licence, before its build. The bench TL is idle.

## Decisions and where each is recorded (`board/decisions/`)
- Earlier ones: this file's git history and `board/decisions/` by date.
- 2026-12-18: `-retro-skill.md`; `-smaller-role-windows-and-carry-on.md` (all roles 400,000, gauged as 550,000; the
  TL fallback void); `-named-context-lines.md` (the twelve names, the short-step line, the second picture);
  `-starting-effective-range.md` (A); `-go-v2-7-gates-skill.md`; `-go-v2-7-cycle-text.md`;
  `-grant-raise-atrio-20261218-5.md`.
- 2026-12-19: `-go-claude-md-gauge-sentence.md`.
- Standing: the envelope `2026-12-17-standing-token-envelope.md` (passed this week; raises are the CEO's until the
  week turns). v2.7 the working version, v3.0 the public one (`2026-12-17-v2-7-the-working-version-v3-0-public.md`).

## Messages received, not yet handled
- None.

## Messages sent, not yet acknowledged
- None that need an ack.

## Message ids handled since the last hand-over
- Next ids: `20261216-2/cto/74`, `20261218-5/cto/6`, `seat/cto/13`.

## Messages drafted, not sent

## Files outside the repo
- The CEO's private requests, in the installation folder's `private/requests/`.
- Measuring scripts, in the installation folder's private area, each run with <PY> -I.

## Owed to the CEO
- Ping when the signing run passes or fails; then the docs go, the release note go, the tag, and "what v2.7 brings".
- After the tag: item 48's estimate; the next benchmark brief's grant; item 123 (the retro skill) and v2.7's retro as
  its first run, with the window-size principles (proposed 12-18, on hold by his word).
- When a natural new-window hand-over comes: check option B (a fresh role window starts at 400k with nothing typed).
- The weekly envelope line, about 2026-12-24.

## Honest misses
- 2026-12-18: ruling `/cto/66` sent a minute before it was written into the brief; a board push just as a merge hold
  began (harmless, told the TL).
- 2026-12-18: the CTO's prepared text for the CEO's second `/atrio` window was wrong in two places (retro row 10).
- 2026-12-18: estimates did not price context re-reads (retro row 11); the forecast was corrected twice that day.
- Older: this file's history.

## Lessons
- Price work as calls times the context carried, for workers and reviewers alike; cap both near 150k by sizing.
- A lane's opening line names every CEO-gated path it touches; ask the CEO's go before the merge window, not at it.
- When a lane adds a check, run it on every open branch at that merge; bring branches up to date only by a rebase.
- A window that applies a prepared plan: the TL trials the plan first, and the window reads only what it writes.
- "Passed" is not "works": every pass reported to the CEO carries one line of what was not checked live.
- Read the Definition of Done line by line before accepting; run `atrio_check.py --record` on every record.

## Local procedures
- Write a ruling, scope or hold into the brief first, then send it.
- Time: `date -u -d '+2 hours'` in the command that writes a time; never type one.
- Shared checkout: commit only own paths (`git add -- <path>` for new files), then fetch, `rebase -q --autostash
  origin/main`, push. No push during a TL merge hold or a CEO `/atrio` window.
- Fencing: check `.claude/atrio/seats/cto.json` names this session before a brief, a ruling or a go.
- A go record carries `branch:`, `head:` (the last commit on a gated path) and `paths:`, quoting the CEO's words.
- Refresh `board/BOARD.md` at every decision, go or grant that touches the CEO; re-tell him its "Next for the CEO" on
  every re-boot.
- Two sub-project TLs report to me ("bench TL:", "vscode TL:"); their briefs live on this board; nothing of them in
  `skills/**`. Their agents carry "Use no connector (MCP) tool and send no message. Your final answer is your only
  report."
- No lowercase program name `claude` in a shell command line; never pipe a script to the interpreter.

## Checklist
- [ ] v2.7: the signing run, the docs, the CEO's two gos, the tag, the release news to the CEO.
- [ ] The weekly envelope line to the CEO (about 2026-12-24).
- [ ] The private item's discovery.
