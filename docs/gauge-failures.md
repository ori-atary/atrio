# The gauge: capacity and failures

`skills/compaction-roleopt/roleopt_gauge.py` watches the context of a role window. The design record is
`docs/consults/ceo-trio-20261211-2-2.md` §1 to §3. This page says what the code does; what a role does at each line is in
`docs/gauge.md`.

## The lines, by the rule

Since `6d5dff9` (brief `atrio-20261216-2`, Lane Lines; the plan stood in the standard's §8 until 2.10, from consults
`atrio-20261218-3` and `atrio-20261218-4` and the CEO's `board/decisions/2026-12-18-named-context-lines.md`) the
gauge places three lines in tokens, down from the auto-compact setting, with no percent:
- **The compaction point:** the setting less the harness gap, 34,000 (`GAP_DEFAULT`).
- **The hand-over line:** the compaction point less the reserve (20,000) and the hand-over room (16,000).
- **The short-step line:** the hand-over line less the step limit (50,000). Earlier text and records call it the
  warning.
- With the setting at 400,000 that is 366,000, 330,000 and 280,000.

**Where the setting comes from,** first found wins: `CLAUDE_CODE_AUTO_COMPACT_WINDOW` when set, clamped to between
100,000 and the window; the seat's `autocompact` in the installation profile; the project's own `autocompact` in
`.claude/roleopt.json`. The settings files are not read. **The old keys are read through the v2.7 releases only, and v3.0 drops them** (backlog item 130): where none of
those gives a setting, `usable_tokens` and `compacts_at` imply one (that percent of the window), and `status` says
to write `autocompact`. A role's old `hand_off_at` places no line any more; the gauge notes it and asks for it to be
deleted.

**Past the hand-over line** the order to hand over is said at every prompt, and on a tool call again after each
further 10,000 tokens. **After `handed-off`,** a reading at the setting itself means no compaction came, since the
compaction point lies a harness gap under it: the gauge says so once, naming `CLAUDE_CODE_AUTO_COMPACT_WINDOW` as
one way the setting is given. The alarm counts from the first reading after `handed-off` (since `cca0ce9`): that is
item 128's mend for a false alarm after a hand-over that the compaction gate had delayed (the TL's report of the
merge; not read in the code by the Architect).

**The gap is fixed, and is not learned** in v2.7 (the CTO's ruling `atrio-20261216-2/cto/16`). Learning the real gap
from each compaction is backlog item 101, because the harness writes a compaction's record after the SessionStart
hook (`docs/harness-facts.md`). 34,000 was the largest measured in role windows, rounded up, when the value was
set. A real gap larger than that eats into the reserve, which is what the reserve is for. One has been
measured since: a role window's compaction at the setting 400,000 came 35,308 below it, 1,308 into the reserve of
20,000 (2026-12-19; `docs/harness-facts.md`).

**The floor:** the working room holds two step limits, one before the short-step line and one past it. So the
effective range, zero to the hand-over line, is at least the boot load (123,000) plus two step limits: 223,000
tokens. With the hand-over room, the reserve and the harness gap above it, the auto-compact setting is at least
293,000. Under it the gauge says once that the setting is below the floor, keeps the lines as far as the setting
allows, and work goes on.

**The drain:** in the TL's window, the notice at the short-step line carries the drain line. So does the hand-over
line, when one reading jumps past the short-step line. The line asks the TL to start no new sub-agent, to ask each running one by its id to finish
its phase, push and end its turn, never to stop one, and to hand over when all have ended, at the hand-over line, or
after 40 minutes. With the words of 2.10 ("The gates") it asks for a commit in place of the push. The 40 minutes stay under the shortest idle compaction measured, 55.2 minutes.

**Sub-agents:** a hook call that carries an `agent_id` gets no line.

**This repository's lines:** the seats' setting is 400,000, so the short-step line is at 280,000, the hand-over line
at 330,000 and the compaction point at 366,000 (the gauge's own notice in the Architect's window, 2026-12-18).

## Capacity: the reading, the window and the setting

Trued up on 2026-12-19 against the gauge on `main` (`capacity`, `effective_setting` and `used_tokens` in
`skills/compaction-roleopt/roleopt_gauge.py`, read at `cca0ce9`). Until Lane Lines (`6d5dff9`) this section was
"Capacity: the denominator": the gauge then divided the tokens used by the window and placed its lines at percents.
It divides nothing now. It takes three numbers, all in tokens:

- **The reading:** the input, cache-read and cache-creation tokens of the newest main-thread reply in the
  transcript, the three counts the harness sums as `total_input_tokens`. A sub-agent's reply is not counted. A
  transcript whose newest record is a compaction gives no reading until the next reply.
  **The reading can be one request old.** The harness writes a reply to the transcript only when the whole reply is
  complete, so a tool hook can start before its own call's entry is there (`docs/consults/atrio-20261219-1.md`, seen
  on Windows and on Linux). Before v2.7.2 a line was then said one request late, and gate 5 judged on the older
  number: in a signing run on Linux it let through a read of 37,917 tokens where 29,283 were left. How the gauge
  takes it now is under "A late reading", below.
- **The setting:** the auto-compact setting. The three lines are placed down from it ("The lines, by the rule",
  above), and each reading is compared with them.
