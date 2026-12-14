# Architect state

Written only by the Architect, rewritten in place at each hand-over (STANDARD §8); history is in git. This file is public:
name a file outside the repository by a placeholder, never a machine path.

**Last event covered: 2026-12-14, mid-morning: the releases lane and its follow-up landed (`8d247d8`, `0a29c9b`),
the TL's hold is over, and my docs for them are in.** No hold is in force. Briefs `atrio-20261214-1` to `-3` are
granted and running; the CEO is away for about twelve hours from 07:42. This window runs in the VS Code panel (seat generation 2, Claude Code
2.1.346). It was compacted a second time on 2026-12-14 while idle, with no hand-over, and booted again in place.

## Decisions and where each is recorded
- The standard is frozen (the CEO): a defect found in it goes to the CTO as a finding with a recommendation. It
  is v2.4 since 2026-12-14 (the CEO's own merge, `5500af7`): the CTO may consult this seat before a brief is
  written (§4 step 1); the outcome goes to a file first. §13, the board contract, binds this seat.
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
- **The CEO's key rule** (2026-12-14, `board/decisions/2026-12-14-grant-atrio-20261214-1-to-3.md`, forward
  lines; backlog item 67 for the standard): build the right strategic items; no unnecessary side quest and no
  polish of nuances; keep improving the estimates. For this seat: weigh each piece of advice and each audit
  finding against milestone M2 (the first adoption) first; a finding outside a lane is recorded and pointed to,
  never worked up; my own advice has a grant in that record (8M central, 12M buffered for the three briefs).
- Supported platforms today: Windows 11 only, as `docs/facts.md` says. The guard review bar
  (`board/decisions/2026-12-11-guard-review-bar.md`): a bypass that needs a crafted input is a named limit.
- The casing rule (the CEO): "ATRIO" for the brand and titles, "atrio" for technical names, `ATRIO_` variables.
- `README.md` is the CEO's text: this seat never edits it. A wording change goes through the CTO to the CEO.
- A status row that says "armed" cites its evidence. The guard's `session` entry is armed since the patch at
  `11704aa` (2026-12-13); the docs say so.

