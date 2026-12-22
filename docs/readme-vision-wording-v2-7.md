# README and vision: the wording for v2.7

**What this is.** The exact replacement text for `README.md` and `docs/vision.md`, place by place, so that both
are true for v2.7 and lead a newcomer to the manual (`docs/manual.md`). It is a proposal to the CEO, for one go
together with the manual.

- **Why a page and not an edit:** both files are his and are CEO-gated (`docs/architecture.md`, rule 10). The
  Architect cannot write them. A worker applies this page on the lane's branch, and nothing here binds until his go
  names that branch's head (scope `atrio-20261216-2/cto/74`).
- **The direction is his already:** consult `atrio-20261217-8`, part 3, which he approved
  (`board/decisions/2026-12-17-readme-vision-direction-and-human-read.md`). The words below are new.
- **He may keep any line as it is.** Each item stands alone: striking one leaves the others whole.
- **Line numbers** are those of `main` at `c8919cd` (2026-12-19).
- **Not looked at:** the pictures themselves. Items R3 and V3 say what they must stop saying.

## `README.md`

**R1. The badge and a "Start here" line.** Line 14: `Standard-v2.6-blue` becomes `Standard-v2.7-blue`. After the
row of links (line 26), a new block:

```html
<p align="center">
  <strong>New here? Start with <a href="https://github.com/ori-atary/atrio/blob/main/docs/manual.md">Working with a trio</a></strong>,
  the one-page manual, from install to upgrade.<br>
  v2.7 is the working version (<a href="https://github.com/ori-atary/atrio/blob/main/skills/atrio/RELEASE.md">what it brings</a>);
  v3.0, the public one, follows the benchmarks.
</p>
```

**R2. The roles table** (after line 58), one new row:

```text
| **Helpers** | Each leadership role's own assistant for lookups and checks. It writes nothing and talks only to its role. |
```

**R3. Persistence** (lines 110 to 117). The percents are gone from the standard and the gauge: the lines are token
amounts. The picture's `alt` text becomes:

```text
The context lifecycle: a role is active while context accumulates; at the short-step line it starts no long step; at the hand-over line it stops, writes its state file and hands over; at the compaction point Claude Code compacts the window; the same role boots again in the same window, reads its state, reconciles it with project reality and resumes.
```

The three bullets become:

```text
- **At the short-step line** the role starts no new long step.
- **At the hand-over line** it reaches a safe point, tells the other roles, and rewrites its state file: decisions,
  work in flight, open messages, lessons. Then it works on in short steps.
- **At the compaction point** Claude Code compacts the window, and a hook tells the same role to boot again in the
  same window. It reloads its state, checks it against git, and pull requests and CI where it has them, and
  carries on.

The lines are token amounts, set down from the window's auto-compact setting. With the reference setting of
400,000 they lie at 280,000, 330,000 and about 366,000. A smaller setting moves them earlier, and under a setting
of 293,000 a window cannot hold a role
([the manual, part 8](https://github.com/ori-atary/atrio/blob/main/docs/manual.md#8-hand-over-and-compaction-seen-from-outside)).
```

**The two pictures** `docs/diagrams/context-lifecycle-light.svg` and `-dark.svg` carry 55 %, 60 % and 65 % (their
`alt` text says so). They should carry the three names instead: the short-step line, the hand-over line, the
compaction point, with or without the reference amounts.

**R4. Quick start.** Three places:
- Lines 156 to 157 become:

  ```text
  `/atrio` studies your project, then asks you only what the repository cannot answer: a short intake, each question
  with a recommended answer. Your answers become a one-page charter that every role is built from. It then sets up
  the three roles fitted to the project, checks the result, and gives you the three commands to launch your CTO,
  Architect and Team Lead. From then on, you talk to your CTO.
  ```

- Line 160: "so each role hands over at 60 % and boots again" becomes "so each role hands over at its hand-over
  line and boots again".
