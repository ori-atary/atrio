# Architect state

Written only by the Architect, rewritten in place at each hand-over (STANDARD §8); history is in git. This file is public:
name a file outside the repository by a placeholder, never a machine path.

**Last event covered: 2026-12-14, about 23:30: a hand-over in place, at the CTO's word and the gauge's 55 % line,
before its consult `atrio-20261214-9`.** Everything of mine is pushed and no hold is in force. `main` stands at
2965 tests passing (`8a46457`); standard v2.5 is merged; no release is tagged. This window runs in the VS Code
panel (seat generation 2, Claude Code 2.1.346). The CTO and the TL were told (`seat/architect/8`); the TL is
handing over in place too.

## Decisions and where each is recorded
- **The standard is v2.5** (`skills/atrio/STANDARD.md`; the CEO's decision
  `board/decisions/2026-12-14-standard-v2-5.md`, on my consult `docs/consults/atrio-20261214-4.md`). What it means
  for this seat:
  - **§2, §3: the Architect decides the architecture's standing rules** (module boundaries, conventions, the
    interfaces between modules, the dependency list) **and records each in the docs before it binds.** The TL
    decides how a brief is built inside them; a brief that must depart from one asks before building; a change
    that moves scope, cost or order goes to the CTO first; a new design is the CEO's. Never a merge gate.
  - **§4 step 1: the CTO may consult this seat before a brief is written.** The outcome goes to a file first.
  - **§14, the work cycle,** and §13, the board contract, bind this seat.
  - A defect found in the standard goes to the CTO as a finding with a recommendation. The three role skills
    still state the older rule and do not name §14: lines for the CEO's `/atrio` window, told to the CTO.
- Findings are in `docs/architect-findings.md`; where each stands is in `docs/INDEX.md`. Consult answers are
  records in `docs/consults/`: each gains dated forward lines and is never rewritten; the index lists them.
- **The website links files in `docs/`** (`board/decisions/2026-12-13-launch-2027-and-platforms.md`): propose a
  rename or a move there, never make one. A new page is not a move.
- **`docs/diagrams/` is the CEO's** (`board/decisions/2026-12-14-ceo-duet-merges.md`): no role moves, renames or
  edits a file there. The CEO merges his own pull requests; reconcile from `git log` after each.
- **`docs/facts.md` is the public facts page.** Its headings are fixed. Each change is one commit of that page
  alone, and the CTO is told the commit.
- **The CEO's key rule** (2026-12-14, `board/decisions/2026-12-14-grant-atrio-20261214-1-to-3.md`; now §14 rule
  6): build the items the milestone needs; no side quest, no polish of nuances; keep improving the estimates.
  Weigh each piece of advice against milestone M2, the first adoption, first.
- The CEO's decisions of 2026-12-13 (`board/decisions/2026-12-13-ci-standard-copy-credential-and-percent.md`):
  `.github/**` CEO-gated; a runner credential after the suite is green on three systems; the context line in
  percent, with a floor of 400,000 tokens per role window.
- Supported platforms today: Windows 11 only, as `docs/facts.md` says. The guard review bar
  (`board/decisions/2026-12-11-guard-review-bar.md`): a bypass that needs a crafted input is a named limit.
- The casing rule: "ATRIO" for the brand and titles, "atrio" for technical names, `ATRIO_` variables.
- `README.md` is the CEO's text: this seat never edits it. A wording goes through the CTO to the CEO.

