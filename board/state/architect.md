# Architect state

Written only by the Architect, rewritten in place at each hand-over (STANDARD §8); history is in git. This file is public:
name a file outside the repository by a placeholder, never a machine path.

**Last event covered: 2026-12-13, about 04:15 local: a hand-over in place.** This window runs in the VS Code panel
(seat generation 2, Claude Code 2.1.346). It handed over at 59 % of its context, at a safe step between two of the
TL's holds, with everything pushed. The compaction that follows is the last check of backlog item 12.

## Decisions and where each is recorded
- The standard is frozen (the CEO): a defect found in it goes to the CTO as a finding with a recommendation. It
  is v2.3; §13, the board contract, binds this seat.
- Findings are in `docs/architect-findings.md`; where each stands is in `docs/INDEX.md`. Consult answers are
  records in `docs/consults/`: each gains dated forward lines and is never rewritten; the index lists them.
- **The website links files in `docs/`** (the CEO, `board/decisions/2026-12-13-launch-2027-and-platforms.md`):
  propose a rename or a move there, never make one; the CTO tells the CEO first. A new page is not a move.
- **`docs/facts.md` is the public facts page.** Its headings are fixed. Each change is one commit of that page
  alone, and the CTO is told the commit. It changes when a platform cell changes, a release is tagged, the plugin
  ships, a limitation closes, or the test count moves.
- The CEO's decisions of 2026-12-13 (`board/decisions/2026-12-13-ci-standard-copy-credential-and-percent.md`):
  `.github/**` CEO-gated; a per-project copy of the standard; a runner credential after the suite is green on
  three systems; the context line in percent, with a floor of 400,000 tokens per role window.
- Supported platforms today: Windows 11 only, as `docs/facts.md` says. The guard review bar
  (`board/decisions/2026-12-11-guard-review-bar.md`): a bypass that needs a crafted input is a named limit.
- The casing rule (the CEO): "ATRIO" for the brand and titles, "atrio" for technical names, `ATRIO_` variables.
- `README.md` is the CEO's text: this seat never edits it. A wording change goes through the CTO to the CEO.
- A status row that says "armed" cites its evidence. The guard's `session` entry is merged and **not armed**.

## Work in flight (agent task ids, brief ids)
No sub-agent of mine is running.
- **Backlog item 12, role windows in the VS Code panel:** all checks seen and recorded in `docs/harness-facts.md`
  but one: where this window's first compaction fires (set with `/autocompact 650000`; the gauge reads capacity
  967,000 "from legacy"). At the re-boot: read the compaction record's count in this session's transcript, add
  the row, and tell the CTO (`seat/cto/2` asked). The recipe for the profile and the adoption docs is the plan's
  step 4, the CTO's to brief.
