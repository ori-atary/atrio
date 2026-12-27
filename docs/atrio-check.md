# The setup check: `atrio_check.py`

The check lives beside the guard, as one unit with it: the guard (`atrio_guard.py`), its paths module
(`atrio_paths.py`), the merge tool (`merge.py`), its search for private text (`premerge.py`) and the check. In this
repository they are in `tools/`. In an adopting project `/atrio` copies the five and the programs that the role pages
call (`atrio_asks.py`, `atrio_log.py`, `atrio_tasks.py`, `record_review.py`, `atrio_spend.py`, `atrio_meeting.py`) into
`.claude/atrio/tools/`, and the standard to `.claude/atrio/STANDARD.md` (`skills/atrio/atrio_adopt.py`). The check
names each of these programs that is missing. Where the copy's record names the standard, a standard that is missing or
differs from the record fails; a project set up before that gets a line and no fail. So far that has run in a scratch
project and in the tests' fixtures, and in no real project. Run it from the copy:

    "$ATRIO_PY" -I .claude/atrio/tools/atrio_check.py [--before-arming | --print-hooks | --caps | --record FILE | --board]

It prints one line per check, then one "Not checked" line, and exits 1 when any check fails (2 on a usage error). It
reads the project and writes nothing into it; its probe seat lives in a scratch folder. It never starts Claude Code
and never uses the network. `--caps`, `--record` and `--board` are modes of another
kind, each with its own section below.

A line can hold a name that comes from the project. Where the output's encoding cannot write a character of it,
the line shows that character as its backslash escape, so the run goes on and two different names stay different
(since 2026-12-15; before it the run ended in a traceback, finding A14).

## Three modes, one canon

The hooks are checked by equality, not read for meaning: option B of `docs/consults/ceo-trio-20261211-2-29.md`,
ruled in `board/decisions/2026-12-12-guard-delivery-road.md`. The check holds the canonical hook text in one place,
and `/atrio` writes what the check prints.

| Mode | Passes (exit 0) when |
|---|---|
| `--print-hooks` | the config can be read (exit 2 when it cannot): it prints, as JSON, the guard path the canon names, the value of the settings file's `hooks` key, and each role skill's frontmatter `hooks` block |
| `--before-arming` | no PreToolUse hook is in `.claude/settings.json` and no role skill has one yet, and every other line is ok. This exit code is the gate: no hook is written without it |
| none (after arming) | the hooks equal the canon, and every other line is ok |

**The canon** names the guard in the check's own folder, when the check sits inside the project, and
`.claude/atrio/tools/atrio_guard.py` otherwise. So the same rule gives `.claude/atrio/tools/` in an adopting
project and `tools/` here, where it equals the hooks armed today:

- `.claude/settings.json`: `hooks.PreToolUse` is exactly one entry, matcher `*`, one command hook
  `"$ATRIO_PY" -I "$CLAUDE_PROJECT_DIR/<copy>/atrio_guard.py" session || exit 2`, with `"shell": "bash"` and
  `"onFailure": "block"`. Compared as parsed JSON, so whitespace, key order and the file's other keys are free; a
  repeated key fails.
- each role skill (a key of `write_allowlist`) at `.claude/skills/<role>/SKILL.md`: its whole frontmatter is
  `name: <role>`, a folded `description: >`, and the canonical `hooks` block naming `role <role>` with the nine-name
  matcher. Compared as text after line endings, so any other key or line fails.
- no other skill under `.claude/skills/` and no agent under `.claude/agents/` has `hooks:` in its frontmatter: a
  role window runs those too.
- `disableAllHooks` is not true in `.claude/settings.json` or `.claude/settings.local.json`.

