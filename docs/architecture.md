# The architecture's standing rules

The rules of this repository's architecture that outlast a task, in one place. STANDARD sections 3 and 4 give them
to the Architect to decide and record, and say that a rule binds once it is in the docs. This page is where they are
recorded. A change that departs from a rule here without citing it is a finding of its reader.

**How to read it.** Each rule names where it was decided: a decision of the CEO, a ruling of the CTO, a consult,
the standard, or "the Architect" with a date for a rule decided here. A rule held by a mechanism names it. The last
section lists habits that are not rules yet.

**How a rule changes.** A task that needs to depart from a rule asks before building. The Architect then
changes the rule here with a dated line, records an exception, or says no. A change that costs more than the directive
says, or means something else, goes to the CTO first and needs a new final word of the CEO.
**Section signs:** where a rule's record names a section of the standard with the sign §, it means the standard before
2.10.

First written on 2026-12-14, from the pages and records it cites. The detail of each mechanism stays in its own
page; this page states the rule and points there.

**Its five numbered headings are held by a test** since 2026-12-15. Every project that `/atrio` sets up gets a
rules page with the same five (`skills/atrio/templates/architecture.md`), and
`skills/atrio/test_atrio_templates.py` holds the template equal to this page's headings, word for word. A heading
here changes only together with the template, on a branch, and never in a docs-only commit.

## 1. The module map and its boundaries

