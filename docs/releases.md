# Releases: how ATRIO is numbered, cut and installed

An adopting project runs a numbered ATRIO release, never this repository's `main`, which changes several times a day.
A project changes only when its CEO chooses to upgrade (the README's principle: the CEO keeps the wheel). The
decision behind this: `board/decisions/2026-12-12-evolution-releases-and-measurement.md`, decision 1.

## What a release is

**The first release, `v2.6`, was tagged on 2026-12-15** at `a5a127c`: standard v2.6, with the release note
`skills/atrio/RELEASE.md`, which says that 2.5 was never tagged on its own. The CTO installed it from a fresh
clone into a scratch config folder; the output ended "Installed: release v2.6". The examples below use its
number. This machine's own skills link moved to it on 2026-12-16 ("This machine").

A release is a git tag on a commit of `main`. Nothing else makes one: no branch, no archive file, no list.
- **Name:** `v` and the number, for example `v2.6`. The number is the standard's version (`skills/atrio/STANDARD.md`,
  first line) when the release carries that standard; a release that changes skills or tools but no rule adds a third
  number (`v2.6.1`). A tag is never moved or deleted: a mistake is fixed by the next release.
- **What it holds:** the whole repository at that commit. What an adopter receives is the `skills/` folder of the tag
  and nothing else, because the installer delivers the skill folders only. A plugin is built from the same folder at
  the tag, with its manifest, README, licence and notice beside it (step 6 below). Every folder under `skills/` that holds a
  `SKILL.md` is delivered, so a new skill ships with the next release without a change to the installer.
- **Its version and note:** one small file inside the payload, `skills/atrio/RELEASE.md`. Its `version:` line is the
  number; below it, one section per release, newest first, in plain words for an adopter. The installer checks that
  the tag and the file agree, and refuses a tag whose commit states another version.
- **What it must not hold:** the name of one of this repository's own sub-projects. Since `0fe9553` a test reads every
  tracked file under `skills/`, its name too, and fails on a word of its list
  (`tools/test_release_payload_words.py`, backlog item 112). The list is kept outside the payload.

## The note

Plain words, written for the CEO of an adopting project, not for a developer. Each release's section says:
1. **What this release is:** one short paragraph.
2. **What you get:** what is in it that a project can use.
3. **What changed for a project:** the differences that touch a project's own files or habits, with numbers where there
   are numbers, and "nothing" where there is nothing. It also says what the new gauge does in a project that stays on
   older words: the gauge is the one part that changes in every project as soon as the machine has the release.
4. **How to upgrade:** the two steps below.

The note is part of the release: it is written and reviewed on the branch that cuts the release, and the CEO reads it
before the tag.

## How a release is cut

