---
brief: T-45
branch: issue/T-45
head: eec58415c5c591f8a033a57fcefab921dd2ab5af
round: 2
stage: 2
verdict: FAIL
must_fix: [1]
ceo_only: []
reader: a5e29e3ea9d7d6369
---

**What it does.** `atrio_asks.py reopen CEO-<n> --from <file>` opens a closed ask again at the next `rev`, with the fixed words "brought back:", the reason and the old end under "Changes". `check`, `take` and `close answered` now name an ask that was opened by hand at its old `rev`. The log keeps the line of an answer whose ask came back.

**Should it be there:** yes. It is point 1 of the directive and rightly called risky. All seven files lie in the ticket's `area`, none under `not`. The log files joined the `area` on `main` after the task was taken; the key results and the definition of done did not change.

## Key results

1. **True.** In a made-up project I ran answered, back, answered anew, back, withdrawn, back.
   - Each time: `state: open`, no `closed:`, `rev` one higher, the answer word for word (blank lines, a BOM and CRLF included).
   - The sentence that his decision stands is printed after an answer.
   - The one real closed ask on `main`, run through `_open_text` in memory only, comes out in the form with its answer intact.
2. **True.** By hand at the old `rev`: `atrio_asks.py check` fails and names it, `atrio_check.py --board` shows it as STALE, and `take` and `close answered` refuse. Once that state is committed nobody sees it, as the design and the docs say.
3. **True as far as it can be seen here.** The file and the program carry everything, and `docs/atrio-check.md` names the fixed words. The panel itself was not tried.

Proof lines 1 to 5 hold. An old-revision message is refused with "the ask is at r2 and the answer is for r1: - r2 (...): brought back: ...". A private ask shows only `brought back: Private.`; the reason and the end go to the private file.

## Findings

**1. Must fix: a new refusal has no test, and it is all that stands before a traceback.**
- **Where:** `tools/atrio_asks.py:1070-1072`, "cannot be opened as it stands".
- **Input:** a closed ask with no `closed:`, no Answer part, no `rev`, or `rev: x`.
- **What happens:** with those three lines taken out, all of `tools/test_atrio_asks.py` and `tools/test_atrio_log.py` stay green, and each of the four inputs ends in a traceback instead of a refusal.
- **Same gap, second place:** `close ... answered` on an ask opened by hand (`:1111-1113`). With its reason put back to the old text, no test turns red, though the docs name this refusal.
- **Rule not met:** `docs/trust.md` part 1, "Each refusal has two tests", and section 6, "Risky new logic has a test that fails when it breaks".
- **Smallest mend:** one parametrized test over the four inputs (exit 1, the words, file unchanged), and one line in the by-hand test that runs `close CEO-1 answered` and looks for `aa.BACK`.

**2. Should fix: an answer can drop out of the log although the program says it stands.**
- **Input:** an answered ask with `closed: 2026-12-26`, a day without the time. `check` accepts it, since a closed ask is judged by its end alone.
- **What happens:** `reopen` writes "It had ended: answered, 2026-12-26." and prints that his decision stands. `_HAD_ANSWER` (`:67`) wants the time, `decided()` gives None, and `atrio_log.py write` removes the line.
- **Why not must:** no command writes such a `closed:`, and the answer stays in the file.
- **Smallest mend:** in the refusal of finding 1, also refuse a `closed:` that is not a time.
- **Same root:** if the lines under the bullet are re-indented by hand (tab or four spaces), the log loses the answer and `check` says nothing.

**3. Should fix: the template check was opened wider than the task needs.**
- **Where:** `:324-325` takes every line that begins with two spaces and `> ` out of every part.
- **Input:** `  > <what is at stake>` in "Why it matters" or "For exactly". On `main` it is a fault; at this head it passes.
- **Why not must:** the skeleton writes no such line.
- **Smallest mend:** take those lines out of "Changes" only.

**4. Should fix: the way out in `BACK` leads around the fixed words.**
- **Where:** `:63` says "raise rev".
- **What happens:** whoever follows it writes a hand-made line such as "- r2 (...): back.", and `check` passes; the builder's own test does exactly this. A reader then cannot tell "back" from "changed". `reopen` no longer helps, because the file is open.
- **Smallest mend:** have the message and the docs bullet say to put the file back as committed and run `reopen`.

**5. Should fix: the program and the log disagree on whether an answer still counts.**
- **Input:** answered, back, withdrawn, back.
- **What happens:** `reopen` does not print that his decision stands (`:1097` looks at the last state only), while the log writes "Answered ..., open again: Choice: A".
- **Smallest mend:** print the sentence when `Ask(new, n).decided()` gives an answer.

**Old tests:** one changed, `test_there_are_the_five_commands_and_no_others`, now "six" with `reopen`. The ticket asks for the command. None was removed or switched off.

**A line for `docs/trust.md`, part 1 (no finding):** "A form that another program reads is read back in a test: what the writer wrote, the reader reads. *`test_the_log_reads_what_the_program_writes_when_it_brings_an_ask_back`.*"

## What I ran

- **The three test files at the head:** 484 passed.
- **The change taken away** (the four program files as on the merge base, the head's tests): 31 new tests red.
- **Three small mutations of the new code:** all survived (finding 1). The one red test in that run was a templates folder I had not copied.
- **My own probes in made-up projects:**
  - 14 faulty closed files: 12 refused with the file unchanged, 2 written correctly.
  - 9 odd reasons, among them a heading, a forged bullet and a line separator: none broke the form.
  - Refused flags and files: the reason inside the project, a missing file, another ask's ID, both flags, a worktree, an unreadable seat, an unreadable private file.
  - 7 hand-made "Changes" forms, read through the log.
- **The real records on `main`,** read with the old and the new program without git: 251 entries, identical.
- **Copies:** `skills/atrio/tools/` equals `tools/`. No non-ASCII, name or machine path in the added lines or the four commit messages.

## What I did not check

- Linux and macOS, and the whole suite: only the three files, by the machine's rule.
- The panel, and the status program of T-17. That program reads the bullet as "changed on"; that is its own matter.
- A real CTO seat, and two processes truly at once: read, not run.
- The real records through git. The guard refused a commit in my scratch copy, so I compared without git. Before that refusal, my probe script had made commits inside its made-up projects through the tools' own git helper, as the tests do; none after.
- The first reader's findings. I saw only the subject line of one commit on `main`, which says they were mended and the area widened.