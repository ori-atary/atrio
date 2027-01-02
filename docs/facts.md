# ATRIO: the facts

The short, exact facts about ATRIO for anyone who describes it elsewhere. Every statement here is backed by a page
in this repository, named beside it. If this page and another disagree, this page is wrong and should be fixed.

The headings of this page are fixed: other sites link to them. Each change to this page is one commit.

## What ATRIO is

> Agents write the code. You keep the decisions. ATRIO gives Claude Code a persistent CTO, Architect and Team Lead,
> so you lead an engineering org instead of babysitting sessions.

ATRIO is an operating standard ([`skills/atrio/STANDARD.md`](../skills/atrio/STANDARD.md)) and the tools that run it on Claude Code: three skills
(`/atrio`, `/compaction-roleopt` and, since 2026-12-14, `/roadmap-page`), a context gauge, guards and a merge tool. The licence is Apache-2.0 ([`LICENSE`](../LICENSE)).

## Version

- **The standard:** v2.10, in force in this repository only, and not released yet. The newest release holds v2.8, in force
  since its release tag of 2026-12-22. v2.7 was in force from its release tag of
  2026-12-19 until then, and v2.6 from 2026-12-15 until v2.7. Releases v2.7.1 and v2.7.2 leave v2.7's text unchanged.
