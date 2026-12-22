# CTO state

Written only by the CTO, rewritten in place (STANDARD §8, and whenever a piece of work ends); history is in git. This
file is public: name a file outside the repository by a placeholder, never a machine path, and never another
project's internals.

Last event covered: 2026-12-22 09:01 local: THE CEO ANSWERED (`2026-12-22-one-release-2-8-key-today-and-double-budgets.md`): one release named v2.8, no 2.8.1; the key from today; limits twice the estimate until 2027-01-05, never inside the benchmark's arms; the plugin is for version 3, item 153 asked again (he misread the date 12-13). THE CEO'S GOAL FOR TONIGHT, about 20:45 (`2026-12-22-end-of-day-goal-2-8-1-and-benchmark-running.md`): v2.8 tagged, the panel good, two Team Leads, the plugin forward, and first of all ATRIO at v2.8.1 against plain on one benchmark task, running. Budgets may be raised for it.5.0. HANDED OVER in place. THE CEO IS AWAKE. Order: finish v2.7.2, then 2.8, then 2.8.1. Until the weekly reset (about 2026-12-23, night) every TL keeps at least two workers building side by side (`2026-12-22-use-the-week-run-workers-in-parallel.md`).

## Now
- **THE DAY PLAN, told to the CEO at 08:41** (his three answers awaited; the times are the CTO's estimates): v2.7.2 tagged about 09:30; all of 2.8 and 2.8.1 joined, reviewed and merged once by about 13:00; the named Team Lead's live cycle beside the review; v2.8 tagged by 16:00 to 18:00 as told to him, earlier if the TL's times hold; his `/atrio` window after the tag (changed 08:43, tell him); the benchmark's one task, two arms, started after it. Guard lane not passed by 14:00: next release. Plugin (item 153, then a brief `atrio-20261222-15`): the second Team Lead's first job. He is asked for: 09:15 the bench window, 09:30 the v2.7.2 go, 11:30 the 2.8.1 wording, 14:00 the window, 16:00 to 18:00 the last go. About 380M / 540M in all, part of it spent.
- **v2.7.2** (`atrio-20261219-1`): the CEO chose to ship it signed on Linux only (`2026-12-22-v2-7-2-signed-on-linux-only.md`) and approved the platform words (`2026-12-22-go-v2-7-2-platform-words.md`). Linux is signed at 7f109de; both Windows runs failed, causes confirmed (`/cto/19` to `/cto/22`). NOTHING may change the gauge, its hooks, their setup text or STANDARD §8 before the tag, nor in 2.8. The cut, `issue/atrio-20261219-1-cut272` at 001c1cf, is in its merge run since 08:07.
- **The public check:** 70 old waiting runs are cancelled. One green run at the commit to tag, on all three systems, is still required. Board-only pushes end with `[skip ci]`.
- **Spend on v2.7.2:** about 596M at 07:15, central 611M, ceiling 630M (`/cto/25`). 2.8's new lanes count on 2.8's own 85M / 125M already.
- **2.8** (`atrio-20261222-6`): lane A has the CEO's go at eff3746 (`2026-12-22-go-v2-8-wording.md`), lane B is ready; both merge after the tag. After the TL's re-boot: lane C (12M / 20M) and item 154 side by side, then the reviews of PR 16, 14, 11; local commits only until the tag.
- **Granted on the CEO's three yeses** (`2026-12-22-go-2-8-1-merge-check-and-benchmark-stage-1a.md`): `atrio-20261222-12` (2.8.1, 40M / 62M, and MergeFast's design page 3M / 5M; SeatForms follows 2.8's lane Matcher28), `-13` (the panel's screens, 23M / 35M), `-14` (the benchmark's stage 1a, granted 85M / 127M, now expected near 107M with the network block, a guess; ceiling 127M; the revised plan comes to me before the build if its buffered figure passes that, `/cto/6`; the CEO is told).
- **Role windows' start:** the settings of `docs/consults/atrio-20261222-7.md` show no saving in windows that were open (TL 77.7k, Architect 85.1k, CTO 101.4k, 24k of it a reference skill). Only a fresh window can show it.
- **Models** (`2026-12-22-go-models-5-6.md`): CTO and TL Opus 5.6 medium; Architect and reviewers Opus 5.6 high; workers and helpers Sonnet 5.6 medium. Claude Code 2.1.354.
- **Forecast:** 2.8.1 about 40M / 62M (no new signing); the mend of gate 1 with two signings about 36M / 53M (item 158); the benchmark priced again on 12-22, a draft on one measured lane: 204M / 306M to the smoke run (145M / 216M before), the smoke run about 147M / 220M extra and still a guess (110M / 165M assumed shorter tasks); recommended to him: stage 1a alone, about 85M / 127M, the plain arm working end to end, then priced again (atrio-bench `board/plans/prices.md`: its review checked 1a's sums, 84.6M / 126.9M; about 6M more if the Claude Code version changes after 1a; the page passed its second review); on the CEO's grant only.

## Mine next, in this order
1. **The cut:** the merge go is written at 3c47bca (`2026-12-22-go-v2-7-2-cut-merge.md`; both texts match). It passed its review there; the note's mended sentences passed at 001c1cf (`/cto/26`, `/tl/21`), and the merge was cleared to start at 08:06 on main 56e8af6. 70 old public check runs are cancelled. The Architect's docs line for the note is given: docs and manual true at main d5cdb1d with 3c47bca; the line now stands for main at 1cba18c (the Architect, 08:02; the note's last commit 001c1cf not read by it); the manual's section 8 leaves out the gate 1 limit, which the note names (its sentence goes with item 158).
2. **The release note to the CEO,** with the commit to tag, the suite's count and a green public check there. On his go: the tag is mine (`docs/releases.md` step 4), then the scratch install (step 5).
3. **At the tag:** tell the TL to open 2.8's merges; give the CEO the lines for three fresh role windows (STANDARD §8, "To a new window"; the CTO's drops the reference skill) and measure their first request; refresh his page; bring the CEO MergeFast's page when it is ready, and the first outside user (`docs/consults/atrio-20261222-9.md`).
4. **The bench TL** ("ATRIO bench TL agent"): the fresh window is up and acked `-14/cto/9` to `/cto/11` and `-10/cto/9` (`-14/tl/6`). Its next need is the Linux machine. Tonight's plans: atrio-bench `board/plans/tonight-plain.md` and `atrio-arm.md`. The picking rule waits for a brief of its own before stage 1b (`-10/cto/7`).
5. **Item 154:** the exact text for `check.yml`, so that redundant runs never start; he agreed to the aim, the text goes to him. A small lane after the tag.
6. **The lighter start, measured:** the fresh VS Code window, and each fresh one after it, against the 75,900 average (`docs/consults/atrio-20261222-7.md`); a compaction does not show it.
7. **Duet and the outside PRs** (`2026-12-22-outside-prs-and-duet-rules.md`): it pushes nothing until the tag; then one piece at a time, passed on by the CEO. Order: PR 16, 14, 11, 13; atrio-vscode 13 after item 144; atrio-vscode 11 parked. Its three guard gaps are in the private requests folder, never on the board.
8. **PR 14's AGENTS.md text** for the CEO: section 6 of `docs/proposals/harness-capability-map.md` at fbc33afb, with the bullet of `docs/consults/atrio-20261222-3.md` part 3, on a branch of its own. Recommended: yes.
9. **With the benchmark's grant:** stage 1a first; its task set (ChainSWE `unique`, no shared bug, the picking rule of `atrio-20261222-10/cto/4`); whether the question to ChainSWE's authors may be sent, the four points for the pre-registration, readings 3 and 5 of `/cto/2`, C2 of `/cto/3`, A and B of `-10/cto/8`, no internet for any arm (`-14/cto/3`, `/cto/5`) and which figure the cost ceiling uses (recommended: the first attempt), and one tier for every arm or the release's exact models.
10. **No Windows signing for now:** so ask an `/atrio` window to take `DISABLE_AUTOUPDATER` out only after the next signed release is planned. The weekly envelope line is owed for the week that ended 2026-12-21.

## The windows
- **TL** ("Atrio team lead orchestration"): writes at the cut's head, a stop, or when 630M is at risk. Next rulings: `atrio-20261219-1/cto/27`, `atrio-20261222-6/cto/9`, `atrio-20261222-12/cto/2`.
- **Architect** ("Atrio architect agent"): pushes its consult's forward lines when the TL's docs hold ends; its page `docs/gauge-failures.md`, gate 5, is owed at its next docs pass (item 155).
- **bench TL:** runs `-10` and `-14`; see 4 above. It waits for my word on: a gap for the full suite, the Linux machine (after PR 16's run is recorded), the benchmark's key (after 2.8's tag). Next rulings `-10/cto/10`, `-14/cto/12`. **It needs the Linux machine by about 11:00 (say so the moment the merge run ends) and the key by about 14:00**.
- **vscode TL** ("ATRIO VS Code team lead"): D passed (d2acf5e), A in its last review, then an in-place hand-over, then B (14M; the brief will pass 23M, allowed). It waits for the CEO's yes to push and merge, in its own window, and one click by him for each pull request. No release page for 0.5.0 yet. Next ruling `-13/cto/5`.
- **Both sub-project TLs** bring questions to me, not to the CEO; a publishing yes they take only from the CEO in their own window.

## Work in flight

### Benchmark (item 42)
- Brief `atrio-20261218-5` ACCEPTED (26.6M): the plan for the next brief, the configurations, ChainSWE's runbook, the
  environment script (83 PASS on a clean run). Grant raise `2026-12-18-grant-raise-atrio-20261218-5.md`.
- Next benchmark brief: the figures under "Forecast" above, to the CEO at the tag, once their page is reviewed. It
  waits on item 48 (ATRIO on Linux, size L, not yet estimated): bring its estimate right after the tag.
- To the CEO later: ICAE-Bench's licence, before its build.

## Decisions and where each is recorded (`board/decisions/`)
- Earlier ones: this file's git history and `board/decisions/` by date.
- 2026-12-18: `-retro-skill.md`; `-smaller-role-windows-and-carry-on.md` (all roles 400,000, gauged as 550,000; the
  TL fallback void); `-named-context-lines.md` (the twelve names, the short-step line, the second picture);
  `-starting-effective-range.md` (A); `-go-v2-7-gates-skill.md`; `-go-v2-7-cycle-text.md`;
  `-grant-raise-atrio-20261218-5.md`.
- 2026-12-22: `-reach-2-8-fast.md`; `-go-models-5-6.md`; `-guard-monitor-and-several-tls.md`; `-request-lighter-boot.md` (with the go); `-go-vscode-0-4-1.md`; `-request-multi-agent-research.md`.
- 2026-12-19: `-go-claude-md-gauge-sentence.md`; `-measure-smaller-role-windows.md` (item 135, two addenda); `-request-public-repo-reads-reliable.md` (item 137); `-go-v2-7-readme-vision-manual.md`; `-go-v2-7-gate1bash-skill-and-manual.md`.
- Standing: the envelope `2026-12-17-standing-token-envelope.md` (passed this week; raises are the CEO's until the
  week turns). v2.7 the working version, v3.0 the public one (`2026-12-17-v2-7-the-working-version-v3-0-public.md`).

## Messages received, not yet handled
- None. The CEO's page "ATRIO Near Future" (private artifact, slug b3b11a81-2f2b-4157-a08d-36edcb0f7a12) was last updated at 08:19; his three answers are in; refresh it at v2.7.2's tag.

## Messages sent, not yet acknowledged
- **`hold/quiet-0901`, sent 09:01 to the TL, the bench TL and the vscode TL:** no test run, build, pull or container until v2.7.2's merge run ends (its 3,600 s limit falls at about 09:08). When the TL says it is over, end the hold in one line to the bench TL ("ATRIO bench TL agent", the fresh window's name; the Linux machine is then its own) and to the vscode TL.
- **`atrio-20261222-15` is accepted** (`/cto/2`, sent 08:53): its page `docs/consults/atrio-20261222-15.md` is untracked on disk until v2.8's tag: never commit it. **Mine to write before the second Team Lead opens: brief `atrio-20261222-16`, the plugin's pieces 1 to 3, 13M / 21M, limit 26M, seat `tl-plugin`.** Item 153 awaits the CEO. the TL and the vscode TL acked all. **Owed to the vscode TL before B's review:** any change by SeatWords or SeatForms to how a seat, a brief's "to:" or a Team Lead's state file is written.
- `atrio-20261222-14/cto/9` and `/cto/10` to the bench TL, `atrio-20261222-6/cto/11` and `/cto/12` to the TL (a 0.5M probe of long-lived headless seats on the lab's sign-in once the merge run ends, then its trial folders and that sign-in leave the Linux machine, aimed at 11:00; PR 16's run then needs a new sign-in by the CEO), all four acked; `-14/cto/8` sent before (`/cto/7` acked: 8 to 9 hours to both arms, 6 to plain alone); `atrio-20261222-6/cto/10` and `atrio-20261222-12/cto/2` to the TL, sent 08:42, both acked (SeatForms is open; Matcher28 waits for the next release with the role skills' text; the guard lane goes last on the joined branch; `/cto/9` acked: the joined head 10:45 to 12:15 local, then about 70 minutes; its page of gated texts about 09:30; the guard lane decided at 11:30; one named live cycle before the tag, 10M / 15M; the output trial and the `/atrio` window after it). Asked of the CEO: the key before the tag and tonight's run; no separate 2.8 tag, and the guard lane not waited for past 14:00; the plugin with one standard for each project.
- `atrio-20261222-4/cto/11` and `-13/cto/3` to the vscode TL, sent 08:36; the ack comes with its next message.
- To the TL, 08:42: send the merge commit the moment the run ends, then the public check there. Its lanes GuardQuote28, PublicCheck154 and SeatWords are open since about 08:41. It may push my board commits with its own.

## Message ids handled since the last hand-over
- Handled up to: `atrio-20261219-1/tl/21`; `atrio-20261222-6/tl/5`; `atrio-20261222-11/architect/2`; `atrio-20261222-4/vscode-tl/6`; `atrio-20261222-13/vscode-tl/3`; `atrio-20261222-5/tl/11`; `atrio-20261222-10/tl/12`; `atrio-20261222-14/tl/6`; `atrio-20261222-14/architect/2`; `atrio-20261222-15/architect/1`; `atrio-20261222-6` and `-12`: the TL's acks to `/cto/13` and `/cto/4`; the acks of `-12/cto/1` and `-14/cto/1`. Next brief id: `atrio-20261222-17` (16 is kept for the plugin).

## Messages drafted, not sent

## Files outside the repo
- The CEO's private requests, in the installation folder's `private/requests/`.
- Measuring scripts, in the installation folder's private area, each run with <PY> -I.

## Owed to the CEO
- `merged.tar` in the main checkout's root: a reviewer's leftover, untracked; the guard refuses its removal to the roles, so he deletes it (told 08:50).
- At the tag: a ceremonial release page (brochure) for v2.7, private artifact, made lean.
- Ping when the signing run passes or fails; then the docs go, the release note go, the tag, and "what v2.7 brings".
- After the tag: item 48's estimate; the next benchmark brief's grant; item 123 (the retro skill) and v2.7's retro as
  its first run, with the window-size principles (proposed 12-18, on hold by his word).
- When a natural new-window hand-over comes: check option B (a fresh role window starts at 400k with nothing typed).
- The weekly envelope line, about 2026-12-24.

## Honest misses
- 2026-12-22: the benchmark's forecast given to the CEO was too low twice (145M, then 194M; now 204M to the smoke run, and that run 147M in place of 110M). Say what a figure rests on each time.
- 2026-12-22: `atrio-20261222-6/cto/5` changed STANDARD §8 against that brief's own hard line (the signature must carry to 2.8); withdrawn within the half hour by `/cto/6`, about 1M spent. Read a brief's hard lines before every ruling on it.
- 2026-12-22: briefs `atrio-20261222-1` to `-6` went out without the form check of STANDARD §4, and failed it. `-6` is corrected; `-1` to `-5` stay as sent. Run `atrio_check.py --record` before every send.
- 2026-12-18: ruling `/cto/66` sent a minute before it was written into the brief; a board push just as a merge hold
  began (harmless, told the TL).
- 2026-12-18: the CTO's prepared text for the CEO's second `/atrio` window was wrong in two places (retro row 10).
- 2026-12-18: estimates did not price context re-reads (retro row 11); the forecast was corrected twice that day.
- Older: this file's history.

## Lessons
- Open no large reference skill in this window: it comes back after every compaction (about 22,000 tokens). Send the helper.
- At each boot read the standard's sections before `booted`: a boot skipped them on 2026-12-22.
- Price work as calls times the context carried, for workers and reviewers alike; cap both near 150k by sizing.
- A lane's opening line names every CEO-gated path it touches; ask the CEO's go before the merge window, not at it.
- When a lane adds a check, run it on every open branch at that merge; bring branches up to date only by a rebase.
- A window that applies a prepared plan: the TL trials the plan first, and the window reads only what it writes.
- "Passed" is not "works": every pass reported to the CEO carries one line of what was not checked live.
- Read the Definition of Done line by line before accepting; run `atrio_check.py --record` on every record.

## Local procedures
- Write a ruling, scope or hold into the brief first, then send it.
- A push of board files only ends its last commit's subject with `[skip ci]`; never one with docs, code or a merge.
- Time: `date -u -d '+2 hours'` in the command that writes a time; never type one.
- Shared checkout: commit only own paths (`git add -- <path>` for new files), then fetch, `rebase -q --autostash
  origin/main`, push. No push during a TL merge hold or a CEO `/atrio` window.
- Fencing: check `.claude/atrio/seats/cto.json` names this session before a brief, a ruling or a go.
- A go record carries `branch:`, `head:` (the last commit on a gated path) and `paths:`, quoting the CEO's words.
- Each ask on `board/BOARD.md` carries a "So what:"; an answered question is marked answered in its brief too, or the VS Code page asks it again.
- Refresh `board/BOARD.md` at every decision, go or grant that touches the CEO; re-tell him its "Next for the CEO" on
  every re-boot.
- Two sub-project TLs report to me ("bench TL:", "vscode TL:"); their briefs live on this board; nothing of them in
  `skills/**`. Their agents carry "Use no connector (MCP) tool and send no message. Your final answer is your only
  report."
- GitHub's program is installed in the usual program folder and signed in, but not on the tool shell's path: call it by its full path; do not ask the CEO to install it.
- No lowercase program name `claude` in a shell command line; never pipe a script to the interpreter.

## Checklist
- [x] v2.7 tagged 2026-12-19, installed from a scratch clone, the release page given.
- [ ] The weekly envelope line to the CEO (about 2026-12-24).
- [ ] The private item's discovery.
