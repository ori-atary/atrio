# CTO state

Written only by the CTO, rewritten in place (STANDARD §8, and whenever a piece of work ends); history is in git. This
file is public: name a file outside the repository by a placeholder, never a machine path, and never another
project's internals.

Last event covered: 2026-12-19 10:12 local. The TL idle again since about 08:27 after its hand-over; nudged it with the Architect's 2905e7c and asked for its ETAs. Told the CEO: tag tonight about 19:00-21:00 if the TL resumes now and the signing run passes first time. Item 135's second addendum: courses of action per seat, keeping 400k the default; set aside for the retro. The CEO's addendum on item 135: per seat; the TL first, the CTO (his front) stays unless the evidence is strong, the Architect my call. The CEO: no change to the windows now; measure 400k's improvement and consider smaller (decision 2026-12-19-measure-smaller-role-windows.md, item 135, P1, after the tag). The Architect's /architect/39: docs made true after the night's merges (b245345); the manual's second-read fixes, E3 and R7 on main at 2905e7c; answered A18 = item 134, P3, after the tag. Before the tag the Architect writes the signing-run step in releases.md and the docs line. HarnessFU MERGED at b5ce880 (5606 passed; 39.6M against 6M/9M, 6.6x; retro row added); all four queued lanes in; the TL hands over in place, then Docs-Text's apply, a last cold read, the CEO's go request naming R7, the signing run's preparation. Re-booted in place after a compaction (booted passed, checked in). The TL's stall 04:41-07:57 was its own merge watcher matching itself (fix: merges run as their own background task, no hand-written polls; the signing run's idle leg the same). Docs-Tie merged at 52c65c6 (5553 passed); HarnessFU merging; Docs-Text review PASS WITH MINORS at 1ce3338b, then the Architect's folds, R7, E3, a Sonnet apply and a last narrow cold read; the TL hands over in place after HarnessFU. Spend 2,032.6M; forecast at the tag 2.15B-2.25B. Made the CEO a private page on the night and the road to v2.7 (artifact f9def9af). Next ruling /cto/78. At 08:14 the CEO's page was rebuilt on his asks: the 1.7B gap broken down (role windows 1.07B, never estimated; build agents 732M against 360M), the window-size model, FU explained, and the station crash at 01:35 (bugcheck 0x9F, a driver, after background updates; not traced to ATRIO). Owed to the retro: a role-window line in every estimate, a daily spend line, a trial of a smaller window. Earlier events: git history.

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