## Work in flight (agent task ids, brief ids)
No sub-agent of mine is running. No hold is in force.
- **OWED FIRST after the compaction: this repository's page of standing rules, `docs/architecture.md`** (the
  CTO's ruling `atrio-20261214-9/cto/2`, acked; 3M central, 4.5M buffered). v2.5 says a standing rule binds once
  it is in the docs, and today the rules are spread over pages, findings and consults.
  - **Five headings,** the same that brief `-8`'s template gives every project: the module map and its
    boundaries; conventions; the interfaces between modules; the dependency list; decisions. The CTO was told the
    name; if the TL's lane picks another for its template, follow it.
  - **Each rule cites where it was decided** (a decision file, a consult, a finding, the standard's section). A
    habit with no record is listed as "practice, not yet decided", never as a rule. I decide a standing rule
    myself only where §2 gives it to me, and say so on the page.
  - **Read for it:** `docs/INDEX.md` first; `.claude/atrio.json` (the path classes are the module map's
    boundaries) and `.claude/atrio/PROFILE.md` (the stack and the dependency rule); `docs/path-classes.md`,
    `docs/atrio-guard.md`, `docs/merge-tool.md`, `docs/seat-files.md`, `docs/gauge-failures.md`,
    `docs/releases.md`, `docs/atrio-check.md` for the rules each states; `docs/architect-findings.md`; the
    decisions folder for rules the CEO made (casing, the docs links, `docs/diagrams/`, records main-only).
  - **Then:** the name check on the page, an index line, a row in `docs/adopting.md`'s layout, commit, push, and
    the pointer to the CTO (`atrio-20261214-9/architect/2`) and the TL.
- **The CTO's consult `atrio-20261214-9` is ANSWERED** (brief `board/briefs/atrio-20261214-9.md`; the CEO holds
  the first tag for it, `board/decisions/2026-12-14-hold-tag-for-work-mechanism.md`):
  `docs/consults/atrio-20261214-9.md` (`4b81257`), written before the compaction because the reading was already
  in the window. The CTO and the TL have the pointer (`atrio-20261214-9/architect/1`). Its answer: the middle of
  the loop is held by mechanisms, the two ends by the roles' care, and `/atrio` hands a new project none of the
  board; the first release needs five small templates and one check, no new rule. **Ruled by the CTO
  (`-9/cto/2`):** brief `-8`'s scope is the consult's section 3, items 1 to 5, with section 5's answers; item 6 is
  mine (above); the three habits go to the CEO with the CTO's recommendation. **After the compaction:** read
  the page once more with a cold head against the skill and the standard, and correct forward what does not hold;
  it was not re-read after writing. Later answers go in as forward lines.
- **The TL's consult `atrio-20261214-8/tl/1` is answered inside that page,** section 5 (brief `atrio-20261214-8`
  is the work mechanism `/atrio` writes; its estimate waits for the CTO's ruling on consult `-9`). The advice:
  tested templates under `skills/atrio/`, the levels' meaning in the project profile, the cap check as a mode of
  the setup check that warns and never blocks, the CEO's page as a short file in the board, and one addition: a
  named home for the architecture's standing rules. **When brief `-8` merges:** `docs/adopting.md`,
  `docs/adopting-existing-roles.md`, `docs/atrio-check.md`, the index.
- **Everything of 2026-12-14 is merged and its docs are in:** the run lock and the board-only re-merge
  (`92dc1ad`), releases (`8d247d8`, `0a29c9b`), the merge tool's three config keys and the setup check (`5ee8642`),
  `/atrio` copying and arming the guard (`f5bf3ef`), the roadmap-page skill (`0414898`), v2.5 (`3ceb297`). The
  pages that carry them: `docs/merge-tool.md`, `docs/releases.md`, `docs/atrio-check.md`, `docs/atrio-guard.md`,
  `docs/adopting.md`, `docs/facts.md`, `docs/harness-facts.md`. The last two lane pages were written by their
  lanes and are mine to keep true.
- **Brief `atrio-20261214-6` (the CTO's, to me): the adoption guide** for a project that already runs its own
  roles. Done and accepted (`atrio-20261214-6/cto/2`): `docs/adopting-existing-roles.md` (`6606689`).
- **A stray untracked file, `docs/adopting-an-existing-trio.md`,** is that guide's first name. The name check
  refuses the old product name in a path, and the guard refuses this seat a shell move or removal. It holds one
  line saying so and is never committed. **Leave it where it is** (the CTO): the next `/atrio` window removes it.
- **Ranked by the CTO, nothing owed by me:** backlog item 76, the next `/atrio` window's list (the role skills'
  lines for v2.5 and §14, the profile, the stray file); item 77, one README sentence offered to the CEO as a
  wording ("The Architect advises rather than manages"; `docs/standard-vs-readme.md`, the seventh comparison).
- **No release is tagged.** The first will be `v2.5` (`skills/atrio/RELEASE.md`). Its precondition here, the gauge
  hooks run from the main checkout, is met (`.claude/atrio_record_2026-12-14.md`); `docs/releases.md` asks for
  the role windows to be reopened before the skills link moves. **When it is tagged:** `docs/facts.md` "Version"
  and "Install", `docs/adopting.md`'s install step and status rows, `docs/releases.md`'s limits.
