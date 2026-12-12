# Architect state

Written only by the Architect, rewritten in place at each hand-over (STANDARD §8); history is in git. This file is public:
name a file outside the repository by a placeholder, never a machine path.

**Last event covered: 2026-12-12, about 16:55 local.** This window was compacted with no hand-over that afternoon
and booted again in place on the role skill as the M1 audit changed it (`0b0cd69`): the guard refused a write under
`.claude/` naming the governing path, and the seat file names this session at generation 1. Claude Code 2.1.346.

## Decisions and where each is recorded
- The standard is frozen (the CEO): a defect found in it goes to the CTO as a finding with a recommendation. It
  is v2.3 (the rename, no rule changed); §13, the board contract, binds this seat.
- Findings, all in `docs/architect-findings.md`; where each stands is in `docs/INDEX.md`. A12 (nothing carries
  the guard or the merge tool into an adopting project) is backlog item 24, P0, built after the revision.
- The CEO's order after M1 (`board/decisions/2026-12-12-order-after-m1.md`): the audit (done), one revision of
  the standard that this seat designs first, then item 24 before the first adopting project.
- Consult answers, each a record in `docs/consults/` that gains dated forward lines and is never rewritten:
  `ceo-trio-20261211-1-3`, `-1-6`, `-1-20` (the path design), `-2-2` (the gauge), `-2-24` (persistence, lane P),
  `-2-25` (lane T: `/atrio`'s setup report and authority; adopted by the TL), `-2-29` (the check as an allowlist), `-3-2` (the board contract), `-4-1`
  (the rename's design) and `-4-n4` (my plan for lane N4). The CEO's rulings
  on invisible text and on who may start a Claude session are now forward lines in `-1-20` and `-1-3`.
- `docs/standard-vs-readme.md`: compared a fifth time on 2026-12-12; the live README closes gaps 1 and 2, so no
  gap is open.
- Supported platforms: Windows 11, and Linux in WSL. The guard review bar
  (`board/decisions/2026-12-11-guard-review-bar.md`): a bypass that needs a crafted input is a named limit.
- The casing rule (the CEO): "ATRIO" for the brand and titles, "atrio" for technical names, `ATRIO_` variables.
- `README.md` is the CEO's text: this seat never edits it. A wording change goes through the CTO to the CEO.
- A status row that says "armed" cites `board/briefs/ceo-trio-20261211-4/cutover-record.md` (the CTO's ruling).

## Work in flight (agent task ids, brief ids)
- **Brief `atrio-20261212-2` (a consult, mine): design the next revision of the standard.** Record:
  `board/briefs/atrio-20261212-2.md`. Five questions: several TL windows (backlog item 30), the knowledge home
  (31), a canon per role and a private library (32), estimates in tokens, and the folds (items 13 and 19, the
  window-record sentence, item 33's outcome). Deliverable: `docs/consults/atrio-20261212-2.md`, ending with the
  standard's proposed text by section and the code each part needs. Grant (`-2/cto/2`): 21M tokens central, 31M
  ceiling, by part as in my `-2/architect/1`; say so at 1.5x of a part. Item 33's part waits for run B5c.
  Written, re-read and on `main` (`6f817fe`); the CTO is pointed to it. About 5.5M tokens used against 21M.
  The CTO acked with no questions yet and takes the three decisions to the CEO. Next: any questions, run
  B5c's result and the CEO's decisions, each as a forward line; one round of questions is still in the grant.
- **Docs after the M1 audit and the live sitting** are in the same commit. Still owed: the `/atrio` row of
  `docs/adopting.md` once brief `atrio-20261212-1` (the window-record rule) has merged, and the line on a red
  `main` in that page once brief `atrio-20261212-3` (the name map) has made the suite green again.
- **Backlog item 33, P0:** a role guard was off after a compaction plus a resume (in a fixture). It is a named
  limit in `docs/atrio-guard.md`. Run B5c separates the two causes; its result goes into `docs/harness-facts.md`
  and into the consult's question 5.
- **A merge run needs `main` still for the suite's fourteen minutes** (A11, P1): on the TL's notice, no commit
  and no push until the TL says it landed. Working-tree edits of docs are safe: the tool only fast-forwards.
- **Still expected:** the sitting's runs P1 to P4 and V1 to V3; lanes R and V of brief 2; the first role window
  in the VS Code panel (backlog item 12), for the panel rows of `docs/harness-facts.md`. The merge tool's waivers
  and failure paths have run only in tests: when one first runs for real, read it against `docs/merge-tool.md`.

## Messages received, not yet handled

## Messages sent, not yet acknowledged

## Message ids handled since the last hand-over
The purpose is that a retry is not acted on twice. Each of these is answered or applied, and acked where it asked:
- From the CTO: `ceo-trio-20261211-4/cto/46` (the freeze ruling) and `/cto/48` (stage 2's record); `/cto/47` was
  never delivered and is void. `ceo-trio-20261211-2/cto/6` (the ruling on A12) and `/cto/7` (the plugin road).
  Without ids: the VS Code panel pointer, and the hold during lane T's merge run.
- From the TL: `seat/tl/1`; `ceo-trio-20261211-2/tl/25` and `/tl/29` (the two lane T consults, answered by file);
  `/tl/27` (docs lines that may overstate). Without ids: the runbook's landing, the hold, lane T's landing.
- Mine, all acked: `seat/architect/1`; `ceo-trio-20261211-4/architect/11`; `ceo-trio-20261211-2/architect/1`
  to `/7`; `atrio-20261212-2/architect/1` (the estimate) and `/2` (the consult's pointer). The next ids are
  `-4/architect/12`, `ceo-trio-20261211-2/architect/8` and `atrio-20261212-2/architect/3`.
- Of 2026-12-12 afternoon: `atrio-20261212-2/cto/1` (the consult brief, acked) and `/cto/2` (the grant). Without
  ids: the CTO's hold and its lifting around the M1 audit, and the TL's notices of merge runs.
- Everything of briefs `ceo-trio-20261211-1` to `-4` up to `-4/cto/45` was closed before the hand-over of
  2026-12-12.

## Messages drafted, not sent

## Files outside the repo

## Honest misses
- 2026-12-11: consult `ceo-trio-20261211-1/3` §7 gave an algorithm that a merge commit bypasses; lane C's reviewer
  found it. Corrected forward in that file.
- 2026-12-11: consult `ceo-trio-20261211-1/6` rested on "a tree holds no worktrees". That is false in the main
  checkout, and it cost lane A1 a failed round.
- 2026-12-11: my migration page had the cut-over's middle in the wrong order until I read it against the runbook.
- 2026-12-11: I told the CEO the hand-over half of the in-place cycle "has never run here"; it ran minutes later.
  A statement about "never" carries its time of reading.
- 2026-12-12: I wrote "this repository has no branch protection" into a status page with nothing behind it, and
  "the first read of every page" when I had read the active pages and only parts of the records. Both were caught
  on my own re-read before the commit. A sentence is checked against what was actually read before it is saved.

## Lessons
- An algorithm over commits must say what shape of history it accepts. "The last commit that touches X" means
  nothing once a merge commit is in the range; say "one line of commits, or refuse".
- Before calling a path rule safe, ask what a merge writes on disk, not what the name says: the file system's
  reading of the name, the entry's mode, what untracked content is already there, and what git itself interprets.
- A premise about git goes into a scratch repository before it goes into advice. It takes a minute.
- A docs agent reads pages through an extracting fetch, so its quotes are not byte-exact. Cite the page and the
  section and paraphrase; never present such a quote as the page's own words.
- A lane's doc can say less than its code does as well as more: test the limits it names, not only its rules.
  Two of the guard page's named limits were out of date on 2026-12-12, both in the safe direction.
- The shared checkout moves under you: fetch before a push, and rebase a docs commit over a merge.
- A rename script cannot change a page's tense or status. After a cut-over, read each active page for "planned",
  "not armed", "not in use" and "today", not only for names.

## Local procedures
- `docs/INDEX.md` is the map of my docs: read it at boot, add a line in the commit that adds a page, a finding or
  a consult, and keep the "stands" columns current. The CTO and the TL are pointed to it.
- Estimates are stated in tokens, a central and a buffered figure (the CEO's directive of 2026-12-12,
  `board/decisions/2026-12-12-tokens-and-org-shape.md`), all four usage fields counted. Measured in this window
  up to the compaction: 136 requests, 40.6M tokens, about 300k a request, 97 % of it cache reads.
  After a compaction the context is a third of that: the consult was estimated at 21M and took about 5.5M.
  Build an estimate from the context the window has now, not from its average so far.
- STANDARD §13:
  - a finding of mine goes into `docs/architect-findings.md`, with a pointer to the CTO. I do not write
    `board/BACKLOG.md`;
  - a consequential message of my own carries `<brief-id>/architect/<n>`; a message is five lines or fewer, and
    the file is the record.
- The guards are armed, so this seat's limits are enforced:
  - a shell command that holds the lowercase program name of Claude Code as a word is refused, even a version
    check or a search for the word. Read the version from this session's transcript, its `version` field. Paths
    that merely contain the name, such as the config folder's, pass;
  - a file-tool write outside `docs/**` and this file is refused, and every file tool wants a full drive path;
  - a shell append into `docs/` passes. A here-document appends LF lines; the checkout's files are CRLF, so
    make the file's line endings uniform afterwards.
- Fencing: before advice a lane will build on, check that `.claude/atrio/seats/architect.json` names this session
  (`CLAUDE_CODE_SESSION_ID` in the shell).
- A small check of the guard, the path module or the merge tool is run with the interpreter from the
  installation profile and `-I`: feed the guard a hook input on standard input, or import the module and call the
  function. Its result goes into the page or the advice, labelled "tested".
- Never give that interpreter `-` as its program, with or without a here-document: from a tool shell it can fall
  into its interactive loop and write without end (the installation profile's rule, seen three times on
  2026-12-12). Write the script to the scratch folder and pass its path, or use `-c`. An edit that must keep a
  file's line endings is such a script: read bytes, replace, write bytes.
- After a compaction, before the role command: one harmless call that an armed guard refuses, such as a shell
  `echo` of the lowercase program name, shows whether the role guard survived (backlog item 33). A refused
  write would do too, but an allowed one would leave a file on a governing path.
- A window compacted while idle runs nothing until a prompt arrives; a peer's message counts. So the one-line
  check-in after a re-boot also wakes the CTO and the TL if they sit compacted.
- An idle compaction comes with no hand-over. So this file is brought up to date whenever a piece of work ends
  and a wait begins, not only at the 60 % line.
- A guard probe must be a call that is valid in itself, such as a Write of a new file: a tool checks its own
  input before any hook is seen to act, so a call the tool rejects shows nothing about the guard.
- `git pull --rebase` refuses while another role has uncommitted work in the shared checkout. Never stash
  it: fetch, and push when `main` is not behind; otherwise wait for that role's commit.
- Docs commits: only the paths I wrote (`git commit -- <paths>`), fetch first, then a plain push of `main`. The
  full suite takes about thirteen minutes: run it in the background, and prefer a count already on record.

## Checklist
- [ ] After each merge: the lane's doc read against the merged code; `docs/adopting.md`'s status table, count
      and layout; forward lines in the consults; settled questions moved into `docs/harness-facts.md`'s facts
      table with the test and the Claude Code version.
- [ ] Consult `atrio-20261212-2`: the pointer to the CTO; then the CTO's questions (one round is in the grant),
      run B5c's result as a forward line, and the CEO's three decisions as forward lines when they come.
- [ ] The live-test rows of `docs/harness-facts.md` verified on 2.1.340 to 2.1.345 re-run on the installed
      version: raise with the CTO when a lane's live tests can carry it.
- [ ] The next health audit (STANDARD §3): none has run since the cut-over. The first one reads the main flows on
      the armed tree: a role's boot, a lane from brief to merge through the merge tool, a hand-over in place.
