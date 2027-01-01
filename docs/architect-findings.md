# The Architect's findings

Written only by the Architect (STANDARD §13, rule 4). Each finding is recorded here and pointed to; the CTO lists it
for ranking. A finding is a record: after it is sent it gains dated lines and is not rewritten. Findings A1 to A7
predate this file and are in `board/BACKLOG.md`.

## A8 (2026-12-11): an idle compaction comes with no hand-over, and the standard does not know it exists

**For backlog item 16.** The facts are in `docs/harness-facts.md` (the idle-compaction rows), each with its source.

**What happens.** Claude Code compacts a session that has sat idle for about an hour once its context is past a
threshold, 200,000 tokens by default. A role window runs up to about 650,000, so most waits of an hour or more end in
one. The window then runs nothing until a turn starts.

**What that breaks.**
1. **No hand-over is written first.** STANDARD §8 assumes one road to a compaction: the gauge's 60 % line, the
   old-to-new, then the compaction near 65 %. An idle compaction can come at any fill above the threshold, so the
   state file is as old as the last hand-over. The boot's reconcile step did cover it in the case seen: this window
   rebuilt its picture from git and the board. But every lesson, unacknowledged message and handled message id since
   the last hand-over lives only in the summary.
2. **The window does not boot by itself.** It boots with its next turn. A peer's message starts that turn (seen
   twice). Whether a finished sub-agent's notice does is not tested.

