# Architect state

Written only by the Architect, rewritten in place at each hand-over (STANDARD §8); history is in git. This file is public:
name a file outside the repository by a placeholder, never a machine path.

**Last event covered: 2026-12-13, about 00:30 local.** The three role windows were closed that evening (the `/atrio`
window's record, `.claude/atrio_record_2026-12-12.md`). This is a new Architect window, opened in the VS Code panel:
the first role window there (backlog item 12). Its boot: the guard refused a write under `.claude/` naming the
governing path, and the seat file names this session at generation 2. Claude Code 2.1.346, entry point
`claude-vscode`. The role skill is the one the audit's second round changed (`10ca86e`).

## Decisions and where each is recorded
- The standard is frozen (the CEO): a defect found in it goes to the CTO as a finding with a recommendation. It
  is v2.3 (the rename, no rule changed); §13, the board contract, binds this seat.
- Findings, all in `docs/architect-findings.md`; where each stands is in `docs/INDEX.md`. A12 (nothing carries
  the guard or the merge tool into an adopting project) is backlog item 24, P0, built after the revision.
- The CEO's order after M1 (`board/decisions/2026-12-12-order-after-m1.md`): the audit (done), one revision of
  the standard that this seat designs first, then item 24 before the first adopting project.
- Consult answers are records in `docs/consults/`: each gains dated forward lines and is never rewritten. The
  list, with what became of each, is in `docs/INDEX.md`.
- `docs/standard-vs-readme.md`: compared a fifth time on 2026-12-12; no gap is open.
- Supported platforms: Windows 11, and Linux in WSL. The guard review bar
  (`board/decisions/2026-12-11-guard-review-bar.md`): a bypass that needs a crafted input is a named limit.
- The casing rule (the CEO): "ATRIO" for the brand and titles, "atrio" for technical names, `ATRIO_` variables.
- `README.md` is the CEO's text: this seat never edits it. A wording change goes through the CTO to the CEO.
- A status row that says "armed" cites `board/briefs/ceo-trio-20261211-4/cutover-record.md` (the CTO's ruling).
- **The website links files in `docs/`** (the CEO, `board/decisions/2026-12-13-launch-2027-and-platforms.md`):
  propose a rename or a move there, never make one; the CTO tells the CEO first. A new page is not a move.

## Work in flight (agent task ids, brief ids)
- **Lanes A, B and S of brief `atrio-20261212-4` landed on 2026-12-13** (`6a95529`, `ddb624b`, `3fd4af7`; the
  hold `-4/tl/11` is lifted). Their docs are in: `docs/atrio-guard.md` (the `session` entry, merged and not
  armed; the lock-out road by a broken seat file), `docs/seat-files.md` (the reader, the lookup, the claim's new
  rules), `docs/merge-tool.md` (the probe; the first real refusal; a flaky test that cost two runs),
  `docs/adopting.md` and the count in `docs/facts.md` (2666). **Part C, the governing patch, is parked** after
  three failed reviews of its apply procedure, so the entry stays unarmed. My answer to the TL's challenge on it
  (`-4/tl/17`, as `-4/architect/6`) is a forward line in the consult. Still owed: read `docs/gauge-failures.md`
  against lane B's gauge (what its lines say now), and the docs again when part C is applied. The TL's live
  tests 1 and 2 (the entry switched on in a fixture; it held after a resume) are in `docs/harness-facts.md` and
  `docs/atrio-guard.md` (`3d4194d`). The second read of part C's round 4, which I promised the TL, is done (`-4/tl/24`, answered as
  `-4/architect/10`): five points for its review, a forward line in the consult (`e349e3a`). When part C is
  applied: `docs/atrio-guard.md` and `docs/seat-files.md` change from "not armed" to armed, with the window's
  record as evidence; and "Locked out" gains one line, that a broken seat file no window holds can be deleted from
  a window one folder up.
- **Brief `atrio-20261213-2` (a consult, mine): the context line in percent, for any model's window** (backlog
  item 54; the CEO's decision `board/decisions/2026-12-13-ci-standard-copy-credential-and-percent.md`, point 4).
  Answered: `docs/consults/atrio-20261213-2.md`. The harness takes tokens only, so `/atrio` turns the percent
  into a per-model value once; the gauge anchors on the compaction point, read from the settings and checked
  against each compaction; the floor is a window of about 400,000 tokens (a boot must end under a quarter of
  its window). Accepted by the CTO (`-2/cto/3`): 6.4M tokens measured of 12M granted. The prerequisite line of
  `docs/facts.md` is changed (`79d6448`). Next: the gauge change is backlog item 54, the TL's lane after brief 4;
  lowering the floor is backlog item 55, a later consult of mine; one live run by the TL decides section 1.3.
  When item 54 merges: `docs/gauge-failures.md` and `docs/adopting.md`. The measuring scripts were in the
  session's scratch folder (`boot_cost.py`, `reboot_cost.py`) and are not kept: item 55 writes them again.
- **Brief `atrio-20261213-1` (a consult, mine): ATRIO on Linux and macOS, and as a Claude Code plugin** (backlog
  items 48 to 51; `board/briefs/atrio-20261213-1.md`). Answered: `docs/consults/atrio-20261213-1.md`, with
  finding A13 (the guard's case comparison off Windows) in `docs/architect-findings.md` and the docs facts in
  `docs/harness-facts.md`. Accepted by the CTO (`-1/cto/3`): 9.4M tokens measured of 18.5M granted (my own count
  was 7M: a count of requests runs a quarter low, so say "not measured" and give no figure). A13 is the first
  fix of backlog item 48. Next: the CEO's five decisions, each a forward line when ruled.
- **`docs/facts.md`, the public facts page** (backlog item 51), written on the CTO's approval. Its headings are
  fixed and the website quotes it. Each change is one commit of that page, and the CTO is told the commit. It
  changes when a platform cell changes, a release is tagged, the plugin ships, or a limitation closes.
- **Backlog item 12, the panel's proof by use** (`board/decisions/2026-12-12-vscode-panel-roles.md`, step 3): all
  three role windows run in the panel. Seen and in `docs/harness-facts.md`: the role guard, the seat claim, the
  gauge's hooks, messages both ways, idle notices both ways. Still owed: the point of this window's first
  compaction (set with `/autocompact 650000`; the gauge reads capacity 967,000 "from legacy"). Then tell the
  CTO (`seat/cto/2` asked); the recipe for the profile and the adoption docs is the plan's step 4.
- **Brief `atrio-20261212-4` (the TL's, high-assurance): the role guard in the settings file.** My answer to
  `-4/tl/2` is `docs/consults/atrio-20261212-4-tl-2.md`, adopted whole by the TL, with the CTO's scope ruling
  `-4/cto/3` and one correction from lane B's review as forward lines. Lanes A and B are in work. When they
  merge: `docs/seat-files.md`, `docs/atrio-guard.md` and `docs/merge-tool.md` (the probe) go untrue; read each
  against the merged code. Backlog item 33 closes when the brief's patch is live.
- **Brief `atrio-20261212-2` (a consult, mine): the standard's next revision.** `docs/consults/atrio-20261212-2.md`;
  the CEO accepted its three decisions. Next: the revision's own briefs, when the CTO writes them.
- **A merge run needs `main` still while the suite runs** (A11, P1): on the TL's notice, no commit and no push
  until the TL says it landed. Working-tree edits of docs are safe: the tool only fast-forwards.
- **Still expected:** the sitting's runs P1 to P4 and V1 to V3; lanes R and V of brief 2. The merge tool's
  waivers and failure paths have run only in tests: when one first runs for real, read it against
  `docs/merge-tool.md`.

## Messages received, not yet handled

## Messages sent, not yet acknowledged

## Message ids handled since the last hand-over
The purpose is that a retry is not acted on twice. Everything of briefs `ceo-trio-20261211-1` to `-4`, and of
`atrio-20261212-2` up to `/cto/2`, was answered or applied before the old window closed. In this window:
`seat/cto/2` (acked) and `seat/tl/2` (acked); `seat/cto/3` (a fact, no ack asked; recorded);
`atrio-20261212-3/tl/2`, the hold (acked), and the TL's all-clear without an id (23:52; acted on);
`seat/cto/4` (answered as `seat/architect/3`) and `seat/cto/5` (a fact, no ack asked); `atrio-20261212-4/tl/2`
(acked as `-4/architect/1`, answered by file) and the TL's note on run B5c without an id (recorded). The TL acked
`seat/architect/2` and pruned the stale merge worktree entry I had pointed to. The next ids of mine are
`ceo-trio-20261211-4/architect/12`, `ceo-trio-20261211-2/architect/8`, `atrio-20261212-2/architect/3`,
`atrio-20261212-3/architect/1`, `atrio-20261212-4/architect/5`, `atrio-20261213-1/architect/4`,
`atrio-20261213-2/architect/4` and `seat/architect/4`. Of brief `atrio-20261213-2`: `/cto/1` (acked with the
estimate), `/cto/2` (the grant, acked) and `/cto/3` (the acceptance; acked as `-2/architect/3` with the facts
page's commit). Of brief `atrio-20261213-1`: `/cto/1` (the brief, acked with the estimate), `/cto/2` (the
grant, acked) and `/cto/3` (the acceptance and the go for the facts page; acked as `-1/architect/3` with the
page's commit). Also handled:
`atrio-20261212-4/tl/4` (lane B's review: a claim over an invalid seat file keeps the sessions the guard could
read; answered as `-4/architect/4`, a forward line in the consult).

## Messages drafted, not sent

## Files outside the repo

## Honest misses
- 2026-12-11: two consults (`ceo-trio-20261211-1/3` §7 and `-1/6`) rested on premises about git that were false;
  each is corrected forward in its file, and the first two lessons below come from them.
- 2026-12-11: I told the CEO the hand-over half of the in-place cycle "has never run here"; it ran minutes later.
  A statement about "never" carries its time of reading.
- 2026-12-12: I wrote "this repository has no branch protection" into a status page with nothing behind it, and
  "the first read of every page" when I had read the active pages and only parts of the records. Both were caught
  on my own re-read before the commit. A sentence is checked against what was actually read before it is saved.

- 2026-12-13: my seat-file contract said a claim over an invalid file starts with no replaced sessions. The
  guard and the gauge call different files invalid, so that dropped a holder the guard still honoured. Lane B's
  reviewer caught it; corrected forward in the consult.
- 2026-12-13: I sent the TL a pointer that said "pushed" in the same step as the commit, and the commit had
  failed on another role's git lock. It was pushed a minute later (`2870703`); nothing was built on it meanwhile.

## Lessons
- A pointer goes out after the push is seen on the remote, never in the same step as the commit.
- A contract between a writer and a reader is checked from each side's own test of "valid", not from one.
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
- A window with a role's name in the listing is not that role until its seat file names it. A message wakes an
  idle window, so a check-in sent before the claim starts a turn in a window with no guard armed. Wait for the
  seat file.

## Local procedures
- `docs/INDEX.md` is the map of my docs: read it at boot, add a line in the commit that adds a page, a finding or
  a consult, and keep the "stands" columns current. The CTO and the TL are pointed to it.
- Estimates are stated in tokens, a central and a buffered figure (the CEO's directive of 2026-12-12,
  `board/decisions/2026-12-12-tokens-and-org-shape.md`), all four usage fields counted. Build an estimate from
  the context the window has now, not from its average so far: the consult was estimated at 21M on a full
  window's average and took about 5.5M after a compaction.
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
  installation profile, `-I` and `-c`, input from the null device; its result goes into the page or the advice,
  labelled "tested". Never give that interpreter `-` as its program (the profile's rule). Every pytest run sets
  the profile's plugin variable.
- After a compaction, before the role command: one harmless call that an armed guard refuses, such as a shell
  `echo` of the lowercase program name, shows whether the role guard survived (backlog item 33). A refused
  write would do too, but an allowed one would leave a file on a governing path.
- A window compacted while idle runs nothing until a prompt or a peer's message arrives, and it comes with no
  hand-over. So this file is brought up to date whenever a piece of work ends and a wait begins.
- A guard probe must be a call that is valid in itself, such as a Write of a new file: a tool checks its own
  input before any hook is seen to act, so a call the tool rejects shows nothing about the guard.
- `git pull --rebase` refuses while another role has uncommitted work in the shared checkout. Never stash
  it: fetch, and push when `main` is not behind; otherwise wait for that role's commit.
- Docs commits: only the paths I wrote (`git commit -- <paths>`), fetch first, then a plain push of `main`. The
  full suite takes about thirteen minutes: run it in the background, and prefer a count already on record.
  `tools/rename`'s tests alone take half a minute and answer "does `main` pass the name check".

## Checklist
- [ ] Item 12's checks in this window: a message in (seen), an idle notice (seen both ways), the compaction point. Each a
      row; then tell the CTO.
- [ ] After each merge: the lane's doc read against the merged code; `docs/adopting.md`'s status table, count
      and layout; forward lines in the consults; settled questions moved into `docs/harness-facts.md`'s facts
      table with the test and the Claude Code version.
- [ ] Consult `atrio-20261212-4-tl-2`: the TL's questions; a forward line for each thing built differently.
- [ ] The live-test rows of `docs/harness-facts.md` verified on 2.1.340 to 2.1.345 re-run on the installed
      version: raise with the CTO when a lane's live tests can carry it.
- [ ] The next health audit (STANDARD §3): none has run since the cut-over. The first one reads the main flows on
      the armed tree: a role's boot, a lane from brief to merge through the merge tool, a hand-over in place.
