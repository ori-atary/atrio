# CTO state

Written only by the CTO, rewritten in place (STANDARD §8; the M1 audit's item 7 asks for it whenever a piece of work
ends, not only at the 60 % line); history is in git. This file is public: name a file outside the repository by a
placeholder, never a machine path, and never another project's internals.

Last event covered: 2026-12-17 08:56 local (G2 merging; logo go bound; consults -17-2 answered, -17-6 running).
window since 2026-12-16 23:16). Accepted so far: `atrio-20261213-4`, `-1`, `-2`, `-3`, `-5` (v2.5 merged), `-6`, `-7`. **The first tag is held by
the CEO** until the work mechanism is in (`2026-12-14-hold-tag-for-work-mechanism.md`); the plan is the v2.6 tag after
briefs `-8` and `-11`, on his go; then the first adopter's M2 and the public launch track side by side.

## Decisions and where each is recorded (`board/decisions/`)
- Earlier ones stand (see git history of this file and `board/decisions/` by date): v2.1 to v2.5, the roadmap, tokens
  in every project, releases, ATRIO in a company, the 2027 launch, CI and the per-project copy, the cut-over gos.
- **2026-12-15, the CEO, "yes to all three"** (00:07): the go on brief `-8` lane W1
  (`2026-12-15-go-lane-w1-board.md`, `skills/atrio/SKILL.md` at `4b181d31`); grants for `-11` (67M / 100M) and
  `atrio-20261215-1` (25M / 38M) (`2026-12-15-grant-atrio-20261214-11-and-20261215-1.md`). Commit 5efe910.
- **2026-12-15, the CEO:** a new short README of his, the current one moved to `docs/vision.md`
  (`2026-12-15-readme-replacement.md`, kind: direction; the merge go comes later). Commit 0ca2835.
- **The two `/atrio` windows' records:** `.claude/atrio_record_2026-12-12.md`, `.claude/atrio_record_2026-12-13.md`.

## Work in flight (brief ids)
- **State, 2026-12-16 23:11 local:** v2.6 released (tag on a5a127c). The CEO's `/atrio` window of 2026-12-16 is done
  (`.claude/atrio_record_2026-12-16.md`, aa5c495, bececf5): items 76, 71, 75 done; this machine's skills link on release
  v2.6; README.md and docs/vision.md CEO-gated; item 74's values in the private profile. Backlog updated d66ae68.
- **Open, in order:**
  1. **Reopen the roles:** all three windows are open (2026-12-16 23:30): the CTO (generation 4), the TL
     (`seat/tl/3`, generation 3), and the Architect (`seat/architect/10`, generation 3).
  2. **v2.6.1:** G2 PASS-WITH-MINORS at 5d3d2dad. **Every merge is refused** (`20261215-1/tl/2`): README.md and
     docs/vision.md, CEO-gated since aa5c495, hold five characters outside `allowed_text`. The CEO chose B (the
     Architect's view; `2026-12-17-allowed-text-five-characters.md`): his `/atrio` window adds them. Hold
     `/cto/5` on the G2 merge until that window pushes; then the CTO tells the TL to retry. Spend: about 49M against
     the 46M raised ceiling; the CEO raised the ceiling to 56M (decision 2026-12-17; committed after his /atrio window). After the merge: the live check, then
     the v2.6.1 tag on his go. Minors: item 83 (P1). Item 92 filed (a class-time text check).
  3. **Item 89, the intake design (P0):** consult answered (`docs/consults/atrio-20261216-1.md`, e48129b; `/architect/5`).
     The CEO, about 23:34 local: "yes, yes" (`2026-12-16-charter-design-and-grant-v2-7.md`): charter, no stack at the
     start, the rhythm; build granted 90M / 135M. **Brief `atrio-20261216-2`** sent to the TL as `/cto/1`: T first (after
     G2 merges: both change LOCAL.example.md), then S and K; drills on the assembled tree before the CEO's gos.
     v2.6.1 is G2 alone.
  3b. **The CEO's report and what follows** (`2026-12-17-publish-report-then-bugs-and-benchmarks.md`): the private page
     is updated (the CEO's roadmap artifact, renamed "ATRIO road to publication", 2026-12-17). Next: the benchmark epic
     (item 42, P1) as an Architect consult on his plan (kept outside the repo; its four questions), beside the bugs.
     The CEO, 07:30: "now, start the benchmark design": consult `atrio-20261217-2` sent to the Architect.
  3c. **The benchmark epic** (the CEO, 2026-12-17: "the next major epic of atrio"; design accepted,
     `2026-12-17-benchmark-design-accepted.md`): brief `atrio-20261217-3`, three probes, sent to the TL. **The CEO asks:**
     updates on the epic as it moves, and word when v2.7 is released and what it brings.
  3d. **Housekeeping and the CEO's text:** brief `-17-4` deletes 22 replaced branches after a check (his word);
     brief `-17-5` merges his logo and quick-start change, go record at 4efaa3b6 (d1fc491), after G2. Brief `-17-1`
     (the pinned test) merged f975684 and accepted.
  3e. **Consult `atrio-20261217-6`** (context lines for any window, and the CEO's principle that each role and
     sub-agent compacts on its own clock, announced and acknowledged): estimate 9M / 13.5M inside the envelope; its
     tests (about 14M) a later brief. The CEO wants clear fixed rules, "a core principle".
  4. **Then the first adopting project's M2**, with the new intake (the CEO: "everything we talked about - before
     taffine adoption"; name it by placeholder in tracked files).
- **The record's findings to rank:** 1 done (header pointer); 2 and 5 to the Architect (releases.md L86 and step 3,
  path-classes.md L18); 3 the Architect's own state over its cap; 4 to the CEO (two roadmap skills side by side:
  `roadmap-page` and his own `project-pathway`; which stays, or a description line).