- **Releases:**
  - `v2.6`, the first, tagged on 2026-12-15;
  - `v2.6.1`, tagged on 2026-12-17. Its one change: the guard refuses the command forms that the machine's private
    profile forbids;
  - `v2.7`, tagged on 2026-12-19. It makes a role window's hand-over in place a mechanism: the context
    lines as token amounts, the cycle as recorded states, and six gates in the gauge that can hold a role to it. It
    also brings a helper for each role, a charter, a start-load check and a longer `/atrio`. Its hand-over
    mechanism is signed by one live run on Windows 11, with one leg named as unproven live
    ([`skills/atrio/RELEASE.md`](../skills/atrio/RELEASE.md#release-27), "Release 2.7"; [`docs/releases.md`](releases.md#how-a-release-is-cut), "How a release is cut").
  - `v2.7.1`, tagged on 2026-12-20. A correction release on v2.7: a stricter guard, path fixes, true docs
    and a public check on Ubuntu and Windows. It changes no part of the hand-over mechanism (the gauge, its hooks'
    setup text and §8 of the standard are as at `v2.7`), so it stands on v2.7's signature ([`docs/releases.md`](releases.md#how-a-release-is-cut), "How a
    release is cut");
  - `v2.7.2`, tagged on 2026-12-22. A correction release that changes the context gauge: it
    judges large reads on a truer size and says when it cannot keep its own record. Because it changes the hand-over
    mechanism it was signed again: on Linux only, by one headless session in WSL 2. Two signing runs on Windows 11 did
    not pass every check ([`skills/atrio/RELEASE.md`](../skills/atrio/RELEASE.md#release-272), "Release 2.7.2"; [`docs/releases.md`](releases.md#how-a-release-is-cut), "How a release is cut");
  - `v2.8`, the newest, tagged on 2026-12-22. It brings standard v2.8. It changes no part of the hand-over
    mechanism (the gauge, its hooks' setup text and §8 of the standard are as at `v2.7.2`), so it stands on v2.7.2's
    signature, on Linux only ([`skills/atrio/RELEASE.md`](../skills/atrio/RELEASE.md#release-28), "Release 2.8").

  The installer installs the newest release tag ([`docs/releases.md`](releases.md)).
- **Claude Code:** the reference runs were on versions 2.1.340 to 2.1.346; v2.7.2's signing run was on 2.1.354.

## Prerequisites

- **Claude Code** 2.1.340 or later, with a model whose context window lies above an auto-compact setting of at
  least 293,000 tokens for each of the three role windows; the reference runs use a 1,000,000-token window with
  the setting at 400,000. These are v2.7's numbers, released with the tag `v2.7` on 2026-12-19.
  - **The lines** are token amounts set down from the auto-compact setting, with no percent: Claude Code compacts
    34,000 tokens under the setting; a role hands over 36,000 under that; and 50,000 under the hand-over line it
    starts no long step. At 400,000 that is 366,000, 330,000 and 280,000.
  - **The floor:** a role's start (123,000 tokens, from measured boots) and two 50,000-token steps must fit under
    the hand-over line, which gives 223,000 there and 293,000 for the setting. The gauge says when a setting is
    below it.
  - **Sources:** [`docs/gauge.md`](gauge.md); [`docs/gauge-failures.md`](gauge-failures.md#the-lines-by-the-rule), "The lines, by the rule"; consult
    [`atrio-20261218-3`](consults/atrio-20261218-3.md). The numbers are this repository's measurements on one model, not a claim about another.
- **Git.** On Windows, Git for Windows: the hooks run in its Git Bash. After v2.8, on `main` since 2027-01-02 (`f9332bf6`),
  the merge tool needs git 2.29 or later ([`docs/merge-tool.md`](merge-tool.md)).
- **Python 3.13 or later.** The tools use the standard library only and are tested on Python 3.14. Many systems
  ship an older Python; the installer checks and stops with a plain message if yours is too old.
- **A Git repository** you want to run ATRIO in.

pytest is needed only to run ATRIO's own tests.

## Install

1. Clone this repository:

   ```text
   git clone https://github.com/ori-atary/atrio.git
   cd atrio
   ```

2. Run the installer with the Python you want the tools to use:

   ```text
   <python> install.py
   ```

   On Windows, `.\install.ps1 -Python <python>` does the same. The installer installs a numbered release, the
   newest tag in the clone, and says which one; it checks first, prints its plan, then acts; a failed check changes
   nothing. `--dry-run` shows the plan only. `--uninstall` removes its links. The first release, `v2.6`,
   is tagged since 2026-12-15, and the newest, `v2.8`, since 2026-12-22 ([`docs/releases.md`](releases.md)).
3. Complete the private installation profile the installer created, `atrio/LOCAL.md` in your Claude Code config
   folder.
4. In your project, open Claude Code and type `/atrio`.

What the installer changes: it puts the release's skills in a folder of their own in your Claude Code config
folder, links each of them into your personal skills folder and creates the profile if you have none. Nothing
else. The detail is in [`docs/adopting.md`](adopting.md#install), "Install".

**A plugin install is not available yet.** The sources of a plugin for Claude Code are on `main` since 2026-12-21
(`882976c`), and the public check builds it, installs it and runs its setup steps on Ubuntu, Windows and macOS, with
no sign-in and no model. No release publishes it: `v2.7.1` is older, and `v2.7.2` and `v2.8` skip that step. It is to be built
from a release's tag and published beside it ([`docs/releases.md`](releases.md#how-a-release-is-cut), "How a release is cut", step 6). A package for
Codex is built the same way and is packaging only: no ATRIO skill has run under Codex.

## Platforms

One of three words in each cell, or a short note where one word would say too much. **Verified:** seen working in a live session on that system. **Tests only:** its
tests passed there, and nothing live. **Untested:** neither.

| | Windows 11 | Linux in WSL 2 | Linux | macOS |
|---|---|---|---|---|
| The installer | verified | verified, before releases | tests only; an outside review installed a release once | tests only |
| The test suite | passes (6250 tests at `cbc69bd`) | an early suite only (55 tests) | tests only: the public check, on an Ubuntu runner, since 2026-12-20 | tests only: the public check, on a macOS runner, since 2026-12-21 |
| Role guard and sub-agent guard | verified | the role guard refused each role's test write, in a container; the rest untested | tests only | tests only |
| Seat files and their lock | verified | verified: one seat claimed, in the run below | tests only | tests only |
| The context gauge and the hand-over in place | verified; `v2.7.2`'s newer gauge is not signed here | verified: one signed run of `v2.7.2`'s gauge and one of `main`'s newer one, no window | tests only | tests only |
| The merge tool | verified | untested | tests only | tests only |
| Messages between role windows | verified | no windows; three headless roles messaged each other, in a container | untested | untested |
| `/atrio` | trials only: one audit, in this repository, and setups in scratch and made-up projects (below) | trials only: setups of a practice project, in a container, with no person (below) | tests only: its scripts, no model | tests only: its scripts, no model |
| Role windows in the VS Code panel | verified, one check open | untested | untested | untested |

- **Windows 11** means Windows 11 with Git for Windows. It is the only system ATRIO is used on today.
- **Linux in WSL 2:** the installer was run on Ubuntu 26.04 on 2026-12-11, with the suite as it was that day. That
  was before it installed releases; the install of a release has run on Windows only. On 2026-12-22 one whole
  hand-over cycle ran there live and is signed ([`board/reviews/signing-v2.7.2-linux-20261222.md`](../board/reviews/signing-v2.7.2-linux-20261222.md)): one headless
  session in a scratch project, with the gauge as `v2.7.2` holds it (`7f109de`). The run was named
  a trial beforehand and counted as the signing after its result was known; an earlier run that night had failed, and
  the gauge was mended between them. No role window has been open there.
- **The next version's gauge, in WSL 2:** on 2026-12-26 one headless session in a scratch project went through a whole
  hand-over cycle with the gauge as it was on `main` (`24c0825`) and the words of 2.10 switched on, on Claude Code
  2.1.354. It passed all 24 checks, and a fresh reader found nothing lost that the session had decided, promised or been
  told ([`board/reviews/signing-words-2.10-linux-20261226-run2.md`](../board/reviews/signing-words-2.10-linux-20261226-run2.md)).
  A run before it that day had failed one check, and the gauge was mended between them. No release holds this gauge
  yet. Not seen: an interactive window, a second Team Lead's seat, Windows, macOS.
- **`/atrio` in a container, in WSL 2:** on 2026-12-22 it set up a practice project there: headless, with prepared
  answers in place of a person. A setup can end with the guard not armed
  ([`docs/status-record.md`](status-record.md#added-since), "Added since").
- **The next version's `/atrio`, on Windows 11:** on 2026-12-30 an earlier state of `main`'s text set up a made-up project, with no
  person at the window. Its three roles started there, each one's test write was refused, and its Team Lead built a first task,
  had it read and merged it ([ticket T-18](../board/tasks/TE-1/T-18.md)). Since then its first answer and its questions have
  been seen in other made-up projects. Not seen: a person at the window, a hand-over there, a newer release brought into a
  project, another system. No release holds this text yet.
- **`v2.7.2`'s gauge on Windows 11 is not signed:** two signing runs on 2026-12-22 did not pass every check (14 of
  15, then 13 of 15). So `v2.7.2` is signed on Linux only. `v2.7.1` stands on `v2.7`'s signature on Windows 11.
- **Linux:** since 2026-12-20 the suite runs there in the public check, on a clean Ubuntu runner
  ([`.github/workflows/check.yml`](../.github/workflows/check.yml)). An outside review in December 2026 also installed a release there and ran the
  suite: 5,626 of 5,650 tests passed. Nothing live has run there: no role window, and no
  hand-over cycle.
- **macOS:** since 2026-12-21 the suite runs there in the same check, on a clean macOS runner. Nothing live has run
  there. One question stays open: whether the guard recognises a path typed with the wrong letter case, which a
  macOS disk accepts ([`docs/architect-findings.md`](architect-findings.md), A13).
- **What "tests only" rests on for both:** the public check at `882976c`, where the suite and the plugin check each
  passed on all three systems (read on GitHub on 2026-12-22). At `cbc69bd`, v2.8's commit, it was green on all three
  again ([`board/decisions/2026-12-22-go-v2-8-release-note-and-tag.md`](../board/decisions/2026-12-22-go-v2-8-release-note-and-tag.md)). A test for a Windows form is skipped there, and so is
  one that needs a signed-in Claude Code. The plugin check also arms the guard in a scratch project and shows it
  refuse two governing writes, with sample events and not in a session.
- **The guards and the merge tool are armed in this repository only.** Since 2026-12-14 `/atrio` can copy them
  into another project and arm them there; that has run in a scratch project, and no real project has adopted them
  yet (see "Limitations"). Their row says where they have been seen to work.

Evidence: [`docs/adopting.md`](adopting.md#status), "Status"; [`docs/status-record.md`](status-record.md#what-ran-in-wsl), "What ran in WSL", [`docs/atrio-guard.md`](atrio-guard.md), [`docs/seat-files.md`](seat-files.md),
[`docs/merge-tool.md`](merge-tool.md), [`docs/harness-facts.md`](harness-facts.md). The plan for the other systems is
[`docs/consults/atrio-20261213-1.md`](consults/atrio-20261213-1.md).

## Limitations

- **The guards are not a security boundary.** They stop drift and accidents, not a determined agent. A shell
  command can do anything the operating system's user can ([`skills/atrio/STANDARD.md`](../skills/atrio/STANDARD.md), section 7;
  [`docs/atrio-guard.md`](atrio-guard.md#named-limits), "Named limits").
- **The machine's forbidden command forms are a drift guard, kept in a file the roles can write.** Since lane G2
  merged (`e212cc8`), the guard refuses the shell forms the installation profile's `forbidden_commands` entry lists.
  The profile is outside every repository, so a role's file tool can edit it, and a broken entry refuses every shell
  call on the machine until the CEO mends it ([`docs/atrio-guard.md`](atrio-guard.md)).
- **No real project has been set up by `/atrio` yet.** It has run in this repository (an audit) and in scratch and
  practice projects (setups). A setup can end with the guard not armed, because arming
  asks for a yes of its own; it was seen on 2026-12-22. Read the guard's line in its report ([`docs/status-record.md`](status-record.md#added-since), "Added since").
- **A project on `v2.8` cannot go to the next release, 2.10, yet.** Nothing moves it, and its role pages do not fit the
  standard of 2.10. So 2.10 is not to be installed on a machine where a project runs on `v2.8`
  ([`docs/adopting.md`](adopting.md#upgrade-go-back-remove), "Upgrade, go back, remove").
- **No real project has adopted the guards and the merge tool yet.** `/atrio` copies them into a project and
  switches them on only after a check passes; this was shown in a scratch project on 2026-12-14. Until a project
  has been through that, every limit on its roles is a rule the roles follow, not a mechanism. A project that
  already has a PreToolUse hook of its own cannot be armed yet ([`docs/adopting.md`](adopting.md#status), "Status").
- **Review records kept on another branch are held less firmly.** The merge tool can read a project's verdicts
  from a branch other than the one it merges into. Two limits come with that choice: a verdict withdrawn in the
  moment between the tool's last read and its push is not seen, and who may write the records there is a rule the
  roles follow, not a mechanism. A project that keeps its records on the branch it merges into, as this
  repository does, has neither ([`docs/merge-tool.md`](merge-tool.md#the-three-keys-for-an-adopting-project), "The three keys for an adopting project").
- **There is no spend ceiling.** Claude Code has none for interactive sessions; ATRIO can measure spend and does
  not cap it.
- **A context line can come one request late.** The gauge takes its reading from Claude Code's transcript, which
  gets a reply only when the whole reply is complete, so a hook can find it one request behind (seen on Windows and
  Linux, 2026-12-22). In `v2.7.1` the line is then said at the next reading, and the check on a large read uses the
  older number. From `v2.7.2` on (`7f109de`) that check uses an estimate, and the hook after a tool
  call waits up to one second near a line. A line can still come late in a long reply, or at a prompt
  ([`docs/harness-facts.md`](harness-facts.md); [`docs/gauge-failures.md`](gauge-failures.md#a-late-reading), "A late reading").
- **One checkout, one operating system.** A project's local settings name one machine's interpreter, so the same
  checkout is not opened from Windows and from WSL ([`docs/consults/atrio-20261213-1.md`](consults/atrio-20261213-1.md), section 1.1).
- **The three role windows run in the same permission mode,** or messages between them wait for approval
  ([`docs/adopting.md`](adopting.md#one-rule-for-the-windows), "One rule for the windows").
- **The public check is new, and it decides a merge only when the merge run asks for it.** Since 2026-12-20 the suite runs on a clean
  Ubuntu runner and a clean Windows runner at each pull request and at each push to `main` or to a lane's branch
  that changes anything outside [`board/`](../board); on a lane's branch a newer push ends the older run
  ([`.github/workflows/check.yml`](../.github/workflows/check.yml), merged at `ed349fd`), and since 2026-12-21 on a clean macOS runner too, with a
  second job for the plugins (`882976c`). Since 2027-01-02 (`f13572b9`) all three run for what goes onto `main`, for a pull
  request and for a push that asks for it; any other push runs on Ubuntu alone. It holds no secrets; a test that needs a signed-in Claude Code is skipped
  there. A merge waits for the tool's own required check on the reference machine, or, when the merge tool is run
  with `--on-github`, for this check of the merge commit ([`docs/merge-tool.md`](merge-tool.md)).
- **The spend gate is not built, and the one measurement tool is this repository's own:** [`tools/atrio_spend.py`](../tools/atrio_spend.py)
  reports tokens from a project's transcripts and no release delivers it ([`docs/adopting.md`](adopting.md#status), "Status").

## As of

2026-12-22, after v2.8's tag (`cbc69bd`). The whole page was read that day at `5d3e75f`, the commit tagged `v2.7.2`;
for v2.8, "Version", "Install", the test count and the public check were changed, and
later that day what this page says of `/atrio`. On 2027-01-02 that was brought up to date
again, with the warning for a project on `v2.8`. Kept by the Architect of this
repository.
