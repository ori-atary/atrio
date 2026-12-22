# The Architect's index

Where the architecture's knowledge lives in this repository, one line per place. Kept by the Architect and read at
its boot; open to the CTO and the Team lead, who can ask the Architect about any decision, past or future, and get
the page it rests on. The CEO's decisions are not here: they are in `board/decisions/`, one dated file each, and the
rules are in `skills/atrio/STANDARD.md`.

**Two kinds of page.** An active page says what is true now and is corrected after every merge. A record says what
was found or advised on its day; it gains dated lines at its end and is never rewritten.

## Start from a question

| The question | Read |
|---|---|
| I am new, and I will be a project's CEO. Where do I start? | `manual.md`, read once from start to end |
| What is built, what is armed, and how far has each been seen to hold? | `adopting.md`, "Status" and "Enforcement, said plainly" |
| What may a role, a worker or a reviewer do, and what does the guard not stop? | `atrio-guard.md`, "What each rule is" and "Named limits" |
| Every tool call in the project is refused. What now? | `atrio-guard.md`, "Locked out" |
| Why did the merge tool refuse, and how is a verdict, a waiver or a go written? | `merge-tool.md`, "Every refusal" and "Record formats" |
| What does a merge run do when another run is on, when `main` moves under it, or after exit 4? | `merge-tool.md`, "The run lock", "When `main` moves during a run" and "Re-runs" |
| Is this path governing, CEO-gated, code or docs? | `path-classes.md`; the lists are in `.claude/atrio.json` |
| Who holds a seat, how does a seat change hands, and what is a named Team Lead seat? | `seat-files.md`; how the CEO opens a second Team Lead: `manual.md` |
| Why is the gauge silent, or its percentage not the status line's? | `gauge-failures.md` |
| What can the gauge hold a role to, how is each gate cleared, and is any gate on? | `gauge-failures.md`, "The gates" |
| What exit status does a hook command see on Windows? | `harness-facts.md`, "The exit status a hook command sees on Windows" |
| Does Claude Code really behave the way a design assumes? | `harness-facts.md`: the facts table, then the open questions |
| How does a machine or a project move from the old names? | `migrating-to-atrio.md` |
| Does the standard say what the README says? | `standard-vs-readme.md` (it measures the long README, now `vision.md`) |
| What has the Architect found wrong, and what happened to it? | `architect-findings.md` |
| How many tokens did the roles and their sub-agents spend, and how large are a boot, a hand-over and a step? | no page: the head of `tools/atrio_spend.py` (`spend`, `agents`, `measures`); its status is in `adopting.md` |
| What would the standard's next revision change, and why? | `consults/atrio-20261212-2.md` |
| What may be said in public about ATRIO, and what is supported where today? | `facts.md` |
| What is needed for Linux and macOS, and for a plugin? | `consults/atrio-20261213-1.md` |
| How is a plugin built, and what does it do differently from the installer? | `adopting.md`, "As a Claude Code plugin"; `releases.md`, "How a release is cut", step 6 |
| What was planned for v2.7.2 and v2.8? | `proposals/`; what each release holds is in `skills/atrio/RELEASE.md` |
| Why was it designed this way? | `consults/`, below |

## Active pages

