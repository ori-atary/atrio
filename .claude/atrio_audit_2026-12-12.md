# /atrio audit of this repository's trio, 2026-12-12 (milestone M1)

Mode A, read against STANDARD v2.3 at `5c67157` (the remote integration branch at the time of reading), in a window
the CEO opened. One window read every file itself; the project is small, so no per-role sub-agents were used. Nothing
is applied without the CEO's go, item by item; the last section says what was. The role state files and the backlog belong to their roles: this
window lists what it found there and writes none of them.

**In one line:** the organisation, its names, seats, models, guards and merge road match the standard. What deviates
is small text that went stale at the cut-over, the gauge's hook commands, and two parts of the board contract that
are not built yet. Milestone M1 still waits for live tests that are already on the CEO's approved sitting.

## Counts

| Group | Deviations | Notes only |
|---|---|---|
| Names and seats | 1 | 1 |
| Authority and guards | 1 | 3 |
| Roles and flow | 7 | 0 |
| Models | 0 | 1 |
| Hand-over | 0 | 1 |
| Review and integration | 0 | 2 |
| Hygiene and size | 1 | 2 |
| Found by the fresh reviewer, after the first go | 4 | 0 |

## Names and seats

1. **The private installation profile still carries the old name and one old fact.** Its opening line names the
   standard by its old name; it names the interpreter variable of before the rename and says every hook command uses the full
   path, while the tracked guard hooks read `ATRIO_PY` from the local settings' `env` block
   (`.claude/settings.json:9`, `.claude/skills/atrio-*/SKILL.md:12`). The standard: the profile holds the machine's
   rules (three layers, top of the standard). Fix: this window corrects the profile's wording, with a backup. Size S.
   Risk if skipped: a fresh role reads a rule that does not match the hooks; nothing breaks.
- Note: the seat files are in order. Each of the three names one session at generation 1, they are ignored by git
  twice over, and the role skills are the standard names. The brief ids issued under the old name are kept as
  history, as the adoption points require; new briefs use `atrio-<date>-<n>`.

## Authority and guards

2. **The gauge's four hook commands are still in the form that hides a failure**
   (`.claude/settings.local.json:13,25,38,50`: `2>/dev/null || true`). The gauge skill now asks for the visible form
   (`|| exit 1`, `skills/compaction-roleopt/SKILL.md:42`), and `docs/gauge-failures.md` says the old form leaves
   failure channel 2 silent. The standard, section 0: a mechanism is labelled honestly. `/atrio` never rewrites an
   existing hook by itself (its section 4), so this needs the CEO's word. Fix: replace the four commands with the
   skill's current form, after a backup, and feed each one a sample input in a scratch folder. Size S. Risk if
   skipped: a gauge that cannot start says nothing, and a role window runs past its hand-over line unseen.
- Note, the guards: present by the file test (`tools/atrio_guard.py`, `tools/atrio_paths.py`, `tools/merge.py`, the
  sub-agent hook in `.claude/settings.json`, a role hook in each role skill). No check was run from this window, which
  no guard judges. What has been seen live is in `docs/adopting.md`, "Enforcement, said plainly".
- Note, milestone M1's own bar ("the guards' live tests passing in place"): two of backlog item 1's eight live tests
  are open (the guard re-armed after an in-place compaction; a replaced holder refused after a real second claim),
  and item 1b's three seat cases have run only as unit tests (`board/briefs/ceo-trio-20261211-1/lanes.md`, "DoD 3").
  They are on the sitting the CEO approved (`board/decisions/2026-12-12-live-sitting-approved.md`).
- Note, branch protection (I5): not checked; there is no host CLI here, and no file says `main` is protected. I5
  rests on the merge tool, a drift guard.

## Roles and flow

3. **Three files still describe the merge tool as "not yet", with a hand-merge road beside it**
   (`.claude/skills/atrio-tl/SKILL.md:70-71`, `.claude/atrio/PROFILE.md:21-28`,
   `.claude/skills/atrio-architect/SKILL.md:54`). The config has held the seven patterns since `393f487`, and the tool
   has merged twice (`4fd5198`, `e9bb4ee`). The standard, section 11: one home per rule, and nothing stale. Fix: drop
   the condition and the interim steps; the merge tool is the only road. Size S. Risk if skipped: a role can point at
   the interim road to justify a merge by hand. It also brings the TL skill from 84 lines back under about 80.
