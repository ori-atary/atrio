# ATRIO releases

version: 2.8

This file says which ATRIO release this copy of the skills is, and what each release changed for a project that
adopts ATRIO. The first line after the title, `version:`, is the release's number; the release's tag is `v` and that
number. The newest release is first. How a release is made: `docs/releases.md` in the ATRIO repository.

An upgrade is your choice, never automatic. A project runs the release it was set up with until you run `/atrio` in it
again.

## Next release: 2.10, not released yet

**A project on 2.8 stays on 2.8 for now.** The move of such a project is not built yet (ATRIO's task T-35).
- **If it does not stay:** the role pages of 2.8 read the standard that is installed on the machine. On a machine with
  2.10 they would read rules that their board and their pages do not fit. `/atrio` of 2.10 says that an old
  ATRIO is set up there, and offers to tell you how to go back.
- **So:** while a project of yours is on 2.8, do not install 2.10 on that machine.
- **How to go back:** in your ATRIO clone run `<python> install.py --release v2.8`. Then close each role window and
  open it again.

**A project with roles of its own** comes to 2.10 with `/atrio` (its section "A project with roles of its own"):
its old pages and its own gauge's lines go on your word, its board stays as history, what git does not hold is saved
first, and one command takes the move back. No real project has made this move yet.

**What you can do with it already:**
- `/atrio` first says in plain sentences whether ATRIO is in the project and as new as the one on this machine, or what
  is there in its place, and offers the one next step. Nothing changes before your yes.
- Where the installer put a release on this machine and a newer one is out, `/atrio` names it, says what is new in it,
  and asks whether to fetch it. A no is always fine, and so is no network: it goes on with the release that is there.
  Only a machine whose change of release broke off is brought in order first. A project on 2.8 is not asked, because it
  stays on 2.8 for now. An ATRIO from a checkout or a plugin is renewed there, not by `/atrio`.
- A change that you make to a project's standard is recorded as the project's own (`keep`). A later release does not
  take it away unseen.

## Release 2.8

**What this release is.** It brings standard v2.8: the Team lead runs its brief with less asking and reporting, and each
lane gets a written contract. **The hand-over cycle is unchanged:** the context gauge, its hooks, their setup text and
§8 of the standard are as in release 2.7.2, so this release stands on that release's signature
(`board/reviews/signing-v2.7.2-linux-20261222.md` in the ATRIO repository). **That signature is for Linux (Ubuntu under
WSL 2) only; Windows 11 is not signed.** The release holds everything of release 2.7.2 below.

The whole suite runs on this release before it merges, and that merge's record holds the count. At release 2.7.2 it was
6207 passed, 5 skipped.

**What you get.**
- Everything release 2.7.2 gives, below.
- **The Team lead's independence** (standard §2, §3, §7, §10). Inside its brief and its grant the Team lead decides
  lanes, order, fix rounds, overruns and merges without asking, and messages the CTO at milestones, not at each step.
  A part at 1.5 times its estimate is now a line in its record; the alarm goes to the CTO when the whole forecast
  passes the grant.
- **Task contracts** (§4, §5). A brief names what it requires, and its Definition of Done is numbered checks. Each lane
  has a contract: what it may touch, what it requires, what it ensures and the invariants. The worker checks the
  requires before it writes, and the reviewer checks each ensures. The brief, lane and review forms carry this.
- **Models and effort** (§1, §12). The standard now puts the Architect on a strong model at high effort, where it put
  it on the deepest one. Every sub-agent definition names its `effort:`, and the example profile's launch lines name
  each seat's.
- **`/atrio` commits and pushes.** It commits the files its page lists and, where there is a remote, pushes those
  commits on your yes, after naming any other unpushed commit that would go with them. It never adds a file git
  ignores, never commits `.claude/settings.local.json` and never forces a push. It also sets the interpreter
  variable first, so that the restart this needs comes before any work.
- The role skills `/atrio` writes now name the guard's test exactly.
- **A warning for overlapping briefs.** The board check warns when two briefs in work, for different Team lead seats,
  share a path in their `area:` lines. It warns only, and compares only briefs that have the line. The gauge's own
  line counts it under the words for a brief with no `items:` line.
- **Three smaller changes to the standard.** The Architect corrects the docs that merges made untrue before it gives
  a release's docs line, or sooner when it chooses, not at each merge (§3). A role skill may state up to twelve rules
  that nothing else holds, one line each (§11). When the CTO records your answer, it closes the ask where it was
  asked (§13).
- The guard's seat refusals now name the right command for a window that holds a named Team lead seat.
- In the ATRIO repository only, not installed by a release: the public check no longer runs for a push that changes
  only `board/`, and a newer push to an issue branch ends that branch's older run.

**Several Team leads, new.** A project may now open a further Team lead, and only on the CEO's word: ask for one in an
`/atrio` window (`skills/atrio/SKILL.md`, section 7; in the ATRIO repository, `docs/manual.md`, part 5). It is a named
seat with its own brief and state file. Ask only when two pieces of work share no code; merges still run one at a time.
**Not measured or shown:** no gain in speed was measured. Two Team lead windows live at once, the guard's own rule for a
named seat and a named seat on Linux were not shown live, and no signing run has seen a named seat.

**One live run was made.** In one headless trial on Windows 11, in a scratch project, a named Team lead went through one whole
context cycle (warned, handed off, compacted, booted again) on its own seat and state file, and the first Team lead's two
files stayed byte-identical. A script had made the setup's changes; no `/atrio` window did them. The trial is not a
signing: its last turn ended with the state file one record behind, the known limit of gate 1 below
(`board/reviews/live-cycle-named-tl-20261222.md` in the ATRIO repository).

**The weak spot.** A later `/compaction-roleopt` or `/atrio` audit of the project can undo the settings that a named Team
lead needs. `/<p>-tl <name>` would then take the first Team lead's seat. After either, run section 7 again,
before anyone types that command.

**What changed for a project.**
- Nothing in your files changes until you run `/atrio` and give your word item by item, as for any release.
- Your role skills cite the standard and do not copy it. With the installer they read the installed one, so v2.8's
  rules reach your role windows when you install this release. Close and reopen the role windows afterwards.
- The installer never edits your installation profile. Add `--effort` to its launch lines yourself.
- A project keeps its own copy of the guard and of the checks: run `/atrio` after you install to compare them.

**Known defects.** All are in 2.7.2 too; the last is listed here for the first time.
- Gate 1 does not guard a turn that goes on after its block, and it still misses a state file written, but not
  committed, in the same second as a decision. The mend of the first goes into the next release that is signed.
- The guard's open forms are not mended: the guard work moved again, to a later release.
- The two places in §8 that are not exact, and the busy lock that skips a hook silently, stand as release 2.7.2's note
  describes them.
- The gauge's lines at a hand-over, a compaction and a resume name a named seat's command without its name. In a new
  window type `/<p>-tl <name>`; without the name it takes the first Team lead's seat.

**The limits.** The limits of release 2.7.2 stand, below. No release publishes a plugin yet, this one included.

**How to upgrade.**
- On the machine: in your ATRIO clone run `git pull --tags`, then `<python> install.py`. Run
  `<python> install.py --dry-run` first to read the plan. To go back, run `<python> install.py --release v2.7.2`.
- In a project: run `/atrio` in it, as for any release.

## Release 2.7.2

**What this release is.** A correction release that changes the context gauge, so the hand-over cycle was run live again
for it. **It is signed on Linux (Ubuntu under WSL 2) and not on Windows 11:** two signing runs on Windows did not pass
every check. "The signing", below, says what happened. The signature is
`board/reviews/signing-v2.7.2-linux-20261222.md` in the ATRIO repository. The release holds everything of release 2.7.1
below. The suite at the last merge before this note: 6207 passed, 5 skipped.

**What you get.**
- Everything release 2.7.1 gives, below.
- A gauge that reports two faults it used to hide, and judges large reads better (lane Gauge272):
  - The gate on large reads (gate 5) judges a read on the newest size it can know, and says "about" when that size is an
    estimate. The gauge could read the window's size one reply late, on Windows and on Linux. In the first Linux run
    both context lines came late for that reason, and a read passed that did not fit. Near a line the gauge now waits
    up to one second for that reply; when the wait runs out, a line can still come one reply late. A line said at a
    prompt can also be one reply late, and two large reads in one reply can together pass the line.
  - A read is sized at 2 bytes a token plus 6 bytes for each line, where it was 3 bytes a token. A read that would just
    have fitted can now be refused. Read it in parts.
  - With the boot gate on, gates 2 and 5 now also act in a window that passes its context lines before its boot is
    finished. Gate 4 already refused every spawn there; it now applies its rule for the short-step line first. Gates 4
    and 5 were seen refusing there in small live runs on Linux; gate 2 was not tried.
  - When the gauge cannot save its own record of a window, or cannot read it, it now says so. Before, both passed in
    silence. While the record cannot be saved or read, gates 1, 2, 4 and 5 refuse nothing, `handed-off` and `booted`
    cannot pass, and the lines may not come (`docs/gauge-failures.md`).
- Gate 1 sees a decision committed after the state file's own commit in one shell call within the same second (lane
  CIGate1). Release 2.7.1 named this defect. Still open: a state file written in that second but not committed.
