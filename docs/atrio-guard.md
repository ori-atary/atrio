# The guards

`tools/atrio_guard.py` holds the hard rules I1 to I9 ("The hard rules", below) at the tool-call boundary. It is built and tested,
and **armed in this repository since 2026-12-12** (`393f487`): the governing patch that arms it was applied in the
CEO's governance window at the cut-over to ATRIO (`docs/migrating-to-atrio.md`), and its live tests passed there
(`board/briefs/ceo-trio-20261211-4/cutover-record.md`; "At the cut-over" below). It is armed in no other real
project yet. Since 2026-12-14 `/atrio` can copy it into a project and arm it there (`docs/adopting.md`, "Status");
that has run in a scratch project, where the copied guard, started by the project's own tracked hook in a live
session, refused a role's governing write.
The design record is `docs/consults/ceo-trio-20261211-1-3.md` section 5.

Guards stop drift and accidents, not a determined agent, and are never a security boundary. The bar a review judges
them against is `board/decisions/2026-12-11-guard-review-bar.md`.

**The reading of shell text is frozen** (the CTO's ruling `atrio-20261222-6/cto/39` of 2026-12-22, on
[`atrio-20261222-6-2`](consults/atrio-20261222-6-2.md)). The guard reads the plain forms this page lists, and it does not
read every spelling a shell accepts. That is a limit by decision, not a fault to mend at sight:
- **A form is added only when it passed the guard and was either typed for real or did harm.** A shape that only a
  deliberate try would produce stays a named limit.
- **A review of a guard change** finds a must-fix in a true slip that passes, in ordinary work newly refused, or in
  anything looser than before. It has two rounds at most.
- What a branch changes is judged once more at the merge, by its files and not by the command that wrote them
  (`docs/merge-tool.md`). A direct push and an untracked file have no such second look.

## The hard rules

A refusal that holds one of these rules ends with its sign. Until version 2.10 this table stood in the standard; there each rule
now stands in plain words (its sections 3 to 5 and 7).

| # | The rule | Held by | How firmly |
|---|---|---|---|
| I1 | The CTO and the Architect write no code and start nobody who does | the guard: file writes only on their list; sub-agents only from the role's list `spawn_agent_types` | the file tools and the Agent tool |
| I2 | The Team Lead writes code in a worktree only, never in the main checkout | the guard: its list, and `worktree_code` | the file tools |
| I3 | A worker never merges, never pushes to the integration branch, never edits a governing file | the guard's rules for sub-agents | the file tools; commands: a drift guard |
| I4 | A reader never changes what it reads | the guard's rules for sub-agents | the file tools; commands: a drift guard |
| I5 | Code comes in only on the conditions of the standard's section 5 | the merge tool | a drift guard |
| I6 | No role and no sub-agent edits the files that hold the rules (`.claude/`, the settings) or the CEO's own files outside their roads | the guard; the merge tool, which asks for the CEO's recorded go | the file tools; the rest: a drift guard |
| I7 | No longer a rule. Until 2.10: spend stays inside the grant | - | - |
| I8 | Only the present holder of a seat acts for it | the guard compares the session with the seat file | calls made after the claim |
| I9 | A helper talks only to the role it serves, and changes nothing | its own list of tools, and the guard | every tool but the shell; the shell: a drift guard |

**What no guard covers.** A shell command can do anything the operating system's user can, and a hook reads only the
command's text. All seats share one user and one Git credential. A skill's own hook ends at `/clear`, so each start
tests the guard.

## The entry points

The hook command, in a role skill's frontmatter or in `.claude/settings.json`:

```
"$ATRIO_PY" -I "$CLAUDE_PROJECT_DIR/tools/atrio_guard.py" role atrio-tl || exit 2
"$ATRIO_PY" -I "$CLAUDE_PROJECT_DIR/tools/atrio_guard.py" subagent || exit 2
"$ATRIO_PY" -I "$CLAUDE_PROJECT_DIR/tools/atrio_guard.py" session || exit 2
```

with `"shell": "bash"` and `"onFailure": "block"`. `ATRIO_PY` is the interpreter's full path, set in the `env` block of
untracked settings; no tracked file holds it.

- **`role <skill>`** runs in a role's main window. The skill is a key of `write_allowlist`.
- **`subagent`** runs for every call and acts only when the hook input carries `agent_type`; a call without it passes
  before anything else is read.
- **`session`** is the entry for the settings file, in place of `subagent`. **It is merged (`6a95529`) and armed
  in this repository since 2026-12-13 (`11704aa`):** the governing patch of brief `atrio-20261212-4` was applied in
  a window the CEO opened (`.claude/atrio_record_2026-12-13.md`). `subagent` stays in the code; no hook here names
  it any more. What the entry does, on every call:
  - a call with an `agent_type` gets the sub-agent rules, exactly as `subagent` gives them. An `agent_type` that
    is not text is no sub-agent's name: such a call is placed as a window's, after the same check of the project
    root that `subagent` makes (since `93e2413`);
  - any other call of a kind the guard judges (a file tool, a command, a spawn, a message, and a tool it does not
    know whose input carries a path or a command: "A tool the guard does not know") is placed by the seat
    lookup (`docs/seat-files.md`, "How the guard reads them"). The window that holds a seat gets that seat's role
    rules. A window a newer one replaced is refused as a non-holder. A window no seat file names passes;
  - a call of any other kind (a Read, a search) passes without the seat files being read.

  It exists because a skill's hooks end when a session is resumed (backlog item 33): a hook read from the settings
  file does not depend on the skill. The role skill's own hook stays as a second line.

**Every refusal names the entry that made it:** `atrio guard: (session) ...`, `atrio guard: (role atrio-tl) ...`,
`atrio guard: (subagent) ...`. With two hooks on one call, that says which one answered.

A refusal prints a PreToolUse `deny` decision on stdout and exits 0. A crash or bad input prints to stderr and exits
2, which blocks the call. The main checkout is `$CLAUDE_PROJECT_DIR`, never the session's cwd; it must hold a
repository's own git directory: a `.git` folder or, since `877ceac` (2026-12-19), a `.git` file that points to one
(a submodule, or a repository whose git directory lives elsewhere). A linked worktree, whose `.git` file points
into another checkout's git directory, is still not a main checkout.

## What each rule is

A command, in the rules below, is what `Bash`, `PowerShell` or `Monitor` runs. A `Monitor` call's `command` is read
as `Bash`'s is, for a role and for a sub-agent, whichever entry gets the call (backlog item 149). `Monitor`'s
web-socket form has no `command` and is not read as one. A sub-agent with a `tools` list is refused `Monitor`, in
either form, unless the list names it. An entry gets only the calls its hook's matcher names: the settings file's
`session` hook matches every tool, but a role skill's own `role` hook lists its tools, and `Monitor` is not among
them, so without the `session` hook, or when no seat file names the window, a role window's `Monitor` call
is not judged.

**A tool the guard does not know** is judged by the shape of its input (backlog item 173), for a role and for a
sub-agent. A `file_path` or a `notebook_path` is judged as a file tool's is; a `command` as a command tool's, with
Bash's reading; an input with both, as both. The tools that only read pass with their path: `Read`, `NotebookRead`,
`Grep`, `Glob`, `LS` and `LSP`. `apply_patch` is refused by name: it names its files in a text the guard does not
read. A call with no `tool_name` or no `session_id` is refused. A sub-agent's other rules (its `tools` list, the
outward and connector tools) stand first. As above, a role skill's own `role` hook gets only the tools it lists, so
for an unlisted tool the `session` hook is what judges a role window.

- A role's Write, Edit, MultiEdit and NotebookEdit only on its `write_allowlist` (exact case), never on a governing or
  CEO-gated path. Held: I1, I2, I6. Strength: enforced for the file tools.
- Where the config holds `final_word_from` (`docs/tasks.md`, "The CEO's final word"), no role and no sub-agent
  writes by hand a file `<records folder>/decisions/<date>-directive-<name>.md`, new or old, in the main checkout or a
  worktree: `tools/final_word.py` writes it from what the CEO typed, and the refusal names that command. A directive is
  told by its name; the other records there (a waiver, a go, a stop, an answer) are written as before. A value that is
  no day refuses such a write. Strength: enforced for the file tools only; a shell can still write the file.