4. **The project profile ends on a line that is no longer true** (`.claude/atrio/PROFILE.md:58`: "nothing else
   exists yet; this profile was written at the repository's first commit"). Fix: say what the profile was last read
   against. Size S. Risk if skipped: none beyond a false sentence in a governing file.
5. **The CEO's directive on tokens is in no role's boot text.** Estimates and grants are stated in tokens, a central
   and a buffered figure, since 2026-12-12 (`board/decisions/2026-12-12-tokens-and-org-shape.md`), but the CTO and TL
   skills speak only of dollars (`.claude/skills/atrio-cto/SKILL.md:63-64`, `.claude/skills/atrio-tl/SKILL.md:66-67`).
   The standard, section 11: a correction becomes a rule in its one home. Its home is section 10 at the coming
   revision. Fix until then: one line in the CTO and TL skills pointing at the decision record. Size S. Risk if
   skipped: a role that re-boots estimates in dollars again.
6. **The board has no page for the CEO as a file, and no cap check** (the standard, section 13, rules 6 and 7;
   `docs/adopting.md:124` says the same). The CTO keeps a private status page outside the repository, with its link in
   `board/state/cto.md:39`. Fix: the CTO keeps the page's text in the board (about 60 lines), and a small check of the
   caps runs at each boot. The check is code, so it is a brief for the TL, ranked by the CTO. Size M. Risk if
   skipped: the caps drift, as item 7 shows.
7. **Two state files have drifted from the standard's section 8** (their roles' to fix; this window does not write
   them):
   - `board/state/cto.md` is 155 lines (the cap is about 150); its "Local procedures" section has grown a dated log
     of events (`:130-147`), appended rather than rewritten; its checklist still shows finished work as open
     (`:151-153`).
   - `board/state/tl.md` says its last event was at about 05:45 (`:6`) but records work of 15:18; "Work in flight"
     still lists lane T as building (`:21-24`) though it landed; one message is listed as unanswered (`:30`) that
     the CTO handled.

   Fix: each role rewrites its file in place now, not only at the 60 % line. Size S. Risk if skipped: an idle
   compaction comes with no hand-over, and the window then boots from a stale picture.
8. **Two measuring scripts live only in a window's scratch folder** (`board/state/cto.md:93,134`). The standard,
   section 11: nothing a fresh session needs lives only in a temp folder. Fix: the CTO moves them to the private
   installation folder, beside the first one, until backlog item 29 lands the tool. Size S. Risk if skipped: a
   restart of the machine loses the only way spend and tokens are read.
9. **The backlog is one list, but not kept as the standard describes** (section 3, CTO; section 13, rule 4):
   finished items (1, 1b, 2, 3, 18) sit in the open table, the rows are not in rank order, and one finding of the
   TL's has waited for a rank since 2026-12-11 (`board/BACKLOG.md:59-64`). The CTO's to fix. Size S. Risk if
   skipped: low; the list reads longer and less ordered than it is.

## Models

- Note: in order. The worker names `model: sonnet`, the reviewer `model: opus` with its own `tools:` line, and each
  role skill takes its launch line from the private profile and its rules, the no-fork rule among them, from the
  standard's section 1.

## Hand-over

- Note, the gauge's capacity: each role window's health line reads "capacity 967000 tokens from legacy", because the
  private profile has no "Values the tools read" block yet. Lane P of brief `ceo-trio-20261211-2` sets the measured
  numbers; nothing is changed here. The three windows' gauges were healthy when read (hooks seen within minutes,
  no fault), and the gauge's own tests pass (10 passed).

## Review and integration

- Note, `@` imports: none. `CLAUDE.md` holds none, and there is no `CLAUDE.local.md`, `AGENTS.md`, nested
  instruction file, `.mcp.json`, `.worktreeinclude` or `.gitattributes` in the tree. Nothing for the CEO to decide.
