# CTO state

Written only by the CTO, rewritten in place (STANDARD §8, and whenever a piece of work ends); history is in git. This
file is public: name a file outside the repository by a placeholder, never a machine path, and never another
project's internals.

Last event covered: 2026-12-22 00:18 local. THE CEO'S GO on the models and 2.1.354 (`2026-12-22-go-models-5-6.md`, `atrio-20261219-1/cto/10`): sub-agents may start in all windows; the four windows told. The TL's v2.7.2 preparation accepted (`atrio-20261219-1/cto/9`): CIGate1 merging; the lab gets its own Python 3.14; the trial signing is 14M/20M; Gauge272 (10M/18M) and the reviews of PRs 9 and 10 (2M/5M) wait for the models go. The CEO gave a go on 5.6 for bench PR 3 only, relayed by the bench TL. The week reset early; the CEO says start, in the order of `2026-12-21-focus-after-reset.md` (record: `2026-12-22-start-and-models.md`). All five windows (CTO, Architect, TL, bench TL, vscode TL) are open and were switched to Opus 5.6 on Claude Code 2.1.354 by the CEO's own `/model`; his words still hold every model change until his go, so no window starts a sub-agent until then. Sent to all four; each has its piece. Earlier events: git history.

## Now
- **The models are decided** (`2026-12-22-go-models-5-6.md`): CTO and TL Opus 5.6 medium, Architect Opus 5.6 high, reviewers Opus 5.6 high, workers and helpers Sonnet 5.6 medium; Claude Code 2.1.354. **Mine now:** the text for his `/atrio` window.
- **Running:** two fresh read-only helpers on one design question, brief `atrio-20261222-1` (6M/10M): A is Fable 5.2, B is Opus 5.6, both at high effort. B's answer is in (115k tokens; it disclosed that a search showed it three lines of the brief's marks); A runs. The seat no longer waits for it. On return: mark both against the brief's six points, open their pointers, get the TL's blind choice (tell nobody which is which), then recommend on the Architect's seat.
- **Owed:** an `/atrio` window: full model ids and `effort:` in `.claude/agents/*`, an Opus 5.6 entry in `.claude/settings.local.json` (effort, 400,000), the launch lines in LOCAL.md, the attribution setting. Gated text to show him: STANDARD §1's Architect row and its "Models are explicit" line, `docs/vision.md`'s table. Then `docs/manual.md` line 121 (not gated) and the pin in `.github/workflows/check.yml` (gated) and in atrio-bench.
- **TL:** plans CIGate1's merge and the gauge lane (findings 7, 8, 9), readies the reviews of PRs 9 and 10. PR 12 after the gauge lane, PR 11 after the v2.7.2 tag, PR 13 is a draft.
- **Architect:** the docs pass since v2.7.1 is running, without a helper.
- **bench TL:** PR 3 (head 167d7bc) in review, on the CEO's go for that PR; told that its ATRIO arm needs Python 3.13 or later. **vscode TL:** a reviewer already running covers PR 12 (61a28f5) and reads PR 13 early; a worker on 0.4.1's lane-order fix; its fresh review waits for the go; the CEO asked it for a 0.4.1 .vsix.
- **Linux runs:** 2.1.353 is installed in the lab, with no sign-in and only Python 3.12. Next: Python 3.14 (TL), the chosen version, then the CEO's sign-in. Ask him then, not before.

## Work in flight

### v2.7.1 and the next steps
- **v2.7.1** tagged 6d1969f (2026-12-20), Release published, scratch install passed; brief `atrio-20261219-1` rests at
  about 175M of 400M. CIGate1 (PASS, branch `issue/atrio-20261219-1-cigate1`) merges into v2.7.2. Rulings: last
  `-19-1/cto/8`.
- **Duet's four pieces** (prompt in the private requests folder, `duet-handover-20261220.md`): A the honesty cleanup
  (brief `atrio-20261220-1`, the CEO's go), B the plugin (PR 6) into the release road, C a trimmed v2.7.2 plan,
  D the 2.8 design of items 142 and 143. Each returns as a PR; gated text needs the CEO's go at its head.
- **Mine next:** read each of Duet's PRs on return; adopt C into the board as v2.7.2's plan; bring D to the CEO.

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
- 2026-12-19: `-go-claude-md-gauge-sentence.md`; `-measure-smaller-role-windows.md` (item 135, two addenda); `-request-public-repo-reads-reliable.md` (item 137); `-go-v2-7-readme-vision-manual.md`; `-go-v2-7-gate1bash-skill-and-manual.md`.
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
- At the tag: a ceremonial release page (brochure) for v2.7, private artifact, made lean.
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
- [x] v2.7 tagged 2026-12-19, installed from a scratch clone, the release page given.
- [ ] The weekly envelope line to the CEO (about 2026-12-24).
- [ ] The private item's discovery.