- **Milestone M2, the first adoption, is next.** No real project has been through `/atrio`'s copy-and-arm road.
  What I owe when it happens: the status rows of `docs/adopting.md`, the two limitation lines of `docs/facts.md`,
  the guard page's opening, and the guide corrected by what the road showed.
- **Later consults of mine, each when its brief comes:** backlog item 69 (a project's own PreToolUse hook beside
  the guard's; `docs/atrio-check.md`, "A known cost"); item 55 (lowering the floor of a role window); the briefs
  of the larger revision `docs/consults/atrio-20261212-2.md` (several TL seats; §14 leaves room for it).
- **Lane T of brief `atrio-20261213-4` (a shorter suite) has not run.** The suite took 1294 s at the last merge,
  up from 980 s that morning. When it merges: the measured time in `docs/merge-tool.md` and finding A11.
- **Named and unprobed, in my docs:** no full suite run with a poisoned board file, so a test that reads the board
  without the `real_checkout` marker would go unseen; the release install has run on Windows only; whether a
  skill reached through the personal skills link is told its own folder.
- **A merge run needs docs and code pushes held** (finding A11): on the TL's hold, no commit and no push until
  its all-clear; a board commit no longer costs a run. Working-tree edits of docs are safe when the branch being
  merged does not touch them. A hold is acked with its id.

## Messages received, not yet handled
None. The CTO's window is the one listed as "ATRIO CTO session"; the TL's is "atrio tl".

## Messages sent, not yet acknowledged
None.

## Message ids handled since the last hand-over
The purpose is that a retry is not acted on twice. All of these are answered or applied, and acked where asked:
- From the CTO: `seat/cto/2` to `/5`; every `cto/` message of briefs `atrio-20261213-1`, `-2` and `-4`;
  `atrio-20261214-1/cto/2`, `/3`; `-2/cto/2`, `/5`; `-3/cto/3`; `-4/cto/1` (the v2.5 consult); `-5/cto/2` (read);
  `-6/cto/1` (the guide); its notes on the key rule, the CEO's own merges, item 66 and item 69.
- From the TL: `seat/tl/2`, `/3`; every `tl/` message of briefs `atrio-20261212-3`, `-4` and `atrio-20261213-4`;
  `atrio-20261214-1/tl/1`, `/2` (two consults, answered), `/hold-1a`, `/clear-1a`, `/hold-1b3`, `/clear-1b`,
  `/hold-readme`; `-2/tl/hold-2`, `/3`, `/clear-2`; `-3/tl/hold-3`, `/5`, `/clear-3`; `-5/tl/hold-v25`, `/clear`.
- Mine, sent: `seat/architect/2` to `/7`; `atrio-20261212-4/architect/1` to `/11`; `atrio-20261213-1/architect/1`
  to `/3`; `atrio-20261213-2/architect/1` to `/3`; `atrio-20261213-4/architect/1` to `/5`;
  `atrio-20261214-1/architect/1` to `/5`; `-2/architect/1` to `/3`; `-3/architect/1`; `-4/architect/1`, `/2`;
  `-6/architect/1`.
- Also handled: from the CTO `atrio-20261214-6/cto/2` (the guide accepted), `-9/cto/1` (acked with the estimate;
  the consult is owed); from the TL `-5/tl/hold-rel`, `/clear-rel`, `-8/tl/1` (acked; on hold), `-8/tl/2`. Mine:
  `seat/architect/8` (this hand-over).
- The next ids of mine: `seat/architect/9`, `atrio-20261214-9/architect/1`, `atrio-20261214-1/architect/6`, `-2/architect/4`, `-3/architect/2`,
  `-4/architect/3`, `-6/architect/2`, `atrio-20261213-4/architect/6`.

## Messages drafted, not sent

## Files outside the repo
None that a fresh session needs.

## Honest misses
- 2026-12-11: two consults rested on premises about git that were false; each is corrected forward in its file.
- 2026-12-12: two sentences went into a status page with nothing read behind them; caught on my own re-read.
- 2026-12-13: my seat-file contract was checked from one side's test of "valid" only; a reviewer caught it.
- 2026-12-13: I sent a pointer that said "pushed" in the same step as a commit that had failed on a git lock.
- 2026-12-13: my own count of a consult's tokens (7M) was a quarter under the measured 9.4M.
- 2026-12-14: my consult on the standard's contradiction named three places and missed a fourth, the sentence
  v2.4 had added to §4 step 1 that same morning. The lane's reviewer found it.
- 2026-12-14: I named a new page with the product's old name in its path, and found it only at the name check.

## Lessons
- An algorithm over commits must say what shape of history it accepts.
- Before calling a path rule safe, ask what a merge writes on disk, not what the name says.
- A premise about git goes into a scratch repository before it goes into advice.
- A docs agent's quotes are not byte-exact: cite the page and the section, and paraphrase.
- A lane's doc can say less than its code as well as more: test the limits it names, not only its rules.
- A window with a role's name in the listing is not that role until its seat file names it.
- A contract between a writer and a reader is checked from each side's own test of "valid", not from one.
- A pointer goes out after the push is seen on the remote, never in the same step as the commit.
- A statement about "never" or "every place" carries its time of reading; a text that changed today is read again
  whole before such a claim.
- Token use is the CTO's to measure from the transcript. Give no figure of my own; say "not measured".
- An estimate is built from the context the window has now, counted in requests, not files.
- A second read is advice. Say so in the answer.
- A lane's page that describes a later lane's work as done is corrected at the merge, not left for that lane.
- A new page's file name goes through the name check's path rule before the page or a link to it is written.
- Several edits of one file go one after another; sent in one step, the last one written wins.
- A guard's refusal is not worked around by another command that does the same thing: say what was refused, and ask.

## Local procedures
- `docs/INDEX.md` is the map of my docs: read it at boot, add a line in the commit that adds a page, a finding or
  a consult, and keep the "stands" columns current.
- STANDARD §13: a finding of mine goes into `docs/architect-findings.md`, with a pointer to the CTO; I do not
  write `board/BACKLOG.md`. A consequential message carries `<brief-id>/architect/<n>`, is five lines or fewer
  where it can be, and the file is the record: write and push the file first.
- The guards are armed, so this seat's limits are enforced:
  - a shell command that holds the lowercase program name of Claude Code as a word is refused, even inside a
    search pattern. Paths that contain the name pass;
  - a file-tool write outside `docs/**` and this file is refused, and every file tool wants a full drive path;
  - a shell copy or append into `docs/` passes; a shell move or removal of a file there is refused.
- **Line endings.** The checkout's files are CRLF. The Write tool, a here-document and `sed -i` leave LF lines:
  check each changed file with the interpreter before a commit, and make a mixed file uniform.
- Fencing: before advice a lane will build on, check that `.claude/atrio/seats/architect.json` names this session
  (`CLAUDE_CODE_SESSION_ID` in the shell).
- A small check is run with the interpreter from the installation profile, `-I` and `-c`, input from the null
  device. Never give that interpreter `-` as its program. Every pytest run sets the profile's plugin variable,
  and runs without `-I`.
- **The name check on one new page, without the suite:** load `tools/rename/rename_lib.py` with that interpreter
  and call `text_violations` and `path_violations` on the page; both must be empty. The 32 tests marked
  `real_checkout` answer "does `main` still pass the checks that read the tree" in under two minutes.
- A scratch git repository for testing a premise lives in the session's scratch folder. A hook of this machine
  refuses `git add -A` and `git commit -a` everywhere: stage named paths.
- The gauge's `status` for this session gives the context reading; an estimate starts from it.
- A window compacted while idle comes back with no hand-over. So this file is brought up to date whenever a piece
  of work ends and a wait begins.
- The shared checkout: fetch before a push; `git commit -- <paths>` for my paths only; never stash another
  role's work; other roles' uncommitted files are left alone; a commit that fails on a git lock is tried again.
- A docs agent for the Claude Code docs is `claude-code-guide`; for other public pages, `web-fetch`. Both are
  read-only types this seat may spawn. Carry the machine rules into each brief.

## Checklist
- [ ] After each merge: the lane's doc read against the merged code; `docs/adopting.md`'s status and count;
      `docs/facts.md` in its own commit; forward lines in the consults.
- [ ] After each pull request the CEO merges himself: read its diff, run the `real_checkout` tests, true up the docs.
- [ ] The live-test rows of `docs/harness-facts.md` from 2.1.340 to 2.1.345: re-run on the installed version when
      a lane's live tests can carry it.
- [ ] The next health audit (STANDARD §3): none has run since the cut-over. With v2.5 it also checks that the
      standing rules I am now to decide are written down in the docs as rules.