- Note: verdicts, gos and waivers have one writing seat each in the allowlists (`.claude/atrio.json:43-59`), and the
  merge tool is the road in use. The CTO and the TL both hold `board/briefs/**`, so "one writer per record" between a
  brief and its lane file is kept by the roles, not by the guard. The allowlists are redesigned for several TL seats
  in backlog item 30; leave it until then.

## Hygiene and size

10. **A backlog item's number sits in a role skill** (`.claude/skills/atrio-architect/SKILL.md:58`, "(backlog item
    4)"), and that item's page now exists. The standard, section 11: no ruling numbers in skills. Fix: drop the
    bracket. Size S. Risk if skipped: none.
- Note: this audit file's own name is not in `.gitignore`, which lists only the backup folders. On the CEO's go it
  is committed beside the window's record, so no ignore line is needed. (First listed as item 11; the reviewer
  was right that it is not a deviation. The numbers below continue from 12.)
- Note: two untracked images of the CEO's sit in the live checkout's root, as the cut-over record already says. They
  are in no commit. They are the CEO's to move; a wildcard stage would publish them. 47 `issue/*` branches remain,
  here and on the remote, 29 of them merged; pruning them is the TL's.

## Renames

None is planned: the role skills, agents and config already carry the standard names, and no hook holds an old name.

## Found by the fresh reviewer, after the first go

The reviewer read the applied result against the standard (PASS-WITH-MINORS, no Must-fix) and found four deviations
this audit had missed. None is applied without the CEO's word.

12. **The boot's guard test tells a role to go on after a failed test.** All three role skills say "Report it if the
    write is not refused" (`.claude/skills/atrio-{cto,architect,tl}/SKILL.md:31`). The standard, section 8, boot
    step 1: "if nothing is refused, work read-only and tell the CTO". Fix: use the standard's words. Size S. Risk if
    skipped: a role whose guard is dead keeps writing.
13. **No role skill lists section 13, the board contract, among its rules** (`.claude/skills/atrio-cto/SKILL.md:20`,
    `atrio-tl/SKILL.md:21`, `atrio-architect/SKILL.md:21`), though the CTO owns the backlog and the CEO's page and
    the TL the lane files. The likely root of items 6 and 9. Fix: add §13 to the three lists. Size S. Risk if
    skipped: the board contract is read only by chance.
14. **The CTO skill has the CTO commit all three state files** (`.claude/skills/atrio-cto/SKILL.md`, "Board
    commits"), beside "commit only the paths you wrote". The standard, section 1: one writer per state file. Fix:
    each role commits its own state file. Size S. Risk if skipped: the CTO commits another role's file halfway
    through its rewrite.
15. **The list of governing paths is copied into five files,** and the worker's copy has drifted: it lacks
    `.git/**` and `.worktrees/**`, and the nested instruction files among the CEO-gated ones
    (`.claude/agents/atrio-worker.md:23-24`; also the CTO and TL skills, the reviewer, the profile). The standard,
    section 11: one home per rule. The guard reads the config, so nothing is unguarded. Fix: keep the pointer to
    `.claude/atrio.json` and drop the copies. Size S. Risk if skipped: a worker reads a shorter list than the
    guard enforces, and is refused without knowing why.

## What this window applied on the CEO's go

Items 1, 2, 3, 4, 5 and 10, each by this window ("go on all, i accept all decisions"), and a fresh reviewer read the
result. Items 6 to 9 go to the CTO as findings: they are the roles' own files, or code for a brief.

Items 12 to 15, on the CEO's second go ("go on all"), with a second fresh review (PASS-WITH-MINORS, no Must-fix,
folded). Item 15 is applied in part: the worker's drifted copy and the profile's copy became pointers to the config.
The CTO skill, the TL skill and the reviewer's file keep their copy of the governing-path list, because a test
requires it there (`tools/test_atrio_governing.py`, `test_governing_wording_is_not_the_old_one_alone`). Giving the
list one home means changing that test, which is code: a finding for the CTO to rank.
