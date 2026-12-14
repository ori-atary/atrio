# Note `atrio-20261215-1/architect/1`: before the guard reads the machine's forbidden command forms

Offered by the Architect on 2026-12-15, not asked: brief `board/briefs/atrio-20261215-1.md` names the Architect for
the challenge of its shape, the lane is high-assurance (STANDARD §4, the classes), and it changes an interface of
`docs/architecture.md`, section 3. Advice; the TL decides inside its brief. Lane G2 had no branch when this was
written.

**The answer.** The shape holds: machine facts stay in the private profile, and a sentence that failed four times
becomes a mechanism. Five points before building. The second and the fourth can each cost a review round if they
are met late.

**Read for it:** the brief and its lane file at `5efe910`; in `tools/atrio_guard.py`, `_flat`, `_flat_commands`,
`_claude_matches`, `_claude_starts`, the head of `refuse_claude_starts` and where the two shell rules are called;
in the gauge, `config_dir`, `profile_path`, `profile_block` and `capacity`; `.claude/atrio.json`'s class lists.
**Not read:** the rest of the guard; its tests; the four slips themselves, so the exact forms that were typed.

## 1. It is a new interface, with a second reader

- **Today the guard reads nothing outside the project** (the config and the seat files). The values block of the
  installation profile has one reader, the gauge (`profile_block`). After this lane it has two.
- **The guard's unit cannot import the gauge:** it is four files that travel as a byte-equal copy, and the gauge
  lives in another skill. So the block's grammar is read a second time, and the place for that is
  `tools/atrio_paths.py`, which the guard, the merge tool and the check already share.
- **A contract with two readers is tested from both sides.** Give both suites the same sample texts: a heading at
  any level, the first `json` fence under it, the next heading of that level or above ending the section.
- **The gauge is not disturbed by a new key:** it reads the keys it knows with `get` and ignores the rest (read).
- **The key needs a public home.** `skills/atrio/LOCAL.example.md` is where an adopter learns what the block may
  hold. That file is in brief `-8`'s lane W1, so it is a shared file: the line lands after W1, or W1 carries it.

## 2. A malformed entry, and the way back

`docs/architecture.md`, convention 3: a bad config refuses, and is never read as its default. Applied here:

| The profile | The guard |
|---|---|
| no file, no values block, or no such key | refuses nothing, as the brief says |
| the key is there and well formed | refuses the forms it lists |
| the key is there and malformed, or the block does not parse | **refuses every shell call,** with a reason that names the profile and says who mends it |

The third row can lock every role's shell in every armed project on the machine (finding A9). It is still the
right row: read as "nothing forbidden", a typing slip in a private file would switch the mechanism off silently.
What makes it bearable is the way back. The profile is outside every repository, so the CEO mends it in any editor
and no guard is in the way. The reason must say that, and `docs/atrio-guard.md`, "Locked out", gains the case.

**A profile that cannot be read at all** (a lock, a permission) is a fourth case for the TL to decide. I would
refuse, with the same reason: the guard cannot know that nothing is forbidden.

## 3. Its off switch is writable by those it binds

A path outside the repository is not the guard's business, so a role's or a worker's file tool can edit the
installation profile and remove the entry. Under the guard review bar
(`board/decisions/2026-12-11-guard-review-bar.md`) that is a deliberate act and a named limit, not a defect: the
guard stops drift, and all four slips were drift. It must be named, in the lane's docs line and in
`docs/facts.md`. Closing it (the guard refusing a file-tool write to that one path) is "any other guard change",
which the brief puts out of scope: a scope question for the CTO, if anyone wants it.

## 4. Match the parsed command, and mind the variable

- **Forms as data, not as patterns.** The guard already turns a command line into simple commands of a program
  and its arguments, through wrappers of a shell (`_flat_commands`). An entry can be a list of forms: a program's
  name, and where needed an argument that must be there. No regular expression from a private file: a bad one is
  one more malformed case, and a slow one runs on every shell call of every window.
- **The near-misses in the lane file pass by construction** with a parsed match: a word inside a path, a quoted
  string, `-` as another program's argument.
- **The form most likely typed is the one a text match cannot see.** The parser does not expand variables. A
  command that starts the interpreter through a variable has that variable's text as its program, not the
  interpreter's path. So an entry must be able to name the variables too, and the tests need each spelling of one
  interpreter: the bare name, the full path with forward and back slashes, quoted, with `.exe` and without, and
  through a variable. A guess, since I did not read the slips: at least one of the four was the variable form.
- **Wrappers:** `env X=1 <program>`, `timeout 600 <program>`. The rule for the harness's own name looks at the
  raw text and at every word of a simple command. For a common program name that would refuse honest lines (the
  name as an argument of another program). Checking the program position, plus a short list of wrappers that are skipped, keeps the
  near-misses passing; what it then misses is a named limit.
- **Where it is called:** beside the two existing shell rules, in both places they are called (the role and
  session entries, and the sub-agent entry), so every judged window gets it.

## 5. What it does not cover, to say in the docs

A main window with no role (the CEO's own, an `/atrio` window): the guard does not judge it. A project on the
same machine with no armed guard. A command inside a script that a permitted command runs (STANDARD §2, "What no
guard covers").

## Who decides what

- **The TL,** inside its brief: every point above; this note is advice.
- **The CTO:** whether closing section 3's limit joins the brief.
- **Mine, recorded when the lane merges and not before:** in `docs/architecture.md`, section 3, the values block
  gains the guard as a reader, and the guard gains its first file outside the project; the docs lines of sections
  2, 3 and 5 in `docs/atrio-guard.md`, `docs/gauge-failures.md` and `docs/facts.md`.

## Forward lines

- 2026-12-15: the CTO ruled on section 3: the limit is named, and closing it stays out of the brief's scope. The
  TL was told by the CTO.
