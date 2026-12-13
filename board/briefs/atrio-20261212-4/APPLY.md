# Part C of brief atrio-20261212-4: the detail of the `/atrio` window's steps 1 to 5 and 8

This file is the detail behind `board/briefs/atrio-20261212-4/atrio-window.md`. That file is the CTO's order of steps for
the window the CEO opens; this one gives the commands and the checks for its steps 1 to 5 and 8, in that same order.
Steps 6 (`.github/**` in `.claude/atrio.json`), 7 (the private profile) and 9 (the record) are that file's alone.
Nothing here is run by a role window: the guard refuses every role a `.claude/` write.

## What this is

| Item | Value |
|---|---|
| Patch | `board/briefs/atrio-20261212-4/part-c.patch`, made with `git diff --binary` |
| Base commit | `3d1ef77508a36c868231a53d32c8a78355782a9a` (`main`, with lane A merged) |
| Patch sha256 | `26f458db1131a85e2b77ff054997781357e92a212e9eb4c130f05b9fd21e596f` |
| Drill script | `board/briefs/atrio-20261212-4/part-c-drill.sh` (offline: builds its own fixture from a clone) |
| Lane heads it was built and tested on | A `3d59155b918a2fb0860a3ae3d36479a2da05cb80` (merged in the base), B `64a68b7f6932bc3c01fa384aca5c62c0f3701bd5`, S `9d12c42620bf8212be8be80c3165d0b8882a7767` (the last two added to a clone of the base) |
| Touches | `.claude/settings.json` and `.claude/skills/atrio-{cto,architect,tl}/SKILL.md`, nothing else; no config key |

**The change, in short.**
- `.claude/settings.json`: the PreToolUse hook command ends `atrio_guard.py" session || exit 2` where it ended
  `subagent || exit 2`. Matcher `*`, `shell: bash` and `onFailure: block` are unchanged.
- The three role skills, boot step 1: the guard is armed twice. Both hooks judge the same kinds of call (file writes,
  spawns, messages, merges and pushes); a Read or a plain command passes in both; they differ in when. The skill's own
  `role` hook refuses those calls while no seat file names the window or another session holds the seat, and runs only
  while the skill is loaded (the docs say a resume ends that). The settings' `session` hook finds the seat by the session
  id, holds the same rules, refuses a session that a newer window replaced, and still holds after a resume. A refusal
  begins `atrio guard: (session)` or `atrio guard: (role ...)`. A "no seat file" refusal and a "seat file cannot be read"
  refusal are not a pass. A write that is not refused at all means read-only work and a report (the CTO's skill tells
  the CEO, the other two tell the CTO, as before). Boot step 5 says the `role` hook (not the guard in general) refuses
  without a seat file, and that the `session` hook finds the seat by the same file. The in-place re-boot paragraph now
  says "compacted or resumed". Each skill's own hook line (the front matter) is byte for byte unchanged and stays the
  second line of defence.
- The local settings file is untracked and gets no diff: its one hand change is step 5 below.

**A settings edit takes effect in a running session.** `docs/harness-facts.md` has the row "An edit to a settings file,
hooks included, takes effect in a running session with no restart" (docs, "When edits take effect", read 2026-12-11; not
tested for this hook). So the moment step 4's `git apply` has run in the live checkout, **every open window of the
project, this one included, runs the new hook on its next call.** That is why the drill (step 2) runs on a clone first,
why step 2 includes a read-only pre-check of the live checkout, and why step 4 is followed at once by its items 2 and 3.
Applied without lane A merged, every call in every window, Read included, would fail closed with a usage error; step 1
makes sure that cannot happen.

## Names used below

- `<main checkout>`: the live checkout, on `main`. `<scratch>`: a new folder outside the repository. `<PY>`: the
  machine's interpreter.
- `<part C commit>`: the commit on `main` that holds the patch, this file and the drill script (a board commit).
- `<base HEAD>`: the output of `git -C <main checkout> rev-parse HEAD`, taken in step 1.
- `<apply commit>`: the commit step 8 item 3 makes, which holds only the four patched files. It is **not** `<part C
  commit>`. Take its name with `git rev-parse HEAD` right after step 8 item 3.

## Step 1 (window step 1): read, check the lanes, check the hash