## Work in flight (agent task ids, brief ids)
No sub-agent of mine is running.
- **Brief `atrio-20261213-4` (the TL's): faster merges and the board-only re-merge.** The CEO granted it
  (`a4be1e5`). My consult for it is answered: `docs/consults/atrio-20261213-4-tl-2.md` (`4e5bd9c`), acked by the
  TL, who started lane M on it. The CTO ruled my two scope points (`d82c892`): a `--status` flag is backlog item
  60; parallel test processes go to the CEO only if the suite's measure points there. Later answers go into the
  page as forward lines; the first two are in (the ruling; the TL's measure: the suite's time is in the tests'
  calls, not their set-up). Lane G merged at `0630c5f` and lane M at `92dc1ad` (2715 passed, 3 skipped; the
  merged `tools/merge.py` is the reviewed head's, byte for byte). My docs for M are in: `docs/merge-tool.md` has
  "The run lock", "When `main` moves during a run", the roles' recovery from exit 4 and the front-matter sentence;
  finding A11, the index, `docs/adopting.md`, `docs/facts.md` and the consult's forward line follow it. Lane T is
  next (its measurement first). When T merges: the suite's measured time in `docs/merge-tool.md` and finding A11.
  - **Open, told to the CTO:** the TL skill's line on review records names the file and not its front matter; the
    TL's first run of lane M was refused for it. The skill is governing, so the fix is not mine.
  - **Unprobed limit:** no full suite run with a poisoned board file was made, so a test that reads the board
    without the `real_checkout` marker would not be found until it fails.
  - **A docs push during a merge run still costs the run** (`docs/**` is not main-only): I keep holding on the
    TL's word. A board commit no longer costs it.
- **Briefs `atrio-20261214-1`, `-2`, `-3` (the TL's, being priced before Wednesday 2026-12-16):** the guard and
  merge tool in an adopting project, numbered releases, the roadmap-page skill. My answer to the TL's pricing
  questions is `docs/consults/atrio-20261214-1-tl-1.md`. The CTO ruled its calls (`0ef5360`: three config keys for
  the merge tool, records on another branch among them; no dependency for the page builder; the gauge hooks'
  re-pointing is backlog item 66). My forward line says what records on another branch cost: the git tie between
  a merge and its records is lost, and the guard does not cover a second checkout. Later answers go in as forward
  lines. Docs that become untrue when they merge:
  `docs/atrio-guard.md`, `docs/adopting.md`, `docs/facts.md`, the parked `docs/atrio-check.md`, a new releases page.
- **No hold is in force.** Standard v2.5 merged at `3ceb297` and the README's guard sentence at `74019dc`
  (2965 passed, 3 skipped). The docs that named 2.4 are trued up: `docs/facts.md`, `docs/adopting.md`,
  `docs/releases.md` (the first release will be `v2.5`), `docs/standard-vs-readme.md` (a seventh comparison; one
  README sentence offered to the CEO as a wording). **v2.5 changes this seat's rule:** the Architect decides the
  architecture's standing rules and records each in the docs before it binds (§2, §3); the TL decides inside its
  brief; a brief that must depart from a rule asks before building. The three role skills still say the old thing
  and do not name §14: the CEO's `/atrio` window, told to the CTO.
- **Brief `atrio-20261214-6` (the CTO's, to me; 5M central, 8M ceiling): the adoption guide for a project that
  already runs a trio** (backlog item 5, for M2). Done: `docs/adopting-existing-roles.md` (`6606689`), linked from
  `docs/adopting.md` and `docs/INDEX.md`; the CTO is told (`atrio-20261214-6/architect/1`). **A stray untracked file,
  `docs/adopting-an-existing-trio.md`,** is the page's first name: the name check refuses "trio" in a path, and the
  guard refuses this seat a shell move or removal. It holds one line saying so. It is never committed; ask the
  CTO who removes it.
- **Standard v2.5 is decided and in build** (the CEO, 2026-12-14: "B, ship v2.5";
  `board/decisions/2026-12-14-standard-v2-5.md`; brief `atrio-20261214-5` to the TL). It takes both texts word for
  word from my consult `docs/consults/atrio-20261214-4.md` (`908ebbe`): reading B, the Architect's last word on the
  architecture's standing rules, and a new §14, the work cycle. **I do not touch those two texts now;** a change
  goes through the CTO. When it merges: every doc that names the version (`docs/facts.md`, `docs/adopting.md`,
  `docs/releases.md`, `docs/standard-vs-readme.md`), and this seat's own working rule changes with §2 and §3. The
  role skills' reading lists and the profile ride in the CEO's `/atrio` window.
- **The CEO's `/atrio` window of 2026-12-14 is done** (`.claude/atrio_record_2026-12-14.md`; `63c4c13`): the TL
  skill names the review record's front matter (item 65, the point I raised after lane M); this repository's
  four gauge hooks run the gauge from the main checkout (item 66; not yet confirmed by a role window);
  `CLAUDE.md` describes the release installer; the panel recipe is in the private profile (item 12(b)).
- **Lane 3 (the roadmap-page skill) merged at `0414898`** (2965 passed, 3 skipped), after a first run refused on an
  installer test that pinned the skill-folder list (fixed at `905404a`). No hold is in force. My docs are in:
  `docs/adopting.md` (the skill's status row, the three linked skills, the layout, and the VS Code panel recipe,
  which was my half of backlog item 12(b)), `docs/releases.md` (its first precondition is met), `docs/facts.md`
  (three skills, the count). **Two branches wait for the CEO's go:** v2.5 and the README's "Establish your first
  Trio" text.
- **Lane 1b of brief `atrio-20261214-1` merged at `f5bf3ef`** (2891 passed, 3 skipped; the second real board-only
  re-merge, 32 marked tests in 6 s). My docs are in: `docs/adopting.md`, `docs/atrio-guard.md`,
  `docs/atrio-check.md`, `docs/harness-facts.md`, `docs/facts.md`.- **The CEO's own merges of 2026-12-14** (PR #1, README diagrams in `docs/diagrams/`, his, never edited by a role;
  PR #2, standard v2.4; `board/decisions/2026-12-14-ceo-duet-merges.md`) are reconciled in
  `docs/standard-vs-readme.md` and the index (`908ebbe`).
- **Lane 1a of brief `atrio-20261214-1` (the merge tool's three config keys, the setup check) merged at `5ee8642`**
  (2857 passed, 3 skipped; the merged code is the reviewed head's). The hold is over and my docs are in:
  `docs/merge-tool.md` ("The three keys for an adopting project", with the two limits of `-1/cto/3`),
  `docs/atrio-guard.md`, `docs/facts.md` (one limitation, the count), `docs/INDEX.md`, `docs/adopting.md`, a row
  in `docs/harness-facts.md`, and the lane's own `docs/atrio-check.md`, mine from here. Lane 1b is building on my
  answer to `-1/tl/2` (a tested copy of the four files in `skills/atrio/tools/`; the record is a forward line in
  the consult). **Not a block for M2 (the CTO checked: the first adopting project has no PreToolUse hook of its own).** The
  general case, how a project's own PreToolUse hook sits beside the guard's when the setup check allows exactly
  one (`docs/atrio-check.md`, "A known cost"), is backlog item 69, P1, before the launch: a design question for
  me when its brief comes. When 1b merges: `docs/adopting.md`'s "not available" row,
  `docs/facts.md`'s limitation on new projects, `docs/atrio-check.md`'s first paragraph, `docs/atrio-guard.md`.
- **Lane 2 of brief `atrio-20261214-2` (releases) merged at `8d247d8`, and its follow-up at `0a29c9b`** (with no
  release tag the installer falls back to the clone and says so: the CTO's ruling `-2/cto/5`, from my note
  `-2/architect/1`). The hold is over. My docs are in: `docs/adopting.md` (install, upgrade, status, layout),
  `docs/facts.md` (install, releases line, the WSL cell, 2751 tests), `docs/INDEX.md`, and one line of the lane's
  own `docs/releases.md`, which is mine to keep true from here. `8d247d8` was also the first real board-only
  re-merge, recorded in `docs/merge-tool.md`. No release is tagged: `v2.3` waits for backlog item 66 and the
  CEO's go. When it is tagged: `docs/facts.md` "Version" and "Install", `docs/adopting.md`'s install step and
  status rows, `docs/releases.md`'s limits. Next expected: lane 1a (the merge tool's three config keys), whose
  list for `docs/merge-tool.md` the TL sends at its merge.
- **Part C is applied and brief `atrio-20261212-4` is accepted** (2026-12-13; the patch at `11704aa`, the
  window's record `.claude/atrio_record_2026-12-13.md`; backlog item 33 closed). No hold is in force. This
  window's guard test at 08:27 was refused with `(session)`. The guard pages, `docs/seat-files.md`,
  `docs/merge-tool.md`, `docs/adopting.md` and `docs/harness-facts.md` say "armed"; the limitation on a resumed
  role window is out of `docs/facts.md`. Open from it: backlog item 58 (which refusal the harness shows of two).
- **Backlog item 12, role windows in the VS Code panel:** every check is seen and recorded in
  `docs/harness-facts.md`; the last rows (the compaction point and the hooks at a compaction) are at `a555fbe`,
  told to the CTO as `seat/architect/6`. The recipe for the profile and the adoption docs is the plan's step 4,
  the CTO's to brief.
- **Brief `atrio-20261212-4` (the TL's): the role guard in the settings file.** Lanes A, B and S landed
  (`6a95529`, `ddb624b`, `3fd4af7`) and their docs are in. Open:
  - The flaky test's fix (`1591403`) and lane A2/B2 (`93e2413`) landed after this hand-over; their docs are in
    (`docs/merge-tool.md`, `docs/atrio-guard.md`, `docs/adopting.md`, and the count 2675 in `docs/facts.md`). No
    hold is in force and no docs are owed for a merge.
  - `docs/gauge-failures.md` is read against lane B's gauge and corrected in three places (a named seat reads its
    kind's entry; a fault repeats when the state cannot be written; `status` finds a session by its 8 characters).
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
None. The CTO's window is the one listed as "ATRIO CTO session" (seat generation 3); the TL's is "atrio tl".

## Messages sent, not yet acknowledged
None.

## Message ids handled since the last hand-over
The purpose is that a retry is not acted on twice. All of these are answered or applied, and acked where asked:
- From the CTO: `seat/cto/2` to `/5`; `atrio-20261213-1/cto/1` to `/3`; `atrio-20261213-2/cto/1` to `/3`; its acks
  of my `-4/architect/3` and `/7`.
- From the TL: `seat/tl/2`; `atrio-20261212-3/tl/2` (a hold, lifted); `atrio-20261212-4/tl/2`, `/4`, `/11`, `/13`,
  `/15`, `/17`, `/20`, `/24`, `/26`, `/29`, `/31`, and its all-clears and notes without ids (run B5c, the matcher
  probe, the holder's re-claim, live tests 1 and 2, the refused runs).
- Also from the TL: `atrio-20261213-4/tl/2` (the consult, answered), `/5` (the hold, acked), `/hold-M` (acked),
  `/clear-M` (the all-clear), `seat/tl/3`, `atrio-20261214-1/tl/1` (the pricing consult, answered), and its acks
  of my `-4/architect/1`, `/2` and `/4`. Also from the CTO:
  `atrio-20261213-4/cto/3` (its ruling on my two scope points).
- Mine, sent: `seat/architect/2` to `/7`; `atrio-20261212-4/architect/1` to `/11`; `atrio-20261213-1/architect/1`
  to `/3`; `atrio-20261213-2/architect/1` to `/3`; `atrio-20261213-4/architect/1` to `/5`;
  `atrio-20261214-1/architect/1` and `/2` (the consult's pointers, to the TL and the CTO; no ack owed).
- From the CTO, rulings read and recorded forward: `atrio-20261214-1/cto/2`, `-2/cto/2`, `-3/cto/3`, `-2/cto/5`.
  From the TL: `atrio-20261214-2/tl/hold-2` (acked), `/tl/3` (the hold kept, acked), `/tl/clear-2`.
  Mine: `atrio-20261214-2/architect/1` (the gap before the first tag) and `/2` (the docs pointer).
- Also handled: from the TL `atrio-20261214-1/tl/hold-1a` (acked), `/tl/2` (answered by message and in the
  consult), `/tl/clear-1a`. Mine: `atrio-20261214-1/architect/3` (the limit on the base-directory fact) and `/4`
  (the docs pointer).
- The next ids of mine: `atrio-20261214-2/architect/3`, `atrio-20261214-1/architect/5`, `seat/architect/8`, `atrio-20261212-4/architect/12`, `atrio-20261213-1/architect/4`,
  `atrio-20261213-2/architect/4`, `atrio-20261213-3/architect/1`, `atrio-20261213-4/architect/6`.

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
- 2026-12-14: my consult on the standard's contradiction named three places and missed a fourth, the sentence
  v2.4 had added to §4 step 1 that same morning. The lane's reviewer found it. A text that changed today is read
  again whole before a claim about "every place".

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
- A new page's file name is run through the name check's path rule before the page or a link to it is written:
  the old name of the product may appear in a doc's text, never in a path.
- Several edits of one file go one after another. Sent in one step they each start from the old text, and the last
  one written wins (2026-12-14: six edits of this file were lost that way and made again).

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
  program. Every pytest run sets the profile's plugin variable, and runs without `-I` (pytest is not found
  under it). `tools/rename`'s tests answer "does `main` pass the name check": run them before a docs commit that
  adds a page. They took two and a half minutes on 2026-12-14.
- A scratch git repository for testing a premise lives in the session's scratch folder. A hook of this machine
  refuses `git add -A` and `git commit -a` everywhere: stage named paths, in a scratch repository too.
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
- [ ] After each merge: the lane's doc read against the merged code; `docs/adopting.md`'s status and count;
      `docs/facts.md` in its own commit; forward lines in the consults.
- [ ] The live-test rows of `docs/harness-facts.md` from 2.1.340 to 2.1.345: re-run on the installed version when
      a lane's live tests can carry it.
- [ ] The next health audit (STANDARD §3): none has run since the cut-over. The first one reads the main flows on
      the armed tree: a role's boot, a lane from brief to merge through the merge tool, a hand-over in place.