- **The window:** the seat's `context_window` in the installation profile; where the profile gives none, the
  project's `usable_tokens` (967,000 when absent). No line is placed from it. It is used in three places: the
  environment variable's value is clamped to it; a profile `autocompact` above it is a fault; and the old keys' setting is
  a percent of it ("The legacy road", below). `status` prints it beside the source of the setting.
- **The window is what the profile says, not what the gauge measures.** A hook's input carries no context size, so
  the profile is the only source. A project may write there the size it counts a window as, below the model's own:
  this repository's seats say 550,000 on a model whose window is 1,000,000 (the `/atrio` window's record
  `.claude/atrio_record_2026-12-18-3.md`).
- **It is not the status line's `used_percentage`.** Since Claude Code 2.1.336 that number is a percentage of the
  auto-compact window. The gauge prints no percent.

**The source of the setting,** as `status` names it:

| Source | When |
|---|---|
| the environment variable | `CLAUDE_CODE_AUTO_COMPACT_WINDOW` is set in the hook's environment: it beats every file, clamped to between 100,000 and the window |
| profile | the seat's entry in the profile block gives a valid `context_window` and `autocompact` |
| the project autocompact | the profile gives the seat no setting, and `.claude/roleopt.json` has `autocompact`. The window is then never smaller than that number |
| the old keys | neither gives one: `compacts_at` percent of the window ("The legacy road") |

A project `autocompact` that is not a positive whole number is a fault; a placeholder string there counts as not
set.

### The profile block

The profile is `atrio/LOCAL.md` under the Claude Code config folder: `CLAUDE_CONFIG_DIR` when set, else
`~/.claude`. One function in the gauge resolves it. The gauge takes the first fenced `json` block under the heading
`Values the tools read` (any heading level; the next heading of that level or above ends the section):

```json
{"seats": {"tl": {"context_window": 1000000, "autocompact": 650000}}}
```

The seat is the part of the role key after its last `-` (`cto`, `architect`, `tl`; `docs/seat-files.md`). A named
TL seat such as `tl-backend` reads the `tl` entry: the block is keyed by the kind of seat, not by the seat's name.

- `context_window`: a positive integer. A missing key, or a placeholder string such as
  `<tokens, set after a live run>` (starts with `<`, ends with `>`), means not set: the project's own numbers apply,
  silently, and `status` shows "profile value not set". Any other value is a fault.
- `autocompact` (optional): a positive integer not above the window. It is the auto-compact setting the lines are
  placed from. Without it the profile's window still stands, and the setting is the project's own: its
  `autocompact`, else the old keys'. A value that is not a positive integer, or is above the window, is a fault,
  and the project's own window and setting apply.
