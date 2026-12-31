---
brief: T-49
branch: issue/T-49
head: e4e5e0fb3721b4032534b9ecdbb60c6998fa718c
round: 1
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: a194c252e4d37e7b9
---
`merge.py` and `premerge.py` now tell Python to write no compiled files before they import a neighbour. A new test starts each delivered program from its own fresh copy and finds nothing left behind.

It should be there. It is what the ticket and the design ask for, in the right place and no larger than asked. No file lies outside `area`, and no old test was changed.

**Key results**
1. **No compiled files: true.**
   - I started all eleven programs without arguments, each from its own copy, outside the test. None left a `__pycache__`.
   - In a made-up project with a real remote, I used the project's own copy for `premerge.py private`, one full merge, the same merge again and a refused merge. I then called `atrio_check.py`, `atrio_tasks.py`, `atrio_asks.py`, `atrio_log.py`, `atrio_spend.py` and `record_review.py`; most of these stopped early with an error, since the project had no tickets and no transcripts. There was no `__pycache__`, and `git status` was empty.
   - The same run without the line left `.claude/atrio/tools/__pycache__/` untracked after the first command, with three compiled files in it after the merge.
2. **A test holds it: true for the eleven as they are, and only in part for later ones** (finding 1). With the line taken out, exactly the tests for `merge.py` and `premerge.py` turn red.

**Definition of done:** both copies of each of the eleven programs are the same, byte for byte.

**Findings**
1. **Should fix: `tools/test_skill_copy.py`, `test_a_program_of_the_copy_leaves_no_compiled_file`.**
   - **Mechanism:** the test starts each program without arguments, so most of them end at the usage error. An import inside a function never runs. That form is common here: `atrio_tasks.py` and `atrio_asks.py` import `atrio_guard` that way.
   - **Tried:** I gave `atrio_spend.py`, which lacks the line, an `import atrio_paths` inside `main` that runs only with arguments. All 26 tests stayed green, yet `atrio_spend.py spend` left a `__pycache__`.
   - **Effect:** `atrio_spend.py`, `atrio_meeting.py` or a program added later can bring the fault back unseen. Nothing leaks today.
   - **Smallest mend:** in the same test, also read the program's source. If it imports a name from `UNIT` at any depth, it must hold `sys.dont_write_bytecode = True`.
2. **Should fix, only if the commit is made anew anyway: the commit message.** It says "as the other programs that travel already do". `atrio_spend.py` and `atrio_meeting.py` do not have the line, as the ticket itself says. "As the other programs that import a neighbour already do" would be true.

**Tests I ran** (Windows, 2026-12-31, 09:06 to 09:08 local time)
- `tools/test_skill_copy.py`: 26 passed.
- The scan for raw git calls in `tools/test_git_env.py`: passed.
- Three tests picked by name from `tools/test_merge.py`: passed.

**Not checked**
- The whole suite, Linux and macOS. I could not see the result of GitHub's check for this head.
- `--on-github` beyond its first refusal.
- A search with a real private list: the made-up project had none.
- `merge_github.py` started by itself. It is not delivered to projects.