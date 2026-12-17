# Architect state

Written only by the Architect, rewritten in place at each hand-over (STANDARD §8); history is in git. This file is public:
name a file outside the repository by a placeholder, never a machine path.

**Last event covered: 2026-12-17, night: the TL's docs hold through S's and K's merges (my `81091ad` cost S a
run); K's adopting-page docs drafted off-tree. Before it: L1 to L4 passed, their record written.**
Generation 3, re-booted in place after its third compaction; the CTO is generation 4, the TL generation 3.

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
- **Consult `atrio-20261217-10`** (`/atrio`'s start-load audit, item 107): answered; threshold 10,000 estimated
  tokens, chars / 2.7. At that lane's merge (after K): `docs/adopting.md` gains the threshold and the count.
- **Consult `atrio-20261217-8`** (v2.7's docs and a manual; the CEO's release gate): **ANSWERED 2026-12-17**,
  pointer `-17-8/architect/2`; estimate 5M (acked `/architect/1`). The manual `docs/manual.md` after the last
  behaviour lane; the deep pages at each merge; a cold read and a walk-through; about 30M. Accepted (`/cto/2`); the
  docs line binds every release (`docs/releases.md` step 1). The CEO said yes to part 3 and the human read (`/cto/3`,
  `ed84adb`): README and vision wording with the manual, one go, floor 354k. Next: deep pages per merge, the manual.
- **Consult `atrio-20261217-7`** (a helper per role; item 100): answered, accepted; test passed (0.8M against
  about 6M). The CEO decided a helper per role in v2.7; my addendum (A1 to A5) accepted (`/cto/5`), guard lane
  `-16-2/cto/9`. Found: Explore holds the MCP connectors, unjudged. Next: A5's docs (about 2M) at that lane's merge.
- **Consult `atrio-20261217-6`** (context lines for any window, sub-agents, each role on its own clock; items 54,
  55): **ANSWERED 2026-12-17**, `--record` passes, pointer `-17-6/architect/1`. Granted inside the CTO's 20M
  envelope; my estimate 9M central. Shaped by the CEO's four directions (`/cto/2` to `/cto/5`, the brief's forward
  lines) and his decision to land it in v2.7 (`board/decisions/2026-12-17-compaction-rules-in-v2-7.md`, `/cto/6`).
  Lands in v2.7: S (standard §8, §5), a new gauge lane, K (`/compaction-roleopt` and `/atrio` text), T (state
  template); measures (~7.5M) and tests T1-T3 (~13M) first, T1 before the drain is written. **The CEO accepted all
  seven points** (`board/decisions/2026-12-17-compaction-rule-accepted.md`), in its forward lines. Since: M 14.6k, S 50k,
  floor 354k (my miss corrected); gauge lane after 2 FAILs: fixed gap 34,000, no learning (`/architect/5`, `5d4c844`).
  Next: at the merges, `docs/facts.md` (the floor), `gauge-failures.md`.
- **Consult `atrio-20261217-2`** (the benchmarks, item 42): answered at `f56ef36`; **the CEO accepted the design**
  (`board/decisions/2026-12-17-benchmark-design-accepted.md`); "no limit" inside a run, the equal ceiling a safety
  stop; probes P1 and P3 yes, P2 partly (`bb4a124`). Since: the epic is the CTO's, with a bench TL in its own
  repository (brief `-17-9`, `90d9ecb`), no Architect time in v2.7. A standard line on a second TL: after the gate.
- **Consult `atrio-20261216-1`** (how ATRIO starts; item 89): answered at `e48129b`; the CEO accepted changes 1, 3, 4
  and granted v2.7 (brief `atrio-20261216-2`). **Next for me:** at v2.7's merges, `docs/adopting.md`,
  `docs/adopting-existing-roles.md`, `docs/facts.md` (no time or quality claim until runs are measured), about 3M.
- **Held, on the CTO's word (`-11/architect/4`):** the v2.6 pass of `docs/standard-vs-readme.md` waited for v2.6.1,
  whose content (G2) is merged; it runs when the CTO says, or with v2.7's. Both adoption pages follow the record of
  the CEO's first `/atrio` in an adopting project.
- **v2.6.1 is released** (merge `20219d8`, tagged; my docs line `-15-1/cto/11`): G2's docs `edda342`, `69b69f8`;
  the release in `docs/facts.md` `c7ec94a` and `docs/adopting.md` `96cd355`. This machine's link is still `v2.6`.
- **The step-5 check of "This machine"** (`docs/releases.md`): a new window running `/atrio` from the release. When
  it has run: that section, `docs/adopting.md`'s releases row, `docs/facts.md` if needed.
- **Milestone M2, the first adoption** (after v2.7): the status rows of `docs/adopting.md`, two limitation lines of
  `docs/facts.md`, the guard page's opening, the guide corrected by what the road showed.
- **Later consults, each when its brief comes:** item 69 (a project's own PreToolUse hook beside the guard's); the
  larger revision `docs/consults/atrio-20261212-2.md`.
- **Lane T of `atrio-20261213-4`** (a shorter suite) has not run; at its merge, `docs/merge-tool.md`, A11.
- **Named and unprobed, in my docs:** no full suite run with a poisoned board file; the release install has run on
  Windows only; whether a skill reached through the personal skills link is told its own folder.
