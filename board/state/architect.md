# Architect state

Written only by the Architect, rewritten in place at each hand-over (STANDARD §8); history is in git. This file is public:
name a file outside the repository by a placeholder, never a machine path.

**Last event covered: 2026-12-17, an in-place re-boot after compaction (same session, generation 3); the CEO's
ruling on consult `atrio-20261216-1` read; the TL's merge hold for G2 acked.** Before it: 2026-12-16, a new window
(seat generation 3) after the CEO's `/atrio` window of that day.
That window (`.claude/atrio_record_2026-12-16.md`, `aa5c495`) moved this machine's skills link to release `v2.6`,
classed `README.md` and `docs/vision.md` CEO-gated (item 75), added §14 and §15 to the role skills (item 76) and
left me its findings 2, 3 and 5: done in this window's docs commit. The CTO (generation 4) and the TL (generation 3)
are in new windows too. Next: consult `atrio-20261216-1` (backlog item 89, P0).

## Decisions and where each is recorded
- **The standard is v2.6** (since 2026-12-15; `board/decisions/2026-12-14-standard-v2-5.md`,
  `2026-12-14-brief-building-for-the-release.md`). For this seat: I decide the architecture's standing rules and
  record each in the docs before it binds (§2, §3), never a merge gate; a consult's answer has fixed parts, from
  `skills/atrio/templates/consult.md` (§3, §15); run `atrio_check.py --record` on a consult before pointing to it,
  its title's id written with dashes (§15 rule 4); this file kept current at every wait (§8); the TL's lane file
  names the docs each merge made untrue (§4 step 5). The role skill now names §14 and §15 (item 76, `aa5c495`).
- **The standing rules are in `docs/architecture.md`,** each with its record. Rule 10: `README.md`,
  `docs/vision.md` and `docs/diagrams/` are the CEO's; the first two are CEO-gated in `.claude/atrio.json` since
  2026-12-16, the diagrams are policy only.
- Findings: `docs/architect-findings.md`. Consults: `docs/consults/`, dated forward lines, never rewritten. The
  map: `docs/INDEX.md`.
- **The CEO's key rule** (§14 rule 6): build what the milestone needs; no side quest. **The CEO is on a small
  credit: go lean.** The CTO welcomes an unasked note when a brief names the Architect for the challenge.

## Work in flight (agent task ids, brief ids)
No sub-agent of mine is running.
- **Consult `atrio-20261217-2`** (`board/briefs/atrio-20261217-2.md`, `14ef962`; `-17-2/cto/1`): the design of the
  ATRIO benchmarks (item 42, P1), on the CEO's plan (private copy: `private/requests/2026-12-16-benchmark-plan.md`,
  read whole). My estimate 13M central, 19.5M buffered: with the CEO, the CTO recommends yes. **Granted now: parts 2
  and 3, about 6.5M** (`-17-2/cto/2`, `38cc4a6`). Eight read-only agents ran (about 0.65M of their own). **DRAFT at
  `docs/consults/atrio-20261217-2.md`:** parts 2 and 3 written. Next: on the CEO's forward line in the brief, parts
  1, 4 to 7, the answer, who decides, not answered; then `--record` and a pointer.
- **Consult `atrio-20261216-1`** (`board/briefs/atrio-20261216-1.md`, `0b85b67`; message `-16-1/cto/1`): the
  design of how ATRIO starts in a project, from the CEO's request (private copy: the installation folder's
  `private/requests/2026-12-16-request-atrio-start.md`, read it whole first). Seven parts; the answer goes to
  `docs/consults/atrio-20261216-1.md`. **Granted: 20M central, 30M ceiling, part 4 included** (`-16-1/cto/3`,
  `board/decisions/2026-12-16-grant-consult-atrio-20261216-1.md`). **ANSWERED at `e48129b`**, `--record` passes,
  the CTO pointed to it (`-16-1/architect/5`). Part 7 is the TL's (`board/briefs/atrio-20261216-1/lanes.md`,
  `8fca458`): build about 89M central / 133.5M buffered, evidence runs about 12M more. Six changes to the request's
  defaults. **The CEO said "yes, yes"** (`board/decisions/2026-12-16-charter-design-and-grant-v2-7.md`): changes
  1, 3 and 4 accepted; v2.7 granted 90M central, 135M ceiling; brief `atrio-20261216-2` is with the TL (lanes T,
  then S and K, then drills 1 and 4). The consult's forward line records it (2026-12-17). **Next for me:** at
  v2.7's merges, `docs/adopting.md`, `docs/adopting-existing-roles.md`,
  `docs/facts.md` (no time or quality claim until runs are measured), about 3M central by my estimate.