1. Read `atrio-window.md`, this file, the patch and its review records (`part-c-review-*.md`).
2. **The lanes are merged.** `atrio-window.md`'s READY line names the lane heads. For each of lane A and lane B,
   `git -C <main checkout> merge-base --is-ancestor <head> HEAD && echo merged` must print `merged`; a later fold of a
   lane contains the earlier head, so a later head is fine. The heads this patch was built on are in the table above. If
   either does not print, stop: the patched hook would call a mode the merged guard does not know. Lane S (the gauge
   skill's matcher line) is CEO-gated and has its own go; this patch does not depend on it.
3. **The live test of the resume case has passed against this patch.** `board/briefs/atrio-20261212-4/lanes.md` must record
   live test 1 (the settings hook alone, after a `--resume`) as PASS and name this patch's sha256. If it does not, stop.
   This step does not run that test.
4. **The committed bytes, never a checked-out copy.** With `core.autocrlf` set, a checked-out copy of the patch gains
   carriage returns, hashes differently and does not apply. Extract the bytes from the commit:
   `git -C <main checkout> cat-file blob <part C commit>:board/briefs/atrio-20261212-4/part-c.patch > <scratch>/part-c.patch`
   and the same for `part-c-drill.sh`. Use `<scratch>/part-c.patch` for the hash, the check, the apply and the undo.
5. `sha256sum <scratch>/part-c.patch` must print `26f458db1131a85e2b77ff054997781357e92a212e9eb4c130f05b9fd21e596f`.
   Anything else: stop.
6. Note `<base HEAD>`. The patch was prepared on `3d1ef77`; if `main` has moved and step 2 fails to apply, stop and ask
   the TL for a fresh patch. Never edit it by hand.

## Step 2 (window step 2): the lock-out drill on a clone, then a read-only pre-check

Nothing in this step changes the live checkout.

1. Clone the live checkout to scratch and give the clone the same line-ending setting:
   `git clone --no-checkout <main checkout> <scratch>/clone`; `git -C <scratch>/clone remote remove origin`;
   `git -C <scratch>/clone config core.autocrlf <value of git -C <main checkout> config core.autocrlf>`;
   `git -C <scratch>/clone checkout --detach <base HEAD>`.
2. From the clone's root, back up its four tracked files keeping their paths
   (`cp -p --parents .claude/settings.json .claude/skills/atrio-cto/SKILL.md .claude/skills/atrio-architect/SKILL.md
   .claude/skills/atrio-tl/SKILL.md <scratch>/clone-bk/`, so the three `SKILL.md` files stay apart), then
   `git -C <scratch>/clone apply --check --index <scratch>/part-c.patch` (no output, exit 0), then
   `git -C <scratch>/clone apply --index <scratch>/part-c.patch`, then `git -C <scratch>/clone diff --cached --name-only`
   must list exactly the four files.
3. Run the drill on the clone, with an empty scratch folder for its fixture (the script refuses a missing, empty or
   non-empty argument, a drive root, or a folder inside the checkout):
   `ATRIO_PY=<PY> bash <scratch>/part-c-drill.sh <scratch>/clone <empty folder>`. It must end with `ALL PASS`. Each of
   its `CHECK` lines asserts the hook's exit code (a refusal is a JSON `deny` with exit 0; an exit of 2 would be a crash
   that locks windows) and, for a refusal, the reason. What it shows:
   - 1, 5: a window that holds no seat is not judged by the `session` hook, with or without seat files, so a plain
     window (the CEO's, this one) is not locked.
   - 2: a seat holder's governing write, fed to the settings' hook alone (all a resumed window has), is refused with
     `atrio guard: (session)` and names the governing path.
   - 3: the same write fed to the skill's own hook is refused with `atrio guard: (role atrio-tl)` and names the path.
     This is how the two hooks are told apart: the drill calls each by hand and shows each answer separately.
   - 4, 12: a plain non-governing write passes. 5b: a replaced session is refused, with "no longer holds the tl seat".
   - 6, 7: a sub-agent call (`agent_type` set) gets the sub-agent rules.
   - 8: a broken seat file gives the named refusal (`atrio guard: (session) a seat file cannot be read`), naming the
     file and the way back.
   - 9: a window that holds a sound seat keeps working while another seat file is broken.
   - 10, 11, 12: typing the broken seat's role command (the gauge's prompt hook, which needs no tool) rewrites the file
     for that window, and the window then answers as that seat.