| Page | Holds |
|---|---|
| `architecture.md` | **the architecture's standing rules,** in one place: the module map and its boundaries, the conventions, the interfaces between modules, the dependency list, the decisions in force, each with where it was decided. STANDARD §2 and §3 make this the page where a rule starts to bind |
| `facts.md` | the public facts the website quotes: what ATRIO is, version, prerequisites, install, the platform table, limitations. Its headings are fixed; each change is one commit, pointed to the CTO |
| `manual.md` | "Working with a trio": the one page for a person new to ATRIO who will be a project's CEO, in twelve short parts with links to the deep pages (consult `atrio-20261217-8`, part 2). Released with v2.7 on 2026-12-19, and the README links it. It changes only on the CEO's go |
| `readme-vision-wording-v2-7.md` | the exact replacement text for `README.md` and `docs/vision.md`, place by place, for v2.7: a proposal for the CEO's one go with the manual (consult `atrio-20261217-8`, part 3; scope `atrio-20261216-2/cto/74`). Applied with v2.7; a record since; the two proposals at its end (R10 and V7, 2026-12-22) were replaced by the texts the CEO approved for v2.7.2 |
| `adopting.md` | install, the status of every part, the test count, the detail behind the platform table, the repository's layout |
| `adopting-existing-roles.md` | for the CEO of a project that already runs its own roles: what `/atrio` does there, in order, what it keeps, what the CEO decides, how to go back; each step traced to the skill's section |
| `atrio-guard.md` | the guards: each rule and its strength, the named limits, the lock-out roads, the live-test record |
| `merge-tool.md` | the merge tool: its conditions, every refusal, the record formats, what its real runs showed, and the three config keys that give it an adopting project's shape |
| `diagrams/` | the README's three diagrams as images, light and dark, with their sources and a render script. **The CEO's:** no role moves, renames or edits a file there (`board/decisions/2026-12-14-ceo-duet-merges.md`) |
| `atrio-check.md` | the setup check `/atrio` runs before it arms a project: what each line shows, what no line claims, the gate. Written by the lane that built it |
| `releases.md` | releases: what one is, its note, how it is cut and tagged, how a machine installs one, how an upgrade goes, and the steps for moving this machine's own link, and what the move of 2026-12-16 to `v2.6` showed; since 2026-12-17 a cut waits for the Architect's line that the docs are true (step 1, consult `atrio-20261217-8`); since 2026-12-19 step 1 also holds the signing run, for a release that changes the hand-over mechanism (consult `atrio-20261218-1`). since 2026-12-21 step 6 builds the plugins from the tag, whose check the public check's plugin job carries (A20); v2.7.2 and v2.8 skip it. Written by the lane that built it |
| `path-classes.md` | how a path gets its class, and the named limits |
| `seat-files.md` | the seat file: format, claim, lock, limits |
| `gauge-failures.md` | the gauge: where its capacity comes from, the cycle's states and event log, the six gates, and how a failure shows |
| `harness-facts.md` | each Claude Code behaviour the standard rests on, with its source and version, and what is still open |
| `migrating-to-atrio.md` | the rename to ATRIO: what changed, how to move over and back, what ran here |
| `vision.md` | the long README, moved here on 2026-12-15 when the CEO's short README replaced it: why ATRIO exists, the five principles, the full getting-started walkthrough and the known limitations. **The CEO's text:** the README links its principles and limitations here |
| `proposals/` | plans for a coming release, written outside the role windows and kept as dated records: `v2-7-2-trimmed.md` (adopted as v2.7.2's plan on 2026-12-21; its Claude Code version was replaced by 2.1.354 on 2026-12-22), `2-8-tl-independence-and-task-contracts.md` (items 142 and 143), `role-start-load.md` (item 55: what a role loads at its start; an input to consult `atrio-20261222-7`, whose part 1 replaces its section 8). Not kept true by the Architect |

## Records

| Record | Holds |
|---|---|
| `architect-findings.md` | the findings, A8 onward (A1 to A7 are in the backlog), each with what followed |
| `standard-vs-readme.md` | the gaps between the standard and the long README (now `vision.md`), and the CEO's rulings; none is open |
| `atrio-cutover-runbook.md` | the runbook the cut-over of 2026-12-12 followed, with the lock-out drill |

**Findings, and where each stands:**

| Finding | In one line | Stands |
|---|---|---|
| A8 | an idle compaction comes with no hand-over | backlog item 16; one full in-place cycle seen so far |
| A9 | an armed guard can lock the whole project | done: the "Locked out" page and the merge tool's guard probe |
| A10 | role names are tied to one machine's folder name | backlog item 19, for the standard's next revision |
| A11 | every merge runs the whole suite, and needs `main` still while it does | half done at `92dc1ad`: a run lock, and a board commit no longer costs a run; a shorter suite is the next lane (backlog item 22, P1) |
| A12 | nothing carries the guard or the merge tool into another project | backlog item 24, P0; the CEO chose the road: a tracked copy per project, armed by `/atrio` |
| A13 | off Windows the guard decides "inside the repository" with a comparison that minds case, which a macOS volume does not | new on 2026-12-13, read not run; pointed to the CTO for ranking with backlog item 48; a macOS runner exists since 2026-12-21, the test that settles it is not written |
| A14 | the setup check stops with a traceback on a name its piped output cannot encode; it fails closed | done the same day: fixed with the cap check's last round, merged at `a289abd` |
| A15 | a worker can commit a file under the board on its branch; only the merge tool refuses it, at the end, when the branch already has its review and its go | new on 2026-12-15, seen on one lane; pointed to the CTO for ranking |
| A16 | a tool or a test that runs git obeys the caller's `GIT_DIR`, so one variable pointed a test fixture at the main repository and emptied its index for eighteen minutes | new on 2026-12-18, seen once, nothing lost; accepted the same day (`atrio-20261216-2/cto/57`); layer 1 merged that day at `7c11ace`: every git call of the tools, the skills and their tests runs through `run_git` in `tools/atrio_paths.py`, held by `tools/test_git_env.py`; the guard's rule (item 121) is not built, so a command typed with `GIT_DIR` set still obeys it |
| A17 | a role window at the setting 400,000 compacted 35,308 tokens under it, more than the 34,000 the gauge assumes and the standard calls the largest measured | new on 2026-12-19, seen once, nothing lost: the reserve covers it; recommended: no change of the value before the tag, the standard's sentence corrected at the next `/atrio` window that touches §8; ranked the same day as backlog item 133, P3, for after the tag |
| A18 | the standard reads as if the CEO's go admits a governing path, where the merge tool always refuses one; and it says `<p>` is the folder name in lower case, where `/atrio` also turns spaces into hyphens | new on 2026-12-19, from the manual's cold read; nothing breaks, the code is the stricter; recommended: two sentences in the standard at the next `/atrio` window; ranked the same day as backlog item 134, P3, after the tag |
| A19 | STANDARD §8 says gate 1 does not see a commit made in a shell, and the gauge merged at `4544098` counts one | new on 2026-12-19, from reading the docs against Lane Gate1Bash's merge; nothing breaks, the code holds a role to more than the standard says; recommended: one sentence in the standard, on the CEO's go through the merge road (the standard is CEO-gated; the finding's first road was wrong and is corrected in it); ranked the same day as backlog item 138, P1, before the tag; **closed** the same day: the sentence merged at `f8d0edd` |
| A20 | `releases.md` step 6 tells the CTO or the TL to type a command the guard refuses for both | settled on 2026-12-22 (item 152): the public check's plugin job carries the check, and step 6 says so |
| A21 | a plugin install keeps one copy of the standard per machine, where the CEO decided on 2026-12-13 one per project | new on 2026-12-22; no worse than the installer today; item 153: the CTO asks the CEO before a release carries the plugin |
| A22 | nothing holds the look for a compacted reviewer that STANDARD §5 asks of the TL | new on 2026-12-22; no harm so far; backlog item 150, P2; recommended: a tool makes the look |

**Consults,** in `consults/`, named by the message that asked:

| File | The question | What became of it |
|---|---|---|
| `ceo-trio-20261211-1-3` | seat files, the guard's hook command, where tests run, the merge records | built; one algorithm corrected forward (a merge commit bypassed it) |
| `ceo-trio-20261211-1-6` | where the worktree prefix is stripped from a path | rested on a false premise about worktrees, which cost a review round |
| `ceo-trio-20261211-1-20` | is the path design complete? | the ways a path, or a file's text, can pass a review as something it is not; the config and the merge tool close them |
| `ceo-trio-20261211-2-2` | the installation profile, context capacity, gauge failures, the installer | built in brief 2's lanes G and I |
| `ceo-trio-20261211-2-24` | how to verify persistence end to end | lane P is parked; its live runs are owed |
| `ceo-trio-20261211-2-25` | what `/atrio`'s setup report rests on, and what its authority is | adopted; the skill landed without the check |
| `ceo-trio-20261211-2-29` | the setup check after two failed reviews: an allowlist | the design for backlog item 24's brief |
| `ceo-trio-20261211-3-2` | an independent view of the board contract | the contract is STANDARD §13 |
| `ceo-trio-20261211-4-1` | the design of the rename to ATRIO | adopted whole; the cut-over ran on 2026-12-12 |
| `ceo-trio-20261211-4-n4` | the plan for the docs through the rename | done |
| `atrio-20261212-2` | the design of the standard's next revision: several TL windows, the knowledge home, a canon per role, estimates in tokens, where the role guard lives | the CEO accepted its three decisions on 2026-12-12; the role guard's settings entry is in work as brief `atrio-20261212-4`; the rest waits for the revision's own briefs |
| `atrio-20261213-1` | ATRIO on Linux and macOS (the Windows assumptions, live checks per system, the support matrix, the CI's shape) and as a Claude Code plugin | accepted by the CTO; the CEO ruled its decisions on 2026-12-13; the facts page is written; since then the public check (`ed349fd`) and the plugin (`882976c`) are built; no live role off Windows yet |
| `atrio-20261213-2` | the context line in percent for any model's window: how the harness takes the compaction point, how the gauge learns it, the smallest window a role can live in | answered for the CTO; one live run decides the set-up's shape; replaced by token amounts in v2.7 (`atrio-20261218-3`) |
| `atrio-20261212-4-tl-2` | for the settings-file role guard: are named TL seats the same code, what is the seat file's contract, and is the lane split sound? | answered before building; nothing built yet |
| `atrio-20261213-4-tl-2` | for faster merges: which lock a merge run takes on Windows and how a dead run frees it, whether "only board commits since the tested base" is enough to skip the suite, which checks read the board, how to cut the suite's time, and the lane order | answered before building on 2026-12-13; the lock and the re-merge merged at `92dc1ad` and are described in `merge-tool.md`; the suite's lane is next |
| `atrio-20261214-9` | is the persistent organisation's memory and workflow defined and grounded? A map of every record (who writes it, what `/atrio` creates, what holds it, whether a cold window can rebuild from it), the loop's steps that rest on memory, and what the first release needs; it also answers the TL's five questions for the work mechanism (brief `atrio-20261214-8`) | answered for the CTO on 2026-12-14; built as brief `atrio-20261214-8`, merged on 2026-12-15 (`a289abd`, `205d6db`); its three habits become rules in v2.6 |
| `atrio-20261214-10` | brief-building in the CTO's role, for the first release: does the CTO's proposal hold against the standard, the text for §4 step 1, the two forms of a brief part by part and who writes each, what a check of a brief's form can test, and how it lands beside brief `atrio-20261214-8` | answered for the CTO on 2026-12-14; the CEO said yes to its three decisions the same day (the brief in two halves, the full form by the size of the work, three habits as rules in v2.6); built: standard v2.6 at `31e8a07`, the templates at `a5a127c`, the check at `f67dd8c`; consult `atrio-20261214-12` changed three details (its forward lines) |
| `atrio-20261214-12` | a protocol for every handoff between the organisation's entities: a map of thirteen handoffs (where each is defined, its form in practice, what is missing, what it yields to measure), one shape for every answer, the forms for a consult, a review record, the TL's report and the CTO's acceptance, a new section of the standard, one check mode for a record's form, and the cost to build it with brief-building | answered for the CTO on 2026-12-14 and taken whole; built by brief `atrio-20261214-11` on 2026-12-15: §15 of standard v2.6, four templates, the check's record mode with five forms; no live run of `/atrio` with them yet |
| `atrio-20261214-11-tl-1` | the three habits as text for the standard, in the wording of "Handoffs": the CTO records the CEO's words (§13 rule 3), a state file is kept current between hand-overs (§8), the TL names the docs a merge made untrue (§4 step 5, and one more row of the handoffs table) | answered for the TL on 2026-12-15, for lane S of brief `atrio-20261214-11`; two places differ from consult `atrio-20261214-10` on purpose; built as written in standard v2.6 (`31e8a07`) |
| `atrio-20261215-1-architect-1` | a note offered before the guard learns the machine's forbidden command forms: the profile's values block gains a second reader, what a malformed entry does and the way back, the entry as an off switch its subjects can write, matching the parsed command and the variable form, what stays uncovered | offered to the TL on 2026-12-15, before the lane had a branch; nothing built |
| `atrio-20261216-1` | how ATRIO starts in a project (backlog item 89): the intake that asks only what the repository cannot say, the one page every role cites (the charter), the cases, the six open questions, the state of the art read at its sources, where each part lands, the evidence plan | answered for the CTO on 2026-12-16, part 7 by the TL (about 89M central for the build); six changes to the request's defaults, three of them for the CEO; built in v2.7 (`75c393c`); no project set up by it yet |
| `atrio-20261217-2` | the design of the ATRIO benchmarks (backlog item 42): whether the plan proves its claim, the benchmarks read at their sources, how the ATRIO arm runs unattended, the measures, the CEO's four questions, the phases and their cost, the order | answered for the CTO on 2026-12-17: seven changes to the plan (three arms, equal cost, two benchmarks swapped, a driver after three probes, Linux runs, a separate repository, a frozen tag) and eight decisions for the CEO; the smoke run measures the cost first; the CEO accepted the design; the work is in its own repository, `atrio-bench` |
| `atrio-20261217-6` | the context lines for any window size, and for sub-agents (backlog items 54 and 55): the 55 / 60 / 65 % lines with token minimums counted back from the real compaction, the floor, sub-agents' compaction, each role on its own clock with the TL's drain, where it lands in v2.7, what to measure first | answered for the CTO on 2026-12-17, shaped by the CEO's four directions of that morning; it lands in v2.7, with about 20.5M of measures and tests first; built in v2.7, with the lines as token amounts (`6d5dff9`) |
| `atrio-20261217-7` | a read-only helper for each role, to keep its context clean (backlog item 100): what each role may spawn today, the value by role from measured transcripts, the shape, the risks, where and when it lands, the smallest test | answered for the CTO on 2026-12-17: a habit, not a rule or an agent; one paragraph in each role skill and a line in `/atrio`'s drafting step, after a 3M test; Explore's shell and a helper's messages named as unguarded in `docs/atrio-guard.md`; v2.7 went further: a named helper definition for each role |
| `atrio-20261217-8` | the documents v2.7 needs, and a manual for working with a trio (the CEO's release gate): the inventory of adopter-facing pages, the manual's outline and how it stays true, a proposal for the README and `vision.md`, an outsider test, its place in v2.7 | answered for the CTO on 2026-12-17: one page `docs/manual.md` after the last behaviour lane, a cold read and a walk-through before the tag, about 30M central; three statements untrue today; done: the manual shipped with v2.7 |
| `atrio-20261217-10` | the threshold of `/atrio`'s start-load audit and what counts as loaded (backlog item 107, `atrio-20261216-2/cto/24`): the instruction files, imports, rules, memory index and start hooks a session loads, the token estimate, the tests | answered for the TL on 2026-12-17: 10,000 estimated tokens; characters divided by 2.7, measured; eight fixture tests; the script in `skills/atrio/`; built in v2.7 (`0c57a1b`) |
| `atrio-20261218-1` | a role window compacted while idle, with no hand-over, and a role that handed over and then waited for a compaction (backlog item 114): what the transcripts and the docs show, the CTO's four directions judged, the smallest change for each | answered for the CTO on 2026-12-18: the harness compacts an idle window 54 minutes after its last request, the gauge did not fail, the hand-over is a checkpoint and not a stop, the turn's end is the hand-over that counts. Revised the same day on the CEO's direction: the cycle as a state machine with an event log and six gates, and a live test that signs it (item 115), with estimates. On `main` on 2026-12-18: the states and the event log (`357814f`), the signing run's harness (`0a3f746`) and the six gates (`2bf5064`). The gates are on in this repository's three role windows since 2026-12-19 (`c08b12a`) and in no other project; v2.7 is signed by the third run of 2026-12-19 |
| `atrio-20261218-2` | Lane Records of brief `atrio-20261216-2` after its second FAIL: the TL's three options challenged (STANDARD §6) | answered for the TL on 2026-12-18: one narrow round 3, with three additions to its text (what the gauge does with a warning line, the refresh date read only at a line's start, the zone rule in the template); the lane merged the same day (`0fe9553`) |
| `atrio-20261218-3` | named context lines instead of percents (the CEO's directive of 2026-12-18): the ten names of the stack, today's values with their measures, where the change lands in v2.7, sub-agents, the estimate | answered for the CTO on 2026-12-18; the CEO accepted its three points the same day (the effective range ends at the hand-over line, three kinds of value, the sub-agents' setting stays a backstop); built in v2.7 (`63beb2d`, `6d5dff9`) |
| `atrio-20261218-4` | names with meaning for the context lines (the CEO's words of 2026-12-18): the criteria, what aviation, diving, mountaineering, hospitals, plants, ships and computing call the same structure, the candidates, a recommended set of twelve names tested on the persistence principle | answered for the CTO on 2026-12-18; the CEO picked the set the same day, with the short-step line and a second picture; in the standard since `63beb2d` |
| `atrio-20261222-3` | four rulings on the harness capability map (the guard and unknown tools, Codex as the second environment, the AGENTS.md text, a live Codex run), and whether a new project's setup needs its restart | answered for the CTO on 2026-12-22: `Monitor` runs a command the guard does not judge, built and merged the same day (`9822878`); unlisted tools by input shape, planned then for 2.8: not in v2.8, it waits for a later release |
| `atrio-20261219-1` | why the gauge reads its context one request late, and whether a wait mends it | answered for the TL on 2026-12-22: gate 5 judges on an estimate and never waits; one short wait after a tool call, only next to a line; merged the same day (`7f109de`); signed on Linux, not on Windows 11 |
| `atrio-20261222-6` | the Architect's reading of 2.8's gated wording, before the CEO reads it | answered for the TL on 2026-12-22: four places to change and four small ones; the TL took changes 1 to 7 into the lane; the CEO approved the text the same day (`board/decisions/2026-12-22-go-v2-8-wording.md`); in v2.8 |
| `atrio-20261222-7` | a lighter boot: what a role must have read, which settings take weight away, and what waits | accepted by the CTO on 2026-12-22; the settings are applied (`fee4416`), the saving is not measured yet; the rules of part 1 go into 2.8 |
| `atrio-20261222-11` | can gate 1 hold a new record in a turn that already goes on after a block, and never loop | answered for the CTO on 2026-12-22: yes, at most three blocks by the gauge's own count; the limit is fair as it stands, and a mend costs both signings again; nothing built, the choice is the CEO's |
| `atrio-20261222-15` | what the plugin still needs before version 3, what can start before v2.8's tag, and the CEO's choice of one standard for each project or one for the machine | accepted by the CTO on 2026-12-22 (`atrio-20261222-15/cto/2`); nothing built from it yet; the choice (item 153) is the CEO's and is open |
| `atrio-20261222-9` | 2.8.1: two or more Team Leads, what would show that a second one pays, and the short road to the first outside user | accepted by the CTO on 2026-12-22; the gauge's part, `{seat}` in `state_file`, is merged (`7f109de`) and off until a project's config sets it; the words, the forms, the guard's refusals for named seats and the warning when two Team Leads' briefs share an area are in v2.8 |
| `atrio-20261214-4` | two clarity fixes to the standard, for v2.5: who has the last word on an architecture question (§2 against §3 and §6), and a short "work cycle" section | answered for the CTO on 2026-12-14, the first consult under v2.4's §4 step 1; the CEO chose its recommended reading and v2.5 the same day; merged at `3ceb297` as brief `atrio-20261214-5`, with the page's text and one sentence more (its forward line) |
| `atrio-20261214-1-tl-1` | for pricing three briefs (the guard and merge tool in an adopting project, numbered releases, the roadmap-page skill): where the tracked copy lives, whether to rebase the parked setup check, what the drill must run live, how this repository's windows stay on `main`, where release notes live, Node or Python, and which files the lanes share | answered on 2026-12-14 for the TL's estimate; nothing built; one scope question in it is the CTO's (the merge tool's values fixed to this repository) |

## What is not here

- The Architect's working state is `board/state/architect.md`: what is in flight, messages, lessons, procedures.
- A view across several projects on one machine belongs in the private installation folder, never in a public
  repository. None is kept yet (backlog item 31).
- Machine facts (the interpreter, model ids, measured prices) are in the private installation profile.

## Keeping it

A new page, finding or consult gets its line here in the commit that adds it. A finding's or a consult's last
column changes when its state does. If a question in the first table has no page, that is a gap to fill or a
finding to record.