- The guard judges a command given to the Monitor tool as it judges one given to Bash (lane Monitor149). In a role
  window this needs the guard's `session` hook and a window that holds its seat, and it reaches a project only when
  `/atrio` updates its copy of the guard.
- The board and record checks give truer reasons and read a refresh line with Markdown around it (items 79, 84 and
  117).
- In the repository's spend tool, which no release installs: it goes on past a transcript line with a field of the wrong
  type, and finds the gauge's state folder where `ROLEOPT_STATE_DIR` names it (item 127).
- A stricter test that this repository's own tools start git in a clean environment (item 125). It changes nothing in
  an adopting project.
- In the gauge, unused so far: `{seat}` in a role's `state_file` setting is filled with the window's own seat, for
  several Team leads side by side. No ATRIO text sets it up yet.
- Steps for a plugin install in `/atrio` and `/compaction-roleopt`. No plugin is published yet (see "The limits").

**The signing, said plainly.** A signing run is one live session that fills a window past its lines, hands over, is
compacted and boots again. A checker then judges 15 points. All four runs were made on 2026-12-22 with Claude Code
2.1.354 and Claude Opus 5.6.

| Run | Result | What happened |
|---|---|---|
| Linux, first (a trial) | 12 of 15 | Both context lines came one reply late, and a read that did not fit was let through. The gauge was mended. |
| Linux, second | **15 of 15, signed** | It was named a trial before it started, and was counted as the signing after its result was known. |
| Windows, first | 14 of 15 | The window was compacted twice where the check expects once. After its boot the role tried again a large read that had been refused before. There was room by then, so the gauge was right to allow it. The test's instructions had not ruled it out. |
| Windows, second | 13 of 15 | One sentence was added to the instructions: do not try a refused step again. The Linux runs had no such sentence. The window was compacted once, as expected, but its last turn ended with an out-of-date state file. Both failed checks came from that one event. See the first known defect. |

