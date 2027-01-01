# Seat files

The context gauge (`skills/compaction-roleopt/roleopt_gauge.py`) writes one seat file per role seat. A seat file
names the session that holds the seat; a named TL seat (`tl-<name>`, below) has a file of its own. The design record is
`docs/consults/ceo-trio-20261211-1-3.md` §1 to §4.

## Format

`.claude/atrio/seats/<seat>.json`, with `<seat>` one of `cto`, `architect`, `tl`:

```json
{"role": "tl", "skill": "atrio-tl", "session_id": "<id>", "generation": 1, "claimed_at": "2026-12-11T09:30:00Z"}
```

`skill` is the role key from `roleopt.json`. `claimed_at` is when this holder took the seat.

## How the guard reads them

Since `6a95529` (2026-12-13) the guard has one reader for seat files, used by both of its entries that need
a seat (`docs/atrio-guard.md`, "The entry points"). The contract's record is
`docs/consults/atrio-20261212-4-tl-2.md`, section 2.

- **Which files.** `<seat>.json` in the seats folder, where `<seat>` is `cto`, `architect`, `tl`, or `tl-<name>`
  with the name a lower-case letter and up to 15 more lower-case letters or digits. Every other name there (a lock
  file, a temp file, `.gitignore`) is ignored. The gauge writes a `tl-<name>` file only where the
  project's config switches named TL seats on ("When the gauge writes it").
- **Which fields.** Two: `session_id`, the holder, and `replaced`, a list of session ids the holder replaced, where
  a missing list means none. The gauge writes both since `ddb624b` (2026-12-13).
- **A file it cannot read** is one that is not JSON, not an object, without a `session_id` string, or with a
  `replaced` that is not a list of strings. A file held open by a claim is read again, five times.
- **The lookup, in this order,** for the settings file's `session` entry:
  1. no seat file at all: the window holds no seat, and its call passes;
  2. the session is the holder in one readable file: that seat's rules apply. In two files: refused, both named;
  3. otherwise, if any seat file cannot be read: refused, with the file, the reason and the way back named;
  4. otherwise, if the session is in a `replaced` list: refused as a window that no longer holds the seat;
  5. otherwise the call passes: not a role window.
- **The skill's entry** (`role <skill>`) asks the same reader whether the session holds a seat of the role's kind,
  and refuses with the reasons it always gave: no seat file, unreadable, invalid, locked, no longer the holder.

The `session` entry is armed in this repository since 2026-12-13 (`11704aa`). Step 2 has been seen in its three
role windows; steps 3 and 4 in tests and in a scratch clone's live runs; no other project runs the entry.

## When the gauge writes it

In `prompt` mode, when the first word of the typed prompt is exactly `/<role key>` of the project's `roleopt.json`
and the part of the key after its last `-` is `cto`, `architect` or `tl`. Examples: `atrio-tl` gives `tl`;
`atrio-tl-oldtonew` gives no seat; `x-lead` gives no seat. Sub-agent hooks never claim.

- Same session again: nothing is written; the file stays byte for byte.
- A different session: the generation goes up by one.
- A missing or unreadable file (or one without a valid `session_id` and `generation`): replaced, generation 1.

**Since `ddb624b` (2026-12-13)** the claim also does this:
- **It keeps the sessions it replaced.** The file gains `replaced`: session ids, newest first, no duplicates, never
  the holder, at most 16. A new holder puts the old one at the front and leaves the list if it was in it.
- **It never forgets a session the guard could read.** Over a file that is invalid to the gauge but still names
  a holder, the old holder and the old list's string items are carried into `replaced`; only the generation
  starts again at 1.
- **The holder's own command repairs its file** when `replaced` is malformed: the holder and the generation stay,
  the string items stay, and `claimed_at` is then the time of the repair, not of the claim. This is the way back
  the guard's refusal names.
- **One window holds one seat.** A session that is the holder in another seat file claims nothing and is told
  which seat it holds. A seat file that cannot be read is skipped in that check, so a broken file never blocks
  the claim that repairs another.