A hook that differs is reported as "a hook this check did not write: read it yourself", never as broken. The merge
tool reads hooks for its own job (finding the guard in a branch's settings); a test holds that its reader finds the
guard and its entry in the canonical commands.

## What a line shows

Each line ends in one of these words. The merge tool's probe (`merge.guard_probe_calls`, `merge.run_guard_call`)
makes the calls, and the check adds the refusals the standard counts on.

| Word | It means |
|---|---|
| present, absent | the file, the hook entry, the config entry or the ignore rule is there, or is not |
| starts | the guard script, run in a scratch folder as a hook runs it, answered a harmless call |
| answers as configured | the guard let through the calls the config allows, at its `session`, `subagent` and `role` entries |
| refused the probe | the guard refused a call the config forbids: a worker's governing write, a reviewer's write inside the repository, an unnamed type's CEO-gated write (each through the `session` entry, as the canonical hook runs it), a role's governing write, a call from a session that does not hold the seat |

The failing forms are "does not start", "did not answer as configured" and "did not refuse the probe".

The config lines also show that the merge tool's three keys parse (`integration_branch`, `required_check`,
`records`, `docs/merge-tool.md`), and, where the records live on another branch, that the worker's `no_push_to`
names that branch.

## What no line claims

- That a hook fires. The check reads the settings file and runs the script itself; the harness is not in the loop.
- That any window is guarded, or that a role skill's hook fires. That takes a typed role command and belongs to the
  role's first boot.
- That `ATRIO_PY` reaches a hook. The line shows the variable in the check's own environment, and whether it names
  the interpreter running the check.
- Hooks from outside the project's tracked files: the user's and managed settings, personal skills, plugins, a
  `--settings` flag.
- Anything about branch protection, or about a platform it did not run on.

It never prints "verified", "enforced", "active", "protected" or "secure". A pass means "installed". `/atrio` adds
"verified" only beside a live observation it names.

## The caps mode

`--caps` stands beside the hook checks and shares the file with them, nothing else (merged 2026-12-15, brief
`atrio-20261214-8`). The standard before 2.10 asked for it (its §13 rule 7, and the sections named here). The mode holds
the sizes that standard fixed, and no other:
- a role's state file, about 150 lines (§8);
- the CEO's page, about 60 lines (§13 rule 6);
- since lane T of brief `atrio-20261216-2`, merged at `26002e1`, the project's charter, about 60 lines. The rule for it is consult `atrio-20261216-1`, part 2, and
  it reaches the standard with lane S.

    "$ATRIO_PY" -I .claude/atrio/tools/atrio_check.py --caps

- **What it reads.** The board's folder: the path the config's `records` key names, else `board`. In it,
  `state/<name>.md` for each role of the config's `write_allowlist` (the last word of the role's name, so
  `<p>-cto` gives `cto`) and for any other `.md` file found in `state/`; and the page, `BOARD.md`. Where the
  board's folder holds no `BOARD.md` and the project's root does, the root's page is counted, under the same cap:
  a project that already kept its front page there keeps it. And the charter, `CHARTER.md`, when the board's
  folder holds one. A project that has not run v2.7's start has none, and gets no line for it, not a `--`.
- **What it prints.** One line per file: `ok` with the count and the cap; `WARN` when the file is over its cap;
  `--` when the file is not there, or the project has no board folder. Lines are counted by their newline bytes.
- **It warns and never blocks.** It exits 0 whatever it finds: a file over its cap, a config that cannot be read
  (the default folder is used, and no line says so), a failure inside the mode (one line, no traceback). Only a wrong command line
  exits 2. A role over its cap must still be able to boot and rewrite its file.
- **It needs no merge tool beside it,** runs no guard and writes nothing.

What it does not show:
- **That a role runs it.** A role skill that `/atrio` drafts calls it in its boot (the skill's mode B step 2, merged
  at `205d6db`), and says what a role does with a WARN: rewrite its own file, tell the owner of another. This
  repository's own role skills do not call it yet; they are governing files and wait for the CEO's next `/atrio`
  window. Either way, running the check is policy.
- **Anything about a file's content** or its headings.
- **A board kept on another branch.** The folder is looked for in the working tree only; where it is not there, the
  one line says so.