In all four runs every one of the 25 test decisions was right (in the last one compared by hand, since the checker
stops at the out-of-date state file). Between the two Linux runs no pass condition was loosened; one search text of the
checker was made stricter. Another agent, the CTO's helper, confirmed the causes of both Windows results from the runs'
logs, their transcripts and the gauge.

**What changed for a project.**
- Nothing in your files changes until you run `/atrio` and give your word item by item, as for any release.
- The gauge's hooks run the installed copy, so the gauge's changes above reach your role windows when you install this
  release. Close and reopen the role windows afterwards.
- A project keeps its own copy of the guard and of the checks: run `/atrio` after you install to compare them.

**Known defects.**
- **Gate 1 does not guard a turn that goes on after its block.** When it stops a turn because the state file is out of
  date, and the role then makes one more record in that same turn, the turn can end with the state file behind, and the
  next turn does not catch it. The gauge logs this as a `gate miss`. The standard states the limit (§8, gate 1). It can
  happen on any system. The mend goes into the next release that is signed.
- **The guard's three quoting forms are still open.** Release 2.7.1's note said they would be fixed in v2.7.2. They are
  not: the work moved to v2.8. They are Bash's unquoted backslash escapes (`rm -rf .cla\ude`), quoted `GIT_` names in
  front of a helper's git, and PowerShell's backtick-escaped quote.
  A review of release 2.7.1 by the CEO's own AI assistant, made outside this team, reported three further forms, and
  said that one line of that release's note, on `/tmp` and linked worktrees, claims more than its tests show. We have
  not checked these reports yet. They go to v2.8's guard lane.