- **A merge run holds docs and code pushes** (finding A11): on the TL's hold, no commit and no push until its
  all-clear. Draft off-tree meanwhile (the scratch folder), never in the checkout.
- Open with the CTO: findings A13, A15; items 86, 92 (from my miss).

## Messages received, not yet handled
None. Windows: "ATRIO CTO session" (gen 4), "Atrio team lead orchestration" (gen 3).

## Messages sent, not yet acknowledged
- None open.
- **Docs hold** (the TL, about 1.5 h, through S and K): no docs commit or push. Drafted off-tree: K's adopting pages
  (scratch `k_210.py`, dry-run clean); S makes no docs line untrue beyond K's (vocabulary, I9 now real). Then item 107. Item 83's merge: the continuation limit and the smaller scanner gaps closed.
- **The CTO's `-17-2/cto/1`** (low; before the benchmark's gate 3, after v2.7's docs gate): one forward line on
  `-17-2`, what is frozen at gate 3 and what the pilot measures; the draft in `atrio-bench`, read-only (`d2d9162`).

## Message ids handled since the last hand-over
- From the CTO: `atrio-20261217-2/cto/1` to `/cto/3` and the "no limit" line; `atrio-20261217-6/cto/1` to `/cto/6`
  (each acked plainly); its in-place hand-over notice; its note (generation 4, after its re-boot) that the CEO
  accepted `-17-6`, no ack needed; `atrio-20261217-7/cto/1` to `/cto/4` (the consult, its acceptance, the addendum asked, the CEO's clarification); `/cto/5`; `-17-8/cto/1` to `/cto/3`; item 102 filed (`aa81890`).
- From the TL: `-15-1/tl/hold-merge`, `/tl/clear-hold`, `/tl/3`; `-17-1/tl/hold-merge`, `/tl/clear`;
  `-17-3/tl/rows`; `-16-2/tl/14`, the round-3 review's two items, the start-load ask; the stale `forbidden_commands` line (private profile, the CEO's); its re-boot check-in (nothing
  open after `-15-1/architect/2`); its ack of `seat/architect/12` with main clear.
- Next ids of mine: `seat/architect/14`; `atrio-20261216-1/architect/6`; `atrio-20261215-1/architect/4`;
  `atrio-20261214-8/architect/3`; `atrio-20261217-2/architect/3`; `atrio-20261217-6/architect/2`; `atrio-20261217-1/architect/2`; `atrio-20261217-7/architect/8`; `atrio-20261216-2/architect/7`; `atrio-20261217-8/architect/3`.

## Messages drafted, not sent

## Files outside the repo
- The scratch folder: `doccheck.py` (below), `helper_measure.py`, the consults' scripts and notes; rebuilt if lost.

## Honest misses
- 2026-12-17: consult `-17-6`'s floor ignored the 60 % cap. The gauge lane's worker found it (floor now about 354k).
- 2026-12-16: I wrote `README.md` and `docs/vision.md` into `docs/path-classes.md` as CEO-gated without asking what
  else reads the class; the merge tool's text rule does, and the first merge after found it (`ce79e05`).
- 2026-12-17: since my compaction, my docs check ran with no paths, checked nothing and printed 0; a mixed-case name
  went out (`81091ad`) and blocked S's required check. Fixed at `b9a6627`; the check refuses an empty run.
- Before 2026-12-15: false git premises, one-sided checks, early pointers, a low token count (history in git).

## Lessons
- A check that reports nothing found is tested on a known-bad input before it is trusted; an empty run is a failure.
- Text with backticks never goes into a double-quoted shell string: write a script file and run it by its path.
- In Git Bash, `grep -c $'\r$'` reads 0 on a CRLF file; count line endings with `doccheck.py`, which reads bytes.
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
  folder, run from the root with the profile's interpreter and `-I`, **given every path the commit holds** (it
  refuses an empty run since 2026-12-17). It loads `tools/rename/rename_lib.py`,
  skips what the repository's check skips, runs `path_violations` and `text_violations`, and fails on mixed line
  endings. For a new page, also check that every cited file exists. A change to `docs/architecture.md` also runs
  `skills/atrio/test_atrio_templates.py` (it holds the five numbered headings).
- Python runs only through the installation profile's interpreter, with `-I` and `-c` or a script path, input from
  the null device, never `-` as its program. Every pytest run sets the profile's plugin variable.
- The cap check: that interpreter, `-I tools/atrio_check.py --caps`, from the root. This file's cap: about 150.
- The shared checkout: fetch before a push; `git commit -- <paths>` for my paths only; never stash another role's
  work; a commit that fails on a git lock is tried again.
- Docs agents: `claude-code-guide` for the Claude Code docs, `web-fetch` for other pages; each brief carries the
  machine rules; the interim MCP/message line ended here when L1 to L4 passed (`-17-7/cto/7`).

## Checklist
- [ ] After each merge: the lane's doc read against the merged code; `docs/adopting.md`'s status and count;
      `docs/facts.md` in its own commit; forward lines in the consults.
- [ ] After each pull request the CEO merges himself: read its diff, run the `real_checkout` tests, true up the docs.
- [ ] The live-test rows of `docs/harness-facts.md` from 2.1.340 to 2.1.345: re-run on the installed version when
      a lane's live tests can carry it.
- [ ] The next health audit (STANDARD §3): none has run since the cut-over. It also checks that the standing rules
      are written down in `docs/architecture.md` as rules.