- **The step-5 check** of "This machine": the CEO types `/atrio` once in a new window.
- **Directions to carry:** the CEO's key rule (strategic items, no side quests); other projects by placeholder;
  README.md, docs/vision.md and docs/diagrams/ are his; tokens only; be lean with his credit.
- **Spend, 2026-12-15:** -11 about 113M (1.7x), -2 20.5M, -8 53.3M, item 74 about 38M so far (forecast 48M).

## Messages received, not yet handled
- **From the CEO via his `/atrio` window (5408d2e), handled 2026-12-16 23:25 by consult `atrio-20261216-1`:** (1) the request "how ATRIO starts in a project", private copy in the installation folder's `private/requests/2026-12-16-request-atrio-start.md` (read it whole); backlog item 89, P0; turn it into an Architect consult, then a brief (v2.7). He wants it before the windows are reopened for the step-5 check and before `/atrio` runs again: the TL and Architect windows must open for this work, so say that to him plainly. (2) `roadmap-page` description narrowed to ATRIO projects, item 90, next release lane. Record: `board/decisions/2026-12-16-roadmap-page-description-and-start-request.md`. Order now: item 89's design, beside v2.6.1 (G2); then v2.7; then the first adopting project.

## Messages sent, not yet acknowledged
- `atrio-20261217-2/cto/1` (brief) to the Architect, 07:31, idle notice asked. None other open (`atrio-20261216-2/cto/1` acked at 23:36 local; lane file `board/briefs/atrio-20261216-2/lanes.md`). (`20261216-1/cto/1` to `/cto/3` acked as `/architect/1` to `/3`; part 4 runs beside parts 1-3.) (`20261215-1/cto/3`, `20261216-1/cto/1` and `seat/cto/10`: acked.)
- `atrio-20261214-11/cto/8` acked. `atrio-20261214-12/cto/1` to the Architect: answered through consult -11-tl-1.

## Message ids handled since the last hand-over
- 2026-12-15: -8 to `/cto/7`; -11 to `/cto/8`; 20261215-1 to `/cto/2`; 20261215-2 to `/cto/6`, all acked. Next ids:
  `-8/cto/8`, `-11/cto/9`, `20261215-1/cto/8`, `20261215-2/cto/7`, `20261217-1/cto/2`, `seat/cto/12`, `20261216-1/cto/5`, `20261216-2/cto/3`, `20261217-2/cto/4`, `20261217-3/cto/3`, `20261217-4/cto/2`, `20261217-5/cto/2`, `20261217-6/cto/4`. Received: `seat/tl/3`, `seat/architect/10`, `20261216-1/architect/1` to `/3`.