1. **The content is on `main`.** Everything the release should hold has merged through the merge road, with its
   verdicts. A release is never cut from a branch.
   **One exception, decided by the Architect on 2026-12-22:** v2.8's content and its cut are one branch, with one
   review and one merge run (brief `atrio-20261222-6`). What the rule protects still holds: the tag is on a merge
   commit on `main`.

   **The docs are true for it.** This holds for every release: the CEO set the gate for v2.7
   (`board/decisions/2026-12-17-docs-ready-before-v2-7-tag.md`), and the CTO made it standing (consult
   `atrio-20261217-8`, its forward lines).
   - Before the cut, the Architect says in one line that `docs/**` and the manual (`docs/manual.md`) are true for this
     release, naming the manual's sections it checked.
   - The CTO cites that line when it brings the note (step 3).
   - The manual exists since 2026-12-19 as a first draft, written for v2.7. Its cold read and its walk-through
     (consult `atrio-20261217-8`, part 4) come before the line is given for that release.

   **The hand-over cycle is signed for it,** when the release changes the mechanism: the gauge, its hooks or their
   setup text, or `docs/gauge.md`. The CEO made it a step of every such release
   (`board/decisions/2026-12-18-persistence-full-build-and-grant.md`; consult `atrio-20261218-1`, "The signature").
   A release that changes none of these says so in its note and stands on the last signature. It is also run again
   when a Claude Code version changes how compaction behaves.
   - **What it is:** one paid session in a scratch project outside the repository. It fills a role window past its
     lines, hands over, is compacted and boots again. A checker then judges the cycle's marks from that session's
     event log, its transcript and its git history, and one fresh reviewer on the strong tier reads the state file
     as handed over, the summary and the first steps after the boot.
   - **Who runs it:** the TL, on the CTO's word, with the gauge as it is on `main` at the commit to be signed:
     `tools/signing/sign_fixture.py build`, then `launch`, which starts the one capped command and nothing else.
     The cap is the harness's own flag for a headless run; the spend is reported in tokens.
   - **What signs:** `tools/signing/sign_marks.py run` exits 0 only when every mark of the cycle passed and
     nothing failed in the run's other legs. A mark the run did not exercise is not a pass. `sign_marks.py record` then writes the signature under `board/reviews/`: the
     mechanism's full commit id, the Claude Code version, the model, the marks table, the reviewer's verdict and the
     tokens. It never overwrites a record.
   - **A run that does not sign** goes to the CTO, and is diagnosed before anything is fixed: a failed mark can be
     the mechanism's, the harness's or the mark's own.
   - The CTO cites the signature record when it brings the note (step 3).
   - It is never part of the suite, and no release delivers `tools/`: an adopting project does not run it.
   - **v2.7 is signed, since 2026-12-19** (written at 15:12 local, 13:12 UTC): the record is
     `board/reviews/signing-v2.7-run3-20261219.md`, for the mechanism at `5015adc`, on Claude Code 2.1.346. It was
     the third run of that day. The first showed that gate 1 did not see a commit made in a shell, mended at
     `4544098`; the second showed the gate seeing such commits, and its failed marks were faults of the marks and of
     the run's own prompt. The third passed all twelve marks and the harness-version check, and its reviewer passed it. **One leg was not
     exercised:** a role that ignores the warning and pushes on. The role did not push on, so no gate had to refuse
     it. The CTO ruled that the run signs with that leg named as unproven live, covered by unit tests only
     (`atrio-20261216-2/cto/90`); the record and the release note both say so.
   - **v2.7.2 is signed on Linux and not on Windows 11** (written on 2026-12-22). It changes the gauge, so it needs its own
     signature, and its brief asks for one on each system. **Linux** (Ubuntu in WSL 2):
     `board/reviews/signing-v2.7.2-linux-20261222.md`, for the mechanism at `7f109de`, on Claude Code 2.1.354, every mark
     passed. The record says that the run was named a trial beforehand and counted afterwards (`atrio-20261219-1/cto/19`),
     and that a first run had failed on the late reading. **Windows 11:** two runs, neither signed. In the first the run's
     own task filled the window twice, so there were two compactions where mark 8 expects one. In the second a turn ended
     with the state file older than the last decision, inside gate 1's known bound. The signings then stopped, by the CTO's
     ruling `/cto/20`; the causes are in the lane file of brief `atrio-20261219-1`, the lines of 04:16 and 04:27 UTC. A
     signature holds only while nothing of the mechanism differs between `7f109de` and the release's commit.

   **The change of the gauge is tried under an open role window,** before each release and both ways: the last release's
   gauge begins a seat and the new one takes over, then back again. The seat must stay. It was tried once, on 2026-12-27,
   between v2.8 and the `main` of that day, and holds for those two only (`docs/consults/T-38.md`).
2. **One change cuts it:** a branch that sets `version:` in `skills/atrio/RELEASE.md` and adds the new section on top,
   headed exactly `## Release <number>`: `atrio_fetch.py` offers no release whose note lacks it.
   The same change sets `version` in both tracked plugin manifests, `plugins/claude-code/.claude-plugin/plugin.json`
   and `plugins/codex/plugin.json`: the plugin check and its test fail while they differ from `RELEASE.md`.
   It is code-class (it lives under `skills/`), so it merges like any code, on a fresh reviewer's verdict.
3. **The CTO brings the CEO the note** with the commit it would tag, and asks for the go. The note is the thing the
   CEO decides on.
4. **The tag is the release act, and it is the CTO's, on the CEO's go only.** On the merge commit of step 2:
   `git tag -a v2.6 <commit> -m "ATRIO 2.6"`, then `git push origin v2.6`. No worker, reviewer or TL creates or
   pushes a tag.
5. **Shown before it is announced:** a scratch clone of the public repository, `git fetch --tags`, then
   `<python> install.py --config-dir <scratch folder> --release v2.6`. The output says which release it installed.