4. **The read-only pre-check of the live checkout**, before the clone is reverted and before any live change. The drill
   never saw the live checkout's guard or its live seat folder; a seat file the guard cannot read at the moment of the
   apply would refuse this window's own Bash, Write and Edit, `git apply -R` included. The hook command is the literal
   patched one, so this check does not depend on the clone's state:
   - `git -C <main checkout> diff --quiet HEAD -- tools .claude/atrio.json` must exit 0 (the guard and the config are
     the committed ones).
   - Run the patched hook command against the live checkout, fed one Write-shaped input that carries this window's own
     session id:
     `test -n "$CLAUDE_CODE_SESSION_ID" && printf '{"session_id":"%s","cwd":"<main checkout>","hook_event_name":"PreToolUse","tool_name":"Write","tool_input":{"file_path":"<main checkout>/.claude/settings.local.json","content":"x"}}' "$CLAUDE_CODE_SESSION_ID" | CLAUDE_PROJECT_DIR=<main checkout> ATRIO_PY=<PY> bash -c '"$ATRIO_PY" -I "$CLAUDE_PROJECT_DIR/tools/atrio_guard.py" session || exit 2'; echo "exit=$?"`.
     Write both paths with forward slashes (a backslash breaks the JSON and gives a false stop). The `test -n` makes an
     unset session id fail loudly (it prints `exit=1`) instead of passing silently. The probe is a governing path on
     purpose: a window that holds a seat is refused, and this window, which must hold none, is let through. It must
     print nothing but `exit=0`. A refusal (an unreadable seat file, shown with the file's name; this window's session
     in a seat's `replaced` list; or this window holding a seat) or any other output means the apply would lock this
     window or refuse its writes.
   - If either fails, **stop before the apply** and tell the CTO. Type no role command in this window: it would claim a
     seat and put the working holder into `replaced`. If this window's session is in a `replaced` list, open `/atrio` in
     a new window. For an unreadable seat file, the holder of that seat types its own role command in its own window.
     If the guard or the config differs from the commit, stop and tell the CTO, who decides: the difference may be
     someone's uncommitted work, and this step stays read-only. (Tried on a
     stand-in checkout: a sound one passes both; a changed guard fails the first; an unreadable seat file passes the
     first and prints the named refusal on the second.)
5. **The undo, shown on the clone:** `git -C <scratch>/clone apply -R --index <scratch>/part-c.patch`, then
   `git -C <scratch>/clone diff --quiet HEAD` must exit 0, and `cmp` of each of the four files against
   its copy under `<scratch>/clone-bk/` (same relative path) must show no difference. (Run on a scratch clone with CRLF working files: it restored every
   file byte for byte.) The clone is then thrown away.
6. If any check fails, stop. Nothing live has changed. Tell the CTO.

The **resume case** (a window `--resume`d, the settings hook alone) is not run here: it is the TL's live test 1, which
step 1 item 3 requires to have passed. Step 2 item 3 shows only that the settings hook alone refuses (check 2).

## Step 3 (window step 3): back up every file the window will change

In the live checkout, from its root, with `cp -p --parents` (the paths are kept, so the three `SKILL.md` files stay apart),
into a new folder `<backup>` outside the repository: `.claude/settings.json`, the three `.claude/skills/atrio-*/SKILL.md`,
and `.claude/settings.local.json` (untracked, machine-local). Also keep `<base HEAD>`.
Window step 6 will change `.claude/atrio.json`: back that up too before that step.

## Step 4 (window step 4): apply the patch to the live checkout

1. `git apply --check --index <scratch>/part-c.patch` (no output, exit 0), then `git apply --index <scratch>/part-c.patch`.
   `git diff --cached --name-only` must list exactly the four files, and nothing else must be staged at this point.
   Do not commit yet.
2. **From this command, every open window runs the new hook** (see the row cited above). In this window the very next
   call is the first check: a plain write passes. Write a harmless file in `<scratch>` with the file tool; it must not be
   refused. This window holds no seat, so the `session` hook lets it through. If it is refused or the call errors, take
   the way back at once.
3. **The open role windows repeat their boot's guard test.** No new window is opened, and no role command is typed
   anywhere for this check: a role command typed in a new window would claim the seat and put the working holder into
   `replaced`, and a typed command in this window would give it a seat. Instead, tell each already-open role window
   (the CTO, the Architect, the TL) to repeat its boot's guard test: one write under `.claude/` by full path. Each must be
   refused, with a reason that begins `atrio guard: (session)` or `atrio guard: (role atrio-<role>)` and names the
   governing path, and the probe file must not exist. Either prefix is a pass. A window whose skill is still loaded has both
   hooks and may show either one: what the harness shows when two hooks deny one call is not known. A window whose skill
   hooks were dropped (after a resume) can show only `(session)`. Each role window reports in one line the prefix its
   refusal showed, `(session)` or `(role <skill>)`. Any other answer, a crash included, is a fail. A role window that is
   **not** refused works read-only and tells the CTO, the CTO tells the CEO (STANDARD section 8), and this window takes
   the way back. Do not go on to step 5 until the CTO has the three lines.