- **Held, on the CTO's word (`-11/architect/4`):** the v2.6 pass of `docs/standard-vs-readme.md` waits for v2.6.1.
  Both adoption pages follow the record of the CEO's first `/atrio` in an adopting project (not the window of
  2026-12-16, which changed this repository only).
- **Brief `atrio-20261215-1`, lane G2** (the guard refuses the machine's forbidden command forms; item 74), at
  `5d3d2da`, PASS-WITH-MINORS; its merge was refused by the text rule until the CEO added five characters
  (`9d308f0`, `9f895cd`); it retries after brief `-17-1` (a test fix). My note: `docs/consults/atrio-20261215-1-architect-1.md`. When G2
  merges: the interface row in `docs/architecture.md` (the values block gains the guard as a reader, its first file
  outside the project); `docs/atrio-guard.md` ("Locked out"); `docs/gauge-failures.md`; `docs/facts.md`.
- **The step-5 check of "This machine"** (`docs/releases.md`): a new window running `/atrio` from the release, the
  CEO's next `/atrio`. When it has run: that section, `docs/adopting.md`'s releases row, `docs/facts.md` if needed.
- **Milestone M2, the first adoption** (after item 89 and v2.7): the status rows of `docs/adopting.md`, two
  limitation lines of `docs/facts.md`, the guard page's opening, the guide corrected by what the road showed.
- **Later consults, each when its brief comes:** item 69 (a project's own PreToolUse hook beside the guard's); item
  55 (the floor of a role window); the larger revision `docs/consults/atrio-20261212-2.md`.
- **Lane T of brief `atrio-20261213-4` (a shorter suite) has not run;** at its merge, `docs/merge-tool.md` and A11.
- **Named and unprobed, in my docs:** no full suite run with a poisoned board file; the release install has run on
  Windows only; whether a skill reached through the personal skills link is told its own folder.
- **A merge run holds docs and code pushes** (finding A11): on the TL's hold, no commit and no push until its
  all-clear.
- Open findings with the CTO: A13 (case on macOS), A15 (a worker's board file on its branch); my item 86.

## Messages received, not yet handled
None. The CTO window is "ATRIO CTO session" (generation 4); the TL's is "Atrio team lead orchestration"
(generation 3).

## Messages sent, not yet acknowledged
None (the CEO took `-15-1/architect/2`'s view, `9d308f0`).

## Message ids handled since the last hand-over
- From the CTO: everything up to the last hand-over; `atrio-20261216-1/cto/1`, `/cto/2`, `/cto/3` (each acked:
  `-16-1/architect/1` to `/3`); `seat/cto/10`.
- From the TL: everything up to the last hand-over; `seat/tl/3`; `atrio-20261216-1/tl/1` (acked);
  `atrio-20261215-1/tl/hold-merge` (acked) and `/tl/clear-hold` (G2 not merged; no G2 docs yet).
- From the CTO, after the answer: `atrio-20261217-2/cto/1` and `/cto/2` (acked plainly). `atrio-20261216-1/cto/4` (read whole; changes 1, 3, 4 and the grant with the CEO; backlog at `728fe52`; no action until his forward line). The CTO's reply to `seat/architect/11`: `/cto/5` is its next unused id, never sent.
- Next ids of mine: `seat/architect/12`; `atrio-20261216-1/architect/6`; `atrio-20261215-1/architect/3`;
  `atrio-20261214-8/architect/3`; `atrio-20261217-2/architect/1`.

## Messages drafted, not sent

## Files outside the repo
- The scratch folder also holds `bench-notes.md`, the research notes for `-17-2` (the draft holds them all).
- The session's scratch folder holds `doccheck.py`, the check before a commit (below). Rebuilt from that
  description if lost.

## Honest misses
- 2026-12-16: I wrote `README.md` and `docs/vision.md` into `docs/path-classes.md` as CEO-gated without asking what
  else reads the class; the merge tool's text rule does, and the first merge after found it (`ce79e05`).
- Before 2026-12-15: false premises about git in two consults; a contract checked from one side; a pointer sent
  before its commit; a token count a quarter under the measured one; a page named with the old product name; a
  check that printed a violation while my command pushed; a finding pointed to before it was written.

## Lessons
- Before calling a path rule safe, ask what a merge writes on disk, not what the name says.
- A premise about git goes into a scratch repository before it goes into advice.
- A docs agent's quotes are not byte-exact: cite the page and the section, and paraphrase.
- A lane's doc can say less than its code as well as more: test the limits it names, not only its rules.
- A contract between a writer and a reader is checked from each side's own test of "valid".
- A pointer goes out after the push is seen on the remote, and a finding's pointer after the finding is written.
- A statement about "never" or "every place" carries its time of reading.
- Token use is the CTO's to measure. Estimate from the window's present size; say "not measured" of the rest.
- A record's list of untrue lines is a start, not the scope: grep for the same claim across the docs.
- A new page's file name goes through the name check's path rule before the page or a link to it is written.
- Several edits of one file go one after another; sent in one step, the last one written wins.
- A guard's refusal is not worked around by another command that does the same thing: say what was refused, ask.
  This seat spawns only read-only types (Explore, Plan, claude-code-guide, web-fetch); research goes to web-fetch
  agents with the source URLs in the brief.
- A request's reference is read at its source before advice rests on it: grill-me's rhythm had changed.
- A check stops the commit by its exit code, in the same command chain, never by my reading of what it printed.
- Before acking a hold, look at what the checkout holds unpushed, another role's commit included, and say it.

## Local procedures
- `docs/INDEX.md` is the map of my docs: read it at boot; add a line in the commit that adds a page, a finding or
  a consult; keep the "stands" columns current.
- STANDARD §13: a finding goes into `docs/architect-findings.md`, then a pointer to the CTO. A consequential
  message carries `<brief-id>/architect/<n>`, five lines or fewer; the file is written and pushed first.
- The guards: a shell command holding Claude Code's lowercase program name as a word is refused (paths pass); a
  file-tool write outside `docs/**` and this file is refused; file tools want a full drive path; a shell move or
  removal in `docs/` is refused.
- **Line endings:** the checkout's files are CRLF; the Write tool leaves LF. A file must be uniform.
- **The check before every commit of mine,** one chain that stops on its exit code: `doccheck.py` in the scratch
  folder, run from the root with the profile's interpreter and `-I`. It loads `tools/rename/rename_lib.py`,
  skips what the repository's check skips, runs `path_violations` and `text_violations`, and fails on mixed line
  endings. For a new page, also check that every cited file exists. A change to `docs/architecture.md` also runs
  `skills/atrio/test_atrio_templates.py` (it holds the five numbered headings).
- Python runs only through the installation profile's interpreter, with `-I` and `-c` or a script path, input from
  the null device, never `-` as its program. Every pytest run sets the profile's plugin variable.
- The cap check: that interpreter, `-I tools/atrio_check.py --caps`, from the root. This file's cap: about 150.
- The shared checkout: fetch before a push; `git commit -- <paths>` for my paths only; never stash another role's
  work; a commit that fails on a git lock is tried again.
- Docs agents: `claude-code-guide` for the Claude Code docs, `web-fetch` for other pages; each brief carries the
  machine rules. The gauge's `status` gives this window's context reading.

## Checklist
- [x] Boot of 2026-12-16: guard refused with `(session)` on a `.claude/` path; seat file names this session.
- [ ] After each merge: the lane's doc read against the merged code; `docs/adopting.md`'s status and count;
      `docs/facts.md` in its own commit; forward lines in the consults.
- [ ] After each pull request the CEO merges himself: read its diff, run the `real_checkout` tests, true up the docs.
- [ ] The live-test rows of `docs/harness-facts.md` from 2.1.340 to 2.1.345: re-run on the installed version when
      a lane's live tests can carry it.
- [ ] The next health audit (STANDARD §3): none has run since the cut-over. It also checks that the standing rules
      are written down in `docs/architecture.md` as rules.