- **Named TL seats are off until a project's config switches them on.** With `"named": true` on the TL's entry in
  `roleopt.json`, `/<p>-tl <name>` claims the seat `tl-<name>`; a bad name, or more than one word, claims nothing
  and says why; a bare TL command in a window that holds a named seat is that seat, and in a window that holds
  no seat it claims the plain seat `tl`. Without the key the name is ignored, and the command claims the plain seat.
  `roleopt.json` is a governing file, so only a window the CEO opens sets the key: since v2.8 `/atrio` does it, with the
  two `{seat}` paths below, when the CEO asks for a second Team Lead (`skills/atrio/SKILL.md`, section 7). This repository's config sets the key
  and both paths since `c885737d` (2026-12-25), for `/atrio-tl second` and later `/atrio-tl third`; the first
  two windows with such a name took their seats here on 2027-01-01. Since `7f109de` (2026-12-22) the gauge fills `{seat}` in a role's `state_file` with the window's seat, so
  that each named seat can have its own state file (`docs/gauge-failures.md`, "The gates"), and its "type it again"
  lines name a named seat's own command. The guard fills `{seat}` in a role's `write_allowlist` patterns in
  `.claude/atrio.json` with the calling seat's name. No signing run has seen a named seat.

`<python> roleopt_gauge.py seats`, from a role's own shell, prints the seat this session holds and each seat
file's holder, generation and time.

The gauge's line after a compaction now names the seat the window holds, and the gauge has the same line for a
resumed session. That line is heard only where the SessionStart hook's matcher admits a resume. The skill
prescribes `compact|resume` since `3fd4af7` (2026-12-13, `skills/compaction-roleopt/SKILL.md`); a project set up
before that keeps `compact` in its untracked local settings until a window the CEO opens changes it. This
repository's own says `compact|resume` (read on 2026-12-22).

`/clear` gives a window a new session id, so its next role command raises the generation. Seat files are per
checkout. A role command typed anywhere (a headless run too) takes the seat there.

Only a prompt claims. When the model invokes the role skill itself, as in the re-boot after a compaction, no prompt
is submitted and nothing is written: the seat file must already name that session. So a window gets its seat from
the role command being typed in it at least once after the gauge with this feature is installed.

## Lock

The claim runs before, and independently of, the gauge's per-session state lock, so a busy reading never skips it.
It holds an OS lock on the persistent `<seat>.lock` (`msvcrt.locking` with `LK_NBLCK` on Windows, `fcntl.flock`
elsewhere), asking without waiting in a loop of about 2 seconds. The read of the current file and the `os.replace`
of a temp file both happen inside the lock. A replace refused with `PermissionError` (a reader has the file open)
is retried 20 times at 50 ms, then the claim fails. The lock file is never deleted.

A failed claim never blocks the prompt: the hook exits 0 and adds one line of context saying the claim failed, why,
and to type the role command again.

## Other projects

When the seats folder is made, the gauge writes `.claude/atrio/seats/.gitignore` holding `*` unless one exists, so
the folder ignores itself (seat files, lock files, leftover temp files) in any project.

## Retire

`handed-off --retire` leaves the seat file. The retired session stays the named holder until the next claim raises
the generation. There is no vacant state.

## Limits

- The `fcntl.flock` branch has run only inside the seat tests, which carry no platform skip: in WSL on 2026-12-11
  (`docs/status-record.md`, "What ran in WSL"), and in the public check on Ubuntu since 2026-12-20 and on macOS since
  2026-12-21. One live claim was seen on Linux: a headless session took the `tl` seat in WSL on 2026-12-22
  (`board/reviews/signing-v2.7.2-linux-20261222.md`, mark 1). No two sessions have competed for a seat there, and no
  session has claimed one on macOS.
- After a corrupted file is repaired, a `seat/<role>/<generation>` id can repeat.
- The gauge's own per-session `Lock` is unchanged; it still has its dead-lock takeover.
- A fault at import makes the gauge exit 1, and with a hook command that ends in `|| exit 1` the harness shows its
  hook-failed notice; with the older `2>/dev/null || true` command it is silent. A fault the gauge catches is said
  in the window once. See `docs/gauge-failures.md`.
