---
brief: T-11
branch: issue/T-11
head: dcdfdadea484c829845fd3142a285d0db24f0dcc
stage: 2
verdict: FAIL
must_fix: [1, 2, 3]
ceo_only: []
reader: a7f207e2263500fe6
---
**What this change does.** It adds `tools/atrio_tasks.py` (`new`, `check`, `show`), its tests, one docs page and two index lines. **Stage 1: pass.** It is wanted, in the right place, within scope, and "normal" is the right class.

**Must fix**
1. **A used number is given again after the folder moves** (`tools/atrio_tasks.py:609`). The history is read only under the folder's present path. I committed T-5 and T-6 in `board/briefs/tasks`, deleted T-6 and committed, moved the folder to `board/tasks` and committed. `new task` then wrote T-6 again. The planned move is this case. No number is lost today: every number in the old folder's history still stands in its files. `docs/tasks.md` ("The number is one higher than...") does not name the limit. Fix: read the old path's history too, or keep the highest number in a file; add a test. Skipping it: one number can mean two tasks.
2. **`check` passes an epic without an approval** (`:261`, `:309-311`). With `approved: []`, `[ ]`, `[,]` or `[<the decision file>]` and an objective nobody approved, it names no fault for the epic. The word-for-word check is skipped too; the comment "named as missing already" is untrue here. Fix: judge the list's entries at `:261`; add a test. Skipping it: an unapproved epic looks approved.
3. **`new --in` can leave half a result** (`:759-764`). With the epic's file read-only on Windows, it exits 1 with only "a file could not be read or written". T-2.md is written but not in the epic's `tasks:`, and a second run makes T-3. Fix: take the new ticket back, or say exactly what was written and what to add; add a test. Skipping it: stray tickets after a failure. A `.asks-*.tmp` file also stays behind, from the older helper `atrio_asks._write`.

**Should fix**
- Two overlapping runs can give one number twice (`:749`, named only in a code comment). I forced the overlap: `single/T-2.md` and `TE-1/T-2.md` were both written. `check` names it afterwards. 24 unforced parallel runs gave no double. Not a must-fix, since one seat makes tickets. Fix: a lock, or a line in the docs.
- `check` is silent when a live task needs a dropped one (`show` says "WAITS FOR T-2 (dropped)" for ever), when a task needs its own epic, and when an epic is "achieved" while a task is planned.
- Control characters go through: `new` takes a title with ESC or NUL, and `show` prints ESC raw to the terminal (`:728`, `:463`). Fix: refuse them in `new`, escape them in `show`.
- A Definition of done of only `- [ ]`, or an objective of only `-`, counts as filled (`:149`).

**Nice to have**
- False faults: a line that is only `<https://...>` counts as a gap; a numbered list inside a key result is counted as key results.
- `T-2.MD` is silently not read. The text `T-999999999` in a ticket makes the next number one that `check` rejects.
- A title with ` | ` looks like two columns in `show`.
- No test fails when `-m` is taken out of the `git log` call.
- By reading: on macOS, `--folder` in another letter case may find no history.

**The ticket, line by line**
- Key result 1, a number never used before: **not met** (1). Met after a drop, a move inside the folder, a committed deletion, a number only listed, another branch, and a merge commit. Refused in a shallow clone, without history, and when git cannot start. A ticket deleted before any commit and listed nowhere is forgotten; the docs say so, the ticket does not allow it: the CTO should accept that on record.
- Key result 2, `check`: **not met** (2). On a copy of the real tickets: "18 tickets, no fault", one true note, nothing false seen.
- Key result 3, `show TE-1`: met. It shows 1 of 21 done, 4 in work, 11 planned in order, 5 without a ticket, size 34, the risky ones, and what waits for what. "Done" includes "built", which it does not explain.
- Each refusal has a test: met for the nine rules I took out one at a time; each made a test fail. Linux not run.
- Standard library only, commits nothing, sends nothing: met, by reading.
- Docs: one page, and the index names it; two statements are untrue until 1 and 2 are fixed.
- `new` overwrites nothing, keeps line ends and the byte-order mark, and refuses the other seats: met. A window with no seat may write while no CTO seat file exists; a test expects this.
- Out of scope respected; no private path in the changed files or commit messages.

**My scenarios,** all in scratch repositories: the folder move after a deletion; needs and state contradictions; nine odd titles; six broken ticket files (no traceback; a folder named `T-1.md` is passed over in silence); approval forms; a read-only epic; parallel and forced overlapping runs; a number only in a merge commit.
**Tests, on Windows:** `test_atrio_tasks.py` 119 passed; `test_known_skips.py` 2 passed.

**Assumed:** the move to `board/tasks` is made as one ordinary commit.
**Not checked:** Linux and macOS runs; the full suite; the public run; a git call that times out; most single refusals beyond the nine; speed on a long history. `docs/adopting.md` and `docs/architecture.md` were left out as told.

**The ticket as a contract.** Easier: numbered key results, exact commands and a proof section gave me my scenarios directly. Harder: "never used before" does not say whether uncommitted deletions or two runs at once count, and "each contradiction" is wider than the list under the commands. The coming folder move stands under "Today", not in a key result, so its effect on the numbers was easy to miss.