6. **The plugins, built from the tag.** Only for a release that carries them; its note says whether it does.
   **v2.7.2 and v2.8 skip this step:** they ship without the plugin files, and their notes say that no release carries the
   plugin yet (v2.7.2: `atrio-20261219-1/cto/16`, (e); v2.8: the CEO,
   `board/decisions/2026-12-22-one-release-2-8-key-today-and-double-budgets.md`, point 5). Findings A20 and A21 come first. The version in the two manifests is still
   set (step 2), because the test asks for it.
   - **The check is the public check's, and no role runs it.** Before the tag is made (step 4), the CTO reads the
     `plugins` job of the `check` workflow on GitHub, in the run for the very commit to be tagged. It must be green on
     Ubuntu, Windows and macOS. The job builds both plugins from that commit. It validates the Claude Code plugin with
     `--strict`, installs it in a scratch config folder and runs its setup steps, and it checks the Codex package; no
     sign-in, no model.
   - **Only a full run counts** (since T-70, `f13572b9`). Its last job is named `suite (every test, once)`; a small run
     is Linux alone, and its last job is `suite (every test, on Linux only)`. After a merge with `--on-github` the full run
     is the one of the passing branch, `issue/candidate-...`, on the very same commit, and the run on `main` is small.
     After a merge that ran its tests on this computer the run on `main` is the full one. Has the commit to be tagged no
     full run, as when only the board moved while the merge waited for GitHub, start the workflow by hand on the tag,
     and read it before anything is published.
   - **Why not a role:** the check starts Claude Code, and the guard refuses that start to the CTO and the TL. The
     CTO ruled on 2026-12-22 that the job carries it (finding A20, backlog item 152). So no role types the `validate`
     command, nor `tools/plugin_check.py`, which starts the same program from inside a script.
   - **The build is a role's:** the CTO, or the TL for the CTO, in a scratch clone at the tag, never the main
     checkout: `<python> tools/build_plugin.py --out <scratch>/plugins --zip`. It builds the Claude Code plugin and the
     Codex package from the tagged commit's `skills/` and `plugins/` sources, with the version from
     `skills/atrio/RELEASE.md`, and writes nothing in the repository. It starts no other program.
   - **Where it is published:** the two zips, `atrio-claude-code-plugin-<version>.zip` and
     `atrio-codex-plugin-<version>.zip`, are attached to the tag's GitHub Release by the CTO, on the Release page.
     The Codex zip is marked "experimental: packaging only; no ATRIO skill has run under Codex" in the Release text.
   - **For Claude Code's plugin directory**, which reads a folder of a repository at a git ref, the listing's source
     is not settled yet. The recommendation: a branch `plugin-release` in this repository that holds only the built
     `plugins/claude-code/` (and `plugins/codex/`), one commit per release, pushed by the CTO after the zips are
     attached; the listing tracks that branch, so each commit there is one release. The CTO settles it before the
     CEO's first save in the portal, since a listing's repository and folder cannot change afterwards. Submitting
     and publishing in the portal are the CEO's.
7. **Then the CTO tells the CEO** it is out, and the machine step below can follow.

A release is not cut by a script. One release at a time needs a page and a checklist; automation waits until the
number of releases asks for it.

## How a machine installs one

**In a clone that holds no release tag** (one made before the first tag and not fetched since), the default run says "No release is tagged
yet, so this installs from this checkout" and installs as `--from-checkout` does. `--release v2.6` with no such tag
still refuses. Once any `vX.Y` tag exists, the default installs the newest one, as below.

`<python> install.py` run in a clone installs the newest release tag (`--release v2.6` names one). It extracts the
tag's `skills/` into `<config>/atrio-releases/v2.6` (a folder of its own; it is never changed after, and a later
release goes beside it), links every skill folder from there into `<config>/skills`, and prints
`Installed: release v2.6 (commit ...)`.
- **Why an extraction and not a second checkout:** a checkout is a git repository that can be switched, pulled or left
  in a half state by a tool; an extracted folder is plain files, cannot drift, has no history to carry and holds only
  what is delivered. The installer marks the folder with the commit it came from (`.atrio-release.json`), and it
  refuses to reuse a folder whose tag has since moved.
- **Checks first:** a failed check, a conflict or a dry run changes nothing, and nothing is extracted into the config
  folder until the plan holds. `--replace`, `--dry-run`, `--uninstall` and `--old-checkout` work as before;
  `--uninstall` removes the links the installer made, into the checkout or a release folder, and leaves the releases, the
  profile and your own links.
- **For development only:** `--from-checkout` links the checkout's own skills, as the installer did before releases.
  The output says "This is not a release."

## How an upgrade goes

Two separate choices, both deliberate:
- **The machine,** by one of two roads. On both the new release is extracted beside the old one and the links move; the
  old release stays.
  - *With the program* `atrio_fetch.py`, which the releases after v2.8 carry in `skills/atrio/`. It needs no clone.
    `look` names the newest release and shows what is new in it, and changes nothing. `get <tag> <commit>`, with the two
    values that `look` printed, installs exactly that release; with an older tag it goes back. Both need the network.
    The commands stand in [`adopting.md`](adopting.md).
  - *In a clone:* `git pull --tags`, then `<python> install.py` (read `--dry-run` first). Going back is
    `<python> install.py --release v2.6`, naming it.
