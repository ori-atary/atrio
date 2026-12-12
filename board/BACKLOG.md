# Backlog

Ranked by the CTO, in rank order. P0: authority, safety, integrity. P1: scrutiny, recovery, adoption. P2: measurement
and economy. P3: polish. Sizes are S, M or L; estimates in a brief are in tokens, central and buffered
(`board/decisions/2026-12-12-tokens-and-org-shape.md`).

**In flight:**
- `atrio-20261212-4`, the role guard in the settings file (item 33; the CEO's go, `board/decisions/2026-12-12-revision-decisions-and-guard.md`):
  the TL's token estimate first; then parts A and B; part C in an `/atrio` window the CEO opens.
- `ceo-trio-20261211-2`, public adoption readiness: lane T accepted; lanes P and V through the approved live sitting;
  lane R after them.
- `atrio-20261212-2`, the Architect's design of the next standard revision (items 13, 19, 30, 31, 32, the token
  wording, the window-record sentence, and item 33's outcome).

**Accepted:** `atrio-20261212-3`, the name map (merged ca41d9c, accepted 2026-12-12); `atrio-20261212-1`, the `/atrio`
window's record rule (merged 90c4042, accepted 2026-12-12); `ceo-trio-20261211-4`, the ATRIO rename (2026-12-12); `ceo-trio-20261211-1`, the guards, items 1, 1b, 2
and 3 (2026-12-12, with item 33 as its named escape).

**Done:** item 4 (`docs/harness-facts.md`, kept by the Architect); item 9 (`docs/adopting.md`); item 10
(`docs/standard-vs-readme.md`, every gap closed by the live README); item 18 ("Locked out" in `docs/atrio-guard.md`, and
the merge tool's guard probe).

**Milestones** (`board/decisions/2026-12-11-roadmap-and-vision.md`):
- M1, proven at home: the guards accepted and the CEO's `/atrio` audit run here (2026-12-12, `.claude/atrio_audit_2026-12-12.md`).
  The audit's items 12 to 15 are applied (10ca86e; item 15 in part, the rest is item 37). Open to its bar: item 33.
- M2: the first adopting project, through `/atrio` mode A (items 24, 5, 11, 39 and 40). Accepted when the CEO adopts it
  from the public README alone; every point where the CEO needs a role is a defect fixed before M3
  (`board/decisions/2026-12-12-evolution-releases-and-measurement.md`).
- M3: the second adopting project, the same way (item 11).

| # | P | Item | Size |
|---|---|---|---|
| 33 | P0 | **A role guard may be off after a compaction or a resume** (the TL's live run B5b, `-2/tl/43`, 2026-12-12, in a fixture): a governing write was allowed in a resumed, compacted TL session. The role guard lives in the role skill's frontmatter hooks, so it is lost either at the compaction or at `--resume`; the run cannot tell which. The sub-agent guard (settings file) is not affected. Today's cover is policy: the re-boot line makes the window re-invoke its skill first. **Cause settled by run B5c** (`board/briefs/atrio-20261212-4/lanes.md` at 37e97c9, 2026-12-12): a compaction alone keeps the skill's guard; the `--resume` drops it, as the docs say. Not yet seen: a compaction between turns, or one started by `/compact`. The cure is brief `atrio-20261212-4` (the settings-file guard). Brief 1's named escape. | S |
| 24 | P0 | **The guard and the merge tool delivered to an adopting project** (the Architect's A12; the CEO's road, `board/decisions/2026-12-12-guard-delivery-road.md`): a tracked copy per project, armed by `/atrio` in the CEO's window and recorded against its upstream commit; the installer or a plugin only delivers the files. Its brief carries `/atrio`'s pre-hook check, parked at c6bf79fa, built as option B of consult `ceo-trio-20261211-2-29` (hooks must equal the canonical text; the gate an exit code), the README's wording on guards for a new project (the CEO's text: a wording for approval), and item 28. Gates M2. | M |
| 40 | P1 | **The before-baseline in the projects to adopt** (the CEO's decision, `...-evolution-releases-and-measurement.md`): lead time, tokens per accepted deliverable, estimate accuracy, rework after merge, review rounds, the CEO's operational interventions, read from git and transcripts before adoption; results in the private installation folder only. Not time-bound on this machine (the retention setting is raised; `docs/harness-facts.md` at 15235a8 has the documented 30-day default). An adopter on the default must raise it, or copy its transcripts, before day 30: a line for the adoption guide (item 5) and for `/atrio`'s setup report. Uses item 29's reading. | S |
| 39 | P1 | **Releases** (the same decision): numbered releases with a plain-words note of what changes for an adopter; adopters run a release, never this repository's `main`; this machine's skills link moves to a release before M2; an upgrade is an `/atrio` audit. Gates M2. | M |
| 22 | P1 | **Each merge needs `main` quiet for the suite's 14 minutes** while three roles push board commits; one merge run was lost to that on 2026-12-12 (exit 3, `-2/tl/37`), and several TLs (item 30) would make it worse. Speed the suite up (the Architect's A11: the merge tool's own tests take about 7 of the minutes; measure first, then share one prepared repository per test module), and weigh keeping board commits off the merge's base, or letting the tool re-merge when only `board/` moved. | S |
| 29 | P1 | **Token measurement and token estimates** (the CEO's directive). A small standard-library tool reads each session's and sub-agent's usage fields (new input, cache writes, cache reads, output, by model, each message once) and reports per brief and lane; the CEO's page shows tokens. The CTO's interim scripts are in the private installation folder. Absorbs the measuring parts of items 7 and 23. | S |
| 30 | P1 | **Several TL windows** (the CEO's direction): one CTO and one Architect always, one TL per independent brief, each with its own seat, state file, lanes, sub-agents and message ids. In design: `atrio-20261212-2`. | M |
| 31 | P1 | **The Architect's knowledge home** (the CEO's direction): an index-first layout (started as `docs/INDEX.md`), read at the Architect's boot and open to the CTO and the TLs; the organisation-wide view in the private installation folder. In design: `atrio-20261212-2`. | M |
| 32 | P1 | **A canon per role and a private library** (the CEO's decision, `board/decisions/2026-12-12-role-canon-and-library.md`): principles in our own words, credited by title; no book text in any repository. In design: `atrio-20261212-2`. | S |
| 12 | P1 | **Role windows in the VS Code panel** (`board/decisions/2026-12-12-vscode-panel-roles.md`). The machine settings are written (the M1 audit window). Left: the first role window opened in the panel proves hooks, messages both ways, an idle notice and the compaction point; then the recipe goes to the installation profile and the adoption docs, and the rows to `docs/harness-facts.md`. | S |
| 25 | P1 | **A failed `cd` lets the rest of a command line run where it stands** (the TL's findings in `board/briefs/ceo-trio-20261211-4/lanes.md`: N6-fix Should 1, and a reviewer's staging step that ran in the main checkout on 2026-12-12; undone, nothing committed). Today only policy holds it. Make the scratch check refuse a `cd` into a folder that does not exist, and consider refusing a reviewer's index-changing git commands in the main checkout. | S |
| 16 | P1 | **An idle compaction stops a role until someone types** (the Architect's A8). A peer's message starts the turn and the re-boot line arrives with it; the whole in-place cycle ran once in the TL's window on 2026-12-11 and held, and the Architect re-booted in place on 2026-12-12 after a compaction with no hand-over. Recovery rests on state files kept current whenever work ends (the M1 audit's item 7). Test the hand-over half live once lane P sets the real capacity (650k here, not the assumed 967k). | M |
| 17 | P1 | **A hung sub-agent blocks its lane without a sign.** Two reviewers stopped mid-command on 2026-12-11 and never returned. The TL keeps a stall check (no transcript entry for a set time means stop and respawn); reviewer briefs put a time limit on each test command. Make the check a tool. | S |
| 11 | P1 | **Adoption in the two other projects (M2, M3),** one at a time, each through `/atrio` mode A in a window the CEO opens there. Each project's audit stays in its own repository; its lessons come back here as backlog items. After item 24. | M |
| 5 | P1 | **Adoption guide** for a project with an older trio: the audit-then-migrate path of `/atrio` mode A, keeping live roles running, with a template of the installation profile for an adopter on another machine. | S |
| 6 | P1 | **Evaluate `claude --agent`** as the role launch, which makes the restrictions a launch property rather than a skill hook. Weigh it against item 33's outcome. | S |
| 20 | P1 | **Distribution as ATRIO: a Claude Code plugin and marketplace listings** (the CEO, 2026-12-11). Package the skills as a plugin (`code.claude.com/docs/en/plugins/publish`), then list it, after brief 2's adoption readiness. Under item 24's road the plugin carries the files; `/atrio` arms them. Money channels that keep Apache-2.0 are the CEO's to frame. | M |
| 23 | P1 | **Evidence from our own operation** (the CEO, 2026-12-11): cost per accepted deliverable, estimate accuracy, overruns, stalled agents, bottlenecks, context use, reliability of self-reports, from records. The close fields of briefs 1 and 4 and the rename's `retro.md` are the first records. With items 7, 14 and 29. | M |
| 34 | P2 | **The CEO's page as a board file, and a cap check** (the M1 audit's item 6; STANDARD §13 rules 6 and 7): the page's text kept in the board (about 60 lines) beside the private status page, and a small check of the caps (state files, the page) at each role's boot. A TL brief. | M |
| 26 | P2 | **The merge tool's checks miss three forms** (N2b-tail round 2, `board/reviews/issue-ceo-trio-20261211-4-merge-checks-tail-94ad60cf.md`): probe the role entry with every tool; probe a hook script without a `role` or `subagent` word; and refuse a go record's quoted `paths:` items by name instead of "needs the CEO's go" (`-2/tl/35`). | S |
| 35 | P2 | **The gauge's follow-ups from lane B** (the TL's review of `ceo-trio-20261211-1` at 44780a2b, `board/reviews/issue-ceo-trio-20261211-1-seats-44780a2b.md`, waiting since 2026-12-11): a failed seat claim's line lost when the prompt run also raises; docstring usage lines; one `project_root(hook)` helper; tests for "a sub-agent never claims" and "a failed claim beside a hand-over line"; `skills/compaction-roleopt/SKILL.md` (CEO-gated) runs the seat tests and names the seats folder. | S |
| 36 | P2 | **A possibly flaky merge-tool test** (`board/briefs/atrio-20261212-3/lanes.md`, finding 2): `test_an_instruction_file_with_a_checkout_attribute_is_refused` (the UTF-16BE fixture) failed once in a worker's full run, then passed. A recurrence refuses a merge and costs a 14-minute rerun (item 22). Next time it fails, keep the output and reproduce it alone; fix it in item 22's lane. | S |
| 37 | P2 | **One home for the governing-path list** (the M1 audit's item 15, the half left undone; `.claude/atrio_record_2026-12-12.md`, "Left undone"): the CTO skill, the TL skill and the reviewer keep a copy because `test_governing_wording_is_not_the_old_one_alone` in `tools/test_atrio_governing.py` requires it. Change the test (code, a TL lane), then remove the copies in an `/atrio` window on the CEO's go. | S |
| 28 | P2 | **`/atrio` skill follow-ups after lane T** (`board/briefs/ceo-trio-20261211-2/lanes.md`, "Lane T: reviewed head"): a held-back rename can still be applied through config keys, a skill's `name:` or the `-oldtonew` skills (fails closed); the Nice items; and the two wordings of the window-record review (`board/briefs/atrio-20261212-1/lanes.md`: the record's commit road, and "where a CTO window is running; no ack is awaited"). Folded into item 24's brief. | S |
| 41 | P2 | **The wheel's three signals** (the same decision): intent coverage, real decisions, and the CEO's three questions at each milestone; records and the CEO's word shown side by side. With item 7. | S |
| 42 | P2 | **The ATRIO bench** (the same decision): an Architect consult after the guard work: what benchmarks exist now, then generic tasks run with plain Claude Code and with ATRIO, scored on correctness, tokens, escaped defects and decisions surfaced to the human. Token estimate first. | M |
| 7 | P2 | **The metrics tool** (STANDARD §10): lead time, review rounds, cost per accepted deliverable, the CEO's operational interventions per week, read from git and transcripts. Its token reading comes from item 29. | M |
| 14 | P2 | **Forecasts and retrospectives from the board's estimates** (`board/decisions/2026-12-11-board-kit-shape.md`). Brief it once enough closed tasks carry both numbers. | M |
| 15 | P2 | **The push guard: two narrow forms** (a branch named under `heads/`, and `git -c ...` before `push`), named limits under the CEO's guard bar. A few lines and a test. | S |
| 8 | P2 | **The spend gate:** a hook that refuses new Agent spawns once a lane's grant (in tokens) is used, after item 29 proves the reading. | S |
| 27 | P3 | **The cut-over's Nice-to-haves, in one fast lane** (`board/briefs/ceo-trio-20261211-4/lanes.md`, "Post-cut-over items" and the 2026-12-12 N5 entry). | S |
| 38 | P3 | **The name map's new test does not pin its `$` anchor** (`board/briefs/atrio-20261212-3/lanes.md`, finding 1, the review's Nice 1): add `.claude/atrio_audit_x.md.bak` as a live case. Fold it into item 27's fast lane. | S |
| 21 | P3 | **The installer's hint in the rare both-folders case, and one docstring** (the TL's finding from lane N1-tail). Fold it into the next installer lane. | S |

Folded into `atrio-20261212-2`, the standard revision's design: item 13 (message ids per sender) and item 19 (`<p>`
recorded in the config).

## Findings awaiting the CTO's rank

None. Every finding pointed to by 2026-12-12, 23:30 is ranked above. The record's proposed section 8 sentence (whom
the CTO tells when its own guard test fails) and its section 9 sentence (a governing window writes its own record)
go to the revision, `atrio-20261212-2`.