- Lines 165 to 166 become:

  ```text
  The full walkthrough is one page, [Working with a trio](https://github.com/ori-atary/atrio/blob/main/docs/manual.md).
  The installation detail and the status of each part are in
  [Adopting ATRIO](https://github.com/ori-atary/atrio/blob/main/docs/adopting.md).
  ```

**R5. Learn more** (line 193), a new first bullet:

```text
- [Working with a trio](https://github.com/ori-atary/atrio/blob/main/docs/manual.md): the manual, one page.
```

**R6. Kept as it is:** "no outside adopters and no benchmark yet" (line 184). It stays true at the v2.7 tag, since
the benchmarks start from v2.7. The platform lines (178 to 179) were not checked again for this page.

## `docs/vision.md`

**V1. The badge** (line 18): `Standard-v2.6-blue` becomes `Standard-v2.7-blue`.

**V2. "Getting started"** (lines 107 to 255). It repeats the install pages and is untrue in two places read for
this page: it says the skills link to the cloned repository and that the clone must stay on `main` (the installer
installs a numbered release), and it does not know the intake or the charter. The
proposal keeps the opening (lines 107 to 116: the two skills and the sentence after the table) and his example of a
first request (lines 237 to 247), and replaces parts 1 to 5 and part 7 with:

```text
The road from a clone to a first request is one page, [Working with a trio](manual.md): what you need, the
install, the first sitting with `/atrio` and its intake, launching the three windows, your day as CEO, and the
upgrade. [Adopting ATRIO](adopting.md) holds the installation detail and the status of each part, and
[Harness facts](harness-facts.md) the Claude Code behaviours it all rests on.
```

Part 6 then stands as "### Give your CTO a first request", without its number.

**V3. The lifecycle picture** (line 453): the `alt` text becomes R3's, ending "reconciles it with project reality
(git, PRs, CI, board), checks in and resumes its responsibilities." The illustration under it (line 463, an
uploaded image) was not looked at: if it shows percents, its caption's "conceptual" covers it or it is redrawn,
as he prefers.

**V4. Money words,** by his directive of 2026-12-12 (tokens, never dollars). None of the four names a dollar
figure, so each is a matter of taste:
- Line 303: "The relevant economic metric is the cost of an accepted deliverable, rather than the price of an
  individual model call." becomes "The measure that matters is the tokens an accepted deliverable costs, not the
  tokens of one model call."
- Line 305: "Exact model identifiers and measured costs belong in the installation profile." becomes "Exact model
  identifiers and measured token use belong in the installation profile."
- Line 676: "A budget policy should not be mistaken for a hard financial limit." becomes "A budget policy should
  not be mistaken for a hard limit on spend."
- Line 619, "per unit of human attention, time and money": **recommended to keep.** It is the standard's own
  sentence (STANDARD §0).

**V5. The status line** (line 702) becomes:

```text
Version 2.7 of the operating standard is the working version. Version 3.0, the public one, follows the benchmarks.
The first tagged release was version 2.6.
```

**V6. "Available"** (lines 706 to 717), optional. One line changes and four are added:

```text
- [x] Installer for Windows and Linux: installs a numbered release, creates the installation profile and uninstalls.
- [x] The intake and the one-page charter that every role is built from.
- [x] A helper for each leadership role.
- [x] The hand-over cycle held by the gauge's gates, with an event log.
- [x] The manual, "Working with a trio".
```

"Next" is his list and is left alone.

## What this page does not do

- It changes no rule and no number: each figure is STANDARD §8's, as `docs/facts.md` gives it.
- It does not word the release note; that is the release lane's.
- After the go and the merge, this page becomes a record: a dated line here says what he kept, struck or changed.

## Added on 2026-12-19, after the manual's checks

The cold read failed on six claims and the walk-through passed with stumbles (the lane file of brief
`atrio-20261216-2`, the three lines of 00:35 UTC). Who folds what, as answered to the TL
(`atrio-20261217-8/architect/6`):

- **The Architect, in `docs/manual.md` on `main`:** the idle compaction's threshold; gate 1's "newest record"; the
  guard test only where a guard is armed; `<p>`'s hyphens; Git Bash as a check; which numbers go into a launch
  line; what is Claude Code's own (model ids, effort, the permission mode, another config folder); twelve words.
