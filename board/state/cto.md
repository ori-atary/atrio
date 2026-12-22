# CTO state

Written only by the CTO, rewritten in place (STANDARD §8, and whenever a piece of work ends); history is in git. This
file is public: name a file outside the repository by a placeholder, never a machine path, and never another
project's internals.

Last event covered: 2026-12-22 19:46 local: the design review of 2.9 is accepted (`-20/architect/2`; 33.4M against 12M) and with the CEO as a private page; his answers awaited: (1) the shape, (2) the probe, (3) two small README wordings (asked 19:31; without an answer 8e521e0a merges at its turn). LocalMerge's merge run goes since 19:23; board-only commits, pushed at once, are allowed (`-20/cto/2`), few of them. Past the short-step line at 19:46: HAND OVER next. THE CEO IS AT THE DESK.

## Now
- **THE CEO'S GOAL FOR TODAY** (`2026-12-22-end-of-day-goal-2-8-1-and-benchmark-running.md`, `2026-12-22-one-release-2-8-key-today-and-double-budgets.md`), by about 20:45 local: v2.8 tagged (DONE 14:05); the VS Code panel good (0.6.0 released, DONE); the benchmark, ATRIO at v2.8 against plain on ONE task, running; two Team Leads at work; the plugin forward.
- **His standing answers:** the benchmark's key may be used; until 2027-01-05 a limit is twice the central estimate and crossing it is reported, not a stop (never in a text that ships, never told to the benchmark's arms); the plugin comes with version 3.
- **v2.8** is released at cbc69bdf (tag 14:05, page 14:06, shown from a clean clone; `2026-12-22-go-v2-8-release-note-and-tag.md`). This machine's skills links still run v2.6. After it: items 166, 169, 170, and the guard lane, whose private list grew by one (details only in the private folder).
- **ATRIO's two measured runs are over.** First attempt 14:45 to 15:19, ended early (14.9M at least). **Second attempt 16:03 to 16:56, ended by itself, all three bugs accepted by its own team:** 11.43M, 7.65M, 9.59M, together 28.7M at least, 53 minutes, one shared answer. The plain arm: 0.34M, about 2 minutes. Not scored, no result; no patch judged by anyone else.
- **The benchmark tonight:** the plain arm took 344,688 tokens, about 2 minutes; the task is small, so the pair shows only that the comparison runs end to end and is no evidence for either arm (`-14/cto/23`); the CEO was told, and that ATRIO will very likely cost many times more. No score or comparison leaves the CTO and the bench TL before the record is written.
- **Merge runs need a quiet machine** (v2.8's took 34 minutes; the limit is 60).
- **Models** (`2026-12-22-go-models-5-6.md`): CTO and TL Opus 5.6 medium; Architect and reviewers Opus 5.6 high; workers and helpers Sonnet 5.6 medium. Claude Code 2.1.354.

## Mine next, in this order
00. **2.9.** The CEO's words: `2026-12-22-request-2-9-a-lighter-organisation.md`, `2026-12-22-what-atrio-is-for-and-the-2-9-design-review.md`. The design: `docs/consults/atrio-20261222-20.md` (on disk; the Architect commits it after the merge runs): a program carries the job, roles open to decide, only the CTO's window lives. His page: "ATRIO 2.9 design review", https://claude.ai/artifact/2eSCVYBU2YHEQK9Mu7rEui (source in the scratchpad, `review29/index.html`). ASKED: the shape as a direction; the probe (3M / 6M). **On his yes:** record it; step 0 (the builder's `tools:` line) needs an `/atrio` window, a governing file; the probe's brief goes to the TL, who alone may start headless runs, with a dollar cap in the brief; first question in it: are such runs allowed on the owner's subscription and how do they count (docs not found to say); then the guards, by the private note's untested point too. My additions: the CTO's window must be kept small; the fresh-session arm carries the requests' cost. The five-job trial of -19 is dropped unless he asks. NOT ANSWERED, no need to press: the private look at the patches; the launch needs his go in any case.
0. **THE CEO'S QUESTION, 18:52: ATRIO took 83 times the plain session's tokens; "how should I move on from here?"** Known: 352 model requests against 12 (29 times), about 81k tokens in each against 29k (2.8 times); by bug 113, 104 and 57 times. **The breakdown** (atrio-bench `board/reports/stage-1a.md`, last section): at list price 35 times, since 92% are cache reads; TL 9.9M, CTO 9.1M, Architect 6.1M, workers 1.9M, reviews 1.7M: the three seats 88%, building and reviewing 12%; the workers alone 5.4 times the plain run; the boot 1.0M on bug 1 (9%), the larger part is each seat's 50k to 134k read again for every message, ack and state line. Told to the CEO. He then asked whether the run was on v2.8 and whether first-time setup explains it: told yes to v2.8 by the record, and no (the setup is not in the figures; both attempts used one saved setup; bug 1 may hold some first-time work); answered by `-14/tl/60`: v2.8 byte for byte; 59 messages, 32 of them check-ins or bare acks; the TL kept to milestones, the CTO stepped in once; the Architect was consulted on all three; classes Standard, Standard, High-assurance, none Fast. So the independence rule held and the size did not follow the work. For the light road: who may set Fast, and a Fast that drops seats; check-ins and acks; when a behaviour change is a public interface. My advice to him: go on, but this comes before growth: (a) a light road for small work in ATRIO, since STANDARD §0's "proportional" does not hold in this run; (b) the next benchmark on larger work, with a bar set before it, plain, plain with one reviewer, ATRIO light and full; (c) no launch and no plugin work before that. Offered: a private look at whether both arms' fixes pass the project's tests. Record his answer as a decision first. Think of one honest line on cost in the README's limitations (his go).
1. **The public pages, on his yes** (`2026-12-22-yes-readme-manual-and-website.md`): the first TL builds README and manual (`-17/cto/4`, 3M / 5M); reviewed at 0d648d1f (`-17/tl/1`), the go record is written on disk (`2026-12-22-go-readme-and-manual-opening.md`, to commit after the hold); merge run after GuardQuote28's. No site page needs a change for the new README (`-18/vscode-tl/3`); when it is merged, tell the vscode TL to run the site's build and read the live page. **The CEO's yes to the two cost lines is given (19:24)**; after the README's merge ONE message to the vscode TL: the second line on the site, its build, the live page read. The website is live and accepted (`-18`, 4.7M); its last part lists three open points for me (vision.md's two skills, the line on token savings, the daily build).
2. **The benchmark:** the fresh bench TL (tl/57) found that the driver stands on `issue/results`, whose second review failed: the narrow fix failed its fresh review, the third (`-10/tl/15`, 7.4M); THE LANE RESTS (`-10/cto/12`): the Architect answered (`-10/architect/1`: digest in predictions.jsonl; equal tries; merge the rest first; run the real scorer before building; I lean yes to all), then, with the CEO's word on what the next benchmark is, I rule on (1) one more fix, 5M / 8M, and (2) the driver's merge with that code taken out; the report by part is in (`-14/tl/58`, atrio-bench `board/reports/stage-1a.md`: about 358M from 09:00 and about 15M planning; read it and accept brief -14 line by line); the practice logs are kept to gate 3. Then gate 3's list, before any scored run. Ask about the setups: facts.md says one of seven ended unarmed, `-14/tl/38` said two of six late or not at all.
3. **The merge runs, in this order** (`-6/cto/36`, `/cto/37`): LocalMerge (go recorded, 6a1c4337), GuardQuote28 by the private road (local head 161a0a88); then the README (go recorded, 8e521e0a). While a run goes: board-only commits, pushed at once, and few. Item 171 (P1) builds on a local branch, never pushed. The new role texts hold from each role's next boot.
4. **Brief `atrio-20261222-16`** (the plugin) WAITS on the CEO's word of 19:20, "not now" (`2026-12-22-role-texts-yes-second-team-lead-not-now.md`): no seat, not sent.
5. **Then with him:** fresh role windows (the CTO's drops the reference skill), the .vsix of 0.6.0 installed at that moment (a reload ends every role panel), this machine's skills from v2.6 to v2.8 (every project here).
6. **Item 153, his answer:** the plugin keeps one standard for each project (recommended) or one for the machine. Piece 4 (12M / 18M) waits for it.
7. **Acceptances owed:** `atrio-20261219-1` (v2.7.2; about 640M, an estimate, against 630M, `/tl/23`), `-22-6` and `-22-12` (v2.8), each against its Definition of Done line by line.
8. **Later:** PR 14's AGENTS.md text (recommended yes; the page itself is ready to merge); item 170 (`/atrio` can close with the guard not armed) with 166; STANDARD.md's title line "in force from its release tag" with the next gated change; MergeFast's page with tests in parallel and why the machine's speed varies (item 22); the first outside user (`docs/consults/atrio-20261222-9.md`); whether the gated list should hold the manual; the weekly envelope line, about 2026-12-24. **Gate 3's list for the benchmark's counted runs:** the driver's gaps of `-14/cto/29`, the shared answer that widens a task and the number of runs for each arm (`-14/cto/35`), readings 3 and 5 of `-10/cto/2`, C2 of `/cto/3`, A and B of `/cto/8`, the unscorable chain of `/cto/9`; the advisor tool (`-14/cto/15`), a floor for a bug's text (`/cto/19`), a task's size and repeated bugs (`/cto/20`), the answer pattern frozen before either arm (`/cto/23`), the same test command for both arms (`-14/tl/35`), the Architect's effort (medium tonight, high in ATRIO's own launch lines), no internet, long-lived seats, setup's tokens, one model tier, the question to ChainSWE's authors.

## The windows
- **TL** ("Atrio team lead orchestration", tl generation 3): in work: the window's texts in a fix round, NamedTests, GuardQuote28, PR 14. Next rulings `atrio-20261219-1/cto/27`, `atrio-20261222-6/cto/38`, `atrio-20261222-12/cto/8`. PR 16's run needs a new sign-in by the CEO.
- **Architect** ("Atrio architect agent", generation 3): parts A and B of `-17` are done (10M / 16M). Next rulings `atrio-20261222-17/cto/6`, `-19/cto/2`, `-20/cto/3`.
- **bench TL** ("ATRIO bench TL agent", its old window, kept open for the second attempt; a fresh one after it): writes the record. The measured runs carry no dollar cap, every other session does. Next rulings `-10/cto/13`, `-14/cto/36`.
- **vscode TL** ("Atrio-vscode-tl team lead"): `-13` is accepted, `-18` is accepted and it was told; no brief now. Next rulings `-13/cto/13`, `-18/cto/2`.
- **Sub-project TLs** bring questions to me, not to the CEO; a publishing yes they take from him in their own window, or in his plain words recorded by me.

## Work in flight
- No sub-agent and no background task of mine runs.
- The briefs in work: `atrio-20261219-1`, `-22-6`, `-22-12` (released, to be accepted), `-22-10` and `-22-14` (the benchmark), `-22-17` (the public pages); `-22-16` waits for its seat. Accepted today: `-22-4`, `-22-13`, `-22-15`.

## Decisions and where each is recorded (`board/decisions/`)
- Earlier ones: this file's git history and `board/decisions/` by date.
- 2026-12-18: `-retro-skill.md`; `-smaller-role-windows-and-carry-on.md` (all roles 400,000, gauged as 550,000; the
- 2026-12-22, from 12:26 on: `-go-v2-8-joined-branch.md`; `-go-merge-limit-90-minutes.md`; `-go-vscode-0-6-0-release.md`; `-go-v2-8-release-note-and-tag.md`.
  TL fallback void); `-named-context-lines.md` (the twelve names, the short-step line, the second picture);
  `-starting-effective-range.md` (A); `-go-v2-7-gates-skill.md`; `-go-v2-7-cycle-text.md`;
  `-grant-raise-atrio-20261218-5.md`.
- 2026-12-22, about 10:47 ("Yes to 1,2,3"): `-go-v2-7-2-release-note.md`; `-go-v2-8-several-team-leads-wording.md`; `-go-v2-8-public-check-triggers.md`; `-benchmark-measured-runs-without-the-dollar-cap.md`.
- 2026-12-22: `-reach-2-8-fast.md`; `-go-models-5-6.md`; `-guard-monitor-and-several-tls.md`; `-request-lighter-boot.md` (with the go); `-go-vscode-0-4-1.md`; `-request-multi-agent-research.md`.
- 2026-12-19: `-go-claude-md-gauge-sentence.md`; `-measure-smaller-role-windows.md` (item 135, two addenda); `-request-public-repo-reads-reliable.md` (item 137); `-go-v2-7-readme-vision-manual.md`; `-go-v2-7-gate1bash-skill-and-manual.md`.
- Standing: the envelope `2026-12-17-standing-token-envelope.md` (passed this week; raises are the CEO's until the
  week turns). v2.7 the working version, v3.0 the public one (`2026-12-17-v2-7-the-working-version-v3-0-public.md`).

## Messages received, not yet handled
- None.

## Messages sent, not yet acknowledged
- `-10/cto/11` sent at 18:59, no ack asked. The TL was allowed its one board commit at 18:55 (`-6/tl/37`), and the window was told to read its base again. No ack awaited: `-6/cto/36`, `-17/cto/4` and `-18/cto/1` are acked. The CEO was told that 0.6.0 waits: a reload ends every role panel.
- His page "ATRIO Near Future" was refreshed at 17:00 (asked by him; plan in this session's scratchpad, `near/plan.json`): refreshed again at 18:45; fill and publish it again when the second Team Lead is at work.
- To the CEO, open: item 153; `merged.tar` to delete.

## Message ids handled since the last hand-over
- Handled up to: `atrio-20261219-1/tl/23`; `atrio-20261222-6/tl/37`; `atrio-20261222-6/architect/7`; `atrio-20261222-12/tl/33`; `atrio-20261222-12/architect/1`; `atrio-20261222-4/vscode-tl/6`; `atrio-20261222-13/vscode-tl/15`; `atrio-20261222-18/vscode-tl/3`; `atrio-20261222-10/tl/15`; `atrio-20261222-14/tl/61`; `atrio-20261222-14/architect/3`; `atrio-20261222-15/architect/1`; `atrio-20261222-17/architect/3`; `atrio-20261222-19/architect/1`; `atrio-20261222-20/architect/2`; `atrio-20261222-17/tl/2`. Next brief id: `atrio-20261222-21` (16 is kept for the plugin).

## Messages drafted, not sent

## Files outside the repo
- The CEO's private requests, in the installation folder's `private/requests/`.
- Measuring scripts, in the installation folder's private area, each run with <PY> -I.

## Owed to the CEO
- `merged.tar` in the main checkout's root: a reviewer's leftover, untracked; the guard refuses its removal to the roles, so he deletes it (told 08:50).
- After the tag: item 48's estimate; the next benchmark brief's grant; item 123 (the retro skill) and v2.7's retro as
  its first run, with the window-size principles (proposed 12-18, on hold by his word).
- When a natural new-window hand-over comes: check option B (a fresh role window starts at 400k with nothing typed).
- The weekly envelope line, about 2026-12-24.

## Honest misses
- 2026-12-22: brief -16 told the second Team Lead to message the first, against STANDARD §1; the TL caught it. Read §1's lines on several Team Leads before a brief to a named seat.
- 2026-12-22: v2.8's manual changes were not shown to the CEO with the wording, though his record of 12-19 asks for his go on each; found at 11:25 through the TL's question. Read every file of a diff against his records, not only against the gated list.
- 2026-12-22: the benchmark's forecast given to the CEO was too low twice (145M, then 194M; now 204M to the smoke run, and that run 147M in place of 110M). Say what a figure rests on each time.
- 2026-12-22: `atrio-20261222-6/cto/5` changed STANDARD §8 against that brief's own hard line (the signature must carry to 2.8); withdrawn within the half hour by `/cto/6`, about 1M spent. Read a brief's hard lines before every ruling on it.
- 2026-12-22: briefs `atrio-20261222-1` to `-6` went out without the form check of STANDARD §4, and failed it. `-6` is corrected; `-1` to `-5` stay as sent. Run `atrio_check.py --record` before every send.
- 2026-12-18: ruling `/cto/66` sent a minute before it was written into the brief; a board push just as a merge hold
  began (harmless, told the TL).
- 2026-12-18: the CTO's prepared text for the CEO's second `/atrio` window was wrong in two places (retro row 10).
- 2026-12-18: estimates did not price context re-reads (retro row 11); the forecast was corrected twice that day.
- Older: this file's history.

## Lessons
- A hook on this machine refuses one command that holds both `git commit` and `git tag -a`: run them apart (2026-12-22, at the tag).
- While a merge run goes, never leave an UNPUSHED commit on `main`: the tool then cannot move the checkout forward. A board-only commit pushed at once is fine (`docs/merge-tool.md`; re-merged with the marked tests); docs or code cost the run.
- A rebase with `--autostash` in the shared checkout sets aside other roles' unsaved files too: at 10:20 on 2026-12-22 it met the TL's commit, died unseen behind a hidden error and left the checkout "rebasing" for 11 minutes. Nothing was lost. Rebase only when a push is refused.
- Never search the whole temp folder: it took over two minutes and loaded the disk during a merge run (2026-12-22). Look at named paths, with a `timeout`.
- Write a date to the CEO in words: he read "12-13" as January.
- This window used 61M in the 3.6 hours to 10:52 on 2026-12-22, more than any other: each tool call re-reads the whole context. An ack that asks nothing goes into the state file with the next real event, not in a round of its own.
- Open no large reference skill in this window: it comes back after every compaction (about 22,000 tokens). Send the helper.
- At each boot read the standard's sections before `booted`: a boot skipped them on 2026-12-22.
- Price work as calls times the context carried, for workers and reviewers alike; cap both near 150k by sizing.
- A lane's opening line names every CEO-gated path it touches; ask the CEO's go before the merge window, not at it.
- When a lane adds a check, run it on every open branch at that merge; bring branches up to date only by a rebase.
- A window that applies a prepared plan: the TL trials the plan first, and the window reads only what it writes.
- "Passed" is not "works": every pass reported to the CEO carries one line of what was not checked live.
- Read the Definition of Done line by line before accepting; run `atrio_check.py --record` on every record.

## Local procedures
- Write a ruling, scope or hold into the brief first, then send it; the state file is the LAST write of a turn, after the messages, or gate 1 holds the turn.
- A push of board files only ends its last commit's subject with `[skip ci]`; never one with docs, code or a merge.
- Time: `date -u -d '+2 hours'` in the command that writes a time; never type one.
- Shared checkout: commit only own paths (`git add -- <path>` for new files), then push. Only when the push is refused:
  fetch and `git rebase --autostash origin/main`, its output read, never hidden. No push during a TL merge hold or a CEO `/atrio` window.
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
