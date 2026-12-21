# CTO state

Written only by the CTO, rewritten in place (STANDARD §8, and whenever a piece of work ends); history is in git. This
file is public: name a file outside the repository by a placeholder, never a machine path, and never another
project's internals.

Last event covered: 2026-12-22 00:41 local. THE 2.8 BRIEF IS WRITTEN: `atrio-20261222-6` (85M/125M), to be sent to the TL (ack awaited). The bench TL's old window has stopped; its state is saved for the fresh one. The bench TL told. The bench TL's fix proposal accepted as brief `atrio-20261222-5` (14M/21M; the prompt stays the benchmark's own); it waits for a fresh bench TL window, asked of the CEO. The CEO: reach 2.8 fast, the benchmark only after it (`2026-12-22-reach-2-8-fast.md`): 2.8 runs beside v2.7.2, no gauge change in it, one ask for all its gated text (with the models' wording in the same head). `atrio-20261222-2` APPLIED (0b12702, record `.claude/atrio_record_2026-12-22.md`): the terminal is still on 2.1.346, so the CEO is asked to install 2.1.354 there before the Windows signing run. The bench TL: its key setting is untouched; two sessions (12-20 and tonight, 0.12M tokens) very probably ran on the key; the CEO asked whether the 12-20 one was his; the lab sign-in is still to do. vscode PR 13 FAILED its review at 8f5edf0; its findings go to Duet through the CEO; 0.4.1's fix is in a round. The TL opened lane Monitor149. BOARD.md's list for the CEO cut to the open steps. The TL and the bench TL told of `/cto/12`; the bench TL checks that its key setting is untouched and unspent. THE LAB: the CTO's sign-in steps would have used the benchmark's key; `atrio-20261219-1/cto/12`: every lab run uses its own folder `~/atrio-lab/signin`, the CEO signs in there (steps given); tell the TL when he has. After the Linux signing: tell the bench TL to run its isolation check. bench PR 1 FAILED its review too; the scoring rule is with the Architect, then one fix proposal comes to the CTO. The Architect's window is on high effort (the CEO). While the CEO's /atrio window has uncommitted edits: commit and push only, never `--autostash`. Duet's PRs 15 (item 55, ready) and 16 (item 145, draft) are open, PR 13 is ready now: each needs its review. The CEO: item 149 into v2.7.2 (`atrio-20261219-1/cto/11`), item 30 after 2.8 as "2.8.1" (by `docs/releases.md` lines 15-17 a change to the standard's text takes the next full number; settle it when item 30 is planned); the TL told of `/cto/11`. The Architect's five rulings on `atrio-20261222-3` are in (message architect/1; the file is pushed after CIGate1): the guard misses the Monitor tool, item 149; Codex first, design only; AGENTS.md goes to the CEO with one bullet added (bring him the text once the file is on main); no live run yet; item 148's restart goes if one live test passes, else the variable is written first. The Architect hands over in place. Handed over in place. The TL finds 2.1.354 in the lab but no sign-in file: nothing launched; the CEO asked to check `/status` there and log in again. When he says it is done, tell the TL. The vscode TL acked `atrio-20261222-4` (26.8M since midnight; expects to pass 70M, asks before 100M). Earlier events: git history.

## Now
- **The CEO's order** (`2026-12-22-start-and-models.md`, `2026-12-21-focus-after-reset.md`): the cleared PRs, v2.7.2, the Linux runs, 2.8, the benchmark, adoption.
- **Models** (`2026-12-22-go-models-5-6.md`): CTO and TL Opus 5.6 medium; Architect Opus 5.6 high, confirmed after the comparison (`atrio-20261222-1`, no clear gap); reviewers Opus 5.6 high; workers and helpers Sonnet 5.6 medium. Claude Code 2.1.354 for all signing runs and the benchmark.
- **Forecast before the benchmark:** 308M/473M (four PRs 10/16, comparison 6/10, v2.7.2 206/317, Linux 15/23, 2.8 71/107), plus the panel's brief 70M/100M. The benchmark, 145M/216M and a smoke run 110M/165M, needs the CEO's grant.

## Mine next, in this order
1. **Tell the CEO after the boot:** what moved. Duet's draft for item 53 has not reached me: ask for it as a PR.
2. **The gated wording on a branch,** built and reviewed on the TL's road, then his go at its head: STANDARD §1 (Architect "strong, at high effort (Opus)"; "Every sub-agent definition names its `model:` and its `effort:`. A role window's model and effort are in the installation profile.") and its file list near line 641; `docs/vision.md`'s table; with them `docs/manual.md` line 121 and 2.1.354 in `.github/workflows/check.yml`. He has seen the draft of the first three. Items 147 and 148 (gated `skills/atrio/SKILL.md`) go with 2.8.
3. **The 2.8 brief** (items 142, 143, GuardQuote, 147, 148; the one-commit rule: B's rule with A's exceptions, result in `atrio-20261222-1`). The proposal's "halves the commits" is wrong. Pass lines: `2026-12-21-duet-report-choices.md`.
4. **After the Windows signing run:** ask an `/atrio` window to take `DISABLE_AUTOUPDATER` out of the user settings.
5. The weekly envelope line, owed for the week that ended 2026-12-21.

## The windows
- **TL:** CIGate1 merging (the run lock was held at 00:30); PR 9 PASS-WITH-MINORS, merges after it; PR 10 in one fix round (a stale board could pass silently); Gauge272 (10M/18M) after CIGate1; then PR 12; PR 11 after the v2.7.2 tag; PR 13 is atrio's item 17, a draft. Rulings `atrio-20261219-1/cto/9` and `/cto/10`; `/cto/11`; `/cto/12`; next is `/cto/13`.
- **Architect:** acked `atrio-20261222-3` (PR 14's four questions, guard first, and item 148; 5M/8M). Its docs pass since v2.7.1 is written and waits for the merge run. PR 14 merges as a document after its rulings.
- **bench TL:** atrio-bench PR 3 FAILED its review (two scoring faults), not merged; PR 1's review runs; it asks the Architect for the scoring rule, then brings ME one fix proposal with its size. Nothing is scored before both fixes. Read its `board/plans/start-line.md` before asking the CEO for the grant. That repository still pins 2.1.345; its ATRIO arm needs Python 3.13 or later.
- **vscode TL:** PR 12 merged (5bc050a). Brief `atrio-20261222-4` (70M/100M): items 144 and 146, several Team Leads, 0.4.1, its PRs 13 and 11. Ack awaited.
- **Both sub-project TLs** bring questions to me, not to the CEO, and may consult the Architect (`2026-12-22-sub-project-tls-consult-the-architect.md`).

## Work in flight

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