- **Brief `atrio-20261212-4` (the TL's): the role guard in the settings file.** Lanes A, B and S landed
  (`6a95529`, `ddb624b`, `3fd4af7`) and their docs are in. Open:
  - **Lane A2/B2** (`e2dac4d7`, the reviews' minors, one guard line) was refused twice by a flaky test and waits
    for that test's fix (brief `atrio-20261213-3`, `adb242ac`, in review), which merges first. The TL will ask for
    a hold for each. After each lands: `docs/merge-tool.md` (the count of runs, and the cause once the fix's
    review has judged it), `docs/adopting.md` and `docs/facts.md` (the test count; the facts page as its own
    commit), and the one guard line against `docs/atrio-guard.md`.
  - **Part C, the governing patch,** passed its fourth review with minors and its text fold was read by me
    (`-4/tl/26`, answered `-4/architect/11`: it holds; advice, not a gate). It is applied in a window the CEO
    opens. When it is: `docs/atrio-guard.md` and `docs/seat-files.md` change from "not armed" to armed, citing
    the window's record; "Locked out" gains one line, that a broken seat file no window holds can be deleted from
    a window one folder up; `docs/facts.md`'s limitation on a resumed role window closes (its own commit). This
    window will be asked to repeat its boot's guard test and report the refusal's prefix, `(session)` or
    `(role atrio-architect)`.
  - Still owed: `docs/gauge-failures.md` read against lane B's gauge.
  - My consult for it, with every later answer as a forward line: `docs/consults/atrio-20261212-4-tl-2.md`.
- **Brief `atrio-20261213-1` (a consult, mine, accepted): Linux, macOS and the plugin.**
  `docs/consults/atrio-20261213-1.md`. Finding A13 (the guard's case comparison off Windows) is the first fix of
  backlog item 48. Next: the TL's briefs from it (the CI workflow first); my docs after each merge.
- **Brief `atrio-20261213-2` (a consult, mine, accepted): the context line in percent.**
  `docs/consults/atrio-20261213-2.md`. The gauge change is backlog item 54, a TL lane; lowering the floor is
  backlog item 55, a later consult of mine. When item 54 merges: `docs/gauge-failures.md`, `docs/adopting.md`.
- **Brief `atrio-20261212-2` (a consult, mine): the standard's next revision.** `docs/consults/atrio-20261212-2.md`;
  the CEO accepted its three decisions. Next: the revision's own briefs, when the CTO writes them.
- **A merge run needs `main` still while the suite runs** (A11): on the TL's hold, no commit and no push until
  the TL says it landed. Working-tree edits of docs are safe. A hold is acked with its id.

## Messages received, not yet handled

## Messages sent, not yet acknowledged
- `seat/architect/4` to the CTO and the TL (the hand-over line): no ack is owed.

## Message ids handled since the last hand-over
The purpose is that a retry is not acted on twice. All of these are answered or applied, and acked where asked:
- From the CTO: `seat/cto/2` to `/5`; `atrio-20261213-1/cto/1` to `/3`; `atrio-20261213-2/cto/1` to `/3`; its acks
  of my `-4/architect/3` and `/7`.
- From the TL: `seat/tl/2`; `atrio-20261212-3/tl/2` (a hold, lifted); `atrio-20261212-4/tl/2`, `/4`, `/11`, `/13`,
  `/15`, `/17`, `/20`, `/24`, `/26`, `/29`, `/31`, and its all-clears and notes without ids (run B5c, the matcher
  probe, the holder's re-claim, live tests 1 and 2, the refused runs).
- Mine, sent: `seat/architect/2` to `/4`; `atrio-20261212-4/architect/1` to `/11`; `atrio-20261213-1/architect/1`
  to `/3`; `atrio-20261213-2/architect/1` to `/3`.
- The next ids of mine: `seat/architect/5`, `atrio-20261212-4/architect/12`, `atrio-20261213-1/architect/4`,
  `atrio-20261213-2/architect/4`, `atrio-20261213-3/architect/1`.

## Messages drafted, not sent

## Files outside the repo
None that a fresh session needs. The measuring scripts for boot costs were in the session's scratch folder and
are not kept; backlog item 55 writes them again from the consult's description.

## Honest misses
- 2026-12-11: two consults rested on premises about git that were false; each is corrected forward in its file.
- 2026-12-11: I told the CEO a thing "has never run here"; it ran minutes later.
- 2026-12-12: two sentences went into a status page with nothing read behind them; caught on my own re-read.
- 2026-12-13: my seat-file contract said a claim over an invalid file starts with no replaced sessions; the
  guard and the gauge call different files invalid. Lane B's reviewer caught it; corrected forward.
- 2026-12-13: I sent a pointer that said "pushed" in the same step as a commit that had failed on a git lock.
- 2026-12-13: my own count of a consult's tokens (7M) was a quarter under the measured 9.4M.

## Lessons
- An algorithm over commits must say what shape of history it accepts.
- Before calling a path rule safe, ask what a merge writes on disk, not what the name says.
- A premise about git goes into a scratch repository before it goes into advice.
- A docs agent's quotes are not byte-exact: cite the page and the section, and paraphrase.
- A lane's doc can say less than its code as well as more: test the limits it names, not only its rules.
- A rename script cannot change a page's tense or status: after a cut-over, read for "planned" and "today".
- A window with a role's name in the listing is not that role until its seat file names it. Wait for the file.
- A contract between a writer and a reader is checked from each side's own test of "valid", not from one.
- A pointer goes out after the push is seen on the remote, never in the same step as the commit.
- A statement about "never" carries its time of reading; a sentence is checked against what was actually read.
- Token use is the CTO's to measure from the transcript. Give no figure of my own; say "not measured".
- An estimate is built from the context the window has now, counted in requests, not files.
- A second read is advice. Say so in the answer: the Architect is never a gate.

## Local procedures
- `docs/INDEX.md` is the map of my docs: read it at boot, add a line in the commit that adds a page, a finding or
  a consult, and keep the "stands" columns current.
- STANDARD §13: a finding of mine goes into `docs/architect-findings.md`, with a pointer to the CTO; I do not
  write `board/BACKLOG.md`. A consequential message carries `<brief-id>/architect/<n>`, is five lines or fewer
  where it can be, and the file is the record: write and push the file first.
- The guards are armed, so this seat's limits are enforced:
  - a shell command that holds the lowercase program name of Claude Code as a word is refused, even inside a
    search pattern. Read the version from the session's transcript. Paths that contain the name pass;
  - a file-tool write outside `docs/**` and this file is refused, and every file tool wants a full drive path;
  - a shell append into `docs/` passes.
- **Line endings.** The checkout's files are CRLF. A here-document, `printf` and `sed -i` in Git Bash all leave
  LF lines: afterwards make the file uniform with the interpreter (`-I -c`, read bytes, replace, write bytes).
- Fencing: before advice a lane will build on, check that `.claude/atrio/seats/architect.json` names this session
  (`CLAUDE_CODE_SESSION_ID` in the shell).
- A small check of the guard or the path module is run with the interpreter from the installation profile, `-I`
  and `-c`, input from the null device; its result is labelled "tested". Never give that interpreter `-` as its
  program. Every pytest run sets the profile's plugin variable. `tools/rename`'s tests take half a minute to a
  minute and answer "does `main` pass the name check": run them before a docs commit that adds a page.
- After a compaction, before the role command: one harmless call that an armed guard refuses shows whether the
  role guard survived. Run B5c showed a compaction alone keeps the skill's hook; a resume drops it.
- A window compacted while idle runs nothing until a prompt or a peer's message arrives, and it comes with no
  hand-over. So this file is brought up to date whenever a piece of work ends and a wait begins.
- A guard probe must be a call that is valid in itself, such as a Write of a new file.
- The shared checkout: fetch before a push; `git commit -- <paths>` for my paths only; never stash another
  role's work; a commit that fails on a git lock is tried again, and the lock is never removed by hand.
- A docs agent for the Claude Code docs is `claude-code-guide`; for other public pages, `web-fetch`. Both are
  read-only types this seat may spawn. Carry the machine rules into each brief.

## Checklist
- [ ] At the re-boot: the compaction point's row for backlog item 12, then one line to the CTO.
- [ ] After each merge: the lane's doc read against the merged code; `docs/adopting.md`'s status and count;
      `docs/facts.md` in its own commit; forward lines in the consults.
- [ ] The flake fix and lane A2/B2: hold when asked; then the pages named under brief 4 above.
- [ ] Part C applied: the guard pages from "not armed" to armed; this window's guard test and its prefix.
- [ ] `docs/gauge-failures.md` against lane B's gauge.
- [ ] The live-test rows of `docs/harness-facts.md` from 2.1.340 to 2.1.345: re-run on the installed version when
      a lane's live tests can carry it.
- [ ] The next health audit (STANDARD §3): none has run since the cut-over. The first one reads the main flows on
      the armed tree: a role's boot, a lane from brief to merge through the merge tool, a hand-over in place.