- 2026-12-14 and older: closed (see this file's history).

## Messages drafted, not sent

## Files outside the repo
- The private CEO item's record, in the installation folder's private area; never in this repository.
- Measuring scripts, in the installation folder's private area, each run with <PY> -I: `measure-spend.py`,
  `measure_session.py`, `measure_tokens.py <key folder> <session id> [filter]`.
- The CEO's README preview (HTML) sits in this session's upload folder; its text and logo are now in
  `board/briefs/atrio-20261215-2/`, so nothing depends on it.

## Honest misses
- 2026-12-16: times typed without `date -u` again: rulings `20261215-1/cto/3` ("23:30") and `20261216-1/cto/2` ("23:45") ran about 20 minutes early in fact (the clock read 23:25 at the CEO's answer). The order of events is right. It recurred twice more the same night ("23:45", "23:38"), each corrected forward. Procedure from now on: run `date -u` in the very command that writes a time, never type one.
- 2026-12-15: I accepted brief `-8` without checking its Definition of Done item by item: the `/atrio` drill had not run (the Architect caught it). Ruled open under `-11`, before the tag (b53e509). Lesson: read the DoD line by line against the report before accepting.
- 2026-12-14: brief `-2` left out what the installer does before the first release; caught by the Architect.
- 2026-12-14: other projects named in tracked files and a commit; corrected forward, history kept by the CEO's word.
- 2026-12-14: a forecast in working days; git shows hours. A grant on an estimate that left out planning already spent.
- 2026-12-13: brief 4 ran about 172M against a 124M ceiling, unseen until acceptance. Times typed from memory.
- 2026-12-12: dollar figures on a CEO page; a go record's quoted paths; `-` passed to the interpreter.
- 2026-12-11: estimates priced the build, not the reviews (4.2x, 2.4x).

- 2026-12-17: four requests from the CEO's extension work sat on `design/` branches since 2026-12-15 and 16, never
  seen or ranked (items 94 to 97). Cause: the boot reads the board, never the open branches.

## Lessons
- Measure a brief's use at each merge, the TL window included; before a grant, measure what was already spent.
- Other projects are named only by placeholder, in every tracked file, commit message and branch name.
- A brief that changes the front door states what a stranger sees at every step in between.
- Before writing a go: read each path's class in `.claude/atrio.json` and bind `head:` to `git log -1 -- <gated path>` on
  the branch. The README is docs-class until item 75: the TL holds its merge for the CEO's go by brief.
- Forecast in hours of running work read from git; tokens and the weekly limit set the pace.
- Close the class, not the form. Estimate by parts, review rounds included, central and buffered.
- A FAIL is re-run with a corrected brief, never argued into a PASS; set the stop rule before the round.
- A CEO draft that arrives as a rendered preview: write it out word for word beside the brief, check its pictures
  against the repo's by hash, and say what differs only in form.

- A Fable review costs about 11M, not 5M (G2's delta review measured 10.9M, 2026-12-17). Price reviews from that.

- Write a ruling, scope or hold into the brief first, then send it. Three times tonight the send came first.

- **Tokens: a standing envelope** (`2026-12-17-standing-token-envelope.md`): up to 200M per item and twice its first
  grant, under 1B a week, without asking. A weekly line to the CEO; lower by about a quarter each week until a stop
  signal. Step 0 started 2026-12-17.

## Local procedures
- Spend: measure from transcripts before any review, fold or acceptance, and at each merge.
- Shared checkout: commit only own paths (new files need `git add -- <path>` first), then
  `git fetch -q origin && git rebase -q --autostash origin/main`, push.
- During a merge-tool run or a CEO `/atrio` window: no commit and no push on `main`.
- A go record carries `branch:`, `head:` and `paths:` with bare items, quoting the CEO's words.
- Time: from `date -u` in the same step; local is UTC+2. A CEO message's time is in the transcript's queue line.
- No lowercase program name `claude` in a shell command line; `.claude/` paths are fine.
- At boot, list the remote branches not merged into `main` (`git branch -r --no-merged origin/main`). A branch
  that is not a lane's is a request or a stray: read it and rank it.
- Fencing: check `.claude/atrio/seats/cto.json` names this session before a brief, ruling or go to merge.
- A window is 650k; hand over by about 390k tokens.

## Checklist
- [x] Boot 2026-12-16 23:16: guard refused with `(role atrio-cto)` on a `.claude/` path; seat names this session.
- [x] Check-in sent to the TL and the Architect; `/cto/1` and `/cto/3` sent. Both acked.
- [ ] Brief `-16-2`: the TL's ack; the drills' records; the CEO's gos on S and K; acceptance; the v2.7 tag; the CEO's decisions; the build brief (v2.7).
- [ ] v2.6.1: G2's delta review at 5d3d2da (`/cto/3`); measure the lane's spend at the merge.
- [ ] The private item's discovery.