- **Any other size.** A role skill's length is not a cap the standard fixes, so it is not counted.

In this repository on 2026-12-15 it counts the three state files and says of the page "not found": the CEO's page
is not yet a file of this board.

The modes that print their own lines sit in one table in the check (`SIDE_MODES`): a mode is one function and one
entry there.

## The record mode

`--record <file>` checks that one record holds its form (merged 2026-12-15, brief `atrio-20261214-11`, lane R;
the design is `docs/consults/atrio-20261214-12.md`). The forms are those of standard v2.6, in force since
2026-12-15: its §15 says the project's check reads a record's form, and that a record that fails is corrected
before it is pointed to. `/atrio` writes the four templates into the board's `templates/` folder. Since lane T of brief `atrio-20261216-2`, merged at `26002e1`, the
check also knows the project's charter. Its template, `skills/atrio/templates/charter.md`, stays in the skill with
the intake's. `/atrio` fills it at the intake: how it does so is lane K's.

    "$ATRIO_PY" -I .claude/atrio/tools/atrio_check.py --record <file>

**The form is picked from the record itself,** never by an option, in this order:

| Form | Known by | What must hold |
|---|---|---|
| An ask to the CEO | `kind: ask` and an `id` that starts `CEO-` | what `atrio_asks.py` holds of an ask (below, "The asks"): its keys, its parts in their order, none blank, and the file's name as its ID |
| A request's file | `kind: request` and a `request` key (a decision file of `kind: request` has none) | `request` (the file's name), `state`, `asked`, `briefs`, `private`; a title; "What was asked", "Why", "Done when" and "Result" |
| A review record | a `verdict`, `stage` or `must_fix` key in its header, or a title that starts "# Review:" | the header as the merge tool reads and counts it (the check calls the merge tool's own reader); a title with the header's branch and the first eight characters of its head; "What this change does" and "Read"; a "Stage 1" line that opens with Pass or Fail and agrees with the verdict; the headings "Must fix", "Should fix", "Nice to have" and "Evidence", the first and the last never empty ("None" where there is nothing); "Not checked"; a closing verdict line with the header's word and its full head; the Must-fix numbers the same in the header and the body |
| A decision file | `kind: go` or `kind: waiver`; or a header with `kind` and `date` and no `id` | a date; the CEO's words quoted; and for a go or a waiver, that the merge tool's own reader counts it; a `reach` or `undo` that is not one of its words is a warning |
| A brief | an `id` key in its header, or a title that starts "# Brief " | the header's `id`, `from`, `to`, `date` and `form`; the id as the file's name, or the id and a dash and a suffix that does not begin with a digit and does not make the name another id; the title "# Brief <id>: ..."; the six parts of the short form, and the five more of the full one; "Not authorised:" with words after it; a budget with its unit, or "none"; each grounding fact with exactly one of the five marks, and "check:" on an inferred or unverified one; "Default:" on each decision; a high-assurance brief is never short. A brief with `kind: consult` is checked for its header and title only. Its acceptance, once there: the heading with its time, "Accepted" or "Sent back" on a named report, and the lines Met, Limits accepted, Spend (two numbers and a unit) and Findings filed |
| A lane file | a title that starts "# Lanes of brief" | the title's id as the folder's name; "Challenge"; the five parts of a full brief's half, all or none; the heading "Lane states"; and for its report, once there, the six lines, with two numbers and a unit in "Cost" |
| The project's charter | a title that starts "# Charter:", checked last, so a record with `id`, `kind` or `verdict` keeps its own form | the title "# Charter: <the project>"; under it, one line with the date of the confirmation, the path of its record, and that the charter changes only on the CEO's recorded word; the eight parts What it is, For whom, What "working" means, Off-limits, What comes first, People, Unknowns and Changes. Each content line of the first six ends in its source mark, "(the CEO's words)" or "(from the study, confirmed)", or is an Unknown line. An Unknown line names who settles it, by when, and its backlog id. Changes holds "None yet" or dated lines that name a decision file. A WARN over about 60 lines |
| A consult's answer | a title that starts "# Consult " | the title "# Consult <id>: <the question>"; a file name that is not another consult's id (`consult-<id>.md` is its own); "Asked by ... on <date> under STANDARD ..."; "The answer"; "Read for it"; "Not read", with words after it; "Who decides what"; "Not answered here" when the answer has question sections; and for a departure from a rule, one of the three answers |

In every form, a line of the template left in angle brackets fails. A limit, by design: the check reads nothing
inside a code span or block, since records quote commands and template lines there, so a placeholder written inside
code is not caught. The record templates put none there, and a test holds them to it.

- **What it prints.** One line per fault, `FAIL` or `WARN`; then one line that says the record holds its form or
  does not; then a "Not checked" line. The two warnings: a short brief far over its size, and more than three
  decisions for the CEO.
- **Exit codes.** 0: the record holds its form (a warning is not a fault). 1: it does not, or no form is
  recognised, or the file is not UTF-8 text. 2: no such file, or a wrong command line. Unlike `--caps` it judges:
  a record that fails is corrected before it is pointed to, and nothing is blocked by that.
- **It shows form, never truth.** Its last line says so: not that anything the record says is true, that a mark
  is honest, that advice or findings are sound, or where the record is filed.

What it does not hold:
- **That anyone runs it.** No hook and no merge condition calls it. The merge tool's conditions are unchanged: it
  reads a record's header and never its body.
- **Records written before the forms.** This repository's briefs, reviews and consults of before v2.6 were not
  written to them and are not expected to pass.
- **An id with a slash in a consult's title.** The title's id holds letters, digits, dots, dashes and
  underscores, so a consult named by a message id is written with dashes there.

Run in this repository on 2026-12-15, at `f67dd8c`: the newest go (`board/decisions/2026-12-15-go-readme.md`) and
the consult `docs/consults/atrio-20261214-12.md` hold their forms. The review record of the lane that built the
mode does not (four parts of the body are absent), nor do brief `atrio-20261214-11` and its lane file: all three
were written before the forms. A consult asked by the TL fails on the slash in its title alone.

## The board mode

`--board` reads the board's own records and says which of them is stale (merged on 2026-12-18 at `0fe9553`, brief
`atrio-20261216-2`, backlog item 111). It reads files and git, and writes nothing. It is how the records are kept by
code and not by a role's memory: the gauge runs it and shows its lines to the roles (`docs/gauge-failures.md`, "The
board note").

