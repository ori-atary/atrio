---
brief: T-12
branch: issue/T-12-r2
head: 2aa86ec3d4c0c669b78fbca22672bee801484bec
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: a34e082d3141186ce
---
**What this change does.** `tools/atrio_tasks.py` gains `queue`, `next`, `take`, `wait`, `built`, `pause` and `go`, the four open points of T-11 are closed, and the docs follow. Read: 87f62d8d..head, three commits.

**Stage 1: PASS.** It is what the ticket asks for, in the right file, and the class is right. `docs/INDEX.md` is changed though the ticket's `area` does not name it; the index line would have been out of date otherwise.

**Must fix:** none.

**Should fix**
1. `docs/tasks.md:115-131`: the list "Find, Take, Wait, End" has been re-wrapped into one block. "2. **Take.**", "3." and "4." stand in the middle of lines, the reasons for refusal run on as `;    - `, and one stands alone as a bullet. The words are true, but the page shows one item where four are meant, and this is the part a Team Lead reads. Fix: put the line breaks back. I would do this before the merge.
2. `atrio_tasks.py:750`: any header slip in any ticket stops every `take` and `next`, whatever that ticket's state. Tried: a `built` ticket with one stray header line; `take` of another, full ticket said "T-43: its header cannot be read for certain, so it may be in work". A planned draft with `made:` twice did the same to `next`. Fix: stop everybody only when `state`, `seat`, `area` or `waits` is in doubt; otherwise block that ticket alone. The docs say only "a header that cannot be read", which is narrower than what the program does.
3. `atrio_tasks.py:697` (`_owned`): three spellings of an owned file get a yes. With `tools/merge_github.py` in work at `tl`, `tl-second` could take a task with `tools/merge_github.py.` (Windows drops the last dot), `tools/MERGE_~1.PY`, or the name with an invisible U+200B at its end. All three are unlikely by hand. Fix: refuse in `_NO_PATH` a part that ends in a dot, a `~` anywhere, and invisible format characters.
4. `atrio_tasks.py:852`: `queue` says "nothing blocks it" of a task while its own top lines say "Nothing can be taken until this is mended" or "PAUSED". On the real tickets T-12 and T-6 read so. For the CEO that is a contradiction. Fix: say "ready", or name the general stop in the row.

**Nice to have**
5. The two messages about a task in work without `seat:` or `area:` say what is missing, not who adds it. One half sentence would do.
6. A ticket file named in small letters (`t-24.md`) is not read, so its files count as free. `check` is the only place that can show it.
7. Words with a leading dash (`pause "-budget"`, `--ceo "-stop"`) end in the usage text with exit 2 and write nothing. `--` before the words, or `--ceo="-stop"`, is the way; the docs could say so.
8. `docs/INDEX.md:25` still asks only how a ticket is "made, checked and shown".

**The builder's choice: a task in work without a seat or files blocks every take.** The ticket does not list it, but it follows from "refuse a file that another task owns": unknown files cannot be compared. The message names the ticket and the gap, and the docs have it. I accept it. It bites today: in the copy of the real tickets T-22 is in work without `seat:` and `area:`, so no Team Lead can take anything until the CTO adds both.

**The request, line by line**
- KR1, `queue`: met. The order equals `tasks:` of TE-1, and each reason agrees with `needs:`, `risky`, `size` and the parts of the tickets; the exception in wording is finding 4.
- KR2, `next` and `take`: met; edges in 2 and 3.
- KR3, the switch: met. `tl` without `--ceo` was refused and with it was written down; `go` by `tl` was refused. The test covers every role.
- Two `take` at one moment: met. `wait` frees the seat, a third is refused: met.
- Each refusal has a test: met for the 30 rules I took out. Windows: green here. Linux: by reading only.
- T-11's four points: met (seat at the top folder; folder in another checkout; "in no list"; unnumbered key result).
- Docs say how, and the two lists of tools are true: met; form in finding 1.
- Invariants: `new`, `check` and `show` change only where the ticket asks. No path under `not:` is touched. No contract change seen.

**My scenarios**
- Real tickets, copied: `check` no fault; `queue`, `next` and `take` as described above.
- A walk with two Team Leads and the CTO: take, wait, take again, stopped with and without `--go`, pause, `--named`, built, go. All as the ticket says.
- 30 rounds of three processes at once, on one task or on three spellings of one file: exactly one yes each time, one ticket in work.
- 120 rounds of random damage to the tickets, ten commands each: no traceback, no change on a refusal, no lock or temporary file left; 288 writes changed only `state`, `seat`, `waits`, `went` or `go` lines of the one ticket.
- Also refused: line breaks and empty words, one session in two seats, a folder of another checkout, no session. `PAUSED.md` as a folder still pauses.

**Tests.** `test_atrio_tasks.py` in two parts: "115 passed, 189 deselected" and "189 passed, 115 deselected" (304 in all). `test_docs_release_true.py`: "3 passed". 30 rules taken out one at a time: each made a test fail. An old test was changed only where a message now covers more commands, and in how its repository is set up.

**Public text:** no machine path, session id or private text in the diff or the three commit messages.

**Assumed**
- `docs/tasks.md` counts where it differs from the ticket, as the ticket says (`missed` counts as built for `needs`).

**Not checked**
- Linux and macOS in a run; the public run is the Team Lead's to read.
- A linked worktree by hand: the guard refuses me a commit, so I made none; the change's own test covers it.
- A process killed in the middle of `take`: only a lock left behind (by the tests) and a failed write.
- The full suite, and anything live in a Claude Code window.