| Module | What it is | Its page |
|---|---|---|
| `skills/atrio/` | the standard, `/atrio`, the release note, the example profile, the adoption script, the program that moves a project with roles of its own and takes it back (`atrio_bring.py`), the program that names the newest release and installs exactly that one on a yes (`atrio_fetch.py`, since T-38, in no release yet; that release's own installer does the work), the templates of the board and of the role pages, and the delivered copy of the programs a project gets | `adopting.md`, `adopting-existing-roles.md`, `releases.md` |
| `skills/compaction-roleopt/` | the context gauge and the skill that installs it | `gauge-failures.md`, `seat-files.md` |
| `skills/roadmap-page/` | the roadmap page: a template, a fill script, a check | its own `SKILL.md` |
| `tools/` | the guard's unit (`atrio_guard.py`, `atrio_paths.py`, `merge.py`, `premerge.py`, `atrio_check.py`; the path module is also the one way the tools run git), the CEO's asks as files (`atrio_asks.py`), the log of decisions (`atrio_log.py`), the meeting window (`atrio_meeting.py`), the spend report (`atrio_spend.py`), the command that records a reader's verdict (`record_review.py`), the task tickets and their queue (`atrio_tasks.py`; all of these travel into a project, rule 2), the program that records the CEO's final word from what the CEO typed (`final_word.py`, which does not travel; in force here from 2026-12-31 on), the CEO's status page (`atrio_status.py`, which does not travel; it draws with the roadmap page's scripts), the program that cuts the suite into parts and judges them (`check_parts.py`: for the public check, and since T-67 for a merge's suite on this computer; it does not travel), the program for the plain session that builds a risky task beside the team (`atrio_plain.py`, which does not travel; it reads the forbidden commands through the guard), the signing run's harness (`signing/`), the rename tools, the cut-over's rehearsal script, their tests and the installer's | `atrio-guard.md`, `path-classes.md`, `merge-tool.md`, `atrio-check.md`, `tasks.md`, `meeting.md`, `status.md` |
| `install.py`, `install.ps1` | the installer | `adopting.md`, `releases.md` |
| `plugins/`, with `tools/build_plugin.py` and `tools/plugin_check.py` | the tracked sources of the plugins (a manifest, a README, the licence), the builder that adds the skills, the check | `adopting.md`, `releases.md` |
| `.github/workflows/check.yml` | the public check: the suite, in parts that a last job holds against the whole (`tools/check_parts.py`), and the plugins. A full run is on Ubuntu, Windows and macOS runners, a small one on Ubuntu alone (rule 12) | `adopting.md`, "Status" |
| `docs/`, `board/` | the architecture's record; the organisation's records | `INDEX.md`; STANDARD sections 2 and 8 |
| `.claude/` | this repository's own trio: role skills, agent definitions, the guard's config, the profile | STANDARD section 3; `atrio-guard.md` |

The boundaries:

1. **One place decides a path's class, and one place runs git.** `tools/atrio_paths.py` is imported by the guard,
   the merge tool and the setup check; none of them classes a path itself. The lists live only in
   `.claude/atrio.json`. Held by: the module's tests. Decided: `consults/ceo-trio-20261211-1-20.md`;
   `path-classes.md`. Since 2026-12-18 (`7c11ace`) the same module holds `run_git`: every git call of the tools,
   the skills' scripts and their tests goes through it, so no inherited variable can point git at another
   repository than the one the call names. A script that must run alone (`install.py`, the roadmap page's
   `git_hours.py`, and since `2bf5064` the gauge, for the one git call of its `handed-off` command) holds a copy. Held by: `tools/test_git_env.py`, with the scan's limits it names. Decided: the
   CTO, `atrio-20261216-2/cto/57`, on finding A16 (`architect-findings.md`).
2. **What a project gets moves together: eleven programs and the standard.** `atrio_adopt.py copy` puts the programs
   into the project's `.claude/atrio/tools/` and the standard, byte for byte, to `.claude/atrio/STANDARD.md`, with one
   record of their hashes. All of them are written or none, and a newer release on the machine changes none of them
   until `--replace`. **A standard that the CEO changed there is recorded as the project's own** (`atrio_adopt.py keep`,
   the record's key `own`): `--replace` leaves it where the release changed no word of the rules, and else stops, until the
   CEO takes the release's (`--drop-own`). A program is never a project's own. `tools/` is the programs' home; `skills/atrio/tools/` is a delivered copy: a change is made in
   `tools/` and copied, never the other way. The list stands in `atrio_adopt.py` and in `atrio_check.py`, both as
   `UNIT`. `tools/merge_github.py` is not on it: it knows only this repository's check. Held by: tests, for the two
   lists and for the copy's bytes. Decided: `consults/atrio-20261214-1-tl-1.md` (forward line of 2026-12-14); the CTO's
   brief `atrio-20261214-1`; for the standard the CEO, `board/decisions/2026-12-23-yes-to-seven-asks.md` (CEO-4); built
   in ticket T-32 (`53e1435b`), the key `own` in T-41 (`a06371b0`), and in no release yet.
3. **A release delivers `skills/` and nothing else.** Every folder there that holds a `SKILL.md` is a skill and is
   linked; anything a project needs from this repository travels inside a skill folder. Decided: brief
   `atrio-20261214-2`; `releases.md`. Since 2026-12-21 (`882976c`) a plugin is a second carrier of the same folder:
   it is built from `skills/` at the release's tag, its skills are never tracked a second time, and it ships no hook.
   Held by: `tools/test_build_plugin.py`, for the sources. Decided: the CEO,
   `board/decisions/2026-12-21-duet-report-choices.md` and `2026-12-21-go-plugin-pr6.md`.
4. **The gauge holds a role's own cycle and fails open; the guard, the merge tool and the setup check hold
   authority, refuse and never guess, and fail closed.** The two kinds are not put in one script. Until
   2026-12-18 the rule was that the gauge only watches and that no check that can refuse is added to it
   (`consults/ceo-trio-20261211-2-2.md`; the Architect, 2026-12-14, `consults/atrio-20261214-9.md`, section 5).
   Changed on 2026-12-18 by `consults/atrio-20261218-1.md` (the revision's six gates; the CEO's go for the full
   build, `atrio-20261216-2/cto/51`): the gauge may hold a role to its own hand-over cycle, at a turn's end, a
   compaction, a hand-over, a spawn, a large read and a boot. Four limits bind every gate: it acts at the level
   of a tool or of the role's own command, never by reading a shell command; a fault inside it is logged, said
   once and lets the call through; it is cleared by the act it asks for, or it is bounded; and it never decides
   who may write, spawn, message, merge or push, which stays the guard's and the merge tool's. The gates merged
   on 2026-12-18 (`2bf5064`), and the lane's second review held them to the four limits
   (`board/reviews/issue-atrio-20261216-2-gates-e87ad4d2.md`). They are switched on in this repository's role windows since
   2026-12-19 (`c08b12a`), and in no other project (`gauge-failures.md`, "The gates").
5. **Only the gauge's prompt hook writes a seat file; the guard only reads it,** through one reader and a contract
   of two fields. Held by: the gauge's lock and its tests, the guard's tests. Decided: STANDARD §1;
   `consults/atrio-20261212-4-tl-2.md`, section 2; `seat-files.md`.
6. **The board is main-only.** No branch carries a path under `board/`; the roles write it directly on `main`.
   Held by: the merge tool. Decided: `merge-tool.md`, "What the tool trusts"; the CEO,
   `board/decisions/2026-12-12-revision-decisions-and-guard.md`, for what a board-only move of `main` costs a run.
7. **Everything the merge tool trusts is read from origin's integration branch,** never from the branch under
   review or a working tree. The one exception is the name of that branch. Held by: the merge tool's tests.
   Decided: `consults/ceo-trio-20261211-1-3.md`; `merge-tool.md`.
8. **`.claude/` at any depth, and the files that configure a session or a checkout, are governing** in every
   project: they change only in a window the CEO opens. Held by: the guards and the merge tool's required
   patterns. Decided: STANDARD §2 I6; the CEO, `board/decisions/2026-12-11-instruction-files.md`,
   `2026-12-11-nested-governing-files.md`, `2026-12-11-gitattributes-governing.md`.
9. **Machine facts live only in the private installation profile.** A tracked file never holds a machine path; a
   tracked hook names its interpreter through a variable. Decided: the standard's three layers; the project
   profile's hard rules.
10. **`README.md`, `docs/vision.md` and `docs/diagrams/` are the CEO's.** No role edits, moves or renames them; a
    wording goes through the CTO. `docs/vision.md` is the long README, moved there on 2026-12-15 when his short
    one replaced it, and `CLAUDE.md` names both as his vision. Held by: since 2026-12-16 `.claude/atrio.json`
    classes `README.md` and `docs/vision.md` CEO-gated (backlog item 75), so a change to either merges only on his
    recorded go; `docs/diagrams/` is docs-class, so this rule holds it as policy only. Decided: the CEO,
    `board/decisions/2026-12-14-ceo-duet-merges.md`, `2026-12-15-readme-replacement.md`, `2026-12-15-readme-picks.md`.
11. **No file written into a project names a plugin's own folder,** because that folder moves at every update. What a
    project must reach on the machine is copied to a stable path under `atrio/` in the config folder, and the project
    names that path: since T-32 only the gauge, `gauge/roleopt_gauge.py`. The standard is no longer among them: each
    project has its own (rule 2), and a copy that lies in the config folder from before is left alone. Held by:
    `tools/plugin_check.py`, for the gauge's hooks across an update and for no standard in the config folder. Decided: the CEO's go on the plugin,
    `2026-12-21-go-plugin-pr6.md`; for the standard, CEO-4 (finding A21).
12. **The public check is evidence, not a gate, unless a merge run asks for it.** It holds no secret, signs in nowhere
    and calls no model. A merge rests on the tool's own required check, or, with `--on-github`, on this check of exactly
    the merge commit (`merge-tool.md`, "The check on GitHub"). By v2.8's workflow file a push that changes
    only `board/` starts no run, and a newer push to an issue branch ends that branch's older run; a run on `main` is
    never ended by a newer one (`board/decisions/2026-12-22-go-v2-8-public-check-triggers.md`).
    **Since T-70 (`f13572b9`) a run is full or small.** Full, on all three systems: the passing branch of a merge by
    GitHub's road, `main` after a merge that ran its tests on this computer, a pull request, a start by hand, and a push
    whose last message holds `[all systems]`. Every other run is small, Linux alone, and names its last job differently,
    so the merge tool never takes it for a full one. Held by: `tools/test_public_check_triggers.py`. Decided:
    `merge-tool.md`; the CEO, `board/decisions/2026-12-13-launch-2027-and-platforms.md`, for running it, and
    `2027-01-01-go-t-70-the-public-check.md`, for the two kinds; `consults/T-70.md`.

## 2. Conventions

1. **Python, standard library only;** pytest for tests; PowerShell only for the Windows wrapper of the installer.
   Decided: the project profile.
2. **Every tool change has tests. A change that touches a hook also has a live test,** which only the TL runs, in
   the capped form. Decided: the project profile; `board/decisions/2026-12-11-guard-claude-starts.md`.
3. **A bad config refuses; it is never read as its default.** A malformed key of the guard's config stops the
   merge tool, the guard and the setup check with the reason. Decided: the reviews of the merge tool and the
   config keys; `merge-tool.md`. A key that one tool alone reads refuses there: `final_word_from` in the task tool, and
   in the guard for a directive only, so that a slip in it does not stop a role's other writes. Decided: the Architect,
   2026-12-26, on the second reader of ticket T-29.
4. **Two kinds of page.** An active page says what is true now and is corrected after every merge. A record says
   what was found or advised on its day; it gains dated lines at its end and is never rewritten. Decided:
   STANDARD §13 rule 5; `INDEX.md`.
5. **Nothing is described as live before it is merged and tested.** "Armed" and "verified" cite what was seen;
   "verified" stands only beside a live observation. Decided: STANDARD §11; `atrio-check.md`; `facts.md`.
6. **A behaviour of Claude Code is asserted only with a test or a citation,** and recorded in `harness-facts.md`
   with its version. Decided: the project profile's hard rules.
7. **Names:** "ATRIO" for the brand and titles, "atrio" for technical names. Upper case stands in a technical name
   only as the start of an environment variable's name, as in `ATRIO_PY`. The product's older name appears in no
   tracked path. Held by: the name check (`tools/rename/`), which every merge runs.
   Decided: the CEO, `board/decisions/2026-12-11-atrio-casing.md`, `2026-12-11-atrio-rebrand.md`.
8. **A CEO-gated, governing or instruction file holds only text a terminal shows,** and no instruction file pulls
   in another file. Held by: the merge tool. Decided: the CEO,
   `board/decisions/2026-12-11-invisible-text.md`, `2026-12-11-lane-c-import-check.md`.
9. **The repository is public:** no personal data, machine paths, secrets or another project's internals in a
   tracked file or a commit. Commits are written for an outside reader. Decided: `CLAUDE.md`.
10. **No task gets an estimate beforehand; its size takes that place.** What a task used is read from the records
    afterwards, in tokens, and is not shown to the CEO. Decided: the CEO,
    `board/decisions/2026-12-25-yes-the-additions-and-no-estimate-beforehand.md`; before it
    `2026-12-12-tokens-and-org-shape.md`.
11. **Work happens on `issue/<slug>` branches in worktrees; a branch stays linear** (it is never updated by
    merging `main` into it). Held by: the merge tool. Decided: the project profile; `merge-tool.md`.
    **A lane's worktree is disposable once its head is merged:** what must survive is committed, on the board, or outside
    the worktree, an ignored file included. After the merge has landed, the merge tool may delete the lane's branch on
    origin and its local branch, each only while it is at the merged head. A local branch that a worktree has checked
    out stays with it. A branch that was never on origin is not named to origin.
    **The merge tool removes no worktree and deletes no folder but its own scratch.** `git worktree remove` follows a
    junction out of the folder, takes a worktree nested inside with it, and says nothing of ignored files or of edits
    hidden by a git flag. Whoever clears a lane's worktree by hand looks for these first, and for a shell still open in it.
    Held by: nothing yet; the change is in review (backlog item 87). Decided: the Architect, on
    `atrio-20261222-6/tl/47` and, after the review of `db912a86` showed those losses, `tl/48`, 2026-12-22.
12. **A test that lists or walks this repository's own checkout carries the `real_checkout` marker.** Decided:
    `consults/atrio-20261213-4-tl-2.md`; `pytest.ini`.
13. **`docs/facts.md` has fixed headings and changes one commit at a time; a page in `docs/` is not renamed or
    moved** without the CEO hearing first, because the website links both. Decided: the CEO,
    `board/decisions/2026-12-13-launch-2027-and-platforms.md`.
14. **A template that carries the standard's words is tied to them by a test.** Without the test it is prose in
    another file. Held by: `skills/atrio/test_atrio_templates.py`, since `205d6db`. Decided: the Architect,
    2026-12-14 (`consults/atrio-20261214-9.md`, section 4); the CTO ruled it into brief `atrio-20261214-8`.
15. **A step that writes into a project keeps what is there.** `atrio_adopt.py` replaces no file of the project
    by itself: a copy that differs stops it (replacing it is an upgrade, asked for by name), an existing hook is
    left as it is, and the board step writes only what is absent. The step `roles` writes all its files or none, stops at a
    page that differs, and never changes a settings file that is there; it names what no longer fits (T-33). **The one exception is the move of a project with roles of its own** (`atrio_bring.py`, T-42): it takes old pages and hook
    lines out, each on the CEO's word, saves first what git does not hold, and has one command back. Held by: the tests of both. Decided: `board/decisions/2026-12-12-guard-delivery-road.md`; briefs
    `atrio-20261214-1` and `atrio-20261214-8`.
16. **The context plan has one vocabulary, and it lives in two pages:** the lines a role works by in `gauge.md`, the
    amounts between them in `gauge-failures.md`, "The lines, by the rule" (until 2.10 in STANDARD §8). Every tracked text, every line the gauge prints and every page here uses those names: the boot load,
    the working room, the short-step line, the step limit, the hand-over line, the hand-over room, the reserve,
    the compaction point, the harness gap, the auto-compact setting; the effective range for zero to the
    hand-over line; the context plan for the whole. The earlier working names (the warning, M, S, C) stay only in
    records, which are not rewritten. Each value is sorted as one of three kinds, and the kind fixes how it is
    set: a load is 1.3 times its measured average; an allowance is the same and never below the largest measured;
    a limit is a percentile, a rule a role keeps and not a size it needs. A value that is none of these says what
    it is: chosen, derived, or the harness's. Decided: the CEO, `board/decisions/2026-12-18-named-context-lines.md`
    (consults `atrio-20261218-3` and `atrio-20261218-4`); in the standard since `63beb2d`, in the gauge's rule for the lines since `6d5dff9`. The
    gauge page's capacity section, the last to say otherwise, was trued up on 2026-12-19.
17. **The gauge's settings carry token amounts only.** A line is never set by a percent: each is a fixed number
    of tokens under the auto-compact setting, and the one number a project or a profile gives is that setting
    (`autocompact`). The old keys (`usable_tokens`, `compacts_at`, a role's `hand_off_at`) are read for one release
    and then go: the first two still imply a setting where no `autocompact` is given, the third places no line and
    is noted. Held by: the gauge's tests. Decided: the CEO,
    `board/decisions/2026-12-18-named-context-lines.md` (consult `atrio-20261218-3`); built in Lane Lines
    (`6d5dff9`). The old keys are read through the v2.7 releases only; v3.0 drops them, and
    its release note says so (the CTO, `atrio-20261218-3/cto`, 2026-12-18; backlog item 130).
18. **A gate never waits for the transcript.** The harness writes a reply there only when the whole reply is complete,
    so a tool hook can start before its own call's entry exists, and a wait would last as long as the reply does. A
    gate judges at once: on its own call's entry where that is there, else on an estimate that leans high, and its
    refusal says which. Only once a refusal is decided and saved may its hook wait, for a line that the refusal then
    carries (rule 19); the wait never changes the judgement. Held by:
    `skills/compaction-roleopt/test_roleopt_late_reading.py`. Decided: the Architect, 2026-12-22
    (`consults/atrio-20261219-1.md`); built in Lane Gauge272 (`7f109de`). The wait after a refusal: the Architect,
    2026-12-26, built in ticket T-27.
19. **No wait for the transcript is held inside the gauge's state lock.** The lock gives up after about 2.5 seconds, and
    a hook that does not get it skips its reading, so a wait inside it would cost parallel calls theirs without a word.
    There are two such waits, with one bound: the post-tool hook's, and the pre-tool hook's after gate 4 or 5 has
    refused. Each is taken outside the lock, only next to a line not yet said, for 1 second at most, and never in a
    sub-agent's call. After a refusal, "next to" begins 6,000 tokens under the line, since an estimate can be too low.
    Short retries of the state file's own read and write stay inside the lock. Held by: the same tests. Decided and
    built with rule 18.

## 3. The interfaces between modules

A change to any of these is a change to a public interface: the Architect is consulted before it is built:
such a task is risky (STANDARD section 2).

| Interface | Written by | Read by | Its page |
|---|---|---|---|
| `.claude/atrio.json`: the path lists, `main_only`, `allowed_text`, the write allowlists, the Team Lead's `worktree_code`, the read-only agent types, the sub-agent entries, the merge tool's three keys, and `final_word_from`, the day from which the CEO's final word is asked for | the CEO's `/atrio` window | the guard, the merge tool, the setup check; `final_word_from` the guard and `atrio_tasks.py` | `path-classes.md`, `atrio-guard.md`, `merge-tool.md`, `tasks.md` |
| The seat file: `session_id` and `replaced` | the gauge | the guard | `seat-files.md` |
| The name `{seat}` in a role's `state_file` and in its `write_allowlist` patterns, filled with the window's own seat | `atrio_adopt.py roles`; `/atrio`, when it opens a second Team Lead in a project from before 2.10 | the gauge; the guard | `seat-files.md` |
| The installation profile's block "Values the tools read" | the CEO | the gauge; the guard, for its `forbidden_commands` entry (since `e212cc8`), the guard's one file outside the project | `gauge-failures.md`, `atrio-guard.md` |
| `.claude/roleopt.json` | `atrio_adopt.py roles`; `/compaction-roleopt` | the gauge | `gauge-failures.md` |
| The front matter of a verdict, a waiver and a go | the TL; the CTO | the merge tool | `merge-tool.md`, "Record formats" |
| The merge tool's command line and its exit codes 0 to 5 | - | the TL, the role skills | `merge-tool.md`, "Use" |
| The guard's entries (`role`, `subagent`, `session`), its hook command and the form of its refusal | - | the tracked hooks, the merge tool's probe, the setup check | `atrio-guard.md`, `atrio-check.md` |
| The gauge's modes and commands (`prompt`, `post-tool`, `pre-compact`, `session-start`, `stop`, `pre-tool`; `status`, `seats`, `handed-off`, `booted`, `check`, `hooks`, `stable-copy`) | - | the local hooks, the role skills | `gauge-failures.md`, `seat-files.md` |
| The setup check's modes (`--before-arming`, `--print-hooks`, `--caps`, `--record FILE`) and its exit codes | - | `/atrio`, `atrio_adopt.py`; a role skill from before 2.10, at its boot | `atrio-check.md` |
| A record's form: the header keys and the part names of a review record, a consult's answer, a request for a consult and a decision file | the record's one writer (the CTO, the TL, the Architect) | the setup check's record mode; for a review's, a go's and a waiver's header, the merge tool | `atrio-check.md`, "The record mode"; `merge-tool.md`, "Record formats" |
| A record of the CEO's word: its header, with `by:` and the hash of its text | `final_word.py` alone | `atrio_tasks.py`, for an epic's `approved:` and a task's `from:` | `tasks.md`, "The CEO's final word" |
| `<TID>.steps` beside a ticket: one line of JSON for each `take`, `wait` and `built`, only ever added to; a private task has none | `atrio_tasks.py` alone | its commands `data` and `queue` | `task-data.md`, "Where the times come from" |
| `began:` and `ended:` in the header of a review's record | `record_review.py` alone | `atrio_tasks.py data`; the merge tool passes over them | `task-data.md`, "Where the times come from" |
| What `atrio_tasks.py data` prints: a form with a number, 1 today. A new key keeps the number; a key that goes or means something else raises it | `atrio_tasks.py` | every view of the tasks; none reads it yet | `task-data.md` |
| `atrio_adopt.py`'s commands (`copy`, `roles`, `drift`, `own`, `keep`, `arm`, `board`, `profile`) and its lists of templates | - | `/atrio` | `status-record.md`, "The guards and the merge tool in another project" |
| `atrio_bring.py`'s commands (`start --branch`, `in`, `back`), its exit codes, and its `NOTE` line: a `STOP` without one changed no file of the project | - | `/atrio`, section 9; the CEO, who types `in` and `back` in a terminal | `adopting-existing-roles.md`, the head of `atrio_bring.py` |
| `move.json`, in `atrio/moves/<project>-<date>/` of the config folder: what was saved, one entry with its answer for each old page and hook line, and how far the move is | `atrio_bring.py`; the answers the `/atrio` window | `atrio_bring.py` | the head of `atrio_bring.py`, `consults/T-42.md` |
| A project's `.claude/atrio/roles.json`, the values that fill its role pages and settings | the `/atrio` window | `atrio_adopt.py`, its steps `roles` and `board` | the head of `atrio_adopt.py`, `notes/project-copy.md` |
| A board template's headings, which carry the standard's words | a task's branch, tied by a test | `atrio_adopt.py board`; the cap check reads `BOARD.md` by name | `adopting.md`, `atrio-check.md` |
| `skills/atrio/RELEASE.md`'s `version:` line; a release folder's marker; a project's `upstream.json`, with the key `own` where the standard is the project's own | a release's branch; the installer; `atrio_adopt.py`, its commands `copy` and `keep` | the installer, `/atrio`; `upstream.json` also the setup check | `releases.md`, `adopting.md` |
| The installer's command line, the order in which it moves the links, and the text of its links | - | the README, adopters; `atrio_fetch.py`, which starts the `install.py` of the release it fetched with `--release` and `--config-dir`, and reads from the links whether a change broke off. A change of any of them also reaches each release that already carries the program | `adopting.md`, `releases.md`, `notes/fetch.md` |
| `atrio_fetch.py`'s commands (`look`, `get <tag> <commit>`) and its exit codes 0 to 4 | - | the CEO in a terminal; `/atrio` once T-63 is built | `adopting.md`, "Upgrade, go back, remove"; the head of `atrio_fetch.py` |
| A decision for the CEO, `<records>/asks/CEO-<n>.md`: its header, its parts, and the fixed words `brought back:` | `atrio_asks.py`; the CTO, for its text | the log, the status page, the setup check, the VS Code panel | `atrio-check.md` |
| `atrio/status/<project>.json` in the config folder: when the CEO last read a status, and its link | `atrio_status.py shown` | `atrio_status.py page` | `status.md` |
| The roadmap page's plan | a CTO; its short form `atrio_status.py` | the fill and check scripts | `skills/roadmap-page/references/data.md` |
| A message's id, `<brief-id>/<role>/<n>`; since v2.8 a named Team Lead seat writes its seat's name in the role's place | each sender | every role | the standard before 2.10 (§7); since 2.10 a message is one line with a path and needs no id |

Five rules about them (the fifth is at the end of this list):
1. **A record's header is the merge tool's; its body is the setup check's.** The merge tool reads the header of a
   verdict, a go and a waiver and never a body, and no check of form is a condition of a merge. The record mode
   reads a header through the merge tool's own reader, so the two cannot disagree about what counts. Held by: the
   record mode's tests. Decided: the Architect, 2026-12-15 (`consults/atrio-20261214-12.md`, "Who decides
   what"); built in brief `atrio-20261214-11`, lane R.
2. **One mode for a record's form.** A new form is one function and one entry in the check's table of forms, with
   its tests, never a new mode or a new script. Decided: the Architect, 2026-12-15 (the same consult).
3. **The merge tool takes four settings from a project and no more:** the integration branch, the required
   check, where the records live, and since 2026-12-26 the list `risky`, whose change needs two readers. Decided: the
   CTO, brief `atrio-20261214-1`, ruling `cto/2`; the fourth: the Architect, ticket T-6.
4. **A hook's command is written by a tool from one canon, never by hand,** and an existing hook is never
   rewritten. Decided: `consults/ceo-trio-20261211-2-29.md`; `board/decisions/2026-12-12-guard-delivery-road.md`.
5. **No template sits in a folder the merge tool reads.** The tool parses every `.md` file directly inside the
   reviews and the decisions folders, so a form's template lives in the board's `templates/` folder. Held by:
   the list of templates in `atrio_adopt.py`. Decided: the Architect, 2026-12-15
   (`consults/atrio-20261214-12.md`, section 3); built in brief `atrio-20261214-11`, lane T.

## 4. The dependency list

| Needed | For | Since |
|---|---|---|
| Python 3.13 or later, standard library only | the gauge, the guard's unit, the installer, the roadmap page's scripts | the start |
| Git; on Windows, Git for Windows and its `bash` | everything; the hooks run in `bash` | the start |
| Git 2.29 or later | the merge tool: its fetches leave `FETCH_HEAD` alone (`merge-tool.md`) | T-78 (`f9332bf6`), in no release yet |
| Claude Code 2.1.340 or later | the harness the standard is written for | `harness-facts.md` |
| pytest | the tests only | the start |

- **Nothing else, and a new dependency needs the CEO's go.** Decided: the project profile.
- **No Node, and no package from a registry.** The roadmap page's scripts were ported to Python for this, and its
  render test, which needed one, is not shipped. Decided: the CTO, brief `atrio-20261214-3`, ruling `cto/3`.
  **One exception, for the public check only:** its plugin job installs Claude Code and the Codex command line from
  npm, each pinned to a version, to check that the plugins install. Nothing delivered needs either. Decided: the CEO,
  `board/decisions/2026-12-21-go-plugin-pr6.md`.
- **A page the product draws makes no network request.** Decided: brief `atrio-20261214-3`; shown by its reviewer.
- **Ideas taken from others come with their notice** (`NOTICE`: Ponytail, MIT). Decided: `CLAUDE.md`.
- Not read for this page: the render script in `docs/diagrams/`, which is the CEO's and no part of the product.

## 5. Decisions

The architectural decisions in force, newest first, each with its record. A decision that a later one replaced is
kept in its record, not here.

| Decided | By | Record |
|---|---|---|
| Standard v2.10, in force in this repository and not released: every piece of work is a task with a ticket, one queue, the Team Lead builds, reading by size and risk, two readers for risky work. It replaces what the two rows below say of briefs and lanes | the CEO, 2026-12-25 | `board/decisions/2026-12-25-directive-atrio-2-10.md`, `2026-12-25-directive-everything-is-a-task.md`, `2026-12-25-yes-the-words-of-2-10.md` |
| Each project has its own standard, copied and renewed together with the programs; built in T-32, not released | the CEO, 2026-12-23 | `board/decisions/2026-12-23-yes-to-seven-asks.md` (CEO-4); `consults/atrio-20261222-22-3.md`, `consults/T-18.md` |
| Standard v2.8, in force since its release tag of 2026-12-22: the Team Lead runs its brief alone and reports at milestones; each lane has a contract of what it requires and ensures; a further Team Lead is a named seat, opened only on the CEO's word | the CEO, 2026-12-22 | `board/decisions/2026-12-22-go-v2-8-wording.md`, `2026-12-22-go-v2-8-several-team-leads-wording.md`; `consults/atrio-20261222-6.md`, `atrio-20261222-9.md`; briefs `atrio-20261222-6` and `atrio-20261222-12` |
| Standard v2.6: a brief in two halves (the CTO's file, the TL's lane file), the full form by the size of the work, a protocol at every handoff, three habits as rules. In force since 2026-12-15, with its four templates and the check's record mode | the CEO, 2026-12-14 | `board/decisions/2026-12-14-brief-building-for-the-release.md`; `consults/atrio-20261214-10.md`, `atrio-20261214-12.md`, `atrio-20261214-11-tl-1.md`; brief `atrio-20261214-11` |
| Each role has the last word by scope: the Architect on these rules, the TL inside its brief, the CTO on spend and order | the CEO, 2026-12-14 | `board/decisions/2026-12-14-standard-v2-5.md`; `consults/atrio-20261214-4.md` |
| The board's skeleton and the cap check: templates tied to the standard by a test; the cap check a mode of the setup check that warns and never blocks. Built: merged on 2026-12-15 at `a289abd` and `205d6db` | the CTO, 2026-12-14 | `consults/atrio-20261214-9.md`; brief `atrio-20261214-8` |
| The programs a project gets are delivered as a tested copy inside the `/atrio` skill; a project's record of them hashes each file with line endings folded | the CTO's brief, 2026-12-14 | `consults/atrio-20261214-1-tl-1.md` |
| Review records may live on another branch in an adopting project, with two named limits; here they stay on `main` | the CTO, 2026-12-14 | brief `atrio-20261214-1`, ruling `cto/3`; `merge-tool.md` |
| A release is a tag; a machine installs an extracted folder, never a second checkout; with no tag the installer installs from the clone and says so | the CTO's brief, 2026-12-14 | `releases.md` |
| One merge run at a time per checkout; a base that moved on the board only is merged again without the required check. Here the tests that read the board run once more, on the first new base only; does the board alone move again, their result stands, for up to ten tries, and every other check is made before each push. With a project's own check no test runs again. The merge commit says which base was tested | the CEO, 2026-12-12, and 2027-01-01 for a project's own check; built 2026-12-14, in T-68 (`525b0f0c`) and in T-79 (`ba86138a`) | `board/decisions/2026-12-12-revision-decisions-and-guard.md`, `2027-01-01-yes-a-projects-own-tests-run-once-when-only-the-board-moved.md`, `2027-01-01-yes-ceo-85-and-86-and-fewer-technical-questions.md`; `merge-tool.md` |
| The context line in percent of the model's own window, with a floor per role window | the CEO, 2026-12-13 | `board/decisions/2026-12-13-ci-standard-copy-credential-and-percent.md`; `consults/atrio-20261213-2.md` |
| Linux, macOS and the plugin: the order and the support words | the CEO, 2026-12-13 | `board/decisions/2026-12-13-launch-2027-and-platforms.md`; `consults/atrio-20261213-1.md` |
| A project's guard is a tracked copy in that project, armed by `/atrio`; an installer or a plugin only carries the files | the CEO, 2026-12-12 | `board/decisions/2026-12-12-guard-delivery-road.md` |
| The setup check compares hooks with a canon, by equality | the CEO, 2026-12-12 | `consults/ceo-trio-20261211-2-29.md` |
| A guard's bypass that needs a crafted input is a named limit, not a defect | the CEO, 2026-12-11 | `board/decisions/2026-12-11-guard-review-bar.md` |
| The board contract: one writer per record | the CEO, 2026-12-11 | `board/decisions/2026-12-11-board-contract.md`; STANDARD sections 3 and 8 |

## Practice, not yet decided

Habits of this repository that no record makes a rule. A brief may depart from one without asking; whoever finds
one worth keeping says so.

- The checkout's files have CRLF line endings.
- Docs and code pushes are held by message while a merge run is on (finding A11).
- The Architect keeps one index of the docs (`INDEX.md`).

A state file is kept current between hand-overs: that is the standard's rule (its opening), not this page's.

## Not covered

- The rules of the organisation itself: they are the standard's.
- A rule for a part not built yet (a live role on Linux or macOS, the plugin's listing): it is written here when the
  part merges.
