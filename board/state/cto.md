# CTO state

Written only by the CTO, rewritten in place (STANDARD §8, and whenever a piece of work ends); history is in git. This
file is public: name a file outside the repository by a placeholder, never a machine path, and never another
project's internals.

Last event covered: 2026-12-22 00:30 local. The Architect, the vscode TL and the bench TL told; the Architect's ack on `atrio-20261222-3` is awaited. The CEO: sub-project TLs consult the Architect directly (`2026-12-22-sub-project-tls-consult-the-architect.md`); PR 14's four questions and item 148 went to the Architect (`atrio-20261222-3`, 5M/8M); items 147 and 148 filed. TL handed over in place; PR 9 PASS-WITH-MINORS, merges after CIGate1; PR 10 gets one fix round. Item 30's rank waits for the CEO. vscode sizes in, sub-agents only, rough: item 144 25M/35M, the several-Team-Leads view 30M/42M; both run on the CEO's word in that window and stay running; forecast before the benchmark now 363M/550M. The CEO confirmed Opus 5.6 for the Architect (cost, at the same quality). Asked him: may the sub-project TLs consult this Architect directly (the 12-18 record's "neither" was the CTO's wording), and where item 30 (several TLs) ranks. The vscode TL builds a several-Team-Leads view on his word. The lab's 2.1.353 was most likely a hand install from the CTO's own 12-19 steps, which named no version (not confirmed with the CEO); both TLs corrected. The comparison is done, no clear gap (result in `atrio-20261222-1`; feed B's rule with A's exceptions to the Architect for item 142). The text for the /atrio window is written (`atrio-20261222-2`). bench PR 3 FAILED review (two scoring faults), PR 1 in review, the bench TL brings the CEO one fix. vscode PR 12 merged (5bc050a); three reviews run there (0.4.1's fix, PR 13, PR 11). The lab's Python 3.14.11 is in. The TL reviews PRs 9 and 10; Gauge272 opens after CIGate1 lands. THE CEO'S GO on the models and 2.1.354 (`2026-12-22-go-models-5-6.md`, `atrio-20261219-1/cto/10`): sub-agents may start in all windows; the four windows told. The TL's v2.7.2 preparation accepted (`atrio-20261219-1/cto/9`): CIGate1 merging; the lab gets its own Python 3.14; the trial signing is 14M/20M; Gauge272 (10M/18M) and the reviews of PRs 9 and 10 (2M/5M) wait for the models go. The CEO gave a go on 5.6 for bench PR 3 only, relayed by the bench TL. The week reset early; the CEO says start, in the order of `2026-12-21-focus-after-reset.md` (record: `2026-12-22-start-and-models.md`). All five windows (CTO, Architect, TL, bench TL, vscode TL) are open and were switched to Opus 5.6 on Claude Code 2.1.354 by the CEO's own `/model`; his words still hold every model change until his go, so no window starts a sub-agent until then. Sent to all four; each has its piece. Earlier events: git history.

## Now
- **The models are decided** (`2026-12-22-go-models-5-6.md`): CTO and TL Opus 5.6 medium, Architect Opus 5.6 high, reviewers Opus 5.6 high, workers and helpers Sonnet 5.6 medium; Claude Code 2.1.354. **Mine now:** the text for his `/atrio` window.
- **Mine next:** a brief for the vscode TL covering item 144 and the several-Team-Leads view (55M/77M, both running); a branch for the gated wording (STANDARD §1 and its file list, `docs/vision.md`, `docs/manual.md` 121, 2.1.354 in the public check), to the CEO at its head; the 2.8 brief.
- **With the CEO:** his `/atrio` window on `atrio-20261222-2`; high effort in the Architect's window; the lab visit.
- **TL:** CIGate1 merging; the reviews of PRs 9 and 10 run; Gauge272 opens when CIGate1 lands; then PR 12. PR 11 after the v2.7.2 tag.
- **Architect:** the docs pass since v2.7.1 is running, without a helper.
- **bench TL:** PR 3 (167d7bc) FAILED its review, not merged; PR 1's review runs; then one fix proposal for both to the CEO. **vscode TL:** PR 12 merged; three reviews run; sizing item 144.
- **Linux runs:** the CEO is asked for one visit to the lab: install 2.1.354, sign in. Then the TL launches the trial signing (14M/20M) and item 145 (3M/5M).

## Work in flight

### v2.7.1 and the next steps
- **v2.7.1** tagged 6d1969f (2026-12-20), Release published, scratch install passed; brief `atrio-20261219-1` rests at
  about 175M of 400M. CIGate1 (PASS, branch `issue/atrio-20261219-1-cigate1`) merges into v2.7.2. Rulings: last
  `-19-1/cto/8`.
- **Duet's four pieces** (prompt in the private requests folder, `duet-handover-20261220.md`): A the honesty cleanup
  (brief `atrio-20261220-1`, the CEO's go), B the plugin (PR 6) into the release road, C a trimmed v2.7.2 plan,
  D the 2.8 design of items 142 and 143. Each returns as a PR; gated text needs the CEO's go at its head.
- **Mine next:** a brief for the vscode TL covering item 144 and the several-Team-Leads view (55M/77M, both running); read each of Duet's PRs on return; adopt C into the board as v2.7.2's plan; bring D to the CEO.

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
