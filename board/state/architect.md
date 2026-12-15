# Architect state

Written only by the Architect, rewritten in place at each hand-over (STANDARD §8); history is in git. This file is public:
name a file outside the repository by a placeholder, never a machine path.

**Last event covered: 2026-12-15: the CEO's new README is merged** (`2ebd654`, brief `atrio-20261215-2`; 3009
passed), after both lanes of brief `-8` (`a289abd`, `205d6db`); **then lane R of brief `-11`, `--record`**
(`f67dd8c`; 3076 passed), with its docs done. The TL's hold is lifted (`atrio-20261214-11/tl/clear-K`); no hold
is in force. This window runs in the VS Code panel (seat generation 2,
Claude Code 2.1.346); it booted again in place on 2026-12-14 (`seat/architect/9`). No release is tagged; the
first will be v2.6.

## Decisions and where each is recorded
- **The standard is v2.5** (`board/decisions/2026-12-14-standard-v2-5.md`). For this seat: §2 and §3, the
  Architect decides the architecture's standing rules and records each in the docs before it binds; the TL decides
  how a brief is built inside them; a change that moves scope, cost or order goes to the CTO first; a new design
  is the CEO's; never a merge gate. §4 step 1: the CTO may consult this seat before a brief. §13 and §14 bind it.
- **v2.6 is decided and not built** (`board/decisions/2026-12-14-brief-building-for-the-release.md`, the CEO's
  "yes to all"): brief-building in two halves, the full form by the size of the work, three habits as rules, and
  a protocol at every handoff. Brief `atrio-20261214-11` builds it after brief `-8`, from my consults
  `docs/consults/atrio-20261214-10.md` (`4dca14f`) and `-12` (`8c91dae`).
- **The standing rules are in `docs/architecture.md`,** each with its record: `README.md`, `docs/vision.md` (the
  long README, the vision to read at boot beside the short one) and `docs/diagrams/` are the CEO's; a page in
  `docs/` is never renamed or moved by a role; the casing rule; the fixed headings of `docs/facts.md` (each change
  of that page is one commit alone, and the CTO is told).
- Findings: `docs/architect-findings.md`. Consults: `docs/consults/`, each with dated forward lines, never
  rewritten. Where each stands: `docs/INDEX.md`.
- **The CEO's key rule** (§14 rule 6): build what the milestone needs; no side quest. Weigh advice against M2,
  the first adoption, first.
- **The CTO, 2026-12-15:** an unasked note is welcome when a brief names the Architect for the challenge.

## Work in flight (agent task ids, brief ids)
No sub-agent of mine is running.
- **The docs brief `-8`'s merges made untrue are DONE** (`799dc3f`; `docs/facts.md` alone at `5b95a36`):
  `docs/adopting.md`, `docs/adopting-existing-roles.md`, `docs/architecture.md`, `docs/atrio-check.md`,
  `docs/releases.md` (the first release named `v2.6`), forward lines in consult `-9`. The CTO and the TL are told
  (`atrio-20261214-8/architect/3`). **The drill:** the reviewers drilled the board step in scratch projects; no
  live run of `/atrio` was made. The TL plans one capped live run after `-11`'s lane T: then correct both pages.
- **`docs/architecture.md`'s five numbered headings are held by a test** (`skills/atrio/test_atrio_templates.py`,
  against the template every project gets). Before pushing a change to that page, run that test file.