- **The CEO's page against the decisions.**
  - The page is `BOARD.md` in the board folder, or at the project's root. Its refresh time is on a `Refreshed:` line,
    or on the first line that begins with a date under `## Refresh time`. A page with neither is stale.
  - A decision's date is its `date:` line, or else the date its file name starts with.
  - The page is stale when its day is before the newest decision's day. On the page's own day, each decision of
    that day is compared by its latest commit time with the page's time. A page that gives a date and no clock
    time is dated by its own latest commit.
- **The refresh time is the machine's local time.** After a valid clock, `hh:mm` or `hh:mm:ss`, the line may hold nothing, or the
  word `local`. Any other word there, `local` followed by a zone's name included, gives a stale line that says to
  write local time; such a page is compared no further. The line says the time names a zone when the word looks
  like one (`UTC`, `Z`, `+02:00`, a common abbreviation such as `CET`), and otherwise names the word itself
  (`has "(after" after the time`). Markdown around the line is read through: list and quote marks before it, and
  bold, italic or code marks in it (a bulleted `**Refreshed:**` line reads like a plain one). A plain line, of
  either form, is looked for first (under the heading a list mark `-` or `*` still counts as plain), and a
  marked-up line is read as the refresh time only when the page has no plain one. A marked-up line whose
  `Refreshed:` label sits in a single code span is an example and is not read. A fenced or indented code block
  is not told apart: an example line there is read by the same rule. Since `76c5c45` the whole line is read:
  text after the date that is not a clock, and a clock out of range (an hour over 23, minutes or seconds over 59),
  give a stale line that says the time cannot be read. Refusing a zone is one case; honouring one was many, and it
  failed a review round
  (`docs/consults/atrio-20261218-2.md`).