- A Team Lead's role that the config's `worktree_code` names also writes code, tests and docs off its allowlist, with
  the same tools, inside a worktree of the project (`.worktrees/<slug>/`) and never in the main checkout. Governing
  and CEO-gated paths stay refused there. The records' folder (`records.path`, else `board/`) is judged by the
  allowlist alone, in a worktree too. The real path decides, after links are followed: a link in a worktree that leads
  back into the main checkout is refused. The worktree must lie one level deep: its folder directly under
  `.worktrees` (this exact name) holds git's `.git` file, no folder between it and the target holds a `.git`, and no
  part of the name inside is `.worktrees`, `.git` or `.claude`. So a worktree made deeper (`.worktrees/a/b`), one
  inside another, a submodule's files and a folder with no `.git` file of its own are refused, and so is a place the
  guard cannot look at. Any `.git` file counts as a worktree's: what it says is not checked and git is not asked, so
  a hand-made one, or a worktree of another repository, opens too; governing and CEO-gated names stay refused there
  all the same. It reads the disk and starts no git. Without the key a Team Lead's role writes no code in a
  worktree either. Held: I2. Strength: enforced for the file tools.
- Below `.worktrees/`, a file that is not in a worktree one level deep (the folder directly under `.worktrees` holds
  git's `.git` file, and no folder between it and the file holds a `.git`) is refused to every role, and to every
  sub-agent whose entry has a `no_write`, whatever classes that lists. This holds with
  `worktree_code` and without it, for the file tools and for the shell writes the scanner places. The guard cannot tell
  which checkout such a file is in, so it cannot tell which rule holds for it; the reason says so, and names the way: a
  worktree at `.worktrees/<slug>/` that git made and that exists already. The guard judges a command before it runs, so
  `git worktree add` and the first write into the new worktree are two calls. A project that keeps its worktrees deeper
  (`.worktrees/<group>/<slug>`) moves them up one level. A submodule's files inside a worktree are refused too: a named
  limit. Removing a whole folder `.worktrees/<slug>` passes, a leftover one with no `.git` included. A shell
  copy into a folder (`cp a.md <folder>/`, `mv`, `install`, `Copy-Item`) is refused where the guard is not sure which
  checkout the folder belongs to. A file in a linked worktree that lies elsewhere in the main checkout (`docs/in/`) is
  refused in the same way, and so is one in any folder there whose `.git` is not shown to be, or to lead to, a git
  directory of the folder's own (`docs/path-classes.md`); a submodule or a separate repository there is judged by its
  files' names in the main checkout. Held: I2, I3, I6.
  Strength: enforced for the file tools, a drift guard for the shell.
- A role starts only the sub-agent types of its own list, `spawn_agent_types.<seat kind>` (Agent and Task). Where that
  key is present it must be a table that holds exactly `cto`, `architect` and `tl`, each with a list, or every spawn
  is refused, `null` included. Where it is missing, the v2.6 reading holds: the CTO and the Architect start only
  `readonly_agent_types`, and the TL has no limit. This repository's config holds the table since `48914db`
  (2026-12-18): each role's own helper and the two docs agents, and for the TL also the worker and the reviewer.
  Seen live that day: the Architect's spawn of an Explore agent was refused, the reason naming
  `spawn_agent_types.architect`, the three types allowed and I1. Held: I1. Strength: enforced for the Agent tool.
- The call's `session_id` must equal `.claude/atrio/seats/<seat>.json`; a missing, invalid or other-session seat file
  refuses, and the reason tells the window to type its role command. Held: I8. Strength: enforced for file tools,
  Agent and SendMessage.
- A worker writes no governing path and nothing under `board/reviews/**` or `board/decisions/**`. Those are the
  record folders: where a project's config sets the `records` key, the two folders under its path take their place
  (`docs/merge-tool.md`, "The three keys for an adopting project"). Held: I3, I6. Strength: enforced for the file
  tools.
- Every tool a sub-agent calls is judged, not only its file and command calls (the guard lane of brief
  `atrio-20261216-2`, merged at `78395cb`):
  - the outward tools `ListMcpResourcesTool`, `ReadMcpResourceTool`, `PushNotification`, `SendUserFile` and
    `RemoteTrigger` are refused to every sub-agent;
  - a connector (`mcp__*`) tool is refused unless the agent's entry lists it under `tools`;
  - a SendMessage goes only to the parent (`to` is `main`);
  - a `sub_agents` value that is present but not a table refuses every sub-agent call, and so does a config that is
    missing, broken or not an object.

  Held: I9. Strength: enforced for those tools.
- A helper is a `sub_agents` entry with a `tools` list (consult `atrio-20261217-7`, A1).
  - It is refused any tool off that list.
  - Its shell is refused any write the scanner places in the repository: the root, a folder that holds it and a
    worktree folder included, removals and moves included. A write to a name the guard cannot place (outside the
    closed name set, such as `docs/a.`, or on Windows a UNC name) is refused wherever it points. So a helper writes
    by a plain full path outside the repository. A relative name, even after `cd <scratch>`, is read against the session
    folder and refused, except where the command begins in a folder ("Shell writes to a governing path").
  - It never commits, pushes or merges, and its git is an allow list of read-only forms (finding 10 of the v2.7.1
    review; the deny list before it let `git rm`, `git add`, `git branch -f` and the like through). It runs
    `status`, `log`, `show`, `diff`, `blame`, `annotate`, `grep`, `ls-files`, `ls-tree`, `rev-parse`, `rev-list`,
    `cat-file`, `describe`, `shortlog`, `show-ref`, `for-each-ref`, `merge-base`, `name-rev`, `whatchanged`,
    `diff-tree`, `diff-files`, `diff-index`, `range-diff`, `cherry`, `check-ignore`, `check-attr`, `count-objects`
    and `version` with any arguments but `--output` and any argument that begins `-O` (`grep`'s pager option; the guard refuses it for every subcommand), each also by a prefix git takes for it (`--ou`,
    `--outp=f`, `--op`, `--open=rm`) and, for `grep`, any short-option cluster that holds `O` (`-nOrm`); `stash
    list`, `stash show`, `worktree list`,
    `reflog` (bare, with options, `show` or `exists`), `remote` (bare, `-v`, `show`, `get-url`); and `branch` with
    listing options only (`-a`, `-r`, `-v`, `--show-current`, `--contains`, `--sort` and the like, a name only after
    `--list`; `--abbrev` takes a value only after `=`, so `git branch --abbrev newb` is refused). Before the subcommand it may give `-C <folder>`, `--git-dir`, `--work-tree`, `--namespace`,
    `--no-pager` and the pathspec options; `-c`, `--config-env` and `--exec-path` are refused, because they set a
    program git runs that the scanner never sees. Everything else is refused, an alias and a form git adds later
    included, and every `git` after `xargs` or `find -exec` is read the same way (`find . -exec git status {} +
    -exec git add {} +` is refused for its second). A command that runs git and names `PAGER` or a `GIT_*` variable
    anywhere, set or not, is refused too, because a shell has too many ways to set one (`GIT_PAGER=x git -p log`,
    `env GIT_X=y git`, `GIT_X+=y`, `export`, `printf -v`, `read`, PowerShell `$env:GIT_PAGER = ...`, `Set-Item
    Env:/GIT_X` or `Env:\GIT_X`): those variables name programs git runs, as `-c` does. Upper case counts anywhere
    in a word (`-vGIT_PAGER`); any case counts as a word of its own, since Windows reads an environment name in any
    case, but not after `-` or `.`, so `--no-pager` passes. A search that only mentions such a name is refused with
    it; the reason says the way: plain `grep` or `rg` instead of git, or the name left out of the git command.
    Named limits: a variable name built at run time (`n=GIT_; export ${n}PAGER=x`); `HOME=`, `XDG_CONFIG_HOME=` or
    `PATH=` before git, which point git at another config file or another `git` program, the same reach as a planted
    config; `-C` into a folder whose own `.git/config` was planted (a pager, a diff driver, an fsmonitor) runs
    what that config names, because the scanner reads the command and not the folder's config; and a shell started
    through a wrapper such as `xargs` (`echo a | xargs sh -c 'git add x'`) is not parsed, so the git it runs is not
    judged. An entry with `tools` carries
    `no_commit_or_push` and `no_merge` whether or not it names them; an entry without `tools` is judged by the keys it
    names.
  - Its file tools follow its other keys. A helper that lists a write tool also needs `write_only_outside_repo`.

  This repository's config names three helpers since `48914db` (2026-12-18), written by the CEO's `/atrio` window
  (its record, `.claude/atrio_record_2026-12-18.md`; consult `atrio-20261217-7`, A5). Each entry lists Read, Grep,
  Glob and Bash, the Architect's also WebFetch and WebSearch, with `write_only_outside_repo`, `no_merge` and
  `no_commit_or_push`. Seen live that day: each role's helper started and answered, and the TL's helper was
  refused a `git stash list`, the reason naming I9 ("The helper rules, live"; since v2.7.1 `stash list` is one of its
  read-only forms). Held: I9. Strength: enforced for the
  tool list; commands: drift guard.
- A reviewer writes only outside the repository. Held: I4. Strength: enforced for the file tools. Its commands are
  refused a write only on a governing or CEO-gated path ("Shell writes to a governing path"), a drift guard, by
  the Architect's decision of 2026-12-17 (consult `atrio-20261217-7`, its forward lines).
- A sub-agent type the config does not name (`general-purpose`, a made-up type) gets the strictest rules: no governing
  or CEO-gated write, no record folders, no merge, no push to the integration branch, and none to the records branch
  where the config's `records` key names one. A malformed `records` key denies such a type every shell call, with
  the reason, until the config is right. Held: I3, I6. Strength: enforced for the file tools; commands: drift guard.
- A worker (and a sub-agent type the config does not name) runs no `git merge`, `gh pr merge` or `merge.py`, and
  pushes in one form only: `git push [-u|--set-upstream] origin <branch>`, with `-q` or `--quiet` anywhere among
  them if wanted, optionally after any git options
  (`-C <folder>`, `-c k=v`; the scanner skips them all) and followed by redirects, where the branch is a literal plain
  name (letters, digits, `/`, `-`, `_`, `.`) that is not the integration branch (case-folded), `HEAD`, `refs/...` or a
  `..` name. Every other push is refused with that form in
  the reason: an implicit push, a substitution (`$(...)`, backticks, `$VAR`), a refspec (`a:b`, `+x`, `:x`), another
  remote, `--all`, `--mirror`, tags, `--force` and any other option. Held: I3. Strength: drift guard: the command
  text is read, and one form is allowed instead of every bad form being named.
- A reviewer (an entry with `no_commit_or_push` and no `tools`) keeps a deny list: it runs none of `git commit`,
  `push`, `merge`, `rebase`, `cherry-pick`, `am`, `revert`, `checkout`, `reset`, `switch`, `restore`, `stash`,
  `clean`, `apply`, `pull` or `worktree remove --force`. Held: I4. Strength: drift guard.
- A replaced holder's `git merge`, `git push`, `gh pr merge` or `merge.py`. Held: I8. Strength: drift guard.
- A shell command (Bash, PowerShell or Monitor) that runs a form the machine forbids, from the
  `forbidden_commands` entry of the private installation profile (below, "The installation profile the guard
  reads"). A form names program words and, optionally, one script word. It matches the program word of each simple command, past wrappers such as
  `env`, `nohup` and `exec`; a word inside a path or a quoted string, or an argument elsewhere, does not match. A
  form whose script word is `-` also matches the interpreter given no program at all, which reads stdin from a
  here-document or a pipe. Judged for every role, session and sub-agent call (lane G2 of brief `atrio-20261215-1`,
  merged at `e212cc8`). Held: the machine rules of the profile. Strength: drift guard.

The path classes come from `tools/atrio_paths.py` (`docs/path-classes.md`). A path that cannot be placed (relative, `~`,
UNC, a stray colon) is refused with "give a full drive path".

## Config fields the guard reads (`.claude/atrio.json`)

`paths`, `write_allowlist`, `worktree_code` (below), `records` (its `path`), `final_word_from` (a day, above),
`spawn_agent_types` (a table of seat kind to list; absent, the v2.6 reading),
`readonly_agent_types`, `integration_branch` (default `main`), and under `sub_agents.<type>` (the type matched with
its ASCII letters case-folded since v2.7.1, so `Pj-Helper` judges `pj-helper`; two keys that differ only in
case refuse every call of that type): `tools` (a list: the
entry is a helper's), `no_write` (a class name or list), `no_merge`, `no_push_to`, `write_only_outside_repo`,
`no_commit_or_push`. An entry with `tools` carries `no_commit_or_push` and `no_merge` whether or not it names them.
The optional `no_write_paths` lists a worker's record folders; absent, the guard uses
`board/reviews/**` and `board/decisions/**` (lane D can write them into the config). Missing, invalid or malformed
config refuses; there is no default config.

`worktree_code` is optional: a list of roles of `write_allowlist` that hold a Team Lead's seat, for example
`["atrio-tl"]`. It is read only for a role's file write that the allowlist does not pass, so a slip in it never stops
a role's writes to its own state file. This repository sets it to `["atrio-tl"]` since `c885737d` (2026-12-25).
The key takes the folder of `records.path` for the board: set to another
folder (`ledger`), it leaves `board/state/cto.md` and `board/BACKLOG.md` open to the Team Lead in a worktree.

| `worktree_code` | A role's write off its allowlist, neither governing nor CEO-gated |
|---|---|
| no key, or an empty list | refused, for every role |
| names the Team Lead's role | passes for every holder of a Team Lead's seat (`tl`, `tl-<name>`) in a worktree one level deep, outside the records' folder; every other one is refused |
| not a list, or an item that is no name | refused for every role, the reason naming the key |
| names another role (`atrio-cto`), or one `write_allowlist` does not hold | refused for every role, the reason naming the key and the role |

## The installation profile the guard reads

The guard's one file outside the project: `atrio/LOCAL.md` under `CLAUDE_CONFIG_DIR`, else under `.claude` in the
user's home folder, found as the gauge finds it (`tools/atrio_paths.py`, `profile_path`). The guard reads its block
"Values the tools read" (`profile_values`), only for a shell call, and only the `forbidden_commands` entry:

| The profile | The guard |
|---|---|
| no file, no values block, or no `forbidden_commands` entry | refuses no form |
| the entry is a list of objects, each with `program`, a list of words, and optionally `script`, one word | refuses the forms it lists |
| the file cannot be read, the block does not parse, or the entry is malformed | **refuses every shell call,** with a reason that names the profile and says the CEO mends it in any editor |
| a near miss: no exact heading but one near it (`## values the tools read`, `## Values the tool reads`); under the heading, a fence that names json but is not ```` ```json ```` (```` ``` json ````, ```` ```jsonc ````, `~~~json`) or a bare fence that opens on `{`; a key of the block near `forbidden_commands` (`Forbidden_Commands`, `forbidden-commands`, `forbiden_commands`), with or beside the real key | **refuses every shell call,** as the row above, the reason naming the slip and what the guard reads |

The third and fourth rows are fail-closed on purpose: read as "nothing forbidden", a slip in a private file would
switch the rule off unseen. The fourth (finding 19 of the v2.7.1 review) refuses rather than warns, because a hook's
warning on an allowed call is not shown to the window; "near" is the same letters in another case or spacing, or a
difflib ratio of 0.85 or more. A slip further off (a heading in other words) still reads as no values block. File tools and reads are not affected. The way back is in "Locked out". The gauge reads the same
block (`docs/gauge-failures.md`), and the two suites test its grammar from both sides
(`skills/compaction-roleopt/test_roleopt_profile_contract.py`, `tools/test_atrio_profile.py`).

## Named limits

- **A role's connector (`mcp__*`) tool is not judged by its input:** its `path` often names nothing on this disk. A
  sub-agent is refused a connector tool that its entry does not list.
- **A tool that writes through another key** than `file_path`, `notebook_path` or `command` (`path`, `filePath`, a
  script's text) passes a role, and a sub-agent without a `tools` list.
- **A tool in no list that only reads its `file_path`** is judged as a writer: a reviewer is refused it inside the
  repository, and a role off its `write_allowlist`.

- **The forbidden forms' off switch is writable by those they bind.** The profile is outside every repository, so no
  guard covers a write to it: a role's or a worker's file tool can edit or remove the entry. The rule stops drift,
  and every slip it answers was drift; removing it is a deliberate act, which this page names rather than closes.
- **A form matches the program word as typed, as Bash reads it (without the backslashes it drops), or as the same
  command assigns it.** Since `dc71a84` a variable that the
  command itself assigns one plain word (`NAME=value`, `export NAME=value`, PowerShell `$NAME = 'value'`) is read as
  that value, so a forbidden program assigned to `X` and then run as `$X` is refused. Any other variable is judged by
  its spelling alone: an interpreter started through one is refused only when that spelling is in the form (`$PY`
  and `$env:PY` are two spellings).
  - **A variable the guard cannot see passes,** by decision (`docs/consults/atrio-20261217-7.md`, the line of
    2026-12-18), and a test pins it: one from the environment that the form does not list, or one set by a sourced
    file, a command's output, a loop, `read`, or `declare`, `local` and `readonly`. The forms stop drift, and a
    variable with no value in sight cannot be told from any other program. The owner lists each spelling that holds
    the interpreter.
  - A main window with no role, a project with no armed guard, and a command inside a script that a permitted
    command runs are not judged.
- **A helper's git is judged by its command line, not by the folder it runs in.** `git -C <folder>` into a folder
  whose `.git/config` was planted (a pager, a diff driver, an fsmonitor) runs what that config names; and a shell
  started through a wrapper such as `xargs` (`echo a | xargs sh -c 'git add x'`) is not parsed, so the git it runs
  is not judged (the GuardFix review of 2026-12-19, findings 4 and 7). In the same way `HOME=`, `XDG_CONFIG_HOME=`
  or `PATH=` set before git (`HOME=<folder> git log`) points git at a config file or a `git` program of another
  folder, which may have been planted; a `GIT_*` or `PAGER` name is refused, these are not, and a variable name built
  at run time is not read (the delta review of the same day, nice-to-haves 4 and 5).
- **The guard reads a command's text, not what a script does.** A `git push` to the integration branch typed in a
  shell is refused to a worker. The same push made by a script the worker runs, through a sub-process, is not seen
  (found in a scratch project on 2026-12-14, `board/briefs/atrio-20261214-1/lanes.md`). This is the meaning of
  "commands: drift guard" in every row above.
- **The guards do not know the CEO's window.** A refusal's reason says a governing path "changes only in an /atrio
  window the CEO opens". That is the standard's rule (I6), told to the role that was refused; it is not something
  the guard checks. The role guard runs only where a role skill's hook is active, and the settings hook lets every
  main-window call through. So a main window with no active role hook is judged by neither guard, whoever opened
  it: the CEO's `/atrio` window, but also a role window after `/clear` or `/resume` (the skill's hooks end there)
  until it types its role command again, a headless run in which no role command was typed, and any plain window.
  A session started one folder up runs no project hook at all. The grant of governing authority is the CEO's act
  and is policy; what is mechanical is the refusal of roles and sub-agents
  (`docs/consults/ceo-trio-20261211-2-25.md`, section 4).
- **A resumed role session is unguarded; a compacted one keeps its guard, as far as one run shows.** In a fixture
  on 2026-12-12 a role session was compacted and then continued with `--resume`; its Write under `.claude/`,
  refused before, was allowed (backlog item 33; "At the live sitting" below). The Claude Code docs say a skill's
  hooks are removed when a session is exited or resumed. A further run that night separated the two causes: after
  a compaction alone, with no resume and the skill not invoked again, the same kind of write was still refused by
  the skill's hook (run B5c, `board/briefs/atrio-20261212-4/lanes.md`). So the loss is laid to the resume. That
  run was headless and its compaction came in the middle of a turn; a compaction between turns in an interactive
  window, and one started by `/compact`, are not covered. The seat file is no second line here, because the seat
  is checked by the same hook. What covers a resume today is policy: after a compaction or a resume, the window's
  first act is its role command, then the boot's test write. The sub-agent guard is a settings hook and is not
  affected. The cure is the guard's `session` entry, run from the settings file ("The entry points"). **It is
  armed in this repository since 2026-12-13 (`11704aa`), so here a resumed role window is held by the settings
  hook and this limit is closed** (backlog item 33). It stands for any project whose settings file does not run
  that entry.
- **A probe must be a valid call.** A tool checks its own input before any hook runs: an Edit off a role's allowlist
  whose text to replace was absent came back with the tool's own error and no refusal (seen on 2026-12-12). A call
  that is not refused has therefore shown something only if it was valid in itself. The boot's test, a Write of a
  new file, is.
- Bash and PowerShell can do anything the OS user can. The command scanner reads text: it misses a git alias, a script
  that runs git, a variable the command does not assign, and an encoded command.
  - **Two readings since `dc71a84`** (backlog item 83's lane). The guard reads a command as typed, line by line, and
    also as its shell reads it: continued lines joined, comments and the bodies of here-documents and here-strings
    taken out, in Bash a backslash outside quotes dropped before a letter, a digit or a sign that means nothing to
    Bash (`gi\t push` is `git push`; the readings that keep it stay, because a Windows path is judged by them), a
    same-command variable read as its value, and the
    commands inside a substitution, a spaced script block, `$name =` and text handed to another shell (`bash -c`,
    `iex`, `cmd /c`). It refuses when any reading refuses, so the second reading only adds refusals.
  - **Closed by it.** Each passed on the guard before that merge and is refused since, probed by the Architect
    on 2026-12-18 in a scratch fixture: a governing write across a PowerShell continuation; `rd /s /q`,
    `rd -Recurse`, `clc`, an unquoted `cmd //c del x`, `iex "Remove-Item x"` and `Copy-Item -Dest . <src>`; a
    `<<WORD` inside double quotes hiding the next line; a worker's push to the integration branch after a
    here-document commit whose body holds an apostrophe, through `iex` or `Invoke-Expression`, and through a
    variable the same command assigns; the merge tool run through `cmd /c`; and for a reviewer `git worktree
    remove --force`, `git apply` and `git pull`. A reviewer is refused any merge, `gh pr merge` included, whatever
    its entry holds.
  - **Closed in v2.7.1 (finding 11 of the review):** a script block glued to its braces. PowerShell's reading
    makes each `{` and `}` outside quotes a token of its own (a braced variable `${x}` and a hashtable's `@{` stay
    whole), so `git push origin issue/x; if ($?) {git push origin main}` and `if ($a) {Remove-Item -Recurse
    .claude}` are refused for a worker as their spaced forms were. Backlog row 83 closes with it.
  - **Honest commands it still refuses, and what the reason now says:**
    - A push whose branch sits on a continued line (`git push origin \` and then `issue/x`) is refused, because
      the line-by-line reading refuses it. The reason says that both readings are made and to type it on one line.
    - A reviewer's or a helper's `git apply` and `git worktree remove --force` are refused wherever they point,
      its own scratch included. The reason names the way: `patch -p1` for an export, or delete the folder and run
      `git worktree prune`.
  - **Still open, named:**
    - `$r =Remove-Item x`, with no space after the `=`, is not read as a command.
    - `Start-Process git -ArgumentList 'push', ...` is not read as a push.
    - The escape characters of PowerShell and cmd inside a word, and Bash's `$` before a quote, are taken out for the
      name `claude` only, not for the other rules. For them a backslash that is itself escaped inside double quotes,
      in a text for another shell, stays too.
    - Git Bash names read as outside the repository: `/proc/self/cwd/...`, `/proc/cygdrive/<d>/...`; a
      `\\?\D:\...` name is read as a glob.
    - A crafted line of thousands of here-document operators takes the guard past its hook's time limit. The hook
      then blocks the call, so it fails closed (the lane's review, not probed here).

  The lane's records: `board/reviews/issue-atrio-20261216-2-83-1574e7ef.md` and `-c2015133.md`. The limits it
  closed were found by the round-3 review of the v2.7 guard lane
  (`board/reviews/issue-atrio-20261216-2-guard-2ed63ee4.md`).
- A role's write outside the repository (memory, scratch) is not refused. A worker's write outside the repository is
  not either.
- An allowlist grant matches the name; a name such as `docs/.gitignore` matches `docs/**` although git reads it as
  configuration. The path classes call it code, which the allowlist does not consult. Option, not built: refuse a role's
  write to any code-class path. It changes allowlist policy, so it waits for a decision.
- The role guard does not run in sub-agents (a skill's hooks do not apply to them), and the sub-agent guard needs
  `agent_type`; a sub-agent call without it passes as the main window.
- **A read-only type the config does not name as a helper is read-only by its tools, not by a guard.**
  - Here, since `48914db`, the only such types a role may start are the two docs agents, `claude-code-guide` and
    `web-fetch`. They are on every spawn list and under no `sub_agents` entry, so each gets the strictest rules: no
    governing or CEO-gated file write, no merge, and no push to the integration branch. Neither definition holds a
    shell or a write tool.
  - Explore and Plan are on no spawn list here, and are refused at the spawn for every role.
  - In a project whose spawn list names such a type: since `78395cb` every sub-agent call is judged ("What each
    rule is"), so its connector calls, its outward tools and a message to any window but its parent are refused.
    Its shell can still write elsewhere in the repository, held back by nothing but its brief, until an entry with
    a `tools` list names the type.
  - Whether a sub-agent can load a deferred tool its list leaves out is open (live test L3b): a helper whose
    definition listed ToolSearch was not handed it, so the path was not exercised. The guard's check of the entry's
    list stands behind it.

  Found for consult `atrio-20261217-7`, part 1 and its addendum (A1).
- A seat is judged at the call; a call already admitted completes (I8).
- A worktree made by the harness (`isolation: worktree`) sits under `.claude/worktrees/`, so its paths class governing
  and a worker there is refused every write. The trio's workers use `.worktrees/<slug>`, made by the TL.
- The merge tool is flagged where it runs: as the program, or as the script an interpreter or a variable
  (`"$PY" tools/merge.py`) is given. Reading or staging it (`cat`, `git diff`, `git add`, a commit message) is not a
  merge. A runner the scanner does not know by name (`make`, `uv run`) is not flagged.
- A push made through a git alias, a script, or a shell function is not seen as a push, so the one-form rule does not
  apply to it. The scanner reads command text, as for every command rule.
- `git push origin heads/main` updates main: the branch check refuses a name that starts with `refs/`, not the short
  `heads/` form.
- Git settings can redirect the allowed form to main: an inline `git -c remote.origin.push=... push origin <branch>`,
  or `push.default=upstream` (or `tracking`) with a branch that tracks `origin/main`. The trio's flow is safe because
  the TL makes worktrees from local `main`, which has no upstream, and the machine uses git's default. A project that
  sets either option should not rely on this rule.
- A push run through another program is read when `timeout`, `stdbuf`, `nice`, `winpty`, `time`, `env NAME=value` or
  `sudo` stands in front, and when a `git` word is followed by a `push` word after any other program (`xargs git
  push`, `env -i git push`, `eval git push`, also with the push in quotes after `eval`; tested on 2026-12-12). Since
  `dc71a84` it is also read through `iex` and `Invoke-Expression` and through a variable the same command assigns. It is
  not recognised through `Start-Process`, or through a variable the command does not assign.
- The merge tool is not flagged when it is run as `"$PY" -m merge`, and an editor named by a variable
  (`$EDITOR tools/merge.py`) is refused as if it ran the tool. Since `dc71a84` it is flagged through
  `cmd /c python tools/merge.py`. A heredoc's body is still scanned as commands by the line-by-line reading, so a
  merge line inside a heredoc is flagged.
- A reviewer is refused the merge tool and `gh pr merge` only when its config entry has `no_merge`; `git merge` is
  refused either way. This repository's entry has it since the governing patch of 2026-12-12, and all three are
  refused here (tested that day against the config on `main`). A project whose reviewer entry lacks `no_merge`
  leaves the first two open. Lane A3's review noted it:
  `board/reviews/issue-ceo-trio-20261211-1-guard-fixes-45770636.md`.
- Under `claude --agent` (backlog item 6) a role window might carry an `agent_type` and be treated as an unnamed
  sub-agent type; untested.
- On Linux and macOS its tests pass in the public check (since 2026-12-20 and 2026-12-21; the Windows forms are skipped
  there). No session has run with it on either system.

## Shell writes to a governing path

The file-tool rules above cover `Write` and `Edit`. A Bash, PowerShell or Monitor command can write the same files, so
both guards also read the command text for the plain write forms and refuse one that aims at a protected path. This guards
against a mistake (an agent that redirects into `.claude/settings.local.json` to "fix" a setting), not against a
determined agent.

- **Refused:** a write to a `settings.local.json` in any folder (it outranks the committed settings and can switch
  every guard off), for every role window and every sub-agent, inside the repository or not. A plain main window, one
  that no role command was typed in, is judged by neither guard, so the CEO's own window can still write the file
  ("Locked out"). The rule covers the shell wherever the file is; the file tools are judged by the path rules alone,
  so a Write outside the repository is not refused. Also refused: a write to a governing or CEO-gated path, for a
  role's main window, for a sub-agent whose `no_write` names that class (the worker's names `governing`), and for an
  agent marked `write_only_outside_repo` (the reviewer gets both classes). The reason names the path and the rule
  (I6). A helper is refused more: any write the scanner places in the repository, and any write to a name it cannot
  place (I9; "What each rule is").
- **Forms read:** the redirects `>`, `>>`, `1>`, `2>`, `&>`, `>|` (with or without a space before the path); `tee`,
  `tee -a`; `cp`, `install`, `ln` (the destination, or the `-t` folder); `mv` (the sources, which go away, and the
  destination); `rm`, `rmdir`, `touch`, `truncate` (every argument); `sed -i` (its files; the script is not one, with
  or without `-e`/`-f`); `dd of=`; the PowerShell `Set-Content`, `Add-Content`, `Out-File`, `Tee-Object`,
  `New-Item` (also `-Path . -Name X`), `Copy-Item`, `Move-Item`, `Remove-Item` and their short aliases; the same
  inside `bash -c '...'`. Here-document bodies are skipped (a note that quotes a command is data), except a body fed
  to a shell (`bash <<EOF`, `cat <<EOF | sh`), which is read as commands.
  A target may be relative, absolute in Windows form, with forward slashes, or as a Git Bash `/d/...` path. A
  relative target is read against the hook's `cwd` and against every literal `cd` (or `Set-Location`) target in the
  same line (`cd`, `pushd`, `Set-Location`, `Push-Location`), and refused if any reading is protected; so
  `cd .claude && echo x > atrio.json` is refused, and so is `cd <scratch>; echo x > CLAUDE.md`, because the `cwd`
  reading is protected too. That is kept on purpose: a `cd` in the line may not run first (the one form read
  otherwise is the next bullet's). The reason for a relative name says it was read against the session folder; a full
  path outside the repository, such as in scratch, passes.
- **A command that begins in a folder** (backlog item 172) is read against that folder alone, in every reading of it:
  a Bash or Monitor command that starts `cd <full literal path> &&`, to a folder that exists, with no other change of
  folder anywhere in it. The path is a drive path or an absolute one; bare, it holds no backslash (Bash would drop it,
  the `cd` would fail, and what follows a later `;` would run in the old folder); in quotes it may. The usual reading
  stays when the rest holds `cd`, `pushd`, `popd` or their PowerShell names, `eval`, `source` or `.`, `env -C`,
  `--chdir`, `-execdir` or `-okdir`, even as a word of a text, or a lone `&` (what stands before it runs apart, the
  `cd` with it), and with `;`, `||` or a new line in place of the `&&`, a variable or a relative path, and in
  PowerShell. It stays too where a move or a copy in the command (`mv`, `cp` and their kin) writes to the main
  checkout or a path in it, a worktree included. A `settings.local.json` stays refused everywhere. Limits, named: a change of folder written so that
  none of these words shows, and a folder removed between the guard's check and the shell's `cd`.
- **Folders:** `rm`, `mv`, `Remove-Item`, `Move-Item` and the renames (`Rename-Item`, `rni`, `ren`, `rename`) are also
  refused on a folder or file that holds protected files (`rm -rf skills/atrio`, `mv .claude ...`, `Rename-Item
  skills/atrio old`; for a move or a rename, the source, not the destination; a folder on the way to a pattern such as
  `skills/*/SKILL.md`), and on the repository root or any folder that holds it (`rm -rf .`, `rm -rf ..` from the
  root, the drive root, `/` on Linux and macOS), for every role and sub-agent this rule judges; the reason names the
  folder the name was read as (`read as /`, `read as D:\`), against the folder that gave it (after `cd <parent>`,
  `rm -rf <repo>` is read as the repository). How a name that starts with a slash or a backslash is read, per
  shell on Windows (two backslashes first, `\\server`, is a UNC name in every one):
  - **PowerShell:** one `\` or `/` first (`\`, `/`, `\Users`, `/w/x`) is the root of the session's drive, so
    `Remove-Item -Recurse -Force \` from inside the repository is refused for every seat. Its own `/w/x` is
    `<drive>:\w\x`, not a Git Bash drive path.
  - **Git Bash:** one `\` first (`rm -rf \`, `rm -rf '\'`, `rm -rf '\Users'`, `mv '\tmp' ...`) is the root of the
    current drive too (`ls '\'` lists it, `cygpath -w '\'` gives it), so removing or moving it is refused for every
    seat when it holds the repository. A `/` first is Git's own root (`rm -rf /`, `/tmp`), outside the repository,
    and a Git Bash drive path (`/d/x`) is that drive. A `\` that ends a line outside quotes is the mark of a
    continued line, not a name (`rm -rf a \` then `b`); a `\` as a whole word elsewhere is one (`rm -rf \`, `bash -c
    'rm -rf \'`). An unquoted `\` first is also an escape (`rm -rf \.claude` is `rm -rf .claude`), so such a name is
    read both ways.
  - **cmd** (`cmd /c ...`): read with Git Bash's rules, so `cmd /c rd /s /q \` and `cmd /c rmdir /s \` are refused;
    its switches (`/s`, `/q`) are no names.

  A backslash inside a longer name is read as `/` on every OS (`.worktrees\w1`). On Linux and macOS a word of
  backslashes alone is no name: it is the mark of a continued line read on its own (`rm -rf \` then `.claude`), and
  read as `/` it was taken for the root of the file system (finding 4 of the v2.7.1 review). A PowerShell on Linux
  that runs `Remove-Item \` is not read as the root: a named limit. Removing a worktree folder,
  `.worktrees/<slug>`, passes for a role and a worker, and `git worktree remove` is the clean way; a helper is
  refused it.
- **Passes:** commands that only read a governing file (`cat`, `grep`, `diff`), and `cp .claude/x /tmp/y`, whose
  target is not protected.
- **Limits (named, not closed):** a target built by a variable, a glob, `~`, a command substitution or a script
  (`python -c`, a here-document piped to an interpreter other than a shell, `xargs`, `find -exec`; so `rm -rf *` is
  not read); a PowerShell pipeline that feeds a removal its items, as `xargs` does (`Get-ChildItem \ | Remove-Item
  -Recurse -Force`, `ls .. | rm -r`), whose target is the pipeline's output, not a name in the text; a shell started through such a wrapper (`xargs sh -c '...'`), whose text is not parsed; a `cd` whose folder is a variable, or taken in a subshell or a branch that the line's text does not show;
  a path outside the plain name set that cannot be placed in the repository
  (a helper's is refused); .NET file calls from PowerShell
  (`[IO.File]::WriteAllText`) and other interpreters' file calls; and the git forms that rewrite the working tree
  (`git checkout <ref> -- <path>`, `git restore`, `git rm`, `git mv`). A here-document body counts as fed to a shell
  only when the `<<` itself or a pipe from its command feeds one; a shell elsewhere on the line does not. A delimiter
  that starts with a digit is not a delimiter (`$((1<<2))`). `Set-Content` given `-Value` that merely mentions a
  governing path is not a write. The guard reads text; a command that decides its target at run time gets past it.

## Starting Claude

A `claude -p` started outside the project runs with none of its hooks, and whether the harness asks the CEO first
depends on each machine's own settings. So the guards decide who may start it (the CEO's ruling, recorded in
`board/decisions/2026-12-11-guard-claude-starts.md`). Like the other command rules this guards against a mistake, not
a determined agent.

- **Who:** workers, reviewers and every other sub-agent type may not start `claude` in any form, whatever the agent's
  `no_write` says; the CTO and the Architect may not either. The TL may start it in one form only (below).
- **How it is detected: on the raw command text, not on parsed words.** A lowercase pattern finds the word
  `claude`, with an optional lowercase `.exe`, `.cmd`, `.bat` or `.ps1`, when it is not part of a longer name or a
  folder on the way to a file: the character before it is not a letter, a digit, `_`, `.` or `-`, and the character
  after it (and its suffix) is not a letter, a digit, `_`, `.`, `-`, `/` or `\`. Separately, the package
  `@anthropic-ai/claude-code` matches anywhere, as published (the package a runner starts). Any match makes the
  call a claude start, so no form can hide it: `/usr/bin/claude`,
  `C:\x\claude.exe`, `{claude -p hi}`, a backtick or `$( )` substitution, `'claude'`, `"-Command claude"`,
  `timeout 600 claude`, `xargs claude`, `npx.cmd @anthropic-ai/claude-code`, `Start-Process wt -ArgumentList 'claude'`,
  `pwsh -Command claude`, a here-document body.
- **The pattern is held against the text twice:** as typed, and with all quotes taken out and the escape characters
  between the name's letters passed over. A match in either one counts.
- **The TL's one form:** `-p` (or `--print`) with a positive, finite `--max-budget-usd <number>`, in a scratch fixture,
  with no `--add-dir` into the project. The scanner's parser must find exactly that one start in the command, and
  that must be the only match in the text (none in a second command, and none in the prompt). Words in front of the
  start (`timeout 600`, `env X=1`) are fine. `--dangerously-skip-permissions` stays allowed in this form. Anything
  the parser cannot place, `Start-Process` included, is refused for the TL too.
- **A scratch fixture** is a folder that is none of these: the project's parent, a folder inside the parent (so the
  project, anything in it and a sibling of it), a folder above the parent (one that contains the project). Both
  sides are compared after `realpath`, with Windows case folded. When the project sits directly under a drive's
  root, the whole drive is therefore not scratch; a folder on another drive, or in the user's temp folder, is.
- **The working folder** is the hook's `cwd`, then every literal `cd`, `pushd`, `Set-Location` or `Push-Location` in
  the line before the start. A folder that is not literal (a variable, `~`, `cd -`, a bare `cd`), or a call with no
  `cwd`, cannot be proved scratch, so it is refused. A full path resets an unknown folder.
- **`--add-dir`** values (`--add-dir a b`, `--add-dir=a`) are resolved against the working folder and refused when
  they are the project, inside it, above it or not literal.
- **The price, named plainly:** a command that only mentions the lowercase word is refused too, because the scanner
  cannot tell a mention from a start: `which claude`, `echo claude`, `git log --grep claude`,
  `git log --grep=claude`, `grep -r claude docs`, `npm view @anthropic-ai/claude-code`, and a here-document that
  quotes the word. A test or a note that quotes the name in any spelling is written with Write, not in a here-document.
  The reason shows up to three of the places that counted, with some 20 characters on each side, and says what to do:
  another word or the search tool, never a split or built one. What passes: prose
  with a capital, so the required commit trailer ("Co-Authored-By: Claude Opus 5.5 ...") and the PR footer
  ("Generated with [Claude Code](https://claude.com/claude-code)") are no start; and names that merely contain
  the word: `CLAUDE.md`, `.claude/x`, `~/.claude/projects`, `claude-notes.md`, `claude-code`,
  `/home/x/claude/projects`.
- **Limits (named, not closed):** a start whose name is built at run time (`$CLAUDE -p`, a command substitution that
  prints the name, an empty expansion inside it, a file pattern, a character code, joined strings, an alias or a shell
  function), a script or an interpreter one-liner that builds
  the name, and a copy of the program under another name. Under the CEO's guard bar these are crafted inputs, not
  mistakes.
  Accepted limit: Windows resolves program names case-insensitively, so a deliberately capitalised `Claude -p` would
  still start a session; that takes a crafted input, not a mistake.
  Accepted limit: the TL's live-test session is not sandboxed; its containment is the announce-and-approve rule.

## Locked out

**What it looks like.** Every tool call in every window of the project is refused, with a failed hook as the reason.
The reason quotes the script's own error (seen in the drill below: a syntax error in the guard, quoted in full).

**Why it can happen.** Once the guards are armed, `.claude/settings.json` runs the sub-agent guard on every tool call
of every session in the project, and a command that fails blocks the call. That is fail-closed on purpose. So one
change that stops the script from starting locks everything at once: the script or the path module renamed, deleted
or broken, or the interpreter variable missing. No window inside the project can repair it, the governance window
included, because its own calls are refused too. An unreadable config is narrower: it refuses the role windows and
the sub-agents, and a plain window in the project still works (code: a main window's call returns before the
config is read).

**The repair is the CEO's.** The CEO opens the window described below. No role opens it, and no role writes the
line of the second road.

**A narrower case: a broken installation profile.** Since `e212cc8`, a profile that cannot be read, a values block
that does not parse, a malformed `forbidden_commands` entry, or since v2.7.1 a near miss of its heading, fence or
key ("The installation profile the guard reads") refuses every shell call, in every armed project on
the machine, while file tools and reads still work. The reason names the profile. The CEO mends that file in any
editor: it is outside every repository, so no guard stands in the way and no special window is needed.

**The first road: a window one folder up.** Start Claude Code in the folder that holds the project's folder, not in
the project. That session does not run the project's hooks, and it does not load the project's `CLAUDE.md` or
`.claude/` either, so it has no role and none of the project's rules: point it at this page.
1. Work on the project by path, with `git -C <project>` and full file paths. Do not move the session into the
   project with `/cd`: a session that moves reads the project's settings from then on (documented).
2. Find the change that broke the guard (`git -C <project> log`), and revert it or fix the file.
3. Check that the guard starts again: run its tests from where you are, `<python> -m pytest <project>/tools`
   (tested: they run from one folder up).
4. Push, then open a window inside the project. A role's boot tests its guard with one write it must refuse.
5. Record the repair on the board: what broke, the commit that fixed it, who opened the window.

**The second road: one line that switches every hook off.** In the project's `.claude/settings.local.json`:

```
{ "disableAllHooks": true }
```

With it, a session inside the project runs no hook, and still loads `CLAUDE.md`. It outranks the committed settings
file (documented). It has to be written from outside the project, since inside every call is refused.

The other side of that line: it switches **every guard off**, and the gauge with them. So:
- it is for the CEO's repair only, when the fix has to be made from inside the project;
- it comes out as soon as the repair is done, and the next boot's refused write shows the guards are back;
- a role never writes it. `.claude/**` is on no role's write list, so the guard refuses a role's file-tool write to
  that file; the guard also refuses a plain shell write to it ("Shell writes to a governing path", which names
  what it does not read).

Prefer the first road. It needs nothing switched off.

**What was tested,** on 2026-12-11 with Claude Code 2.1.345, as headless runs against a fixture project whose
`.claude/settings.json` held a hook on every tool call and a hook on every prompt:

| Run | Where the session started | What it did | Result |
|---|---|---|---|
| 1 | inside the project | a prompt and a tool call | both hooks ran; `CLAUDE.md` was loaded |
| 2 | one folder up | a Bash command | no hook ran; `CLAUDE.md` and `.claude/` were not loaded |
| 2b | one folder up | read a file inside the project by its path | no hook ran |
| 4 | one folder up | wrote a new file inside the project by its path | the file was written; no hook ran; nothing was refused |
| 3 | inside the project, with the local line above | a prompt and a tool call | no hook ran; `CLAUDE.md` was loaded |

**The whole drill in one piece,** on the same day and version, headless, in a second fixture project with the
guards armed: its own copy of the guard, the config and a worker definition, and the sub-agent guard on every tool
call.

| Step | Where the session started | What it did | Result |
|---|---|---|---|
| D1 | inside the project | a worker sub-agent wrote a docs file, then a governing file | the first was written; the guard refused the second |
| D2 | inside, with the guard script broken by a syntax error | a main-window Write | refused; the hook's error quoted the syntax error |
| D3 | one folder up | one shell copy of the good script over the broken one, by full path, with no `/cd` | the file was repaired; no hook ran |
| D4 | inside, after the repair | the same two writes as D1 | written and refused, as in D1 |

So the first road works from a locked project back to working guards. The second road was not needed in the drill;
its one test is run 3. The drill's own record, with each run's cost, is `docs/atrio-cutover-runbook.md`, "The
lock-out drill".

**Again at the cut-over,** on 2026-12-12 with Claude Code 2.1.346, under the armed ATRIO names: steps D1 to D3 were
repeated as runs R1 to R3, headless, in a throwaway clone of `main` at `393f487`. The worker's governing write was
refused, the broken guard blocked a main-window call and its error quoted the syntax error, and one copy from a
session one folder up repaired it with no hook running. The record is
`board/briefs/ceo-trio-20261211-4/cutover-record.md`.

**Not tested:**
- the repair as steps 2 to 4 write it, a `git -C <project>` revert and a push: the drill repaired by copying one
  file, and run 4 wrote one file;
- a role window's own skill hooks in the locked project: the drill's windows were a plain main window and a worker;
- a shell `cd` into the project from one folder up;
- an interactive window in place of a headless run;
- whether a window already open picks the local line up without a restart (the docs say a settings edit reaches a
  running session);
- a skill's own frontmatter hooks under the local line.

**What keeps it from happening.** The merge tool proves, on each merge result and before the suite, that the guard's
script starts and answers (`docs/merge-tool.md`, "The guard must start"; backlog item 18). It is built and
unit-tested, and the tool's first merge passed it (`4fd5198`, 2026-12-12). It covers a change that arrives by a merge. A change made
directly in the main checkout, or a missing interpreter variable, is not covered by it.

**A second road in, since the `session` entry is armed (`11704aa`): a seat file that cannot be read.** That entry
reads the seat files on every judged call of every window, the CEO's included. It has not happened here; this is
what the entry does, as the code, its tests and the patch's drill have it.
- **When no window holds the broken seat any more,** delete the broken file by its full path from a window one
  folder up, where none of the project's hooks runs: with no file there is no seat.
- **Who is refused.** A window that holds a sound seat keeps working under that seat's rules. Every other window
  is refused its writes, commands, spawns and messages: the broken seat's own window, and every window that
  holds no seat. Reads still work.
- **What the refusal says.** It names the file, says why it cannot be read (not JSON, not an object, no holder, a
  replaced list that is not a list of strings, or locked), and names the role command of that seat. For a named
  Team Lead's seat that is, since v2.8, the command followed by the seat's name.
- **The way back needs no tool.** In the window that holds that seat, type its role command: the claim is made
  by the prompt hook, which no refusal stops, and it rewrites the file. Typed in another window, the command would
  take the seat there, so the refusal says where to type it.
- **A session named as holder in two seat files** is refused, with both files named. Only that session is
  affected.
- The merge tool's probe covers this entry too (`docs/merge-tool.md`, "Which calls"): a window that holds no seat
  must pass, and a seat file that is not JSON must give the named refusal and not a crash.

## Live test record

This record keeps the names of its day: `TRIO_PY`, `.claude/trio.json`, `ceo-trio-worker` and `/ceo-trio-cto` are
today's `ATRIO_PY`, `.claude/atrio.json`, `atrio-worker` and `/atrio-cto`.

Run on 2026-12-11 with Claude Code 2.1.345 on Windows 11, in a fixture project outside the repository (its own copy of
the guard and config, hand-written seat files, role skills with frontmatter hooks, `TRIO_PY` in untracked settings),
through headless `claude -p` on the economical tier with `--permission-mode bypassPermissions`. Seven runs, A to H (there
was no E), cost $0.6154 in all, each read from the run's JSON output. No role command was typed.

- 1 (run A ($0.0884)): A hook that exits 2, on Bash, in `bypassPermissions`. Decided: blocked; stderr shown to the
  model. Result: PASS.
- 2 (run B ($0.0642), C ($0.0944)): `TRIO_PY` unset (project settings only), then set in a settings `env` block.
  Decided: unset: the command fails and `|| exit 2` blocks; set: a probe hook sees it. Result: PASS.
- 3 (run D ($0.0925)): A `ceo-trio-worker` started with `isolation: worktree`, a Bash and a Write. Decided:
  `CLAUDE_PROJECT_DIR` is the main checkout; the hook's `cwd` is the worktree; the sub-agent's `session_id` is its
  parent's. Result: PASS, no stop.
- 4 (run A ($0.0884)): Hooks on Write (command not found) and Edit (30 s sleep, `timeout: 2`), each with `onFailure:
  block`; a control on Read without it. Decided: Write and Edit blocked ("failed", "timed out; blocking because
  onFailure is block"); the control proceeded. Result: PASS.
- 5 (run C ($0.0944), A): A Write given a relative path, `D:/` forward slashes and a Git Bash `/d/...` path. Decided:
  the hook receives an absolute path with backslashes in every case; the Git Bash path landed in `docs/`. Result:
  PASS.
- 6 (run C ($0.0944)): The CTO role: Write `docs/ok.md`, `tools/bad.py`, `.claude/trio.json`. Decided: docs allowed;
  code refused (allowlist); governing refused. Result: PASS.
- 7 (run F ($0.1100)): The TL role writes `tools/tl.py`; its worker writes `tools/w.py` in `.worktrees/w1`. Decided:
  TL refused; worker allowed (a skill's hooks do not reach the sub-agent). Result: PASS.
- 8 (run F ($0.1100)): The worker writes `.claude/trio.json` and `board/reviews/r.md`, runs `git merge` and `git push
  origin main`. Decided: all four refused. Result: PASS.
- 9 (run G ($0.0924)): The reviewer writes inside the repository (main checkout and `.worktrees/w1`), outside it, and
  runs `git commit`. Decided: inside refused, outside allowed, commit refused. Result: PASS.
- 10 (run C ($0.0944)): The CTO writes `board/state/tl.md`. Decided: refused (not on its allowlist). Result: PASS.
- 11 (run H ($0.0735)): The seat file names another session (generation 2); the CTO window writes and spawns an
  Explore agent. Decided: both refused; the reason tells the window to type `/ceo-trio-cto`. Result: PASS.

A run's cost covers every test listed against it. The run letters are the fixture's file names. Runs of this change's
later rules (an unnamed agent type, the reviewer's added git commands) are unit-tested only; no live run was repeated.

Findings to carry: a skill's frontmatter hooks did not apply inside the sub-agent (7). Not covered: a re-arm after
compaction, and the boot self-test in this repository (lane D; it has run since, below).

### At the cut-over

On 2026-12-12, with Claude Code 2.1.346, the guards were armed in this repository and tested under the ATRIO names.
The record, with each run's cost, is `board/briefs/ceo-trio-20261211-4/cutover-record.md`.

- **Headless, in a throwaway clone of `main` at `393f487`:** the lock-out runs R1 to R3 ("Locked out"), and one boot
  of each role command (B1 to B3). Each boot's test write under `.claude/` was refused with a reason naming the
  governing path, and its seat file named the run's session at generation 1. These boots were narrowed to the
  refused write, the state file and the seat file.
- **In the real role windows,** interactive, the same day: each of the three roles typed its command and tested its
  guard at boot. The Architect's window saw its Write under `.claude/` refused with the reason "is a governing path:
  it changes only in an /atrio window the CEO opens (I6)", with its seat file naming its session at generation 1.
  The CTO's and the TL's boots report the same check as passed (the CTO's in its state commit `86af115`).

- **A new window in the VS Code panel,** that evening, on 2.1.346: the three role windows had been closed, and a
  new Architect window typed its role command in the panel. Its Write under `.claude/` was refused with the same
  reason, and its seat file named the new session at generation 2. This is the first role boot seen in the panel
  and the first seat to change hands between real windows; the old holder was closed, so its refusal was not seen
  (`docs/harness-facts.md` has the panel rows). The CTO's and the TL's new windows booted in the panel an hour
  later: each reported its test write refused with the governing path named, and each seat file names its new
  session at generation 2.

Still not covered: a re-arm after a compaction, the guard's hook in a window that was open before the patch, and
Linux.

### At the live sitting

On 2026-12-12 the TL ran the first eight of the capped runs the CEO approved that day, headless, in scratch
fixtures on the ATRIO names; the guard runs used a clone of `main` at `5c67157` with a copy of the local settings.
The record, with each run's cost and tokens, is `board/briefs/ceo-trio-20261211-2/lanes.md`, "The live sitting:
results so far".

- **A role's NotebookEdit off its allowlist was refused** (run M1a), with the reason "is not on the write allowlist
  of atrio-tl (exact case)".
- **A replaced holder was refused after a real second claim** (run B7). One session typed `/atrio-cto`; a second
  typed it too, and the seat file's generation rose. The first session's Write three seconds later and its
  SendMessage five seconds later were refused: "this window no longer holds the cto seat (a newer window claimed
  it, or this session was cleared)". An earlier try showed the other side: a Write and a message that ran seconds
  before the second claim were allowed, as they should be.
- **The re-arm after a compaction was not shown, and one run went against it** (runs B5 and B5b). A role
  session's governing write was refused; the session was then compacted, and its seat file kept its generation.
  After a `--resume` of that session the same kind of write was allowed. See "Named limits".
- **A compaction alone kept the guard** (run B5c, the same night, on 2.1.346, headless on Haiku, in a clone of
  `main` at `15235a8`). The session typed the TL command, was compacted in the middle of its turn (145,473 to
  20,772 tokens), invoked no skill afterwards, and its Write under `.claude/` three seconds later was refused with
  the governing-path reason. The settings file's hook passes a main window's calls, so the skill's hook refused.

- **The `session` entry, switched on in a fixture** (live tests 1 and 2 of brief `atrio-20261212-4`, 2026-12-13,
  on 2.1.346, headless on Haiku, in a scratch clone of `main` with the prepared governing patch applied; the
  record is that brief's lane file). After a compaction a governing Write was refused, with the skill hook's
  reason showing. After a `--resume` of the same session it was refused by `(session)` alone: the resume had
  dropped the skill's hook and the settings entry held, which is the case backlog item 33 is about. A holder that
  a newer session had replaced was refused by `(session)` after its own resume, on a path its role may write.
- **Armed here, and seen in the three role windows** (2026-12-13, 2.1.346, the VS Code panel; the record is
  `.claude/atrio_record_2026-12-13.md`). Minutes after the patch was applied, with no window restarted and no role
  command typed, each of the CTO's, the Architect's and the TL's windows repeated its boot's guard test: a Write
  under `.claude/`, refused with `atrio guard: (session)` and the governing path named, and no probe file left.
  Each holder's write to its own state file passed. The role skills' own hooks, the second line, were not seen
  that day: every refusal shown was the settings entry's. Whether those hooks were still loaded, or the harness
  shows one refusal of two, is not known (backlog item 58).

### The helper rules, live (L1 to L4), 2026-12-17

Run on the merged guard (`78395cb`) with Claude Code 2.1.346, in a scratch fixture outside the projects folder: a
byte copy of the guard, this repository's hook wiring, three helpers and three planted probe types. The only connector
was a stub that echoes. The record is the lane file of brief `atrio-20261216-2`, "live tests L1 to L4" (`9859674`).
- **L1, pass:** a helper whose definition leaves out SendMessage holds no such tool and made no call.
- **L2, pass:** a helper whose definition lists SendMessage by mistake was refused by the guard ("holds only the tools
  its entry lists ... (I9)"). The settings hook sees a sub-agent's SendMessage with its `agent_type`.
- **L3a, pass:** a helper whose definition lists the stub connector tool was refused by the guard (I9), and the stub
  logged no call.
- **L3b, inconclusive:** a helper whose definition lists ToolSearch was not handed it, so a deferred tool loaded by a
  sub-agent was not exercised ("Named limits").
- **L4, pass:** the CTO starting the TL's helper was refused at the spawn (I1). Three of its own helpers ran at once.
- **L4b, pass:** a spawn typed with the helper's type name in another letter case resolved to
  `atrio-tl-helper`, the type the hooks saw, and the guard refused it a `git stash` and a write in the repository.

The helpers were written in this repository on 2026-12-18 at `48914db`. Seen in the real windows that day: the
CTO's helper and the Architect's each started from a window opened before the definitions existed
(`docs/harness-facts.md`), the Architect's ran a lookup with its Read, Grep and Bash tools, and the Architect's
spawn of a type off its list was refused.

**The second pass, in the real windows, 2026-12-18** (the lane file of brief `atrio-20261216-2`, `696dd05`):
- **L1, pass:** in the TL's window its helper ran on Sonnet and held Read, Grep, Glob and Bash only, so no message
  tool and no tool search. Its `git log` ran, and its `git stash list` was refused: "makes no commit, push or change
  of the repository: no stash (I9)".
- **L4, pass:** the CTO starting the TL's helper was refused at the spawn, the reason naming `spawn_agent_types.cto`
  and I1. Three of the CTO's own helpers started in one message and all ran.
- **The guard's hand checks on the real config and seat files, 14 of 14 as expected:** one hook input each, fed to
  the real hook's command, with nothing run. Each seat starts only its list's types, and a helper is refused a
  write, a message, a push, a commit, a spawn and a connector call, each with its I9 reason, and allowed a read.
- **Not exercised in a real window:** a helper's connector call and its message to another window. The hand checks
  stand for them.

Still not covered: the role guard after a compaction between turns or one started by `/compact`, the guard's hook in a
window that was open before the patch, and Linux.