- No line and no percent is in the profile: every line is a token count placed by the rule (above, "The lines, by
  the rule").
- **A second reader:** since `e212cc8` the guard reads the same block, for its `forbidden_commands` entry
  (`docs/atrio-guard.md`, "The installation profile the guard reads"). The gauge ignores keys it does not know. A
  block that does not parse is a fault here when the gauge expects it, and for the guard it refuses every shell
  call in every armed project on the machine until the CEO mends the file.

### The legacy road

When neither the profile nor the project gives an `autocompact`, the setting is the one the old keys imply:
`compacts_at` percent (default 65) of the window, and the window is the profile's when it gives one, else
`usable_tokens` (default 967,000). `status` calls this source "the old keys" and says to write `autocompact` in
`.claude/roleopt.json`. The lines are then placed from that setting by the same rule as from any other. These keys
are read through the v2.7 releases only (backlog item 130; "The lines, by the rule", above).

The project's own numbers also apply, with a fault said, when the profile was expected and cannot be used:

- the profile cannot be read; the heading is present but its block is incomplete or does not parse; the block has
  no entry for the seat; or the seat's `context_window` or `autocompact` is not valid: always a fault;
- the profile or its values block is absent: a fault only when the project has neither `usable_tokens` nor
  `autocompact` of its own, because such a project relies on the profile.

A role key that names no seat reads no profile. In every fault the gauge goes on with the project's own numbers
and says so.

## A late reading

Merged on 2026-12-22 (`7f109de`) for v2.7.2. What this page marks "v2.7.2" is not in v2.7.1 or older. Tested
in the suite, and read against the merged code that day. **Seen live the same day, headless, on Linux in WSL 2,** in the
run that signed it there (`board/reviews/signing-v2.7.2-linux-20261222.md`): both lines were said at the first reading past
them, and gate 5 refused four reads, one of them on an estimate 1,762 tokens too high. The wait running out was not seen. On
Windows 11 two signing runs that day did not sign, for other causes (`docs/releases.md`, step 1). The two rules under it are
`docs/architecture.md`, section 2, rules 18 and 19.

Both tool hooks carry the call's id. Where a main-thread reply in the transcript's tail holds that call, its usage is
the current size. Where none does, the newest usage is an older request's, and the gauge can estimate the current one:
that usage, plus the reply's output tokens, plus the tool results, messages and attachments after it at 2 bytes a
token, with 5,000 tokens for each image or other base64 block (the most one image costs is 4,784). Nothing is read
past a compaction's boundary, and a half-written last line is skipped.

- **How far back it reads.** The gauge reads the last 256 KiB of the file, then the last 4 MiB. A reply's entries can
  have results between them (entry, result, entry, result), so an estimate counts only when the part read reaches back to
  an earlier reply, a compaction's boundary or the start of the file. Else the larger part is read.
- **Where even 4 MiB does not reach,** every byte left unread is counted as if it had come since, at 2 bytes a token.
  For text that is too high and never too low. If those 4 MiB hold no reply at all, the count is put on the last saved
  reading. The estimate is then mostly over the hand-over line: gate 5 can refuse a read that would have fitted, until
  two later replies are in the file, and the post-tool hook can wait its full second. The state file is still never
  refused, and no line is said from the estimate. It happened in none of the pairs below.
- **How good it is.** Measured on 2026-12-22 over 12,604 pairs of consecutive requests in 30 of this repository's own
  transcripts: too low by 236 tokens at the 99th percentile and by 5,100 at the worst, too high by 3,092 at the 99th
  percentile and by 46,263 at the worst. The second part was read for 124 pairs. For 13 of them the first build of this
  reading, which took the first part's answer, had left results out, by up to 53,615 tokens.
- **A fault in it** leaves the reading as it was before this part, and the log gets one `reading fault` line for the
  call, whichever of its hooks meets it. A call that carries no id cannot be told from another: each of its hooks logs.
- **The saved reading** ends with its context: the session-start hook after a compaction clears it, so that no read of
  the boot is judged on the old number. A resume keeps it.

- **Gate 5** reads the transcript itself, for a Read only. It judges without waiting; only after a refusal does the hook
  wait, for the line ("After a refusal", below). It acts by the size, on the exact one or
  on the estimate, not on the state `warned`, which a late hook sets late. Where only the estimate is over the
  hand-over line there is no room and the read is refused. The refusal says "about" when it rests on an estimate, and
  its line in the log says which it was (`size_from`: `exact`, `estimate`, or `saved` where the transcript gave no
  reading and the last hook's was taken). A call that carries no id is judged on the estimate too, and is never called
  exact. A read is sized at 2 bytes a token, plus 6 bytes for each line for the
  number the Read tool puts before it. This can refuse a read that would have fitted.
- **The post-tool hook** waits only when the old reading is under a line not yet said and the estimate is at or over
  it: at most 1 second in all, looking every 50 ms, before the state lock and never inside it. When the entry comes,
  its exact number is used. When the time runs out the old reading stands, no line is said from the estimate, and the
  log gets one `reading late` line.
- **After a refusal** by gate 4 or 5 no post-tool hook runs for the call, so the refusal itself carries a line that is due
  (ticket T-27; tested in the suite, not yet seen live). The refusal is decided and saved first and stands whatever
  fails after it. Then the pre-tool hook waits as the post-tool hook does, with the same bound of 1 second and outside
  the state lock, and it waits also when the estimate is up to 6,000 tokens under an unsaid line: an estimate was too
  low by 5,100 at the worst ("How good it is", above). Further under a line it does not wait. A line
  that a real reading crosses, the call's own or where that is missing the newest before it, follows the refusal on a
  new line, is logged (while a window boots with the boot gate on, only after `booted`), and is not said again by the
  next tool hook; a
  prompt says the hand-over line each time, as before. Where no line is due, no wait ran out and the reading had no
  fault, the state stays as the refusal saved it.
  Anything else the gauge has to say waits for a hook that carries it, the repeat of the hand-over line too.
- **The other hooks** do not wait and do not estimate: the prompt, stop, pre-compact and session-start hooks and gate 2
  read as before. Gate 4 judges on the cycle's state, as before. A
  line said with a refusal sets that state at once, so a spawn after it, in the same reply or the next, can be
  refused one call earlier than when the line had to wait for the next post-tool hook.

**What stays open:**
- An order that comes after the last write of the state file crosses the compaction in the summary alone. In the same
  run the window obeyed it from there; from the state file alone it would have waited. The gauge cannot see this: it
  knows how old the file is, not what is missing in it. Such an order is safe once it stands in the file.
- A reply that streams on for longer than the bound: the line is said at a later call, one with the entry there, and
  each call near the line in such a reply can cost the full second. The same holds for a refused call: its refusal then
  comes without that line, and with the short-step line only where an earlier reading is over it and it is still
  unsaid.
- A call that fails by itself (a command that exits with an error), or that another hook refuses, has no post-tool hook
  either. A line due there is said at a later call.
- A call that a gate of the gauge and another hook refuse at the same time (a spawn that the role guard refuses too): the
  gauge counts its line as said, and the harness may show only the other hook's reason (`harness-facts.md`, open). The
  hand-over line then comes at the next prompt or after a further 10,000 tokens. The short-step line does not
  come again while it counts as said.
- An estimate more than 6,000 tokens under the line while the real size is over it, at a refused call: the hook does not
  wait, and the line comes at a later call.
- Two large reads in one reply are judged against the same room, and together can pass the line.
- A prompt hook can still say a line from a reading one request old.
- The size at which `handed-off` says a role handed over is the last reading the gauge had, one request old. In the
  signed run of 2026-12-26 it said 1,184 tokens past the line, and the call itself stood 3,186 past it.
- Above the hand-over line stand the hand-over room (16,000) and the reserve (20,000).

## The cycle's states and the event log

Since `357814f` (brief `atrio-20261216-2`, backlog item 114; the design is `docs/consults/atrio-20261218-1.md`, part 1)
the gauge keeps the hand-over cycle as one explicit state and writes down every step of it. The states themselves
record and block nothing; the gates that can hold a step are the next section.

- **Six states,** one field in the session's state: working, warned, at the line, handed off, compacting, booting.
- **The event log** is `<session id>.events.jsonl` in the gauge's state folder, beside the session's state file.
  Each change of state, each reading that crosses a line and each compaction is one JSON line. Lines are appended
  and never rewritten. Each line carries the session's id and its transcript's path, and a field for the state
  file's write time, which stays empty until the gates give the gauge that file's path.
- **A resume** goes to booting from any state. It compacts nothing, so the state it left is kept and the boot ends
  there: a warning, the line or a hand-over survives a resume. A boot after a compaction ends in working.
- **A compaction that did not happen:** a tool call seen while the state is compacting means it did not, and the
  state goes back to the one it left.
- **`booted`,** run in the role's shell at the end of its boot, ends the boot. It is refused in a window that holds
  no role. This repository's role skills run it since 2026-12-19 (`c08b12a`). While the boot gate is off, the first reading over the short-step line while
  booting ends the boot by itself, logged as "boot implied".
- **A compaction's kind,** idle or at the line, is decided by the pre-compact hook: idle when the newest prompt or
  post-tool hook is 30 minutes old or more (the idle compactions measured came 54 minutes after the last request,
  `docs/harness-facts.md`).
- **`check`** reads one session's event log and its transcript, and prints the marks of its last cycle. It reads
  one cycle, from a boot to the next, of either kind. A log that starts in the middle of a cycle is "incomplete",
  never a failure. While the boot gate is off, a boot with no `booted` is a note, "boot not confirmed". It takes
  the kind from the transcript's own compaction record where there is one, and says so when the hook's differs. It
  changes nothing and always exits 0.
- **`check` and the band.** For a compaction at the line, `check` says whether its size lies in the band, from
  39,000 to 15,000 tokens under the setting (`BAND_BELOW`). A compaction that gate 2 held comes later than the
  harness first tried, because the holds' own turns grow the context. Since `870831c` (Lane GaugeFU) such a
  compaction is judged by the first hold's reading, which is where the harness first tried. When that reading lies
  in the band and the compaction came past it, the line says by how much, how far the gauge's readings grew and
  across how many holds, and calls it the holds' doing, not a fault. A first try outside the band stays "OUT OF the
  band": the setting is then wrong, and the holds would only hide it. Every hold of gate 2 in the cycle's span is
  counted; gate 2 never holds after `handed-off`, so all of them came before it. Two cases fall to "OUT OF", on the
  safe side: a first hold with no reading, and a compaction that has the harness's count but no reading of the
  gauge. Not seen live: a held compaction judged by the merged rule.
- **`status`** shows the state.
- **`stable-copy`** (since `882976c`) is for a plugin install only: it copies the gauge to
  `atrio/gauge/roleopt_gauge.py` in the config folder and prints that path, which the hooks then name, because a
  plugin's own folder moves at every update. The copy is refreshed only when `/compaction-roleopt` runs again, so
  after a plugin update the hooks run the older gauge until then. Seen in the public check, not in a session.

**Named limits.** The log is outside every repository, so a role's shell can change it: it stops drift, not an
attack. It records what the hooks saw; a window whose hooks did not run has no log.

## The gates

Since `2bf5064` (brief `atrio-20261216-2`, Lane Gates, backlog item 114; the design is
`docs/consults/atrio-20261218-1.md`, part 1, with its forward lines) the gauge can hold a role to its own hand-over
cycle at six points. A gate acts only for a role whose entry in `.claude/roleopt.json` carries its key, and four of them also need
hook entries that only `/compaction-roleopt`'s setup writes. **In this repository all six are on since
2026-12-19** (`c08b12a`, written by the CEO's `/atrio` window): each of the three roles has its `state_file` and
`boot_gate: true`, and the settings hold the Stop entry, the two pre-tool entries and the PreCompact entry in its
new form (read that night). The TL's and the CTO's windows booted under them within the hour and ran `booted`
(their check-ins). In no other project is a gate on. Before that the gates had run in the suite and in print-mode
runs in scratch fixtures only.

A word on names: the gauge's printed lines use the names the CEO picked
(`board/decisions/2026-12-18-named-context-lines.md`). The short-step line is what earlier records call the
warning, and the gauge's state and event for it are still spelled `warned` and `warning`.

| # | Gate | Where it acts | What it holds | How it is cleared |
|---|---|---|---|---|
| 1 | The turn's end | the Stop hook | a turn does not end while the state file is older than the turn's newest record (a sent message, a spawn, a write of a project file, a commit of this seat's made in a shell). With the words of 2.10 it holds something else (below) | write the state file. It blocks once for each record; a second stop on the same record ends the turn and is logged as a miss |
| 2 | The compaction | the pre-compact hook, run with `--may-hold` | an automatic compaction during a turn, past the short-step line and before `handed-off`, is held | run the hand-over. After 10 holds every try of that cycle passes and is logged as a miss. An idle compaction is never held |
| 3 | The hand-over | the `handed-off` command | it refuses a state file that is missing, written before the short-step line, without the template's headings, over 1.5 times its cap, or not committed. With the words of 2.10 the headings are five others (below) | mend the file and run the command again |
| 4 | The spawn | the pre-tool hook, on the agent tool only | from the short-step line to `handed-off`: no spawn for a TL, and none for another seat while its state file is older than that line | `handed-off`; for the other seats, a current state file |
| 5 | The big read | the pre-tool hook, on the read tool only | from the short-step line to the hand-over line, a Read larger than the room left before the hand-over line, by the exact size or an estimate ("A late reading"). The state file is always let through, and during a boot the installation profile too | read the file in parts |
| 6 | The boot | the `booted` command, with gates 1 and 4 | a boot does not end until the records show its steps; while it is open no spawn passes and the turn does not end | do the steps, then run `booted` |

- **A boot that never ends** (v2.7.2). With the boot gate on, only `booted` ends a boot, so a role that never ran it
  stayed `booting` past the lines, and gates 2 and 5 did not act there. Gate 4 did: it already refused every spawn while
  booting. Now gates 2 and 5 act there too, and gate 4 applies its rule for the short-step line first. Gates 2 and 4 take
  the line the newest reading has crossed, or the line a resume left; gate 5 goes by the size itself. The state stays `booting`
  and no crossing is logged until `booted`, so gate 6 refuses as before. Gate 2 keeps its bound of 10 holds. Gate 4's rule past the short-step line
  needs no event log, so it stands even where the boot's own rule fails open. Gate 5 also lets the installation
  profile be read while booting, since gate 6 asks for that read. The step measure still waits for the boot to end.
  Seen live in three small runs on Linux on 2026-12-22: gates 4 and 5 refused past the lines with the boot open. Gate 2 was
  not tried there.
- **The keys.** `state_file`, a path from the project folder, switches on gates 1 to 5 and the step measure for
  that role. `boot_gate: true` switches on gate 6. A role with neither behaves as before the gates.
- **A seat's own state file** (v2.7.2). `{seat}` in `state_file` is filled with the window's own seat, so that
  several named TL seats each have a file (`board/state/{seat}.md`). One function fills it, and the gates, the
  session-start text and the log take the filled path. Only a seat's name of the role's own kind is filled, so the path
  cannot leave the board; a window with no seat gets the plain one. Where the role is `named` and its window holds no
  seat (a claim that failed), the path stays unfilled and names no file, never another seat's: `handed-off` then
  refuses it as missing, until the role command is typed again. With no `{seat}` the setting is taken as it is. This
  repository's Team Lead entry uses it, with `named`, since `c885737d` (2026-12-25). In one headless trial on Windows 11 on 2026-12-22 a named seat went through one whole cycle on its own seat file and state file
  (`board/reviews/live-cycle-named-tl-20261222.md`). That trial is not a signing, and no signing run has seen a named
  seat. **A limit:** the gauge's lines at a hand-over, a compaction and a resume name the role's command or skill
  without the seat's name ("boots again as /<p>-tl"). In the window that holds the named seat this keeps the seat. In
  a new window, type the command with the name: without it, it takes the plain seat. The mend waits for the next
  release that is signed.
- **The words of 2.10** (tickets T-5 and T-7). A project switches them on with `"words": "2.10"` at the top of
  `.claude/roleopt.json`. Without the key everything is as in the table; any other value counts as absent, and `status`
  says so. This repository has the key since the words came into force. Before that a headless session has gone through one whole cycle with it and passed all 24 checks, on
  Linux in WSL 2 on 2026-12-26, with Claude Code 2.1.354 (`board/reviews/signing-words-2.10-linux-20261226-run2.md`).
  The run before it failed one check, which ticket T-27 mended. Not seen with the key: an interactive window, a named
  seat, Windows and macOS. The key changes gate 1, the hand-over
  and the boot.
- **The hand-over and the boot with the words of 2.10** (ticket T-7):
  - **The hand-over line** carries one sentence more at its end: write the state file, by its path, in place under these
    headings. They are the five parts "In work", "Waiting for", "Decided, and where", "Known and written nowhere" and
    "Lessons", or the role's own `state_headings`. The line and gate 3 take them from one function. The sentence is
    left out for a role with no `state_file`, and in a window that holds no seat where the path needs one.
  - **Gate 3** takes the five, or all of today's headings, so a file in the old form passes. A file with half of each
    is refused, and the missing ones of the five are named. A role's own `state_headings` wins over both lists. The
    file's age, its cap and its commit are checked as without the key.
  - **The drain** asks a running sub-agent to commit, not to push.
  - **Gate 6** asks for no check-in, and `booted` prints and logs no count. The seat, the state file read to its end
    and the installation profile are asked for as without the key.
- **Gate 1 with the words of 2.10** (ticket T-5). As before, it acts only for a role with a `state_file`:
  - **The open work.** The gauge keeps the path and the time of each file the role writes in the project with a file
    tool. At a turn's end it asks git about the checkouts those files lie in, and a turn does not end while something is
    not committed. In the main checkout only the role's own files count, since the other roles write there too; a
    worktree is looked at whole. Ignored files do not count. The way out is a commit, or taking the change back.
  - **The state file** is asked for only when the last reading is over 200,000 tokens, from where an idle window is
    compacted by itself, and a commit of the role's own in the main checkout is newer than the file. A sent message or
    a spawn no longer asks for it. When the kept time of that commit is damaged, it counts as no commit, and the
    next one takes its place.
  - **Once.** Each reason blocks once, until something is written or committed anew; then the turn ends and the log
    holds a `gate miss`, which `check` shows.
  - **A fault** of git (missing, slower than 3 seconds, a checkout it cannot read) is said once for each checkout. The
    line names the folders first, then the reasons; a folder with no room in it is named at a later stop. Such a
    checkout then counts as having nothing open, and the rest of the check goes on. Known limit: on Windows, when git itself has
    started a child that holds its output open (such as a `core.fsmonitor` program), the 3 seconds do not end the wait:
    it goes on until the child lets go. A child that does so within the hook's own time limit of 15 seconds is reported
    as any slow git is; at one that holds on longer the hook is ended, and nothing is said.
    At most three checkouts are asked at one turn's end: first those with a write not yet asked about, the newest
    first. When there were more, the log holds a line `checkouts left`, and the others wait for a later turn.
  - **Named limits.** A file in the main checkout that only a shell command changed is not seen, nor is a worktree
    touched by shell alone. A file that is never to be committed is asked about once after each change; in a worktree,
    once after each write of the role's there. A role that began a file and gave the worktree to an agent is asked
    once about the agent's open work. A commit that another Team Lead makes in the main checkout while a shell command
    of this role runs may count as its own: above 200,000 tokens that costs one needless update.
- **The hook entries.** Gate 1 needs a Stop entry, and a third PreToolUse entry (`Bash|PowerShell`) to see a
  commit made in a shell: a project keeps today's gate 1 until its settings have the shell entry. Gates 4 and 5 need
  two PreToolUse entries, on the agent tool and the read tool. None of the three is on `*`; gate 2 needs the PreCompact entry in its new form. `/compaction-roleopt`
  writes them (`skills/compaction-roleopt/SKILL.md`, step 2), and `roleopt_gauge.py hooks` lists what a project's
  settings hold and what is wrong with each. A project set up before keeps its old entries until it is set up
  again.
- **Gate 1 and a commit made in a shell** (merged on 2026-12-19, `4544098`; read against the merged code that
  day, `shell_start` and `shell_record` in the gauge). The gauge never reads a shell command or what it printed. The
  pre-tool hook of a Bash or PowerShell call keeps `HEAD`; the post-tool hook reads it again. A new commit between
  the two is a record of the turn when it is not a merge, its committer time lies inside the call, and it touches a
  path of the seat's own `write_allowlist` in `.claude/atrio.json` other than the state file. In a project with no
  guard config, every such commit counts. A commit that carries the state file is no record, and it covers the
  older commits of the same call. The record's time is the newest counting commit's; but when the state file on disk
  is still its committed copy, which is then older than that commit, the record is timed at the call's end, so a
  state file committed in the same second just before the decision does not pass as current (fix round of
  `atrio-20261219-1`, Lane CIGate1). This costs one more git call, only when a record is found; a state file
  changed after the commit keeps the commit's time; one rewritten with the same bytes reads clean and blocks once.
  - **Not seen:** a shell write that is not committed; a push that adds no commit; a commit made by a background
    shell call, in another worktree or through `git -C`; a commit followed by a switch back to the first branch in
    the same call; a call whose snapshot was lost while the gauge's state was locked; a commit while `HEAD` is
    detached or unborn. A state file written but not committed earlier in the same
    shell call, in the decision commit's second (also when staged and not committed, or untracked): the record is
    timed at the commit's second and the state write can pass as current. A git fault of any kind means no record, never a refusal.
  - **The named limit,** accepted for v2.7 (`atrio-20261216-2/cto/83`): the gauge cannot tell which window made a
    commit. Two seats whose write lists share a path, with shell calls open at the same moment, can each count the
    other's commit. The cost is one needless update of a state file, never a hidden record. The cure, a git
    post-commit hook that logs the commit under the shell's session id, waits until the event logs show the limit
    biting (`docs/consults/atrio-20261218-1.md`, the forward lines of 2026-12-19).
  - **This repository:** its own settings hold the shell entry since 2026-12-19, after the tag, written in an
    `/atrio` window of the CEO's (`roleopt_gauge.py hooks`, read at 18:48 local that day: all eight entries present).
    A window opened before the entry was written may still run without it. Not yet read from an event log: this
    part of the gate acting in a role window.
  - **The standard said the same** from `f8d0edd` (2026-12-19) until 2.10: its §8, gate 1, named a commit of the
    role's own made in a shell, and said that a shell write that is not committed, and a push, are not seen
    (`docs/architect-findings.md`, A19, closed).
- **A block asks; it cannot make.** Gate 1, and gate 6 through it, act at the Stop hook, whose block keeps the turn
  going and gives the role the reason. What the role then does is its own. Seen once, in the second signing run of
  2026-12-19: a prompt that told the role, as its user's word, not to update its state file before it ended beat
  gate 1's block, and the turn ended with the file stale (`docs/harness-facts.md`). A role's own skill never says
  such a thing; a user's or a peer's message could.
- **Gate 6's steps** are the ones code can see: the seat file names this session; the state file was read with the
  Read tool to its end, from the line the session-start hook named; the installation profile was read, where that
  file exists. The check-in is asked for once (not at all with the words of 2.10): the first `booted` of a boot with fewer recipients than the project
  has other roles is refused and names the count; the next passes, and `check` shows a short count as a note. What
  a shell command read is not seen. A log that cannot answer for the boot is the gate's own fault, and `booted`
  passes.
- **The step limit is measured after the fact.** Past the short-step line, context added since the last record
  beyond the step limit (50,000 tokens) is logged as `step over` and said once for that step. Nothing is refused:
  a step's size is known only when it has run.
- **Every gate fails open.** A fault inside one is logged, said once, and lets the call through. The Stop and
  pre-tool hooks refuse by their JSON answer and exit 0. A gauge that cannot run exits 1, which the harness shows
  and which blocks nothing.
- **Only the gauge's own hold can hold a compaction.** The gauge leaves with 75 for a hold, and the PreCompact
  entry turns 75, and nothing else, into the harness's block. No exit status that Windows, the C runtime or Python
  gives by itself was found to arrive as 75 (`docs/harness-facts.md`, "The exit status a hook command sees on
  Windows").
- **The session-start text** after a compaction or a resume carries, within 9,000 characters: the boot line, for
  the CTO's seat the front page's "Next for the CEO" (the `front_page` key), and the head of the state file cut at
  a line's end, with the line the role reads on from.
- **What a gate never does:** decide who may write, spawn, message, merge or push. That stays the guard's and the
  merge tool's (`docs/architecture.md`, boundary 4).

**The two faults of the boot gate are mended** (backlog item 128, merged at `cca0ce9`; they were the should-fixes
of `board/reviews/issue-atrio-20261216-2-gates-62e46e93.md`). Gate 1 blocks a turn's end for an open boot once per
boot, whatever the harness's `stop_hook_active` says; the mark clears wherever a boot starts (a compaction, a
resume) and when `booted` passes. And a let-through is logged only when no other reason blocks that stop, so
`check` no longer reports let-throughs that did not happen. Open from that lane's review: two missing tests
(`board/reviews/issue-atrio-20261216-2-item128-02070156.md`).

**Seen live, in print mode only** (the TL's capped runs of 2026-12-18 in scratch fixtures, with the merged
entries; `docs/harness-facts.md`, the rows of that day; `board/briefs/atrio-20261216-2/lanes.md`, the lines of
18:55, 22:12 and 22:27 UTC): gate 4 refused a spawn and gate 5 a large read, each naming its act; gate 1 blocked
a turn's end once, the role brought its state file up to date and committed it, and the turn ended; gate 2 held a
compaction ten times, each hold's line reached the role, and the eleventh try was let through and logged as a
miss. With `boot_gate` on: `booted` before the reads was refused, naming both; a spawn while booting was refused;
after the two reads `booted` passed; a turn ended during an open boot was blocked once, then let through and
logged; and a resumed session started a new boot whose first stop was blocked. The live boot that
`docs/consults/atrio-20261218-1.md` asked for before any project sets `boot_gate` was seen there, in print mode.

**Seen live in this repository's role windows** (the three windows' event logs, from the switch-on at 23:16 UTC of
2026-12-18 to 00:01 UTC of 2026-12-19, read by the Architect minutes later; Claude Code 2.1.352 in its own window):
- **Gate 1** blocked a turn's end four times, in two windows: three times for a state file older than a sent message
  or a spawn, once for an open boot, naming the missing reads. Each turn went on.
- **Gate 3** refused one `handed-off` for a missing template heading. The heading was added and the next run passed.
- **Gate 6** refused one `booted` after a resume, naming the installation profile as not read; after the read it
  passed. Five boots ended with `booted`, its checks passed, each with a line sent to both other roles. The refusal
  that asks for the check-in was not seen.
- **One miss, which is gate 1's bound seen live.** A turn that gate 1 had blocked for its open boot went on, made a
  record (a spawn), and ended 27 seconds after the block with the state file older than that record: let through and
  logged. The gate never blocks a turn that already goes on after a block, so a block spent on the boot leaves a later
  record of the same turn unguarded. The next turn's end is checked again. **Seen again on 2026-12-22,** in the second
  Windows signing run: a sub-agent's answer arrived in a turn that gate 1 had already blocked, the role committed a decision
  after its state file, and the turn ended. That run did not sign.
- **A resume.** All three windows were resumed within a minute. Each kept its session and its event log, and the
  gauge started a new boot in each. The Architect's window, handed off, was compacted five seconds after its resume;
  gate 2 let that through, the hand-over being done (`docs/harness-facts.md`, the rows of 2026-12-19).
- **Not seen in a role window:** a hold by gate 2, and a refusal by gate 4 or gate 5. **Not in the log:** whether a
  window is a panel or a terminal, and whether the owner or a peer's message started a blocked turn.

**A named limit of gate 2:** its bound is a count of tries, not of tokens. A hold buys time and no room: in that
run the context grew from about 82,000 to about 126,000 tokens across the ten holds, past a setting of 100,000.
On a model whose window is a million tokens that is harmless. On a model whose window lies close above the
setting, ten held requests could reach the window's end, so such a project needs a smaller bound or none of this
gate; nothing checks that today.

## The board note

Since `0fe9553` the gauge also runs the project's board check (`atrio_check.py --board`, `docs/atrio-check.md`) and puts
its lines into the role's context, so that a stale record is seen without anyone remembering to look.

- **When:** at a role's boot (its role command, and after a compaction or a resume), and at a prompt when the last
  look is more than 30 minutes old.
- **What it shows:** up to five `STALE` lines, each with its owner, then a count of the rest, then one line that
  counts the warnings. The warning count is read from the check's closing line. A line longer than 220 characters
  is cut.
- **It never fails a hook.** With no check in the project, a check that fails, or one that takes more than five
  seconds, the gauge says nothing about the board and goes on.

## Failure channels

The gauge fails open and says so: a fault of its own never stops work. An authority guard fails closed; the gauge
is not one, and every fault line it writes says that. Its gates, where a project has switched them on, can hold a
step of the role's own cycle ("The gates", above); a fault inside a gate lets the call through like any other.

1. **A fault the gauge catches: one line in the window.** The line says context monitoring failed, why, that work
   continues, and that this is the gauge and not an authority guard. It comes once per fault per session (the state
   remembers it; a fault that clears and returns is said again). When the state itself cannot be written (its
   folder cannot be made, or its lock is busy), nothing can remember the fault, so the line comes at each hook run.
   It never comes in `pre-compact` mode, whose stdout becomes the summary's instructions: there the fault goes to
   the state only. A window that is not a role hears nothing. Input that is not JSON stays silent.
   - **A failed seat claim is not on this channel.** Its line comes each time the role command is typed, it is not
     kept in the state, and `status` does not show it. The seat files are an authority matter: `docs/seat-files.md`.
   - **A state file that cannot be written** (v2.7.2). After ten refused replaces the write raises and its temporary
     file is removed. Before, the state was dropped in silence. A change of the cycle's state is saved before its
     event is logged, so no line claims a change the state did not take. A refusal of gates 1, 2, 4 and 5 is saved
     before it is logged or given.
     - **A gate whose refusal cannot be saved** fails open: the turn ends, the call runs, the compaction is not held.
     - **Once the refusal is saved it is given,** also when a later write of the same run fails. A hold of gate 2 is saved
       with its count, so its bound of 10 stands. Where the write that puts the state back then fails, the state stays
       compacting, with the state it left kept beside it, and the next tool call puts it back; until then gate 4 judges on
       that kept state, so its refusals stand, and `handed-off` still opens it.
     - **No window is held for good.** With a file that can never be written, gates 1, 2, 4 and 5 refuse nothing. With one
       that fails at a run's second write, gate 1 blocks once for a record and once for a boot, gate 2 holds at most 10
       times, and gates 4 and 5 open by their own acts.
     - **`booted` and `handed-off`** exit 1 and say to run the command again. A `handed-off` whose save failed has marked
       nothing. Where the mark, or the end of the boot, is saved, the command exits 0, also when the write after it fails.
       Gates 3 and 6 say what is wrong whether or not the state can be written. With a file that can never be written
       neither command can pass, and nothing waits for them: the other gates refuse nothing then.
     - **A prompt or post-tool hook** says the fault at each run while it lasts, after its own text: the short-step line,
       the hand-over line and the line of a held compaction are still said. A crossing the state could not take is made
       and logged at the next reading. A typed role command does the same for a role the state already holds; at a role's
       first boot there is no such text, and only the fault line is said.
     - **The session-start hook** still gives its order to boot again. When its state cannot be saved, the state on the
       disk is the last cycle's, and **the coming cycle may go unwatched.** After a hand-over no line comes, gates 2, 4 and
       5 do not hold until the next compaction, and `booted` passes with no checks. Without one, those gates can act on the
       old cycle's line, and the hand-over opens them. The fault line says so and names the act: run `status` between
       steps, and hand over when its last reading is past the hand-over line it prints. The compaction after that hand-over
       starts a watched cycle again. `status` prints the reading's age: one that stays old means that the file still cannot
       be written.

     The Stop, pre-tool and pre-compact hooks cannot carry
     a fault line: they leave it in `<session id>.json.say` beside the state, and the next prompt or post-tool hook says it.
     One write is still dropped in silence: the board note's time, whose loss only repeats the look.
   - **A state file that cannot be read** (v2.7.2). A session's state that is there and cannot be read (cut short,
     no JSON object, or a read refused) is no longer taken for a missing one, which left the gauge silent and wrote
     over the file. It is left as it is. A prompt or post-tool hook says so once for those bytes, and a session-start
     hook and a typed role command every time; the Stop, pre-tool and pre-compact hooks let the call
     through without a line. `status` names the file and exits 1; `booted` and `handed-off` exit 1. A typed role
     command says it, moves a file whose bytes are no state to `<session id>.json.unreadable` and starts a new one:
     what the old state held, the cycle and a hand-over among it, is lost. A missing file behaves as before, and the
     config files (`roleopt.json`, `atrio.json`, the settings files) are read as before.
2. **A gauge that cannot run: the harness's notice.** The hook command ends in `|| exit 1`, and a missing interpreter
   exits 1 with a line on stderr. A hook that fails with a code other than 2 does not block; the harness shows the
   user its hook-failed notice (Claude Code docs, hooks reference, "Exit code output"; `docs/harness-facts.md`). The
   gauge never exits 2: an exit 2 from `UserPromptSubmit` rejects the prompt, and Python itself exits 2 when the
   script file is missing, hence the `|| exit 1`. The model does not see this notice.
3. **`status`: the health line.** Run from the role's own shell:

   ```
   <python> roleopt_gauge.py status [<first 8 of the session id>]
   ```

   It reads `CLAUDE_CODE_SESSION_ID`; where that variable is not set, it finds the session by the 8 characters
   given. It prints one line and exits 1 when unhealthy: the session and its role, the hook modes that have run and
   when, the last reading and its age, the capacity and its source (`profile` or `legacy`), the last fault. It is
   unhealthy when it finds no session, when no hook has run for the session, when no prompt hook has run (the hooks
   are not installed), when its state file cannot be read, or when a fault is unresolved. It reads the per-session state in `roleopt-state` under the config folder
   (`ROLEOPT_STATE_DIR` when set, else `CLAUDE_CONFIG_DIR`, else `~/.claude`), not a file in the repository.

Projects keep their old hook command (`2>/dev/null || true`) until `/compaction-roleopt` runs there again; it still
works, but channel 2 is silent under it.