- **A lane file's state lines.** Every lane in a lane file's `## Lanes` list needs a state line under
  `## Lane states`. A lane file with no such list is an older form and is not checked. The form of a state line, and
  its zone, are the merge tool's (`docs/merge-tool.md`, "The lane's state line").
- **A brief's `items:` line, as a warning.** A brief whose front matter has no `items: [..]` list gets a `WARN` line,
  here and under `--record`. It is never a failure, because a project has briefs written before the key existed. A
  request of `kind: consult` is exempt. Since `76c5c45` so is, under `--board`, a brief whose work is accepted: one with
  a `## Product acceptance (CTO)` heading whose first paragraph begins `**Accepted`. A brief sent back, or with no
  such part, still warns.

- **Two briefs with a shared area, as a warning** (brief `atrio-20261222-12`). A brief's `to:` names a Team Lead's
  seat (`TL`, or a named one as `TL <name>` or `tl-<name>`), and its `area:` line lists the folders and files it may
  change. Two briefs, neither with a recorded acceptance, for different seats, whose areas share a path get one `WARN`
  line: it names both briefs, both seats and the path, and its owner is the CTO. These lines lead the other warnings.
  A folder and a file in it are shared. A leading or closing `/` and a closing `/**` are not part of a path, and an
  entry that is then empty, `.`, `*` or `**` means the whole repository. `[]` and `[none]` mean no area. A product
  acceptance is read as above; a consult's request is not compared. A brief with no `area:` is never compared, so
  write it on both. An `area:` written as a YAML block list reads as empty,
  and a `to:` with an invalid seat name (not a letter and then at most 15 letters or digits) reads as no Team Lead's
  seat, so neither brief is compared. Patterns are not read otherwise, and `--record` does not look at `area:`. The
  gauge only counts
  this warning, and its line calls every warning a brief with no `items:`, so with two Team Leads the CTO runs
  `--board` after writing a brief.

- **The asks.** Where `<board>/decisions/asks/` exists and `atrio_asks.py` is beside the check, each fault of the
  asks is a `STALE` line, and one line `asks  <the reminder>` lists the open asks. Where the folder or the program
  is absent, nothing is said of asks; a failure of the program never stops the rest of the check.
- **The log of decisions.** Where `atrio_log.py` is beside the check, a month of the log that is behind its files, a
  `reach` or `undo` with a wrong value and a `supersedes` that names a missing or a newer file are each a `WARN` line.
  It never stops anything. A project with no log folder and none of the new keys is told nothing.

**What it prints.** One `STALE` line for each fault, then one `WARN` line for each warning, each as
`<file>:<line>: <message> (<owner>)`. The owner is the CTO for the page and the briefs, and the TL for a lane file.
At most 50 lines are printed and the rest are counted. The closing line is `ok    board records: none stale` or
`FAIL  board records: N stale`, with `(N warnings)` after either when there are any. It exits 1 only when a record is
stale. A fault inside the check is one `FAIL` line and exit 1, never a traceback.

**Named limits.**
- **Two records keep two zones:** the page's time is local, and a lane file's state lines are UTC. A role used to
  one will write it in the other once, and be told. One zone for the whole board is a design for later.
- A page's time means something only in the zone of the machine that wrote it. A check run on a machine in another
  zone is off by the difference. The trio runs on one machine.
- A brief written before `items:` that has no recorded acceptance (a `## Product acceptance (CTO)` part opening `**Accepted`) warns under `--board` until someone edits it.
- The mode checks that a record is fresh and has its form, never that what it says is true.