- **Brief `atrio-20261214-11` (v2.6; granted 67M central, 100M ceiling, about 2M of it mine; lanes S, T, R; the
  CEO is away overnight with autonomy, `-11/cto/3`):** the three habits' text is my consult
  `docs/consults/atrio-20261214-11-tl-1.md` (§13 rule 3, §8, §4 step 5, an eleventh row of the handoffs table).
  **Lane R is merged and its docs are done:** `docs/atrio-check.md` ("The record mode"), two rules and a row in
  `docs/architecture.md` section 3, a forward line in consult `-12`. **Lane S (the standard's text) and lane T
  (templates, `/atrio`'s wiring) are not merged.** After T: `docs/adopting-existing-roles.md` lines 8, 87 to 101
  and 105 to 107 (mode A's new step order, board-only adopters, the root page: the TL's list), `docs/adopting.md`,
  the rule "no template in a folder the merge tool reads", and the pages after the live drill. After S: every
  page that quotes v2.5. Under v2.6 a consult's title carries its id with dashes, not slashes.
- **Brief `atrio-20261215-1` (the guard refuses the machine's forbidden command forms; lane G2, high-assurance):**
  my note `docs/consults/atrio-20261215-1-architect-1.md`; the TL adopted its five points, and the CTO ruled the
  writable off switch a named limit. The limits come back in the TL's report. When G2 merges: the interface row
  (the values block gains the guard as a reader; the guard's first file outside the project) in
  `docs/architecture.md`; `docs/atrio-guard.md` ("Locked out"); `docs/gauge-failures.md`; `docs/facts.md`.
- **Brief `atrio-20261215-2`, the CEO's README replacement, is merged** (`2ebd654`): the old README is
  `docs/vision.md`, and the lane re-pointed five of my pages. Its first head carried a file under `board/`
  (finding A15, mine, with the CTO for ranking). Done after it: `docs/adopting.md` now holds the walkthrough the
  short README points to, and the rules page names `docs/vision.md` as the CEO's. The README's badge reads v2.5.
- A stray untracked `docs/adopting-an-existing-trio.md`: leave it (the CTO). `botentic_logo.jpg`: not mine.
- **The first tag will be `v2.6`,** named in `skills/atrio/RELEASE.md` at the merge of the last of the three
  (brief `-8`, brief-building, the handoffs). `docs/releases.md` asks for the role windows to be reopened before
  the skills link moves. When it is tagged: `docs/facts.md` "Version" and "Install", `docs/adopting.md`'s install
  step and status rows, `docs/releases.md`'s limits.
- **Milestone M2, the first adoption, is next.** Owed then: the status rows of `docs/adopting.md`, two limitation
  lines of `docs/facts.md`, the guard page's opening, the guide corrected by what the road showed.
- **Later consults, each when its brief comes:** backlog item 69 (a project's own PreToolUse hook beside the
  guard's); item 55 (the floor of a role window); the larger revision `docs/consults/atrio-20261212-2.md`.
- **Lane T of brief `atrio-20261213-4` (a shorter suite) has not run;** at its merge, `docs/merge-tool.md` and A11.
- **Named and unprobed, in my docs:** no full suite run with a poisoned board file; the release install has run
  on Windows only; whether a skill reached through the personal skills link is told its own folder.
- **A merge run needs docs and code pushes held** (finding A11): on the TL's hold, no commit and no push until its
  all-clear. Working-tree edits of docs are safe when the branch being merged does not touch them.

## Messages received, not yet handled
None. The CTO's window is listed as "ATRIO CTO session" (generation 3; it was handing over in place at 2026-12-15,
early); the TL's as "atrio tl" (generation 2).

## Messages sent, not yet acknowledged
None.

## Message ids handled since the last hand-over
So that a retry is not acted on twice. All are answered or applied, and acked where asked:
- From the CTO: every `cto/` message up to `atrio-20261214-9/cto/2`; `-10/cto/1`; `-12/cto/1`; its acks of my
  `-10/architect/2` and `-12/architect/2`; its rulings on my note for `atrio-20261215-1`.
- From the TL: every `tl/` message up to `atrio-20261214-8/tl/2`; `-8/tl/5`; `-8/tl/hold-W2` (acked; in force).
- Mine, sent: `seat/architect/2` to `/9`; `atrio-20261214-8/architect/1`, `/2`; `-9/architect/1`, `/2`;
  `-10/architect/1`, `/2`; `-12/architect/1`, `/2`; `atrio-20261215-1/architect/1`.
- The next ids of mine: `seat/architect/10`; `atrio-20261214-8/architect/3`; `-9/architect/3`; `-10/architect/3`;
  `-12/architect/3`; `atrio-20261215-1/architect/2`.

## Messages drafted, not sent

## Files outside the repo
None that a fresh session needs.

## Honest misses
- Before 2026-12-14: false premises about git in two consults; a seat-file contract checked from one side only;
  a pointer sent in the same step as a commit that failed; a token count a quarter under the measured one.
- 2026-12-14: a consult on the standard named three places and missed a fourth; a new page named with the
  product's old name; a name check that printed a violation while my command went on to push.
- 2026-12-15: I pointed the CTO to finding A14 before it was written in the findings file.

## Lessons
- Before calling a path rule safe, ask what a merge writes on disk, not what the name says.
- A premise about git goes into a scratch repository before it goes into advice.
- A docs agent's quotes are not byte-exact: cite the page and the section, and paraphrase.
- A lane's doc can say less than its code as well as more: test the limits it names, not only its rules.
- A contract between a writer and a reader is checked from each side's own test of "valid".
- A pointer goes out after the push is seen on the remote, and a finding's pointer after the finding is written.
- A statement about "never" or "every place" carries its time of reading.
- Token use is the CTO's to measure. Give an estimate in requests from the window's present size, and say "not
  measured" of the rest.
- A lane's page that describes a later lane's work as done is corrected at the merge.
- A new page's file name goes through the name check's path rule before the page or a link to it is written.
- Several edits of one file go one after another; sent in one step, the last one written wins.
- A guard's refusal is not worked around by another command that does the same thing: say what was refused, ask.
- A check stops the commit by its exit code, in the same command chain, never by my reading of what it printed.
- Before acking a hold, look at what the checkout holds unpushed, another role's commit included, and say it.

## Local procedures
- `docs/INDEX.md` is the map of my docs: read it at boot; add a line in the commit that adds a page, a finding or
  a consult; keep the "stands" columns current.
- STANDARD §13: a finding goes into `docs/architect-findings.md`, then a pointer to the CTO. A consequential
  message carries `<brief-id>/architect/<n>` and is five lines or fewer; the file is written and pushed first.
- The guards are armed: a shell command that holds the lowercase program name of Claude Code as a word is
  refused, even in a search pattern (paths that contain it pass); a file-tool write outside `docs/**` and this
  file is refused, and every file tool wants a full drive path; a shell move or removal in `docs/` is refused.
- **Line endings.** The checkout's files are CRLF; the Write tool leaves LF. A file must be uniform, one or the
  other: the check below says which.
- **The check before every commit of mine,** one command chain that stops on its exit code: a small script in the
  session's temporary folder that loads `tools/rename/rename_lib.py`, skips a path the repository's own check
  skips (`is_history`, `is_tool`), calls `text_violations` and `path_violations`, and counts CRLF and bare LF
  lines. For a new page, also that every cited file exists.
- Python runs only through the interpreter of the installation profile, with `-I` and `-c` or a script path, input
  from the null device, never `-` as its program. Every pytest run sets the profile's plugin variable.
- The cap check: that interpreter, `-I tools/atrio_check.py --caps`, from the root. This file's cap: about 150.
- A window compacted while idle comes back with no hand-over: this file is brought up to date whenever a piece of
  work ends and a wait begins.
- The shared checkout: fetch before a push; `git commit -- <paths>` for my paths only (a new file is added by its
  name first); never stash another role's work; a commit that fails on a git lock is tried again.
- Docs agents: `claude-code-guide` for the Claude Code docs, `web-fetch` for other pages; each brief carries the
  machine rules. The gauge's `status` gives this window's context reading; an estimate starts from it.

## Checklist
- [ ] After each merge: the lane's doc read against the merged code; `docs/adopting.md`'s status and count;
      `docs/facts.md` in its own commit; forward lines in the consults.
- [ ] After each pull request the CEO merges himself: read its diff, run the `real_checkout` tests, true up the docs.
- [ ] The live-test rows of `docs/harness-facts.md` from 2.1.340 to 2.1.345: re-run on the installed version when
      a lane's live tests can carry it.
- [ ] The next health audit (STANDARD §3): none has run since the cut-over. It also checks that the standing rules
      are written down in `docs/architecture.md` as rules.