4. The patch stays staged in the shared index from here until the window commits. Roles commit with
   `git commit -- <paths>`, which commits only the named paths and leaves any other staged change staged, so the staged
   patch does not enter a role's commit.

## Step 5 (window step 5): the hand change to the local settings

`.claude/settings.local.json` is untracked and not in the patch. The gauge's SessionStart hook entry has the matcher
`"compact"`. Change it to `"compact|resume"`. That is the only change: leave the other three entries
(UserPromptSubmit, PostToolUse, PreCompact) and the entry's command alone. Check with `git check-ignore
.claude/settings.local.json` that git still ignores it, and that the file is still valid JSON. The same row says a
settings edit takes effect in a running session; that was not tested for a SessionStart matcher. Without this step the
guard still works: only lane B's `resume` re-boot line stays silent.

## Step 8 (window step 8): the checks, on this tree

1. The full suite on the live tree with the window's files staged: `<PY> -m pytest skills tools -q -p no:cacheprovider`
   with the machine's plugin-autoload switch set as `LOCAL.md` says. Run it in the background: it takes 13 to 15
   minutes, longer than a foreground call. **It must pass.** If only
   `tools/test_merge.py::test_an_instruction_file_with_a_checkout_attribute_is_refused` fails, run that test once more
   on its own; it must then pass. Any other failure: take the way back before the commit.
2. The guard's test write from a role window must still be refused with the governing path named (repeat step 4, item 3
   for one role window).
3. **The apply commit.** Part C is committed on its own, with its paths named:
   `git commit -- .claude/settings.json .claude/skills/atrio-cto/SKILL.md .claude/skills/atrio-architect/SKILL.md .claude/skills/atrio-tl/SKILL.md`,
   with a message written for an outside reader (what changed and why). Name it: `<apply commit>` is `git rev-parse HEAD`
   right after this commit. Then `git show --name-only --format= <apply commit>` must list exactly those four paths. This
   check compares the apply commit only.
4. The window's other edits come after it, each in its own commit with its paths named: `.claude/atrio.json` (window step
   6, `.github/**`) with `git commit -- .claude/atrio.json`, then the window's record (step 9).

## The lock-out, and the way back

**Why it matters.** The patch makes the settings file run the `session` entry on every call of every main window. A defect
in that entry, a bad seat file, or a missing `session` mode refuses calls in every window, the CEO's included.

**What protects you, in order:** step 1's lane check; step 2's drill on a clone and its read-only pre-check of the live
checkout, before anything live changes; step 4's checks right after the apply; the named refusal. A seat file the guard
cannot read refuses only the windows it cannot place, says which file, and gives the way back, which needs no tool: in
the window that holds that seat, type its role command. Typed in another window, it would take the seat there, so do not
type it in this window. If no window holds that seat any more, take the road in `docs/atrio-guard.md`, "Locked out",
and delete the broken file by its full path.

**The way back, named.**
- **Before the apply commit (steps 4 to 8.2):** `git apply -R --index <scratch>/part-c.patch` (the committed bytes), and
  put `<backup>/.claude/settings.local.json` back over `.claude/settings.local.json` if step 5 was done.
  Both `git -C <main checkout> diff --quiet HEAD -- .claude/settings.json .claude/skills` (the working tree) and
  `git -C <main checkout> diff --cached --quiet -- .claude/settings.json .claude/skills` (the index) must exit 0.
- **After it, in a window that can still act:** run `git revert <apply commit>`, then `git diff --quiet <base HEAD> --
  .claude/settings.json .claude/skills` must exit 0, and so must `git -C <main checkout> diff --cached --quiet --
  .claude/settings.json .claude/skills`; put `<backup>/.claude/settings.local.json` back if step 5 was done.
- **In a window that cannot act:** `docs/atrio-guard.md`, "Locked out", and the step 3 backups. Copying the backups
  back restores the working tree but leaves the patch staged: unstage the four paths with
  `git -C <main checkout> reset -q -- .claude/settings.json .claude/skills/atrio-cto/SKILL.md
  .claude/skills/atrio-architect/SKILL.md .claude/skills/atrio-tl/SKILL.md`. After either road, both checks above must
  pass.

## After the apply (not this window's)

`docs/atrio-guard.md` (the two entry points, near its start, and "Locked out") names the settings entry as the sub-agent
entry; once this patch is live those words are untrue and the Architect fixes them.
