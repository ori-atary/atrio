# CTO state

Written only by the CTO, rewritten in place (STANDARD §8, and whenever a piece of work ends); history is in git. This
file is public: name a file outside the repository by a placeholder, never a machine path, and never another
project's internals.

Last event covered: 2026-12-21 07:51 local. Architect back (gen 3); its docs pass since v2.7.1 held to the weekly reset (envelope spent; sooner only on the CEO's word). Re-booted in place after a compaction (TL [34cab5] and Architect [72737d] told). Answered the CEO on Duet's six backlog PRs: hold item 87 (the merge tool) until v2.7.2 is tagged; item 125 merges after GaugeFix; items 127, 79/84/117, bench L1 minors and the vscode Linux/macOS test are clear; the TL merges at its pace. TL's final report: six PRs merged (plugin 882976c); atrio-20261220-1 accepted; 24.2M, role windows 82%. Next: v2.7.2 from its plan; Wednesday's Linux run; after the reset 2.8, the bench, adoption. The CEO's request on the panel's CEO page recorded, item 146 with 144 for the next .vsix. Wednesday's Linux run agreed; the CEO's focus after the reset recorded (2026-12-21-focus-after-reset.md); PR 8 merged, v2.7.2 builds from it. The TL told: no co-author lines, strip Duet's PR footer. The CEO's five notes recorded (2026-12-21-ceo-five-notes.md): no co-author lines from now on (setting at the next /atrio window), the TL strips Duet's PR footer, Wednesday's Linux run to answer, item 145 the empty-folder test. The plugin's go sent to the TL. The CEO's yes on 0ec13ea; the plugin's merge go written (2026-12-21-go-plugin-pr6.md, head 0ec13ea, three gated paths). Told the TL: two gated heads fine; the third's diff goes to the CEO. TL: cleanup PRs merged; PRs 8 and 7 merging; PR 6 reviewed PASS-WITH-MINORS, one fix round. I read two gated heads (skills/atrio/SKILL.md 41636d4, check.yml a787ec9): as the CEO approved. The third (compaction-roleopt SKILL.md) changes in the round: it needs the CEO's renewed go. The new TL window [34cab5] given the scope: cleanup PRs, PR 8 as v2.7.2's plan, PR 6 (gos from me at its gated heads), PR 7 as a document; 15M/25M, one fix round, one report at the end. Item 144's addendum (button set, gating with green ticks, the TL's busy warning). The CEO's VS Code hand-over request recorded, item 144 for the vscode TL. The keepers' purpose (the CEO, 12-21) added to the choices record. Duet's report in; the CEO took all six recommendations (2026-12-21-duet-report-choices.md). Next: when the TL window opens, the order cleanup PRs, PR 8 as v2.7.2's plan, PR 6 with merge gos written after reading, PR 7. The CEO's go on the honesty cleanup (brief atrio-20261220-1); the CTO wrote Duet's hand-over prompt (private requests folder: duet-handover-20261220.md) with pieces A to D; the board's next steps and lanes updated. Helpers' findings on the CEO's 12-20 work put on the front page (plugin PR 6, site build mended, bench launch candidate after v2.8, extension README). Resumed in place (12-20 evening); the TL and Architect windows are closed. v2.7.1 is tagged (6d1969f) and released; atrio-20261219-1 rests at about 175M of 400M with v2.7.2 to plan. The CEO asked for the board brought up to date and a check of the atrio repo, atrio-vscode, atrio-bench (PR 1 merged 12-20), the site (atriostandard-website) and his plugin prototype (atrio PR 6, branch duet/plugin-prototype): three read-only helpers running. Earlier events: git history.

## Now
- **v2.7.1 released; work rests.** Next, at the CEO's word: the board brought up to date from the three helpers'
  findings, then a smaller v2.7.2 (only what the benchmark needs), then items 142 and 143 designed together for 2.8.
- **This window:** fresh after an in-place compaction (12-21 morning).
- **Duet's six backlog PRs** (CEO, 12-21): item 87 held until the v2.7.2 tag; item 125 after GaugeFix; the rest clear.
- **Architect's docs pass** (plugin, release steps, `docs/adopting.md` status rows): held to the reset, first in its queue.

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