- **A worker, on the lane's branch, from the items below:** the example profile (E1 to E3) and the pictures (P1).
- **Nobody now:** two gaps in the standard itself, recorded as finding A18 for an `/atrio` window.
- **Timing, the TL's and the CTO's:** the lines that say "v2.7" are true once the tag and its release note exist.

**E. `skills/atrio/LOCAL.example.md`.** It is in code class, so the lane's review covers it and it needs no go.

**E1. A seat's model** (lines 37 to 38). "It must be a model with a 1,000,000-token context window, run on Claude
Code 2.1.340 or later (the lowest version the harness facts were verified on). Nothing else is claimed." becomes:

```text
  - `model` is the model id for that seat. Its context window must lie above the seat's auto-compact setting, and
    the setting is at least 293,000 tokens (STANDARD §8, "The floor"); the reference runs use a 1,000,000-token
    window on Claude Code 2.1.340 or later, the lowest version the harness facts were verified on. Nothing else is
    claimed.
```

**E2. The two numbers and the launch line** (lines 39 to 45). After "only when you have confirmed them in a run of
your own.", one sentence more:

```text
    Until then, the number in a launch line is the project's own auto-compact setting, the `autocompact` of its
    `.claude/roleopt.json`, which `/atrio` shows with the three launch commands.
```

**E3. The placeholder forms** (lines 57 to 58). After "Leave the key out, or give `[]`, and nothing is refused.",
one sentence more:

```text
  The two forms in the block below are placeholders: they are well-formed and match no program you would run, so
  they refuse nothing until you replace them with your own.
```

E3 states what `skills/atrio/RELEASE.md` says of release 2.6.1 ("placeholder forms that match nothing"). The
worker confirms it against the guard's tests before writing it. The first wording here, "match no command", was
too strong, as the branch's review found: a command that types the placeholder text as its program is refused.

**P1. The lifecycle pictures,** with R3: "Within the existing session" reads "in the same window". A compaction
that comes with no hand-over, as in an idle window, is not drawn; one line under the picture may say so, as the CEO
prefers.

**R7. The context plan as a second picture** (added on the branch, after R3's paragraph; recorded here so that the
go covers it). The branch at `1ce3338` adds one lead-in line and a picture, `docs/diagrams/context-plan-light.svg`
and `-dark.svg`:

```text
The same plan as one column, read from the bottom up. The role's own lines and the harness's are in two colours:
```

Its `alt` text:

```text
The context plan as one column, read from the bottom up: the boot load, then the working room with the short-step line inside it, then the hand-over line; the effective range runs from zero to the hand-over line. Above it are the hand-over room, the reserve, the compaction point, the harness gap and the auto-compact setting. With the reference setting of 400,000 the short-step line lies at 280,000, the hand-over line at 330,000 and the compaction point at about 366,000.
```

The order and the names are STANDARD §8's, "The context plan", read against it by the Architect. The picture
itself was not looked at.

**One more from that review:** `docs/vision.md` has a double blank line near its line 133 on the branch; the worker
removes it. No wording.

## Added on 2026-12-19, after the signing run

**R8. One more limit** (asked by the CTO, `atrio-20261216-2/cto/82` and `/cto/83`; written here at 11:03 local, inside
the same go). Under "Known limitations", after the "Persistence" bullet, a new bullet:

```text
- **Context lines** can come one request late. The gauge reads Claude Code's own record of the session, and that
  record has been seen one request behind.
```

Why: in the signing run a hook read the request before the current one, so the hand-over line was said one reading
late. It is inferred from that run's timings, not proven (`docs/harness-facts.md`). The same limit is already in
`docs/facts.md`, "Limitations", which the README's limits link to, and in `docs/gauge-failures.md`. **Optional:**
the README's list is short and this limit is small (one request, about 2,400 tokens in that run, against the
36,000 kept free above the hand-over line). The Architect would leave the README as it is and let the link carry it; the
CEO decides.

