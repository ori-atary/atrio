# Architect state

Written only by the Architect, rewritten in place at each hand-over (STANDARD §8); history is in git. This file is public:
name a file outside the repository by a placeholder, never a machine path.

**Last event covered: 2026-12-14, late evening: booted again in place after the compaction (check-in
`seat/architect/9`), and two consults of the CTO answered, `atrio-20261214-10` and `-12`.** Everything of mine
is pushed and no hold is in force. `main` stands at 2965 tests passing (`8a46457`); standard v2.5 is merged; no
release is tagged, and the first will be v2.6. Brief `-8` is granted and building. This window runs in the VS Code panel (seat generation 2, Claude Code 2.1.346).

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
- **The architecture's standing rules are in `docs/architecture.md`,** each with its record: among them that
  `README.md` and `docs/diagrams/` are the CEO's, that a page in `docs/` is never renamed or moved by a role (the
  website links them; a new page is not a move), the casing rule, and the fixed headings of `docs/facts.md`.
  Each change of `docs/facts.md` is one commit of that page alone, and the CTO is told the commit. The CEO merges
  his own pull requests; reconcile from `git log` after each.
- **The CEO's key rule** (2026-12-14, `board/decisions/2026-12-14-grant-atrio-20261214-1-to-3.md`; now §14 rule
  6): build the items the milestone needs; no side quest, no polish of nuances; keep improving the estimates.
  Weigh each piece of advice against milestone M2, the first adoption, first.
- The CEO's decisions of 2026-12-13 (`board/decisions/2026-12-13-ci-standard-copy-credential-and-percent.md`):
  `.github/**` CEO-gated; a runner credential after the suite is green on three systems; the context line in
  percent, with a floor of 400,000 tokens per role window.
- Supported platforms today: Windows 11 only, as `docs/facts.md` says.