- **Two places in the standard are not exact** (§8). It names the state file as the one read gate 5 does not refuse;
  during a boot the gauge does not refuse the installation profile either. And it says the `booted` command ends every
  boot; with the boot gate off, the first reading past the short-step line ends it too.
- **A busy lock skips a hook silently.** When hooks of one window run at once and the lock on its state stays busy
  (about 2.5 seconds), the hook that does not get it is skipped without a word: a reading, a gate check or the order to
  boot again is lost.

**The limits.** The limits of release 2.7 stand, below, with two exceptions: the role that ignores the warning has now
been seen live, on Linux, where gates 4 and 5 refused it, and this release's signature is for Claude Code 2.1.354. And
also:
- **Not signed on Windows 11,** the only system ATRIO is used on today. Release 2.7's signature there is for the older
  gauge.
- **What the Linux signature does not cover:** it was one headless session, with no window open, and one role. It did
  not show gate 2 holding a compaction, refusals by gates 3 and 6, the gauge's wait for a late reading running out, a
  gate failing open, an idle compaction, a resume, a state file too long to be shown whole, messages between roles, or
  Linux outside WSL. Nor did it show a record made after gate 1 had blocked, the case that failed the second Windows
  run, so it does not show that every turn ends with a current state file. macOS has tests only.
- **No release publishes a plugin yet,** this one included. The repository can build one; it is not ready to ship.

**How to upgrade.**
- On the machine: in your ATRIO clone run `git pull --tags`, then `<python> install.py`. Run
  `<python> install.py --dry-run` first to read the plan. To go back, run `<python> install.py --release v2.7.1`.
- In a project: run `/atrio` in it, as for any release.

## Release 2.7.1

**What this release is.** A correction release on release 2.7. It changes no part of the mechanism: the gauge and its
hooks are as in 2.7, and the release stands on release 2.7's signature (`board/reviews/signing-v2.7-run3-20261219.md` in
the ATRIO repository), which is not run again. What it changes is the guard, the path helpers, the docs and the
repository's own checks. It holds everything of release 2.7 below. The suite at the last merge before this note: 5867
passed, 5 skipped, 1 xpassed.

**What you get.**
- Everything release 2.7 gives, below.
- A stricter guard (brief `atrio-20261219-1`, lane GuardFix; `docs/atrio-guard.md` has the rules). A helper's git is
  an allow list of read-only forms, where it was a deny list; a `GIT_*` or `PAGER` name beside a helper's git is
  refused; a PowerShell script block glued to its braces is read as its spaced form; a helper type is matched with its
  ASCII letters case-folded; and a near miss of the values block in a private file is refused rather than read as
  empty. On Windows the guard now refuses the drive-root delete and move forms in PowerShell, Git Bash and `cmd`.
- Path fixes (lane PathsFix): a `.git` file's `gitdir:` pointer is read, so a linked worktree is judged as the
  repository it belongs to; the start-load check honours `CLAUDE_CONFIG_DIR`; on Windows `/tmp` is read as the temp
  folder and the refusal names a working form; the signing tests' scratch folders stay outside the repository; and a
  test that failed on a Windows short (8.3) temp path compares the long form.
- Docs made true (lane DocsFix): the manual's lines on a small auto-compact setting, the README's platforms and
  floor lines, the default window sizes in `skills/atrio/LOCAL.example.md`, the models named by tier, and a test that
  the docs name the newest release and the standard as this file says.
- A public check (lane PublicCheck): a GitHub workflow runs the suite on Ubuntu and on Windows for the repository, and
  a test that needs a signed-in Claude Code is marked and skipped there.