## The CEO's go, 2026-12-19

Written at 11:44 local (09:44 UTC), from the decision record
(`board/decisions/2026-12-19-go-v2-7-readme-vision-manual.md`). The CEO read the branch
`issue/atrio-20261216-2-docs-text` at `6ffa01e` and the manual on `main`, and gave his go.

- **Kept:** R1 to R7 for the README and V1 to V6 for the vision, both lifecycle pictures (P1) and the context-plan
  picture, and `docs/manual.md` as on `main` since `2905e7c`.
- **Not taken:** R8. The README's limits already link to the facts page, which carries that limit.
- **Added by him:** the vision names the helpers, as the README does. Two places, worded in the decision record:
  the sentence before the organisation chart, and a Helper row after the Reviewer in the role table. The go is
  bound to the branch's head with those lines, `4b93774`.
- **Needed no go:** E1 to E3, in code class.
- **Still to come:** the branch merges with or after the v2.7 tag, since its "v2.7" lines are untrue before it.
  Any other change to `README.md`, `docs/vision.md` or the manual needs its own go.

**M1. The manual's line on the turn's end, proposed, not yet true.** The go binds the manual's text, so this change
waits for two things: the merge of the lane that lets gate 1 see a commit made in a shell (Lane Gate1Bash of brief
`atrio-20261216-2`, not merged when this was written), and a go of its own. In part 8, lines 215 to 216,

```text
(a message it sent, a sub-agent it started or a file it wrote)
```

becomes

```text
(a message it sent, a sub-agent it started, a file it wrote or a commit it made in a shell)
```

The Architect reads the merged code before the line goes in. Until then the manual says less than the gate does,
which is the safe side.

**M2. "Each one once", from the last cold read** (a nice-to-have of the review that passed the branch,
`board/reviews/issue-atrio-20261216-2-docs-text-6ffa01ec.md`). It needs a go of its own, with M1; it depends on no
merge. In part 8, line 214,

```text
The gauge's gates hold the steps, each one once.
```

becomes

```text
The gauge's gates hold the steps.
```

Why: only the block of a turn's end is once for each record, and the next sentence already says so. A boot's end
is refused each time until its steps are on record, as the manual's line 216 says, and a large read or a spawn is
refused each time it is tried (`docs/gauge-failures.md`, "The gates", the table). So "each one once" says more than
is true, and the sentences after it carry the detail.

**M1 and M2 are taken** (written at 12:37 local, 10:37 UTC, on 2026-12-19). The CEO gave his go on both, word for word
as above, with the setup text of the gauge's skill
(`board/decisions/2026-12-19-go-v2-7-gate1bash-skill-and-manual.md`). They are not written on `main`: the TL puts
them on the branch `issue/atrio-20261216-2-docs-text`, which merges with or after the tag and so after the lane
that makes M1 true. Still owed by the Architect before that branch merges: M1 read against the merged gate.

**M1 was read against the merged gate** (`4544098`, 2026-12-19): it is true as worded.

## `skills/atrio/STANDARD.md`: one sentence, proposed

Written at 13:12 local (11:12 UTC) on 2026-12-19, for finding A19 (`docs/architect-findings.md`; backlog item 138,
before the tag; `atrio-20261216-2/cto/86`). The standard is CEO-gated, so this needs the CEO's go, and it goes on
the same docs branch.

**S1. Gate 1 and a commit made in a shell.** In §8, "The gates", item 1 (lines 495 to 496):

```text
The gate notes a sent message, a spawn, or a tool write of a project file; a commit or push made in a shell is not seen.
```

becomes

```text
The gate notes a sent message, a spawn, a tool write of a project file, or a commit of the role's own made in a shell; a shell write that is not committed, and a push, are not seen.
```

Why: the gauge merged on 2026-12-19 (`4544098`) counts such a commit, so the old sentence contradicts the release
it ships with. Nothing else in the item changes. "Of the role's own" is as the gauge judges it, by the paths the
role may write (`docs/gauge-failures.md`, "The gates", with the one named limit). The line numbers are those on
`main` at `4544098`; the worker finds the sentence by its words.