## Work in flight (agent task ids, brief ids)
No sub-agent of mine is running. No hold is in force.
- **The CTO's consult `atrio-20261214-10`, brief-building in the CTO's role, is ANSWERED:**
  `docs/consults/atrio-20261214-10.md` (brief `board/briefs/atrio-20261214-10.md`; the CEO's demand,
  `board/decisions/2026-12-14-brief-building-for-the-release.md`; the first tag stays held for it). Acked as
  `-10/architect/1` with 5M tokens central, 7.5M buffered; the pointer is `-10/architect/2`. Its answer: the
  proposal holds with two changes. One is the CEO's to decide: the build parts of a full brief (method,
  architecture, contracts between lanes, testing, phases) are the TL's by v2.5, so the full brief is two halves,
  the CTO's file and the TL's lane file. The other: the full form for high-assurance and multi-lane work, not for
  every standard brief. It gives the text for §4 step 1 (v2.6), both templates, and what `atrio_check.py --brief`
  can test. **The CEO said yes to all three** (the decision file's forward line, 23:36), and the first release
  is now v2.6. **The other project the CEO's note came from is never named or described.**
- **The CTO's consult `atrio-20261214-12`, a protocol at every handoff, is ANSWERED:**
  `docs/consults/atrio-20261214-12.md` (brief `board/briefs/atrio-20261214-12.md`). Acked as `-12/architect/1`
  with 6M tokens central, 9M buffered; the pointer is `-12/architect/2`. Its answer: thirteen handoffs, five with
  a form only by habit (the consult's answer, a review record's body, the TL's report, the acceptance, a hold);
  no new kind of record; one shape for every answer; a new §15 of the standard with a table that points to each
  home; two new templates (`consult.md`, `review.md`); one check mode, `--record <file>`, in place of `--brief`;
  one build brief with brief-building after `-8`, about 57M central by my reckoning. **Waiting for:** the CTO's
  ruling and the CEO's word on §15. **When the build brief merges:** in `docs/architecture.md`, the rows for the
  records' forms in section 3 and three rules I named there as mine (a review's body is read by the setup check,
  never by the merge tool; one mode for a record's form; no template in a folder the merge tool reads); the
  pages that say the first release is v2.5; `docs/atrio-check.md`; `docs/adopting.md`.
- **The page of standing rules is DONE:** `docs/architecture.md` (`96f38d6`, corrected `485ddfe`), with its line
  in the index and in `docs/adopting.md`'s layout; pointer `atrio-20261214-9/architect/2` sent. Read again cold
  after the compaction against the standard and the code; three small corrections, in this commit. **The TL's
  template for brief `-8` takes its five headings word for word** (`c4294bd`): tell the TL before changing one.
- **The CTO's consult `atrio-20261214-9` is answered:** `docs/consults/atrio-20261214-9.md` (`4b81257`); read
  again cold, and its spot checks hold. **Ruled by the CTO (`-9/cto/2`):** brief `-8`'s scope is its section 3,
  items 1 to 5, with section 5's answers (which also answer the TL's `-8/tl/1`); the three habits go to the CEO
  with the CTO's recommendation. Later answers go in as forward lines. **When brief `-8` merges:**
  `docs/adopting.md`, `docs/adopting-existing-roles.md`, `docs/atrio-check.md`, the index.
- **Brief `-8` is building.** Its cap check (`origin/issue/atrio-20261214-8-caps`, read at `06734cc`) failed a
  second review on a print that cannot encode a name. My advice to the TL and the CTO (`-8/architect/1`, on
  `-8/tl/5`): a third round, with a write helper that uses `backslashreplace`, not `sys.stdout.reconfigure`. The
  same fault on `main` is finding A14 (`docs/architect-findings.md`), pointed to the CTO for ranking.
- **Brief `atrio-20261215-1` (the guard refuses the machine's forbidden command forms; high-assurance, lane G2,
  granted 25M central):** my note before it builds is `docs/consults/atrio-20261215-1-architect-1.md`, offered
  as `atrio-20261215-1/architect/1`, not asked. Five points: a second reader of the profile's values block, in
  `tools/atrio_paths.py`; a malformed entry refuses every shell call and names the way back; the entry is an off
  switch its subjects can write (a named limit); match the parsed command, and the variable form; what stays
  uncovered. **When G2 merges:** the interface row and the guard's first file outside the project in
  `docs/architecture.md`; `docs/atrio-guard.md` ("Locked out"), `docs/gauge-failures.md`, `docs/facts.md`.
- **From the CTO's check-in (generation 3, same session; record `5efe910`):** brief `-11` is granted 67M central,
  100M ceiling, about 2M of it for my wording of the three habits inside "Handoffs" (the TL will ask). **The
  README replacement is brief `atrio-20261215-2`** (`0ca2835`): the TL runs its fact check with a reviewer, and I
  am not needed unless the TL asks. When it merges, read it against `docs/facts.md` and
  `docs/standard-vs-readme.md` and true up my pages; the README is the CEO's, and I edit nothing there.
- **The CTO's rulings on my note for the guard brief:** the writable off switch is named as a limit, and closing
  it stays out of scope. **An unasked note is welcome when a brief names the Architect for the challenge.**
- **Everything else of 2026-12-14 is merged and its docs are in** (the run lock, releases, the three config keys
  and the setup check, `/atrio` arming the guard, the roadmap-page skill, v2.5, the adoption guide
  `docs/adopting-existing-roles.md`). The lane-written pages `docs/facts.md` and `docs/harness-facts.md` are mine
  to keep true.
- **A stray untracked file, `docs/adopting-an-existing-trio.md`,** is that guide's first name. The name check
  refuses the old product name in a path, and the guard refuses this seat a shell move or removal. It holds one
  line saying so and is never committed. **Leave it where it is** (the CTO): the next `/atrio` window removes it.
- **No release is tagged.** The first will be `v2.6` (brief `-8`, `cto/4`; `skills/atrio/RELEASE.md` names it at
  the merge of the last of the three: brief `-8`, brief-building, the handoffs). Its precondition here, the gauge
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
None. The CTO acked `atrio-20261214-12/architect/2` and took the answer whole: **brief `atrio-20261214-11`
builds the handoffs with brief-building and the three habits, after brief `-8`,** naming the two consults at
`4dca14f` and `8c91dae`. **Expect from the TL:** a question on the wording of the three habits inside the new
"Handoffs" section; consult `-10`, section 2, has their text and homes (§13 rule 3, §8, §4 step 6).

## Message ids handled since the last hand-over
The purpose is that a retry is not acted on twice. All of these are answered or applied, and acked where asked:
- From the CTO: `seat/cto/2` to `/5`; every `cto/` message of the briefs of 2026-12-13;
  `atrio-20261214-1/cto/2`, `/3`; `-2/cto/2`, `/5`; `-3/cto/3`; `-4/cto/1`; `-5/cto/2`; `-6/cto/1`, `/2`;
  `-9/cto/1`, `/2`; `-10/cto/1`; `-12/cto/1` (both acked and answered).
- From the TL: `seat/tl/2`, `/3`; every `tl/` message of the briefs of 2026-12-12 and 2026-12-13;
  `atrio-20261214-1/tl/1`, `/2` and its holds and clears; every hold and clear of `-2`, `-3` and `-5`;
  `-8/tl/1`, `/2`, `/5` (answered as `-8/architect/1`; `/2` pointed the CTO to finding A14; the next is
  `-8/architect/3`). The TL came back from a compaction in place (same session); its last-round review of the
  cap check runs at `93324313`, and **a hold before the merge will follow if it passes: on the hold, no commit
  and no push until the all-clear.**
- Mine, sent: `seat/architect/2` to `/9`; `atrio-20261214-1/architect/1` to `/5`; `-2/architect/1` to `/3`;
  `-3/architect/1`; `-4/architect/1`, `/2`; `-6/architect/1`; `-9/architect/1`, `/2`; `-10/architect/1`, `/2`;
  `-12/architect/1`, `/2`.
- The next ids of mine: `seat/architect/10`, `atrio-20261214-12/architect/3`, `-10/architect/3`, `-9/architect/3`.

## Messages drafted, not sent

## Files outside the repo
None that a fresh session needs.

## Honest misses
- Before 2026-12-13: false premises about git in two consults; two sentences in a status page with nothing read
  behind them. Each is corrected forward in its file.
- 2026-12-13: my seat-file contract was checked from one side's test of "valid" only; a reviewer caught it.
- 2026-12-13: I sent a pointer that said "pushed" in the same step as a commit that had failed on a git lock.
- 2026-12-13: my own count of a consult's tokens (7M) was a quarter under the measured 9.4M.
- 2026-12-14: my consult on the standard's contradiction named three places and missed a fourth, the sentence
  v2.4 had added to §4 step 1 that same morning. The lane's reviewer found it.
- 2026-12-14: I named a new page with the product's old name in its path, and found it only at the name check.
- 2026-12-14: the name check on the rules page printed a violation, and my command went on to commit and push;
  `main` failed that check for about a minute, until `485ddfe`.
- 2026-12-15: I pointed the CTO to finding A14 before it was written in the findings file; written minutes after.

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
- A check stops the commit by its exit code, in the same command chain, never by my reading of what it printed.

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