## The asks

`atrio_asks.py`, beside the check, keeps what needs the CEO: one file for each ask,
`<board>/decisions/asks/CEO-<n>.md`, with an ID that is never used again. Its commands are `line` (the open asks),
`new` (the next ID and a file to fill in), `take` (the CEO's answers message; nothing changes without `--write`),
`close`, `reopen` (a closed ask is open again) and `check`. Only the CTO's window writes with it, and it commits
nothing. Each command that writes also writes the CEO bullets under "Decisions waiting" on the CEO's page;
`check --write` does so after a file was edited by hand. `--help` on a command says what it takes.

**The number `new` gives** is the highest used one plus one. Every `CEO-<n>` of one to four digits counts as used, in
any case and whatever stands before it: on the whole CEO's page, and in the names and the text of the files in the asks
folder. Write each number out in full (`CEO-35 to CEO-40`): of "CEO-35 to 40" only 35 counts. A number with a digit or
a letter right after it, or a date ("ceo-2026-12-11"), is no ask. A line "the next is CEO-41" counts too, so the new
ask is CEO-42, and `new` says to bring that line up to date. A gap does no harm; a second use does.

**What `take --write` and `close` refuse** (`take` alone says the same and writes nothing):
- **Words that name a currency,** by word, code or sign, with or without a number. `--private <ID>` keeps the words in
  the private folder; `--plain <ID>` writes them where the sentence is fit to be public. An amount with no currency
  beside it ("up to 500", "5k") is not seen: read the words before `--write`.
- **An ask that changed** since the last commit while its `rev` did not: its question, "Why it matters", an option, the
  recommendation, "Waits for it", "Goes on without it", "The options in full", "For exactly", `reach` or `undo`. Raise
  `rev`, or commit a slip of the pen. `short`, `type`, `blocks`, `request` and "Changes" need no new `rev`. `close`
  looks for this with `answered` only.
- **A git that does not answer,** since such a change would not be seen: `--not-compared` goes on without the
  comparison. An ask never committed at its revision is taken, and a note names it. `check` says nothing of either.
- **An ask that was closed in the last commit and is open again at the same `rev`:** an answer to it as it was would
  count for it as it is, and a reader that saw it answered goes on taking it so. `close` looks for this with
  `answered` only. `check` names it too. Put the file back as it was when closed, and bring the ask
  back with `reopen`. Do so before you commit: once such a change is committed, nobody sees it any more, and `reopen`
  refuses the file, since it is open there.
- **An ask whose file changed while the command ran,** and an answers file that lies inside the project.

**A closed ask is brought back** with `reopen CEO-<n> --from <file with the reason>`. It is open under its number, with
`rev` one higher, so an answer to the older revision is refused. Under "Changes" stands, in fixed words that other
programs read:

    - r3 (2026-12-27 10:00): brought back: <the reason, on one line>
      It had ended: withdrawn, 2026-12-26 18:20.
      > <what stood under "Answer", word for word>

By "brought back:" a reader tells "back" from "changed", also one that was not looking when it happened. What the CEO
had decided stands until there is a new answer, and the log of decisions (below) goes on showing it. Of a private ask
the line says `brought back: Private.` and nothing more; the reason and how it had ended go to the private folder. An
ask that is open, that does not exist, whose record has a gap (no `rev`, no answer, no time in `closed`), or that would
not hold the form of an open one is refused, and so is a reason that names an amount of money (`--private` and
`--plain` as above). Then nothing is written.

**How far a decision reaches.** An ask may say `reach` (`piece`, `part`, `project` or `outside`) and `undo` (`easy`,
`costly` or `no`). One that reaches the project or outside it, or cannot be undone, also holds the part
`## The options in full`, before "For exactly": for each option its letter, then `For:`, `Against:`, `Means:` and
`Costs:`, each with something after it; `check` names the option and the word that is missing. A private ask has
neither. Once any ask of a project has one of the two keys, `check` warns of an open ask
without them; no exit code changes.

## The log of decisions

`atrio_log.py`, beside the check, gives one line to each decision file and to each closed ask that has no decision
file of its own.

    "$ATRIO_PY" -I .claude/atrio/tools/atrio_log.py find [words] [--request N] [--touches WORD] [--since DATE] [--standing]
    "$ATRIO_PY" -I .claude/atrio/tools/atrio_log.py write
    "$ATRIO_PY" -I .claude/atrio/tools/atrio_log.py check

- **`write` runs on the integration branch,** after the merge or in the commit that brings a decision. The log is a
  record: the merge tool refuses a branch whose commits add a file under the board's folder.
- `write` makes `<board>/decisions/log/<year>-<month>.md` anew. The merge tool and the board's check read no file in
  that folder as a decision. A second run changes nothing. A month's page without the program's mark was kept by
  hand: `write` then writes nothing, and names it.
- **Only what git tracks or holds staged is written.** Of any other file not even the name goes in; `write` names it
  to the one who runs it, and `find` shows it, marked "only on this machine". Where a public decision names such a
  file, the log says `[not tracked]`. It goes by the name in the text, so every machine writes the same log. The words
  come from what git holds staged: an edit that is not staged is not in the log, and `check` does not call the log
  behind for it.
- **Keys a decision file may hold,** each on one line (`skills/atrio/templates/decision.md`): `summary`, `why`,
  `request`, `touches`, `reach`, `undo`, `ask` and `supersedes`. Old files need no change. `supersedes` names a
  decision file, with or without its path and `.md`. A closed ask has no line of its own once a decision is its
  answer: by `ask: CEO-<n>`, or by his answer in the asks' form (`CEO-<n> r1: A`). A mention does not count.
- **An ask that was brought back** (`reopen`) keeps its line while an answer of the CEO's counts: open again it shows
  the last one, under the day it was given ("Answered 2026-12-26, open again: ..."); withdrawn or overtaken later it
  shows that answer and then the end. A decision file dated on or before the day it came back does not take the line
  of an answer given after that; so one written on that same day stands beside the ask's line. Of a private ask
  nothing is known here, so while it is open again it has no line.
- **What the program worked out stands in [brackets].** What was decided comes from a part named for it ("What it
  decides", "What it covers"), else from the CEO's quoted words, marked "His words"; of several points it shows the
  first that is not the old wording, and says how many there are. Where the file got a later part, such as "Addendum"
  or "Withdrawn", the line names it, since it may change the decision. The request comes from a brief's `items`, a title or
  a date from the file's name. What it did not find, or what is in doubt, is a dash: `summary` says it for sure.
- **Two things it never works out.** Why it was asked is the key `why`, or an ask's part "Why it matters". That a
  decision is replaced, in full or in part, is the key `supersedes` of a file that is not older and that names it by
  its file name and nothing else. Everywhere else stands a dash: most older files name no reason in such a form, and a
  file may say in its text alone that it replaces or withdraws another. So the dash under "Stands" does not say that a
  decision still stands. `find --standing` leaves out what such a key names, and says that the rest is not proven.
- `find` reads the files as they lie here, never the written log. Each word, or phrase in quotes, must stand in the
  file; marks of emphasis, code and links inside a phrase do not matter. It shows 20
  lines and says how many more there are; one full date alone (`find 2026-12-22`) shows them all. Under the decisions
  it names the CTO's rulings in briefs that hold the words: a heading or bullet that calls a CTO message a ruling, or
  a paragraph that opens with ``**Ruling `<brief>/cto/<n>` ``.

## A known cost

A project with a PreToolUse hook of its own in its settings file (a secrets scanner, say) fails the settings line:
the canon allows exactly one entry. How a project's own hooks sit beside the guard's is not decided here.

Tests: `tools/test_atrio_check.py`.