**What changed for a project.**
- A project that adopts release 2.7.1 gets the standard as in 2.7. Nothing in your files changes until you run `/atrio`
  and give your word item by item, as for any release.
- A project keeps its own copy of the guard: run `/atrio` after you install this release to compare it. A copy you
  keep behaves as it did, with the gaps below.
- The gates, their keys and their hook entries are as in release 2.7, below.

**Known defects, fixed in v2.7.2** (the guard's three forms were not: see release 2.7.2).
- The guard does not yet read three forms: Bash's unquoted backslash escapes (`rm -rf .cla\ude` is `rm -rf .claude`
  to Bash), quoted `GIT_` names in front of a helper's git, and PowerShell's backtick-escaped quote. A command written
  in one of these forms can pass where it should be refused. The record is
  `board/reviews/issue-atrio-20261219-1-guardfix-9a9cd501.md`.
- Gate 1 (the check at a turn's end) can miss a state file and a decision committed in one shell call within the same
  second: it then says nothing where it should name the commit. The record is
  `board/reviews/issue-atrio-20261219-1-cigate1-b406dac3.md`.

**The limits, said plainly.** The limits of release 2.7 stand, below. This release was not signed again, because it
changes no part of the mechanism; the public check shows the suite passing on Ubuntu and Windows, and does not run a
role cycle.

**How to upgrade.**
- On the machine: in your ATRIO clone run `git pull --tags`, then `<python> install.py`. Run
  `<python> install.py --dry-run` first to read the plan. To go back, run `<python> install.py --release v2.7`.
- In a project: run `/atrio` in it, as for any release.

## Release 2.7

**What this release is.** The ATRIO standard v2.7: the release that makes a role window's hand-over a mechanism and
not only a habit. A role that fills its context now hands over, is compacted and boots again as the same role, in place,
with gates in the gauge that can hold it to that cycle. It also brings a helper for each role, a charter, a start-load
check, and a longer `/atrio`. It holds everything of release 2.6.1 below. The suite at the last merge before this note:
5646 passed, 4 skipped.

**What you get.**
- Everything release 2.6.1 gives, below.
- The in-place hand-over (standard §8, `/compaction-roleopt`): the context lines are token amounts set down from the
  auto-compact setting, under names the CEO of this repository picked, with no percent. The cycle is six recorded
  states with an event log, and six gates can hold a role to it: at a turn's end, a compaction, a hand-over, a spawn,
  a large read and a boot. The Team lead drains its running sub-agents before it hands over.
- A signature for that mechanism, by a live run. One headless session in a scratch project, with the gauge's real
  hooks, filled a role window past its lines, handed over, was compacted once and booted again, and went on to decide
  all 25 items of its queue to the answer key. Twelve marks passed, a fresh reviewer passed it, and the record is
  `board/reviews/signing-v2.7-run3-20261219.md` in the ATRIO repository.
- In the standard: a helper for each role (§1 and §2), a charter (§13 rule 8), the compaction lines by a rule (§8),
  a sub-agent's work counted from what it hands over (§5), and a standing envelope for grants (§10).
- In `/atrio`: it confirms which case your project is (an empty folder, an early project or a mature one, with or
  without a team), asks within a question budget with a recommended answer on each, writes the charter and a first
  backlog after one page you confirm, drafts a helper for each role, and ends with the first request for your CTO. It
  also measures your project's start load, what a session loads before its first word, from files git tracks, and
  proposes a cut above 10,000 estimated tokens.
- More checks of the board's records, and a guard that reads more PowerShell forms (see the guard note below).

**What changed for a project.**
- A project that adopts release 2.7 gets the standard's new text and the new `/atrio`. Nothing in your files changes
  until you run `/atrio` and give your word item by item, as for any release.
- The gates are not on by themselves. Each needs a key in the project's gauge configuration, and four need new hook
  entries in the project's settings; a seat's gate 1 also counts a commit made in a shell only if the settings hold
  one more hook entry (gate 1 is the check at a turn's end). `docs/gauge-failures.md`, "The gates", in the ATRIO
  repository says which. The old percent keys
  are still read as a fallback in the 2.7 releases, and v3.0 drops them.
- The tools beside the skills (the spend report and the signing run's harness) live in the repository's `tools/` and are
  not delivered by a release.
- A project keeps its own copy of the guard: run `/atrio` after you install this release to compare it. A copy you
  keep behaves as it did. What this release's guard changes, per `docs/atrio-guard.md`: it reads a command as typed
  and also as its shell reads it, and refuses if any reading refuses; each role has its own list of sub-agent types it
  may start; a helper is refused any write the scanner places in the repository; and a sub-agent's message goes only
  to its parent.

**The limits, said plainly.**
- The signing run saw the hand-over, the compaction and the boot again work. It did not see one leg: a role that
  ignores the gauge's warning (the short line it prints as the context nears its limit) and pushes on. In the run the
  role did not push on, so no gate had to refuse it. That leg is unproven live; unit tests cover it, and nothing
  more.
- One run in one scratch project, on one Claude Code version (2.1.346), signs the mechanism. Another version may
  compact differently, and the run is made again when that happens.
- The gates have been seen to act in print-mode runs (a headless `claude -p` run) and in this repository's own role
  windows, but not all in both. In a role window of this repository, gates 1, 3 and 6 were seen to act. A hold by
  gate 2 and a refusal by gate 4 or gate 5 were seen only in print-mode runs, not in a role window. No other project
  runs them yet, and `/atrio` as it now reads has been run in a scratch project only, not in a real one.
- The gates hold a role to its cycle; they do not make a role right. A fresh reviewer's minors on the run are listed
  in its record for after the tag.

**How to upgrade.**
- On the machine: in your ATRIO clone run `git pull --tags`, then `<python> install.py`. Run
  `<python> install.py --dry-run` first to read the plan. To go back, run `<python> install.py --release v2.6.1`.
- In a project: run `/atrio` in it, as for any release, then set the gates' keys and hook entries if you want them.

## Release 2.6.1

**What this release is.** A small step on release 2.6, with one change: the guard can now refuse command forms that
your machine forbids. Nothing else of release 2.6 changes, and everything it holds stays as it was.

**What you get.**
- Everything release 2.6 gives, below.
- A new optional entry, `forbidden_commands`, in the "Values the tools read" block of your machine's private
  installation profile (`LOCAL.md`, in the `atrio` folder of your Claude configuration folder). It lists the command
  forms this machine forbids: the programs a command must never run, such as a launcher that picks the wrong
  interpreter. A form can also name a script word; `-` stands for the program read from standard input, which a
  pipe or a here-document uses, and it also catches the program given nothing to run (no script, no `-c`, `-m`,
  `-V` or `-h`), which reads standard input too.
- The guard refuses a Bash or PowerShell call that runs a listed form, for every role and every sub-agent, and
  names in its reason the program, as typed, that it refused. The example profile, `LOCAL.example.md`, shows the
  entry and the rules of its grammar.

**What changed for a project.**
- The forbidden forms live only in your private profile, never in a project's files. With no profile, no values
  block or no `forbidden_commands` entry, nothing is refused, exactly as before. Release 2.6.1 never changes a
  profile that already exists: you add the entry yourself, in any editor. On a machine with no profile, the
  installer creates one from `LOCAL.example.md`, and that file now holds the entry with placeholder forms that match
  nothing: replace them with your own forms.
- The refusals work in a project whose guard is armed, with the release's copy of the guard. A project holds its own
  copy: run `/atrio` in it after you install this release, and it compares the copy with the release and replaces it
  only on your word. A project that keeps its old copy keeps its old behaviour.
- A form matches the program as it is typed (case, `.exe` and slash direction aside). The guard does not expand
  variables, so an interpreter started through a variable is refused only when that variable's spelling is in the
  form (`$PY` and `$env:PY` are two spellings).
  It reads a command's text, not what a script does: a command inside a script that a permitted command runs is not
  judged. A call that runs the program by a different name or path than any listed is not refused.
- A known hole in PowerShell: a command inside a script block whose brace touches it may not be seen,
  so some such forms pass, for example `if ($a) {python x.py}` and `try { & "<interpreter>"} catch {}`. The same
  with spaced braces is refused.
- The entry is a safety net against slips, not a lock. Your profile is outside every repository, so a role that can
  write files can still edit it.
- Take care with the entry. If it is malformed, or the values block does not parse, the guard refuses every shell
  call of a role window or a sub-agent, in every project that runs this release's guard, with a reason that names
  the profile, until you mend it in any editor. File tools and reads still work. A values block that holds only
  this entry makes the context gauge report that it has no values for a seat: write the whole block as the example
  does.
- What still runs: a command that runs the interpreter in a form the entry does not list, such as `-m pytest`,
  passes. A project that keeps a release 2.6 copy of the guard never reads the profile, and a window that holds no
  role's seat is not judged. A known false refusal: in PowerShell, a bare `$env:PY` that only prints the variable
  is refused when that spelling is listed. The guard's other rules are unchanged.

**How to upgrade.**
- On the machine: in your ATRIO clone run `git pull --tags`, then `<python> install.py`. Run
  `<python> install.py --dry-run` first to read the plan. To go back, run `<python> install.py --release v2.6`.
- In a project: run `/atrio` in it, as for any release. To get the refusals, also add or fill in the
  `forbidden_commands` entry in your profile.

## Release 2.6

**What this release is.** The first numbered release. It is the ATRIO standard v2.6, with the work mechanism and the
organisation's protocols that came with it. Until now a project could only follow the repository's live branch,
which changes several times a day; from this release a project follows a number. It holds everything of release 2.5
below, and two pieces of work on top: the work mechanism (brief `atrio-20261214-8`) and the protocols (brief
`atrio-20261214-11`).

**What you get.**
- Everything release 2.5 gives, below.
- The work mechanism, written by `/atrio` from templates when it sets a project up (brief `-8`):
  - one backlog with the four levels P0 to P3 and each item's fields (size, class, an estimate and, once accepted,
    the measured cost); the project's profile says what each level means in that project, and you confirm it when you
    set the project up;
  - your page, `BOARD.md`, as the board's front door, with the parts the standard names (§13 rule 6);
  - a state file for each role, born with the standard's eleven headings;
  - folders for briefs, reviews and decisions, and a page for the architecture's standing rules;
  - a check at each role's boot (`atrio_check.py --caps`) that warns when a state file or your page has outgrown its
    size. It warns and never blocks.
- The forms of the handoffs, written by `/atrio` into the board's `templates/` folder (brief `-11`): `brief.md`
  and `lanes.md` (a brief in its two halves, short and full), `consult.md` (an Architect's answer) and `review.md`
  (a review record, with the header the merge tool reads).
- A check of a record's form, `atrio_check.py --record <file>`. It finds the form from the record itself and shows
  that the parts are there; it never shows that they are true.
- For a project that already runs its own queue, roadmap and lanes: `/atrio` maps them onto the same board in a table
  on the audit's page, with a row for its briefs, its lane plans, its consults and its review notes. It keeps the
  project's own ids and files and never renumbers or renames.

**What changed for a project.**
- New in the standard (v2.6, §15): "Handoffs". Work, a question or a result passes between seats as a request and
  its answer, each a record with one writer. Four rules say what a request and an answer hold and that a form is
  sized to the work, and a table of eleven handoffs says, for each, who asks, who answers and where its parts are
  defined.
- New in the standard (v2.6, §4 step 1): brief-building. A brief holds at least a short form: its status and
  authority with a line on what it does not authorise, its grounding with each fact marked (exists, designed, new,
  inferred or unverified), the outcome, the Definition of Done, the budget, what is out of scope and the decisions it
  needs from you, each with a default. Work that is high-assurance, or needs more than one lane, uses the full form,
  in two halves: the CTO's file and the Team lead's lane file, and no lane opens before both exist. A brief that fails
  the check is not sent.
- New in the standard (v2.6, three habits): the CTO records your words, with their time, before any role acts on
  them (§13 rule 3); a role brings its state file up to date whenever a piece of work ends and a wait begins (§8); and
  the Team lead names in the lane file, at each merge, the docs the merge made untrue, or "none" (§4 step 5).
- New in the standard (v2.6, the homes of the handoffs): a worker's brief and a reviewer's brief name what each must
  be told (§4 step 4, §5), the report and the acceptance have fixed parts (§4 steps 7 and 8) so that lead time and
  cost can be read from the board later, and a hold is a kind of message (§7).
- New in what `/atrio` writes (brief `-8`): the board above, so a project runs the work cycle (§13, §14) from its
  first day. The example installation profile also says that the session transcripts are the only record of what work
  cost, and that Claude Code deletes them after 30 days unless `cleanupPeriodDays` is raised.
- New in what `/atrio` writes (brief `-11`): the four forms. A file already there is kept as it is, never replaced.
  The forms sit in the board's `templates/` folder, not in `reviews/` or `decisions/`, which the merge tool reads.

**How to upgrade.**
- On the machine: in your ATRIO clone run `git pull --tags`, then `<python> install.py`. Run
  `<python> install.py --dry-run` first to read the plan. To go back, run `<python> install.py --release vX.Y`,
  naming an older release.
- In a project: run `/atrio` in it. It audits the project against the installed release and changes a governing file
  only on your word, item by item. It writes the four forms and any board file that is missing, adds the seat files'
  ignore line to `.gitignore`, and keeps every other file that is there: the project's own brief and review files
  are never renamed.

## Release 2.5

**What this release is.** The ATRIO standard v2.5, in force since 2026-12-14: the standard as it stood when the
project took the name ATRIO (v2.3, in force since 2026-12-12), plus three changes (v2.4's rule and v2.5's two). It
was never tagged on its own: release 2.6, above, is the first numbered release and holds all of this.

**What you get.**
- The standard itself (`skills/atrio/STANDARD.md`): the roles, the briefs and reviews, the guards, and the rule that
  you, the CEO, keep the wheel.
- `/atrio`: the command that sets a project up for ATRIO, or audits one that already works this way.
- The guard and the merge tool, which travel with `/atrio`: it copies them into a project, records which release
  they came from, and arms them only after their check passes.
- `/compaction-roleopt`: the context gauge that lets a role window hand over to itself before its memory runs out.
- `/roadmap-page`: a CTO shows its CEO the road as one page, with the work, the CEO's own steps, milestones and
  spend in tokens. It works as a local file, with no network.
- The installer, which links every skill folder of the release into your Claude Code skills folder and tells you
  which release it installed.

**What changed for a project.**
- New in the standard (v2.4, §4 step 1): when needed, by the CTO's judgment and not for every request, the CTO may
  consult the Architect on direction and fit before a brief is written, as one question or as a short meeting on the
  tension between requirements, capabilities, architecture and implementation design. The Architect advises on
  direction and the CTO decides it; a standing rule of the architecture stays the Architect's (§2). The outcome is
  written to a file, and a change to the request goes back to you, the CEO, before the brief.
- New in the standard (v2.5, §2 and §3): the Architect has the last word by scope. The authority table now says who
  decides what about the architecture: the Architect decides the standing rules (module boundaries, conventions,
  the interfaces between modules, the dependency list) and records them; the Team lead decides how a brief is built
  inside them; a brief that must depart from a rule asks first; a new design or a major commitment stays yours.
- New in the standard (v2.5, §14): the work cycle, six short rules. The CTO ranks one backlog P0 to P3; each step of
  an item's path moves one record with one writer; a Team lead holds one brief at a time; the CTO ranks again at each
  acceptance and sweeps unbriefed items at each milestone; you set the milestones; and work stays on what the
  milestone needs.
- Delivery as a numbered release begins with release 2.6, above: this version was never tagged.

**How to upgrade.**
- On the machine: in your ATRIO clone run `git pull --tags`, then `<python> install.py`. It installs the newest
  release beside the old one and moves the skill links to it. Run `<python> install.py --dry-run` first to read the
  plan. To go back, run `<python> install.py --release vX.Y`, naming an older release.
- In a project: run `/atrio` in it. It audits the project against the installed release, lists what differs, and
  changes a governing file only on your word, item by item.
