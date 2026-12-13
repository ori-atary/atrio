# Instructions for the CEO's `/atrio` window: switch the settings-file role guard on (brief atrio-20261212-4)

Written by the CTO for the window the CEO opens in this repository. The CEO types `/atrio`, then pastes the one line
the CTO gives, which names this file. This window reads this file and acts on it; the CEO approves inside the window.

**Status of this file:** READY (2026-12-13 04:52, the CTO).

- **READY:** 2026-12-13 04:52. On `main`: lanes A2/B2 (93e2413) and brief `atrio-20261213-3` (1591403) have merged; live tests 1
  and 2 PASS against the patch's bytes (`lanes.md`).
- **The three files,** committed at `1313c31` in this folder. Extract each only with
  `git cat-file blob 1313c31:board/briefs/atrio-20261212-4/<file>` (a checked-out copy has CRLF line endings), and
  check its sha256 (the CTO checked all three on 2026-12-13):
  - `part-c.patch` `26f458db1131a85e2b77ff054997781357e92a212e9eb4c130f05b9fd21e596f`
  - `APPLY.md` `66713f523e731a99cea899c82f30ab8e665650799f02d393954890735528c300`
  - `part-c-drill.sh` `97893934c6ddfecc5a8ce5b4b89a7310d6c0140170faec7d7bf9ae1847c6218a`
- **On `main`:** lanes A (6a95529), B (ddb624b) and S (3fd4af7).

## What the CEO decided, and why this window exists
- `board/decisions/2026-12-12-revision-decisions-and-guard.md`, decision 1: the role guard moves into the project's
  settings file, so neither a compaction nor a `--resume` can drop it (backlog item 33; run B5c showed the resume
  drops the skill's guard). The code is merged by the TL; switching it on changes governing files, which only a
  window the CEO opens may do.
- `board/decisions/2026-12-13-ci-standard-copy-credential-and-percent.md`, decision 1: `.github/**` becomes CEO-gated.
- `board/decisions/2026-12-13-tokens-in-every-project.md` and `-launch-2027-and-platforms.md`: facts for the private
  installation profile.

## The steps, in order
1. **Read** this file, the three files above (extracted as said), and part C's four reviews in this folder. Check
   each file's sha256 against the list above; stop if any differs.
2. **The lock-out drill first, before anything is applied** (a settings edit takes effect in running sessions):
   follow the patch's own `APPLY.md` (`board/briefs/atrio-20261212-4/`), whose drill steps follow this order; the road
   back is `docs/atrio-guard.md`, "Locked out". In a fixture outside this project, with no live seat claimed: a
   session that holds no seat is let through, and an unreadable seat file gives the named refusal, not a crash. The
   proof that a role window's governing write is refused after a `--resume` needs a live session: it is the TL's live
   test 1 against a patched fixture, run before this file is marked READY; read its record in
   `board/briefs/atrio-20261212-4/lanes.md` and stop if it is not PASS. If any check fails, stop and tell the CTO.
3. **Back up** every file the window will change. **Before step 4, tell the TL window to hold every merge run and
   wait for its "held":** no merge may run while the patch is staged or applied but not yet committed (the review of
   round 4, Should 3). Tell it again when step 8 has passed, so merges resume. Lanes A2/B2 and brief
   `atrio-20261213-3` have merged before this window opens, so the guard the drill judged is the one that runs.
4. **Apply the patch** (`git apply --check`, then apply, as `APPLY.md` says): `.claude/settings.json`'s
   settings-hook entry and the role skills' boot words, as reviewed. No other edit to those files. `APPLY.md`'s file
   check compares the patch's own commit only.
5. **The local settings file** (`.claude/settings.local.json`, untracked): the gauge's SessionStart hook matches
   `resume` as well as `compact` (ruling `-4/cto/3`). Nothing else in it changes.
6. **The config** (`.claude/atrio.json`), as its own commit after the patch's: add `.github/**` to the CEO-gated
   list. It is outside the patch, so `APPLY.md`'s file check does not cover it; run the path tests after it.
7. **The private installation profile** (outside the repository; never copied into it):
   - the owner facts: every estimate, grant and report to the CEO in tokens, central and buffered, never in dollars;
   - the machine facts: transcript retention is raised to 1000 days in the user settings, and the before-baseline of
     an adopting project depends on it;
   - the VS Code panel recipe, if the Architect has reported item 12's three rows seen (ask the CTO).
8. **Check:** stage the window's own files and run the suite (`PROFILE.md`, "Tests") on this tree; the guard's
   test write from a role window must still be refused with the governing path named. The record says which entry
   answered (most likely the skill's, `(role ...)`, since it answers first in a live window) and never claims the
   settings entry was seen answering live here: that proof is live test 1b in `lanes.md`, against this patch.
9. **Write the window's record** (`.claude/atrio_record_<date>.md`, per `skills/atrio/SKILL.md`), commit it, and tell
   the CTO window its path in one line.

## Not in this window
- The guard's allowance for the TL's `claude plugin validate`: it is guard code, built and reviewed in the plugin's
  brief (backlog item 49).
- The `resume` line in `skills/compaction-roleopt/SKILL.md`: lane S, merged on the CEO's go at its head.
- Anything else. A new idea goes to the CTO as a finding.