- **A project:** run `/atrio` in it. It first says where the project stands (`skills/atrio/SKILL.md`, section 1).
  - In a project that it set up with the words of 2.10, it shows what differs and the newer release notes, and on the
    CEO's yes replaces the copy and renews the pages (section 6). A standard that is the project's own stays where the
    release changed no rule; else the step stops before it writes.
  - A project with roles of its own it brings over to 2.10, on the CEO's yes (`skills/atrio/SKILL.md`, section 9).
  - In a project on old ATRIO words or a mix, it says so and writes nothing.
  - No file of a project changes because the machine did. The role pages of 2.8 do read the installed standard, so
    read the release note before the machine takes a newer one.

## This machine: moving its skills link to a release

This machine's skills link pointed at the main checkout until 2026-12-16, when the CEO's `/atrio` window moved it to
release `v2.6` by the steps below (`.claude/atrio_record_2026-12-16.md`, item 5); they stay as the record of how, and
as the road for the next move and for the way back. Moving it is the only step that can leave every project here
without its skills, so it has a precondition, a check at each step and a way back. **It is not a lane's work and is
never run by the builder of the installer.**

**What the move of 2026-12-16 showed:** steps 3 to 5 gave what they say, with one line step 3 did not list (below),
and the links lead into the release folder. One window was open across the move, the CTO's, whose seat predated the
re-point of step 1; the move went ahead because `skills/` was byte-identical between `v2.6` and `main`, so either
path ran the same gauge. The last check of step 5, a new window running `/atrio` from the release, has not run yet:
it is the CEO's next `/atrio` in a fresh window.
1. **Precondition, met on 2026-12-14** (brief `atrio-20261214-2`, `cto/2`; backlog item 66): the CEO's `/atrio`
   window re-pointed this repository's four gauge hooks, which ran the gauge through the skills link, at the main
   checkout's own `skills/compaction-roleopt/roleopt_gauge.py`, and kept the old four lines as their way back
   (`.claude/atrio_record_2026-12-14.md`). Without that, the hooks would run the release's gauge while the
   hand-over command runs `main`'s, two versions of one program on the same state files. After the re-point the
   TL's window ran the gauge's `status`: its hooks had fired seconds before, with no fault. That shows the new
   commands run where they are loaded; the status line does not say which path a hook ran from, and today both
   paths lead to the same file. A change to a project hook has been seen to reach running windows
   (`docs/harness-facts.md`), but not for this file. So **reopen the role windows before the move:** a window opened
   after the re-point reads the new commands for certain.
2. **Precondition:** release `v2.6` is tagged on the main checkout (the CTO's act, on the CEO's go).
3. **Read the plan:** in the main checkout, on `main`, `<python> install.py --release v2.6 --dry-run`. Expect one
   `remake` line per skill link (each ends "it pointed into another checkout or release of ours; only the link changes") and no `CONFLICT`.
   A release that brings a skill this machine has not linked before adds a `link` line for it: that is a new link
   beside the others, not a conflict (`v2.6` brought `roadmap-page` this way). A skill the release does not have adds a
   `remove the link` line: our link to it goes.
4. **Move:** the same command without `--dry-run`. Expect `relinked` per skill and `Installed: release v2.6`. Only
   links change; the profile is never edited.
5. **Check:** `--dry-run` again reports every link `already linked, no change`; each link in `<config>/skills` leads
   into `<config>/atrio-releases/v2.6/skills/`; open a new window and run `/atrio` there. Windows that were already
   open are not shown to follow the move: close and reopen them.
6. **The way back,** at any point after step 4: in the main checkout, on `main`,
   `<python> install.py --from-checkout`. It remakes each link to the checkout's own skills, and removes our link to any skill the checkout does not have (a link not known to be ours stays). The release folder stays;
   moving forward again is step 4. Windows already open are not shown to follow the move back either: close and reopen them. Both directions are tested against a temporary config folder
   (`tools/test_install.py`, "the live checkout link moves to a release and back") and were shown in a scratch folder
   with the real command line.

## Limits

- The move on this machine ran once, on 2026-12-16, forward only; the way back (step 6) has run in tests and in a
  scratch folder, not on this machine. A new window running `/atrio` from the release is still to be seen (step 5).
- Whether Claude Code loads skills from another config folder is not shown (`docs/harness-facts.md`), so the scratch
  installs show the links and the files, not a window loading them.
- The install steps of `docs/vision.md` (the long README, until 2026-12-15) still describe the checkout as the thing
  that is linked ("Keep this installation checkout on the `main` branch"). That page is the CEO's text; a wording is drafted for him in
  `board/briefs/atrio-20261214-2/lanes.md`. `docs/adopting.md` and `docs/facts.md` describe the installer as it is.
- This repository has seen the install of a release on Windows only. An outside review installed one on Linux once,
  in December 2026, and the installer's tests pass on Ubuntu and macOS in the public check (`docs/adopting.md`,
  "Supported today").
- No plugin has been published from a tag yet: step 6 was written on 2026-12-21, after `v2.7.1`, and v2.7.2 and v2.8
  skip it.