**S1 is taken** (written at 15:12 local, 13:12 UTC, on 2026-12-19). The CEO gave his go, word for word as above
(`board/decisions/2026-12-19-go-v2-7-readme-vision-manual.md`, "The standard's sentence S1"). It is on the docs
branch with M1 and M2, read there by the Architect at `98ea3f3`: all three are as worded on this page. The branch
merges with or after the tag.

## Merged, 2026-12-19

The docs branch merged at `f8d0edd` (written at 16:14 local, 14:14 UTC). Read on `main` by the Architect: M1 and M2
in `docs/manual.md`, part 8, and S1 in STANDARD §8 are as worded on this page; the vision names the helpers; both
badges say v2.7. This page is now a record of what was proposed and what the CEO took. A later change to the
README, the vision, the manual or the standard needs a go of its own.

## Proposed after the tag, for v2.7.1

**R9. The platforms line of "Known limitations"** (written at 18:48 local, 16:48 UTC, on 2026-12-19; asked by the CTO
for the CEO's v2.7.1 request, `board/decisions/2026-12-19-request-v2-7-1.md`, finding 3). It needs the CEO's go.
The Architect has not read the outside review's own text, only its record; the wording below follows
`docs/facts.md`, "Platforms". Today:

```text
- **Platforms:** Windows 11 is the only platform with full tests and real use. On Linux (WSL) the installer and an early test suite
  passed once, in December 2026; no role has run there yet. macOS is untested.
```

Proposed, as reworded by the CTO at about 18:50 local (16:50 UTC) from the review's own findings:

```text
- **Platforms:** Windows 11 is the only platform with full tests, real use and a signed role cycle. On Linux, an outside review in December 2026 ran the installer and the full suite: 5,626 of 5,650 tests passed; no role has run there yet. macOS is untested.
```

Why: the present line understates and misdates what has run on Linux. The review installed a release there and ran
the full suite; three guard tests are among the failures (its finding 4). The Architect's first wording here said
that the install of a release and the full suite had never run on Linux: that was wrong against the review, which
the Architect has not read, and it is replaced. The figures are the review's, as the CTO relayed them, and are
not checked in this repository. `docs/facts.md`, "Platforms", still gives this repository's own evidence only; its
Linux column is for the v2.7.1 docs pass. When v2.7.1 brings a signed role cycle on Linux, this line changes
again.

**R9 is taken** (written at 20:13 local, 18:13 UTC, on 2026-12-19). The CEO gave his go on the reworded line
(`board/decisions/2026-12-19-go-v2-7-1-readme-platforms.md`; the merge go, bound to the commit, is
`2026-12-19-go-v2-7-1-docsfix-readme.md`). It is written on the branch of Lane DocsFix of brief `atrio-20261219-1`,
not on `main`, and merges with that lane. The go covers no other change to the README.

## Proposed on 2026-12-22, after the public check gained macOS

**R10. The platforms line again.** It needs the CEO's go. Its last words, "macOS is untested", are no longer true:
since 2026-12-21 (`882976c`) the public check runs the suite on a macOS runner too, and it passed there and on Ubuntu
(read on GitHub on 2026-12-22). Proposed:

```text
- **Platforms:** Windows 11 is the only platform with full tests, real use and a signed role cycle. On Linux and macOS the test suite passes in the public check; no role has run on either yet.
```

**V7. The same fact in `docs/vision.md`,** line 567. Its last two sentences become:

```text
On Linux and macOS the test suite passes in the public check, but no role has been run there.
```

**When:** the lines understate and mislead no adopter into a failure, so they can wait. v2.7.2 plans a signed role
cycle on Linux, which changes both again. Recommended: one change, with v2.7.2.

**Replaced on 2026-12-22, both R10 and V7.** Neither is applied. The CEO approved other texts for v2.7.2, and those
bind: `board/decisions/2026-12-22-go-v2-7-2-platform-words.md`.