**A doubt about item 16's reading, labelled as a guess.** An idle window is one that waits for an event. If the event
comes (a message, a sub-agent's result, a prompt), the turn starts and the re-boot line comes with it. So the two
quiet hours may have had a second cause: no event came, because the reviewers the TL waited for had hung (item 17)
and no role was awake to message another. I did not read the transcripts, so this is a guess to check, not a finding.

**Options.**
1. **Keep idle compaction and treat it as an ordinary compaction** *(recommended)*:
   - a role rewrites its state file before a wait it expects to be long, not only at the 60 % line;
   - the boot's check-in to the other roles (§8, boot step 3) stays as it is: it is what wakes them;
   - one live test settles whether a sub-agent's notice wakes a compacted window.

   Cost: a local procedure in each role's state file and one test. Nothing governing changes.
2. **Turn it off for role windows** (`"idleCompaction": false` in machine-local settings, Claude Code 2.1.290 or
   later). No compaction arrives unannounced. The price: after any pause longer than the cache lifetime, the next
   message sends the whole history uncached, up to about 650,000 tokens. That price is the reason the feature exists.
   It should be measured before this is chosen (backlog item 7 reads cost).
3. **Have the window wake itself** with an `asyncRewake` hook. The docs describe the hook but not which events accept
   it, and a window that wakes with nothing to do pays for a boot that helps nobody. Not recommended without a need.

**For the standard's next revision** (it is frozen, so this is for the CEO through the CTO): §8 says "Compaction fires
near 65 %". Recommended text: name the second road, an idle compaction at any fill, and say that the boot is the same
and that the state file may then be older than the window's last work.

**2026-12-11, later: a day of transcripts, read.** The three role windows of this repository had seven compactions
between them on 2026-12-11 (Claude Code 2.1.345). Every one was an idle compaction:

| Window | Compactions | Tokens at each | Idle before each |
|---|---|---|---|
| Architect | 4 | 479,000, 322,000, 279,000, 263,000 | 54 to 55 minutes |
| one Opus window | 2 | 501,000, 210,000 | 54 minutes |
| the other Opus window | 1 | 410,000 | 54 minutes |

"Idle before each" is the time from the window's last turn entry to the compaction's record, less the compaction's
own run of about a minute to a minute and a half.

- The gauge's 60 % line (about 580,000 tokens) did not fire once in any of the three windows, and no compaction came
  near the 65 % point. Each window was launched with the `--autocompact` flag, and the gauge's `status` reports this
  window healthy.
- So the re-boot half of the in-place cycle has run here seven times, and the hand-over half has not run here at
  all. In this repository the cycle rests, for that half, on the gauge's tests and on the live test recorded in
  `docs/harness-facts.md`, not on a day's use.
- A window that works in bursts with waits of an hour between them never reaches the line: each wait resets it to
  about 70,000 tokens.

The recommendation stands, with more weight on its first point: with this way of working, the state file written
before a wait **is** the hand-over. For backlog item 16 and the evidence item ranked at `f3f07ed`.

**2026-12-11, later still: the hand-over half ran once, and it held.** Soon after the lines above were written, one
window worked straight through to the line. From its transcript (Claude Code 2.1.345):

| Step | What the record shows |
|---|---|
| The line | the gauge's 55 % warning, then the 60 % line |
| The hand-over | the old-to-new skill invoked two seconds after the line; the state file committed and the window marked handed over about a minute later |
| The compaction | 39 minutes later, in the middle of a turn, at 617,714 tokens: 64 % of the gauge's window, about 32,000 below the launch flag's number |
| The re-boot | the gauge's line named the hand-over as the record; the role skill was invoked two seconds later with no prompt typed, and the window checked in with the other roles |

So the whole cycle of STANDARD §8 has now been seen once in this repository's own windows, and it did what the
standard says. Two things to keep in mind:
- **39 minutes of work came between the hand-over and the compaction.** What a role does in that stretch is carried
  only by the summary, which the gauge asks to hold "only what was done or decided after the hand-over". A role that
  ends a piece of work in that stretch should still write it to its state file.
- **It is one run, in one window.** The count for the day is eight compactions: seven idle ones and this one.

**2026-12-12: read for a second full run; there is none yet.** The three role windows of 2026-12-11 were read again
from their transcripts, to the moment each retired at the cut-over. A second window did reach the line that
evening: it invoked its old-to-new skill and marked itself handed over 34 seconds later. No compaction followed in
the four and a half hours before it retired, so that run shows the hand-over half only. The count stands: the whole
cycle has been seen once in this repository's own windows, on Claude Code 2.1.345, and not yet on 2.1.346. Two
fixture runs of the persistence lane show the same order of steps; they are that lane's to record when its live
results come.

## A9 (2026-12-11): an armed guard can lock the whole project, and no page says how to get back in

**Found while answering consult `ceo-trio-20261211-4/cto/1`; it is not about the rename only.**

Once the arming patch is applied, `.claude/settings.json` runs the sub-agent guard on every tool call of every
session in the project, and blocks the call when the command fails (`docs/trio-guard.md`). So any change on `main`
that stops the script from starting locks every window at once: a renamed or deleted `tools/trio_guard.py`, a syntax
error in it or in `tools/trio_paths.py`, a missing interpreter variable. The governance window is locked too, and it
is the only one allowed to repair `.claude/settings.json`. This is the price of failing closed, and it is the right
price; what is missing is the road back.

**Recommended, for the arming lane (brief `ceo-trio-20261211-1`, lane D) before it is applied:**
1. `docs/trio-guard.md` gains a short "Locked out" section: open a window outside the project's folder, where the
   project's hooks do not run, and fix or revert from there. I can write it; it needs one live test first, that a
   session started one folder up is in fact not subject to the project's hooks.
2. The merge tool's required check already runs the suite on the merge result. Add one check to it: the guard's
   script starts and answers a harmless call, on the merge result. A broken guard then cannot reach `main`.

- **2026-12-11.** Ranked by the CTO as backlog item 18 (P0); it gates the arming lane. The TL runs the live test,
  and the "Locked out" section is written from its result.
- **2026-12-11.** The first live test gave half an answer. Inside the project's folder the hooks ran, as expected.
  The run from one folder up never started: it waited on a permission prompt and was stopped. So the section is
  not written yet. What the documentation adds, read the same day (`docs/harness-facts.md`):
  - Project settings are read from the session's own working folder. That implies a window one folder up is free
    of the project's hooks; the docs do not say it in those words, so it stays a question until the test runs.
  - A session that moves into the project with `/cd` reads the project's settings from then on. A repair window
    must work from outside and never `/cd` in.
  - `"disableAllHooks": true` in the project's local settings file outranks the committed file, and settings
    edits reach running sessions. If a test confirms both, one line written from outside frees every window in
    place. It also silences the gauge's hooks, so it comes out again once the guard is repaired.
- **2026-12-11.** The live test ran and confirmed both roads: a session started one folder up runs none of the
  project's hooks, and the local line switches them off for a session inside. `docs/trio-guard.md` now has its
  "Locked out" section, with the runs and what was not tested. The CTO's condition is in it: the local line
  switches every guard off, so it is for the CEO's repair only and no role writes it. Recommendation 1 is done;
  recommendation 2 (the merge tool's start-up check) is planned as lane N2b of brief `ceo-trio-20261211-4`.
- **2026-12-12.** Both recommendations are done, and the guards are armed (`393f487`). Recommendation 2 is built:
  the merge tool proves on each merge result that the guard starts and answers, before the suite
  (`docs/merge-tool.md`, "The guard must start"). At the cut-over the lock-out drill ran again under the armed
  ATRIO names and passed (`board/briefs/ceo-trio-20261211-4/cutover-record.md`, runs R1 to R3). What the probe does
  not cover: a change made directly in the main checkout, and a missing interpreter variable on one machine; for
  those the road back is the "Locked out" section. The files this finding names are today's `docs/atrio-guard.md`,
  `tools/atrio_guard.py` and `tools/atrio_paths.py`.

## A10 (2026-12-11): the standard ties a project's role names to one machine's folder name

STANDARD §1 says `<p>` is the project's folder name in lower case, and `/trio` reads it from the folder. The role
skills, the agent types, the config keys and the brief ids all carry `<p>`, and all of them are tracked. So the
tracked names depend on what one checkout's folder happens to be called: two clones in differently named folders
would disagree about the project's own role commands, and renaming a folder (as the ATRIO cut-over must) becomes a
governing change. Nothing is broken today.

**Recommended, at the standard's next revision** (it is frozen, so this is for the CEO through the CTO): `<p>` is a
name the project records once, in its config, and `/trio` proposes the folder's name only as the default.

- **2026-12-11.** Ranked by the CTO as backlog item 19 (P2), for the standard's next revision.
- **2026-12-12.** The cost was paid once: at the cut-over to ATRIO the folder had to be renamed as its own stage,
  after the governing patch, with every role window closed. `/trio` above is today's `/atrio`. The recommendation
  stands.

## A11 (2026-12-11): the full suite went from one minute to a quarter of an hour in a day, and every merge will run it

Measured on the reference machine, same day: 854 tests in 56 s at `a141589`; 1082 in 532 s at `8ae1e96`, after the
merge tool merged; 1424 in 935 s at `603cbe3`, with other work running on the machine. The merge tool's own tests
take 427 s alone (132 tests): each builds a small repository and runs git many times, and process starts are slow
on Windows.

Why it matters. The merge tool runs the whole suite on every merge, and again whenever the base moved under it
(`docs/merge-tool.md`, "What stands in for a PR and a required check"). Once the tool is in use, each merge costs
that long at least, with every other lane waiting, and each worker and reviewer that runs the suite pays the same.
Nothing is wrong today: the tool's time limit is an hour (90 minutes, 5400 s, since 2026-12-22), and the count
is not the problem; the time per test is.

**Recommended, after the cut-over, as a small lane:** measure first (`pytest --durations`), then let the merge
tool's tests share one prepared repository per test module instead of building one per test. No test is dropped.
Until then, a lane's own checks run the tests of what it touched, and the full run stays with the merge.

- **2026-12-12.** Measured again at the cut-over, on the same machine with no role window open: 2351 tests in 745 s
  at `393f487`. The merge tool is the merge road from that commit on, so the "once the tool is in use" above is
  now: each code merge costs at least those twelve and a half minutes.
- **2026-12-12, later.** The cost is larger than the minutes. The tool's first two merges took 820 s and 827 s
  of suite each, and a run holds only if `main` stays still for all of it: a push in that time rejects the
  tool's push and the run starts again, and a local commit in the main checkout makes its last step refuse.
  Three role windows commit to that checkout all day. One run of the second merge was lost to a board commit,
  and the roles then held pushes by message for a quarter of an hour. So every merge now stops the board for the
  length of the suite, by a rule nothing enforces. The CTO raised the item to P1 (`76de62b`). A shorter suite is
  still the first fix. A second one to weigh with it: let the tool carry on when the base moved by `board/**`
  commits only, since no branch can touch those paths; whether any test reads the board would have to be shown
  first.
- **2026-12-14.** The second fix is merged (`92dc1ad`, brief `atrio-20261213-4`): a run lock, so two runs cannot
  overlap in one main checkout, and a merge again on the new base when it moved on the board only, with the tests
  that read the checkout run again there (`docs/merge-tool.md`, "The run lock" and "When `main` moves during a
  run"). So a pushed board commit no longer costs a run. Still open, and still held by nothing but the roles: a
  push of docs or code during a run costs the whole run, and a commit left unpushed in the main checkout stops
  the last step. The first fix, a shorter suite, is the brief's next lane; its first measure says the time is in
  the tests' calls, not their set-up. The suite took 980 s at this merge, with 2715 tests.

## A12 (2026-12-12): nothing carries the guard or the merge tool into an adopting project

**Found while answering consult `ceo-trio-20261211-2/tl/25` (lane T); it gates milestone M2.**

The guard's hook command names `$CLAUDE_PROJECT_DIR/tools/atrio_guard.py`: the script is a file of the project's
own tree. In this repository it is there because it is the product. The installer links the two skill folders and
nothing else, and neither `skills/atrio/SKILL.md` nor STANDARD §12 says where another project gets the script, its
path module or the merge tool. So today `/atrio` can write a project's config, its role skills and its settings
file, and none of the mechanisms those name will exist there.

Why it matters now. The hook fails closed. An `/atrio` that writes §12's settings file in a project without the
script locks every window of that project at once (A9), at the moment of setup. And the CEO's brief §3.6 asks that
`/atrio` install "the actual mechanisms needed to support the generated configuration".

**Recommended, in two steps:**
1. **In lane T, with no scope change:** `/atrio` writes no hook that names a script it has not just started, and
   where the script is absent it reports the guards, the merge tool and seat fencing as unavailable. The consult
   answer has the detail (`docs/consults/ceo-trio-20261211-2-25.md`). A first adopter then gets the roles and the
   gauge, and a report that says truthfully that nothing is enforced.
2. **Before M2, as its own consult and brief:** decide how the scripts reach a project. Two roads, read so far:
   - **A tracked copy in the project,** written by `/atrio` in the CEO's window, in a governing-class place, with
     the upstream commit it came from recorded. No role, worker or branch can then change the project's guard; an
     upgrade is an audit item with the CEO's go; the merge tool's probe reads the copy like any guard. The cost is
     that copies drift from upstream until the next audit.
   - **One copy in the installed checkout,** reached through the skill link as the gauge is. It updates with a
     pull. But a pull then changes every project's guard with no go in any of them, a tracked settings file would
     name a per-user location, and anyone who works in the project without the install has every call refused.

   I recommend the first: a project's guard should change only by a governing act in that project. Not examined:
   whether backlog item 20 (distribution as a plugin) offers a third road; the plugin docs were not read for this.

- **2026-12-12.** Ruled by the CTO (`ceo-trio-20261211-2/cto/6`, in that brief's last section): step 1 is lane T's;
  step 2 is backlog item 24, P0, gating M2, and its road is the CEO's decision.
- **2026-12-12, the third road, asked by the CTO (`-2/cto/7`): a Claude Code plugin carries the scripts.** The
  plugin docs were read that day through the docs agent, so what follows is paraphrase, and none of it is tested
  here. The facts are rows in `docs/harness-facts.md`, each with its page and section.

  **What a plugin can do.** It can ship PreToolUse hooks and the scripts they run, and its hooks fire inside
  sub-agents with the same fields the guard reads today. It can put a tool on the session shell's path, which
  would serve the merge tool. One install would bring skills, hooks and tools to a stranger's machine.

  **What decides it: the plugin's hook exists only where the plugin is loaded.** A project can name the plugin in
  its tracked settings, but each person still installs it. Where it is not installed, or a user has switched it
  off in local settings, or the workspace is not yet trusted, the plugin does not load and its hooks are absent.
  The session then runs with no guard and no sign of it in the window. Only an organisation's managed settings can
  force a plugin on. Today's guard fails the other way: the hook is in the project's tracked settings, so a
  missing script stops every call, loudly. The standard says guards stop drift and accidents (§2); a guard that is
  silently absent is the accident.

  Two more points against the plugin as the guard's home:
  - an update replaces the hook's script in every project on the machine with no act in any of them, as on the
    second road. The author can pin a version in the plugin's manifest; a pin set by the project was not found;
  - the role guard and the merge tool's guard probe both rest on a script the project's own files name. Under a
    plugin, each role skill's hook and the probe would have to be designed again.

  | Question | A tracked copy in the project | The installed checkout | A plugin |
  |---|---|---|---|
  | A session where the guard is missing | every call refused | every call refused | runs unguarded, silently |
  | What changes a project's guard | a governing act in that project | a pull on the machine | a plugin update on the machine |
  | What the merge tool's probe does | reads the copy, like any guard | refuses: the hook names a path outside the project | finds no script in the result's settings, and refuses when its fixed path is absent too |
  | What a stranger does | install, then `/atrio` | install, then `/atrio` | install the plugin, then `/atrio` |

  **The recommendation stands, and is now sharper: the plugin is the carrier, not the home.** These are two
  questions. How the files reach a machine is distribution: a plugin is a good answer and backlog item 20 wants it
  anyway. How a project's guard is armed is governance: `/atrio`, in the CEO's window, copies the scripts from
  wherever they were installed into a governing-class place in the project, records the commit they came from,
  and writes the tracked hook that names the copy. The guard stays fail-closed, and it changes only by a governing
  act in that project. So the first road for the mechanism, with either the installer or a plugin delivering the
  source.

  **To settle before building,** each by a docs read or a small test: whether a plugin's skill can find the
  plugin's other files to copy from (the plugin-root variable is not in the session shell's environment, by the
  docs); the marketplace page on pinning a plugin to a commit, which was not read; whether a typed `/atrio` still
  works as a short name once the skill is `plugin:skill`; and where a governing-class copy should sit so that
  nothing the project ships includes it.
- **2026-12-12, the CEO's decision** (`board/decisions/2026-12-12-guard-delivery-road.md`): the recommendation
  above. A tracked copy in each project is the home, armed by `/atrio` in a window the CEO opens there and recorded
  against the upstream commit; the installer, and later a plugin, only carries the files; the check before arming
  is the allowlist of `docs/consults/ceo-trio-20261211-2-29.md`. It is backlog item 24, built after the
  standard's next revision and before the first adopting project. The four points to settle go into its brief.

## A13 (2026-12-13): off Windows, the guard decides "inside the repository" with a comparison that minds case

Found by reading, for the cross-platform consult (`docs/consults/atrio-20261213-1.md`, section 1.1). Not run: no
macOS machine is at hand, so the first two paragraphs are a reading of the code and the third says what would
confirm it.

`tools/atrio_paths.py`, `to_repo_relative`: the path of a tool call and the main checkout's root are each resolved
with `os.path.realpath`, passed through `os.path.normcase`, and compared as text. `normcase` folds case on Windows
and does nothing elsewhere. So on a volume that ignores case, a path that spells one of the root's own folders in
another case (`/users/me/Proj/.claude/x` for a checkout at `/Users/me/proj`) names the same file and fails the
comparison. The function then returns "outside the repository", and for a role or a worker a path outside the
repository is not the guard's business: the write passes. `atrio_guard.is_scratch` uses the same comparison.
Inside the repository the classes are safe: they fold ASCII case, so `.CLAUDE/x` is governing on every system.

Where it bites. macOS, whose default volume ignores case. A WSL checkout under `/mnt/`, which is a Windows volume
seen from Linux. Not Windows, and not an ordinary Linux volume. It needs a path typed in the wrong case, which a
model does produce; under the guard review bar (`board/decisions/2026-12-11-guard-review-bar.md`) a crafted input
would be a named limit, but this one is a plain slip away, on a system we mean to support.

What would confirm or clear it: one test on the macOS runner that asks `to_repo_relative` about a governing file
through a wrongly cased root. If `realpath` there returns the case as stored on disk, the comparison already holds
and this finding closes with that test kept. If it returns the case as typed, the fix is to decide by the file
system and not by text (compare what the two paths resolve to), with the same test.

**Recommended:** fix and test it in the first lane of backlog item 48, before any claim of macOS support, and say
in the public facts that a WSL checkout lives in the Linux file system.

**2026-12-22:** the macOS runner this finding waited for exists since `882976c`: the public check runs the suite there.
The one test that would confirm or clear it is still not written, so the green run says nothing about it.

## A14 (2026-12-15): the setup check stops with a traceback on a name its output cannot encode

Found while answering the TL on the cap check's review (`atrio-20261214-8/tl/5`). Read on `main`, and the failing
write run on a stream; the check itself was not run against such a project.

`tools/atrio_check.py`, `main`: the report's lines are printed one by one with `print`. A line can hold text that
comes from the project: a role's name from the config's keys, the records branch, a hook's own text (the report
class says so of its `names` and `extra`). When the output is piped on Windows, Python encodes it in the
console's code page. A character that page does not hold raises `UnicodeEncodeError` in the middle of the loop:
the lines after it are lost and the run ends with a traceback.

What it costs. Nothing opens: the run exits 1, so the gate before arming does not pass, and `/atrio` arms
nothing. But the reason is hidden behind a traceback, and a project with such a name cannot be armed until
someone reads the code. The cap check's branch met the same fault in its own loop, where it broke the promise
that the mode never stops a role's boot.

**Recommended:** one small write helper for every line the check prints, which encodes with the stream's own
encoding and `backslashreplace`, so the name stays readable and no stream type breaks it; and one test with a
cp1252 stream. Not `sys.stdout.reconfigure`: a stream that is not a text wrapper has none, and "replace" prints a
question mark for each such character, so two names can look alike. Small; it can ride with the cap check's
last round or be ranked on its own.

**What followed, 2026-12-15:** it rode with the cap check's last round and merged at `a289abd`. Every report line,
which is where a project's names appear, goes through one helper (`_say`), and a test holds that the other modes print such a name escaped and
not as a traceback (`tools/test_atrio_check.py`). Read on `main`; closed.

## A15 (2026-12-15): a worker can put a file under the board on its branch, and only the merge tool says no

Seen on brief `atrio-20261215-2`: its worker committed the lane's report as a file under `board/briefs/` on the
branch. The branch was reviewed and given the CEO's go at that head. The fault was caught by reading the branch
before the merge run, not by a mechanism: the merge tool would have refused it.

The rule and where it is held. The board is main-only: no branch carries a path under it
(`docs/architecture.md`, boundary 6). The merge tool holds that, and its path check looks at every commit of the
branch (`tools/merge.py`, `check_paths`), so a later commit that removes the file does not clear it. The guard does
not know the rule at all: `tools/atrio_guard.py` holds no main-only list, and the worker's entry in the config
forbids governing writes only (read on `main`).

What it costs. The rule is held at the last step of a lane. By then a wrong file has a review and a go bound to
its commits, and the only way out is a branch built again without that commit: a new head, a new verdict and, on a
CEO-gated lane, a new go from the CEO. Here that was one lane overnight.

**Recommended:** hold it where it happens. The sub-agent guard refuses a worker's file-tool write under a
main-only path, read from the same list the merge tool reads, so the worker is told at the first write and the
merge tool stays the last line. Until then, one line in the worker's brief: the lane's report is the worker's
return to the TL, never a file under the board (STANDARD §13 rule 1: the TL writes the lane file). Small; it
touches the guard, so it is a high-assurance lane.

## A16 (2026-12-18): a tool that runs git writes to whatever repository the environment names

What happened. On 2026-12-18, from 10:37 to 10:55 local, the main checkout's index was empty: 520 deletions staged,
nothing committed. A reviewer of brief `atrio-20261216-2` had run tests in an export outside the repository with
`GIT_DIR` set to the main repository, so that tests which need git would find one. A fixture in
`tools/rename/test_name_check.py` then ran `git init` and `git add -A` in its own scratch folder, and git obeyed the
variable, not the folder. The TL reset the index to `HEAD`; the commit, the tree, the refs and the config were
untouched (the CTO's account, `seat/cto` message of that hour, and the TL's heads-up).

Where it is. Read on `main` that day: the merge tool drops the inherited git variables before every git call
(`_DROPPED_ENV` in `tools/merge.py`), and the start-load script does the same since the same day. The setup check,
the gauge, `atrio_adopt.py`, `install.py` and five test files that run `git init` do not. A test or a tool that
runs git with the caller's environment can be pointed at any repository on the machine by one variable.

What it costs. Nothing was lost this time, because nothing was committed in those eighteen minutes: every role
here commits by path and none staged. A commit made from that index would have deleted every tracked file. The
same can happen in an adopting project, to its own repository, whenever its reviewer reaches for the same trick.

**Recommended,** three layers, the first the cure:
1. Every place under `tools/` and `skills/` that runs git drops the inherited git variables first, through one
   shared way of running it. Backlog item 120 names the fixture; this is its wider form.
2. The reviewer's brief and definition: a reviewer that needs git works in a detached worktree or a clone outside
   the repository, and never points git at another checkout.
3. The guard refuses, for every caller it judges, a command that assigns `GIT_DIR`, `GIT_WORK_TREE`,
   `GIT_INDEX_FILE` or `GIT_COMMON_DIR`, whatever the value, with the way in its reason (`git -C`, or a worktree).
   It is one name test where the guard already finds an assignment at a command's start, not a new reading of
   commands. Its limits: a script that sets the variable, and `git --git-dir=` on a single command.

**Ruled the same day** (`atrio-20261216-2/cto/57`): layer 1 is backlog item 120, widened to every git caller
through one shared helper, before the v2.7 tag; layer 2 is a standing rule in the TL's briefs; layer 3 is backlog
item 121, after the tag, with its two limits named.

**Layer 1 is merged** (2026-12-18, `7c11ace`, Lane GitEnv of brief `atrio-20261216-2`; review record
`board/reviews/issue-atrio-20261216-2-gitenv-cf8c5c90.md`). "Where it is" above is the reading before that merge
and no longer holds: the merge tool's `_DROPPED_ENV` is gone. Read on `main` at `c493c9e`:
- The one way is in `tools/atrio_paths.py`, under "running git": `GIT_DROPPED_ENV`, `git_env` and `run_git`. The
  list is the fifteen variables git itself clears when it moves into another repository (`git rev-parse
  --local-env-vars`, git 2.51) and `GIT_NAMESPACE`, matched in any letter case. What a caller sets on purpose
  stays: identity, dates, `GIT_CONFIG_GLOBAL`, `GIT_CONFIG_NOSYSTEM`, `GIT_TERMINAL_PROMPT`.
- The merge tool, the setup check, `atrio_adopt.py`, the start-load script, the rename library and the tests'
  fixtures run git through it; the rehearsal cleans its own runner's environment with `git_env`. `install.py` and
  the roadmap page's `git_hours.py` run on their own and each hold a copy. The gauge runs no git itself: it starts
  the setup check. (Since Lane Gates' merge, `2bf5064`, it does in one place: its `handed-off` command asks git
  whether the state file is committed, through a third copy of the rule that the same test holds equal. No hook
  of the gauge runs git.)
- Held by `tools/test_git_env.py`: git's own list must be inside the helper's; a decoy repository named by
  `GIT_DIR`, `GIT_WORK_TREE` and `GIT_INDEX_FILE` stays byte for byte as it was while each tool and two fixtures
  run; the two copies stay equal to their home; and a scan of the source fails on a git start outside `run_git`.
- The limits, as the test and the review name them: the scan sees a command written in the call or assigned in
  the same function, not one built elsewhere or with `+=`, an annotated assignment or at module level (the
  review's should-fix, for the backlog; closed on 2026-12-22, the last paragraph). And the helper covers the tools' own git calls only: a command a role
  or a reviewer types with `GIT_DIR` set still obeys it, which is what layers 2 and 3 are for. Layer 3 is not
  built.

**The scan's gap is closed** (2026-12-22, `ec019d2`, backlog item 125, pull request 12). The scan now also sees a
command held by a name through `+=`, an annotated assignment, a `for` target, a parameter's default or a `global` or
`nonlocal` write, and follows it from name to name in the function, an enclosing function or the module. Still beyond
it, as the test's own text lists: an attribute, a `:=` or tuple target, an argument passed in by a caller, a command
changed in place (`cmd.extend(...)`), and one run through a runner of another name. A few local bindings can raise a
false alarm, which fails loudly and names the line.

## A17 (2026-12-19): a role window compacted further under its setting than the gap the standard calls the largest measured

What happened. On 2026-12-19 at 00:00 UTC the Architect's window, at the auto-compact setting 400,000, was compacted
at 364,692 tokens by the harness's count: 35,308 under the setting. The gauge places the compaction point with a
harness gap of 34,000 (`GAP_DEFAULT`), and STANDARD §8 gives that value as "the largest measured in role windows".
The TL's window, three hours earlier at the same setting, came 32,910 under (`docs/harness-facts.md`, the row on
role windows at 400,000).

What it costs. Today, nothing. The compaction came 1,308 tokens before the gauge's compaction point, in a window
that had handed over, and the reserve of 20,000 is chosen to cover a gap 5,000 larger than assumed. But the
standard's sentence is no longer true as written. One measure does not say why: the earlier role-window gaps, 32k
to 34k, were measured at the setting 650,000 on Claude Code 2.1.345 and 2.1.346; this one is at 400,000 on 2.1.352.

**Recommended:** no change of the value before the tag.
1. The standard's sentence says when the value was set, or names the newer measure, at the next `/atrio` window
   that touches §8. That is the CEO's, through the CTO.
2. Backlog item 101, learning the gap from each compaction, keeps its place; this is one more reason for it.
3. Nothing in the gauge: `check`'s band for the setting, 361,000 to 385,000, holds the measure.

**Ranked the same day:** backlog item 133, P3. Nothing changes before the tag; after it, the sentence and, if the
retro's measures agree, the value.

## A18 (2026-12-19): the standard reads as if a go admits a governing path, and leaves a rule of `<p>` unsaid

Found by the cold read of `docs/manual.md` (the lane file of brief `atrio-20261216-2`, the line of 00:35 UTC,
stumbles (f) and (d)); each read again at its source by the Architect.

1. **A governing path.** STANDARD §2, I6, says the merge tool refuses governing paths "without the CEO's recorded
   go", and §6 lists "any CEO-gated or governing path carries the CEO's recorded go" among the conditions of a
   merge. Both read as if a go lets a governing path through. The merge tool refuses one always, with or without
   a go (`tools/merge.py`, the reason "it changes only in an /atrio window, never through the tool";
   `docs/merge-tool.md`, "Every refusal"). The code is the stricter and is what I6's second half says: governing
   changes run in an `/atrio` window.
2. **The name `<p>`.** STANDARD §1 says `<p>` is the project's folder name in lower case. `/atrio` also turns
   spaces into hyphens (`skills/atrio/SKILL.md`, section 0). A folder with a space in its name gets role commands
   the standard does not describe.

What it costs. Nothing breaks: the tool and the skill do the safe thing, and the manual says what they do. A
reader of the standard alone is told less than the truth in both places.

**Recommended:** two sentences in the standard, at the next `/atrio` window that touches it: I6 and §6 item 4 say
that a go admits a CEO-gated path and never a governing one; §1 says "in lower case, with hyphens for spaces".
Both are the CEO's, through the CTO.

**Ranked the same day:** backlog item 134, P3, size S: after the tag, with the next change to the standard.

## A19 (2026-12-19): the standard says gate 1 does not see a commit made in a shell, and the merged gauge does

Found by the Architect on reading the docs against Lane Gate1Bash's merge (`4544098`).

STANDARD §8, "The gates", item 1, says: "The gate notes a sent message, a spawn, or a tool write of a project
file; a commit or push made in a shell is not seen." Since the merge, the gauge counts a commit of the seat's made
in a shell as a record, in a project whose settings hold the new `Bash|PowerShell` hook entry
(`skills/compaction-roleopt/roleopt_gauge.py`, `shell_record`; `docs/gauge-failures.md`, "The gates"). The second
half of the standard's sentence is still true of a push, and of a commit in a project that has not been set up
again.

What it costs. Nothing breaks: the code holds a role to more than the standard promises, never to less. But v2.7
would ship a standard whose text contradicts its own gauge on one point, and the standard is the rule a reader
trusts. The manual (M1 on the wording page) and the gauge page already say what the code does.

**Recommended:** one sentence in the standard, in a CEO's `/atrio` window, before the v2.7 tag if one is opened
for the tag anyway, else with finding A18's two sentences: "The gate notes a sent message, a spawn, a tool write of
a project file, or a commit of the role's own made in a shell; a shell write that is not committed, and a push,
are not seen." The same window can write this repository's eighth hook entry. The CEO's, through the CTO.

**Corrected and ranked the same day** (`atrio-20261216-2/cto/86`): backlog item 138, P1, before the tag. The road
named above was wrong, and the Architect's miss: `skills/atrio/STANDARD.md` is CEO-gated, not governing
(`.claude/atrio.json`, `paths`), so it needs no `/atrio` window. The sentence goes through the merge road on the
CEO's recorded go, on the docs branch that merges at the tag; its exact wording is S1 on
`docs/readme-vision-wording-v2-7.md`. The same holds for finding A18's two sentences, which stay with item 134,
after the tag. This repository's eighth hook entry is a different thing: its settings are governing, and that
entry waits for an `/atrio` window after the tag.

**Closed on 2026-12-19:** the sentence merged at `f8d0edd` with the docs branch, on the CEO's go
(`board/decisions/2026-12-19-go-v2-7-readme-vision-manual.md`), and was read on `main` by the Architect at 16:14
local: the standard now says what the gauge does.

## A20 (2026-12-22): a release step tells a role to type a command the guard refuses

Found by the Architect on reading `docs/releases.md` step 6 (merged with the plugin, `882976c`) against the guard.

Step 6 has the CTO, or the TL for the CTO, run Claude Code's `plugin validate --strict` on the built plugin. The
guard's rule on starting Claude Code refuses it for both: the CTO may name the program in no shell command, and the
TL only in the capped print form. Run through the rule itself (`refuse_claude_starts` in `tools/atrio_guard.py`) on
2026-12-22: refused for both. The CEO allowed exactly this command for the TL on 2026-12-13
(`board/decisions/2026-12-13-launch-2027-and-platforms.md`, point 2 and its forward line: a code lane of backlog item
49). That lane was not built with the plugin.

A second point in the same step: `tools/plugin_check.py` starts the same program from inside a Python script, which
the guard does not see. It runs no model, but it is a start the rule is meant to cover, so a role should not take it
as the way round.

What it costs. Nothing until the first release that ships a plugin, v2.7.2 if it does. Then the step stops the role.

**Recommended:** let the public check carry it. Its `plugins` job already builds, validates and checks the same plugin at
the tagged commit on three systems, so step 6 becomes "read that job green at the tag", and no role starts the
program. No code, no new allowance. The other road is the allowance as decided, a small guard lane with its review.
Until the CTO rules, `docs/releases.md` says what stands.

**2026-12-22, settled:** the CTO took this road (backlog item 152), and step 6 of `docs/releases.md` is rewritten to it.
v2.7.2 ships without the plugin files, so the first release that carries them is the first to use it.

## A21 (2026-12-22): a plugin install keeps one standard per machine, where the CEO decided one per project

Found by the Architect on reading the merged plugin against the decisions behind it.

On 2026-12-13 the CEO decided that with the plugin "`/atrio` copies `STANDARD.md` into each project and records its
version", so that a project moves to a new standard on purpose
(`board/decisions/2026-12-13-ci-standard-copy-credential-and-percent.md`, point 2). What merged at `882976c` writes one
copy for the whole machine, `atrio/STANDARD.md` in the config folder, and refreshes it at the start of every run of
`/atrio`, in any project (`skills/atrio/SKILL.md`, "A plugin install"; `atrio_adopt.py`, `standard_copy`).

What it does. After a plugin update, running `/atrio` in one project gives every other project's roles the new
standard at their next boot, with no one having chosen it there. The guard does not move with it: each project keeps
its own tracked copy. So a project can run a new standard with an old guard. The installer has the same shape today,
since its one link serves every project, so this is not worse than now; it is the thing the decision meant to end.

The CEO approved the skill's exact text on 2026-12-21, but no record says he was told it departs from his earlier
decision.

**Recommended:** ask him, before a release carries the plugin. Either the decision stands, and `/atrio` writes the
standard's copy beside the guard's, tracked in the project and compared by `drift`; or he accepts one standard per
machine, and the decision gains a line saying so. The first is the better design: one act upgrades a project whole.

**2026-12-22, ranked by the CTO** (backlog item 153): it goes to the CEO with this recommendation before any release
carries the plugin.

**2026-12-26, built** (ticket T-32, `53e1435b`): the CEO decided on one standard for each project (CEO-4,
`board/decisions/2026-12-23-yes-to-seven-asks.md`). `copy` now brings it with the programs into the project, `drift` and
the setup check hold it against the record, and nothing is written into the config folder. What is left: the text of
`/atrio` names the old place until ticket T-18, so no plugin is set up from `main` before that.

## A22 (2026-12-22): nothing holds the look for a compacted reviewer

Found by the Architect while measuring the boots (`docs/consults/atrio-20261222-7.md`, part 1).

STANDARD §5 says a compacted reviewer's verdict does not count, and has the TL look in the reviewer's transcript for a
compaction before it records the verdict. No code makes that look or asks for it, and the TL's role skill does not name
it. A search of the TL's own commands, over the 118 reviewers it started in its present window, found no such look.

What it did so far: nothing. None of the 117 of those transcripts that are on disk holds a compaction, so no recorded
verdict falls for it. What it can do: a reviewer that lost part of its reading passes a head, and the merge rests on it.

**Recommended:** a tool makes the look, because a rule that is never missed when it is skipped stays skipped. The CTO
has ranked it: backlog item 150, P2. From 2.8 the TL's role skill is planned to name the look; that is a reminder, not a
guarantee.

## A23 (2026-12-27): the look at the whole over eleven merges, and what no task asks for yet

**Looked at together:** T-27's merge to T-33's (`24c08254` to `d12ab6f0`): the CEO's final word, the tickets, the asks and
their log, the status page, the guard's new reading of commands, what a project gets. *Followed from end to end:* a
made-up project, set up and then used from its own copy. *Not looked at:* the private tasks' second halves, the plugin's
sources, the VS Code extension.

**The parts fit.** The tickets, the asks, the log and the status page each have one reader that the others use. All of
them ran on the live board without a fault. The guard needs about a tenth of a second for a command of 200 lines, so the
second reading of T-39 costs nothing that is felt.

**What to do, the worst first:**
1. **Nothing for other projects has carried one task to a merge in a live project.** Set-up, copy, roles and board are
   each tried, mostly in tests. T-18 ends when three roles have booted. *Recommended:* T-18's proof gets one small task in
   its practice project, from the ticket through a real reader and `record_review.py` to the merge by the project's own
   copy of the merge tool. T-44 was a fault that only this road would have shown.
2. **`board/PROJECT.md` is behind,** and each Team Lead reads it first. It says that the status command is not finished,
   that T-29 still has to learn that a tapped word counts, and that the role pages come next. All three are merged.
3. **The trial of the second reader has its five tasks** (CEO-49). In T-29, T-32, T-33 and T-45 the second found something
   real in a head that the first had passed or whose findings were mended: a crash, an answer lost from the log, checks
   without a test. In T-44 both found nothing. *Recommended:* keep it for risky tasks. What the count can't say is
   whether the other model finds it or simply a second look.

**What the readers found again and again** is now in `docs/trust.md`, part 1: a new refusal is tried without itself, and a
form that another program reads is read back in a test (item 210). Rule 15 and two missing interfaces are in
`docs/architecture.md` (item 212's part).

**The release:** nothing that is merged speaks against it. What is still missing does: T-40, T-34, T-36, T-18, T-41, T-42,
and point 1.

## A24 (2027-01-01): the look at the whole over ten merges

**Looked at together:** T-40's merge to T-57's (`2fdd7695` to `e824477c`): what other projects get, the move of a project with
roles of its own, the merge tool, the suite in parts. *Followed from end to end:* the road of one merge, from the reader's answer
through `record_review.py` and `merge.py` to the landed commit, in the code and in the ten real merges' own messages. Two
helpers read the reviews and the pages; each place used here was looked at again. *Not looked at:* the private tasks, the
plugin's sources, the VS Code extension.

**The parts fit.** One reader of headers serves the recorder and the merge tool, one module says what kind of file a path is, and the
branch under test cannot judge its own tests. All ten merges landed.

**What to do, the worst first:**
1. **In a project with its own test command, each push to the board during the tests makes the merge void.** The tool merges
   again on a moved board only for this repository's own suite; else it ends with exit 3 and the whole check runs again
   (`remerge` in `tools/merge.py`; held by `test_no_re_merge_with_the_projects_own_check`). That was right when a project had
   no roles that push all day. Here six of the last six merges found the board moved, by 1 to 19 commits. *Recommended,*
   before T-53: merge again there too. The tool already proves that only the board moved, and that the two results differ in
   nothing else. A board commit goes onto the branch without any check anyway, so nothing is lost that was held before. The
   marked tests are left out, since such a project has none, and the merge commit says which base the check ran on. One
   limit is named: a check that reads the board is not run on the newest one. Small, and risky: it is the merge tool.
2. **A merge that runs its tests here holds up everyone.** One such merge took an hour, and T-57 waited most of it. One
   merge at a time is right: two at once would only void each other. *Recommended:* such a merge starts when nothing else is
   ready. And item 208, the tests of the joined code beside the readers, saves up to 17 minutes in every merge.
3. **The pages are what the readers mend most.** An untrue sentence was a must-fix in seven of the ten tasks reviewed (T-58
   among them, a private one not), often in a page the builder had not thought of. It is a line of `docs/trust.md` now.
4. **What can go:** the merge tool's check of a lane's state line (`check_lane_line` and its two readers), once no brief from
   before 2.10 is in work. No ticket has a lane file, and a project's copy carries the code for nothing.
5. **The place of the CEO's page is worked out in four programs** (`atrio_adopt.py`, `atrio_check.py`, `atrio_asks.py`, and the meeting's
   with T-58). They agree today and no test holds them equal. One function, when one of them is next changed.
6. **`board/PROJECT.md`** says that a further Team Lead has not been seen live. Two work since this morning.

**2027-01-01, point 1 is built** (T-68, `525b0f0c`): with a project's own test command too, a merge goes on when only the board moved. Its
tests run once, on the CEO's answer of that day, and the merge commit says that those which read the board did not run
again. The test that point 1 names is gone; `test_the_board_is_pushed_while_the_projects_own_command_runs_and_the_merge_goes_in`
takes its place. Points 2 to 5 stand as they were.

**The second reader of risky work** found a must-fix in a head that the first had passed in T-41, T-42 and T-67, and should-fixes in
T-18. In T-34 it found small points, in T-36, T-40, T-49 and T-58 nothing of its own.

**The release:** nothing that is merged speaks against it. Point 1 speaks against moving a real project before it is mended.

## A25 (2027-01-02): the look at the whole over the next ten merges

**Looked at together:** T-58's merge to T-65's (`10a908a0` to `b0c51075`): the first answer of `/atrio`, the data about a task, the plain
session's program, the merge tool, the setup check. *Followed from end to end:* the life of one task, from `take` through
`wait`, the readers' records and the merge to `built`, in the code and in what `atrio_tasks.py data` says of twelve real tasks.
Two helpers read the reviews and the pages; each place used here was looked at again. *Not looked at:* the private tasks'
records, the plugin's sources, the VS Code extension, T-70.

**The parts fit.** What `data` says agrees with git and with the readers' transcripts. The whole project takes it 0.8 seconds,
beside a running merge. The setup check, with its new lines, passes here.

**What to do, the worst first:**
1. **T-38 and T-59 block each other.** Both are in work, at two seats, and both have `docs/adopting.md` in `area`. So `take`
   refuses each because of the other, and `built` refuses a task that waits. The page came back into T-38's `area` by hand
   after it was taken, for a good reason, and `check` says nothing about it. *The way out today:* once T-38 is merged, the
   page leaves its `area`; then both can be taken up (tried on the board as read, without writing). *Recommended:* `take` no
   longer asks about files when it takes up a task that waits, since `wait` itself says that they stay its own; and `check`
   names two tasks in work at two seats with the same file.
2. **A wait that is over still stands there.** T-38 "waits for its plain session, and the merge of T-68", and T-59 for the
   same merge. T-68 went in at 22:37, and both tasks went on. `queue`, the status page and the data for VS Code all show the
   old sentence, and it hides the true step. In part this is point 1. Besides, a new sentence needs `take` and then `wait`:
   T-70 did that five times in three hours. *Recommended,* with point 1: `wait` on a task that waits already puts the new
   sentence in place of the old one; and where the wait is on a task that is in by now, the program says so.
3. **The way onto `main` is where the time goes.** From the last pass to `main` eight tasks took 37 minutes to 3 hours 48, half
   of them over two hours. In the evening one merge followed the other, 36 to 76 minutes each. T-70 is the right mend.
   *Recommended:* measure three merges after it before anything else is built for speed, and until then no third Team Lead:
   a further seat makes the line longer and not the merges quicker.
4. **The Team Lead's page names only the ticket.** "`take`, `wait` and `built` change the ticket ...: commit and push it". Since T-72
   they also write `<TID>.steps`, and name both files. *Wanted:* "commit and push the files they name". For the next `/atrio`
   window, in the page and its template, with item 263.
5. **T-71 should be counted from its first day.** Four of these tasks were judged 1 x 1 and had two readers. In one of them one
   reader passed a head that the other failed: had the one who passed it been alone, a must-fix would have gone in. In the other
   three nothing would have been lost, since in the design any FAIL brings the second reader. *Recommended:* keep T-71 as it is, and look at its
   first five merges one by one.
6. **`docs/adopting.md` says that no live session has run the new `/atrio`.** Several have, in made-up projects (T-18, T-41, T-66). Two open
   tasks change that page, so it is mended when both are in, with T-70's lines.
7. **`board/PROJECT.md`, "In work",** lists only what has been on `main` for days, and each Team Lead reads it first. And T-1, T-17 and
   T-22 still stand as built and not accepted.

**What the readers found again and again** is in `docs/trust.md` now: a test that holds nothing, or is green for another reason, in
six of the seven public tasks with readings; a new sentence that says more than was tried, in three; and item 270.

**The second reader of risky work** alone found a must-fix in T-64, T-66, T-68, T-72 and T-77, and nothing in T-58. The first alone
found one in T-64, T-66 and T-72. In T-64 and in T-66 one reader passed a mended head that the other failed.

**The release:** nothing that is merged speaks against it.
