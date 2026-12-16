---
brief: atrio-20261215-1
branch: issue/atrio-20261215-1-guardforms-r2
head: 5d3d2dad4ccd4d86c9c381a366525eda3a456e82
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261215-1-guardforms-r2 at 5d3d2dad

A delta review, from 0edcea7d (`issue-atrio-20261215-1-guardforms-r2-0edcea7d.md`), on ruling `atrio-20261215-1/cto/3`.
Recorded by the TL from the reviewer's own result. Its words are unchanged; only three headings and the verdict line are set in the review form.

- **Brief:** `atrio-20261215-1`, lane G2. Class: high-assurance.
- **Head read:** `5d3d2dad4ccd4d86c9c381a366525eda3a456e82`, one commit after `0edcea7d57a753fcf9601f22c6e23d2cdcab6db5`.
  The branch and its remote both stand at this head.
- **Reviewer:** a fresh `atrio-reviewer` on Fable (the worker is Opus), with independent evidence.
- **Verdict: PASS-WITH-MINORS.** No Must fix. Three Should fix, one Nice to have.

**What this change does.**
One commit, three files: `tools/atrio_guard.py`, its copy `skills/atrio/tools/atrio_guard.py` (the same blob,
`29815b45`), and `tools/test_atrio_guard_forms.py` (21 new tests). It folds the 0edcea7d review:
- **The block's end.** In PowerShell, a command's arguments now end at a bare `}`, so `try { & "<i>" } catch { }` is
  read as the interpreter with no program and refused.
- **The expandable here-string.** The `$( )` inside a `@"` here-string are kept and read as commands. A `@'` body
  stays text.
- **The empty here-string.** A here-string's body may be empty and ends at the first closer at the start of a line.
- **Tests** for the eight branches that review found untested.

**Stage 1:** pass. It serves the brief's outcome, sits in the guard, extends the code that was there, adds no
dependency and touches no governing or CEO-gated path. The class is right.

## Are the folds real
| 0edcea7d finding | At 5d3d2dad |
|---|---|
| Should-fix 1, `}` read as the script word | Fixed for a brace that stands alone. **Not fixed for a brace glued to a word** (Should fix 1 below). |
| Should-fix 2, `$( )` in a `@"` here-string runs | Fixed: 12 of 12 of my forms refused, 9 of 9 literal ones pass. |
| Should-fix 4, eight untested branches | Fixed: a mutation of each of the eight is killed by its own test line. |
| Nice-to-have 1, the empty here-string | Fixed: 6 of 6 refused, 4 of 4 near-misses pass. |
| Should-fix 3 and Nice-to-have 2 | Not claimed. Should-fix 3 is backlog item 83. I found no backlog entry for Nice-to-have 2. |

Nothing that was refused at 0edcea7d passes at 5d3d2dad, over 81,292 compared decisions. Bash is unchanged.

## Must fix
None.

## Should fix
1. **`tools/atrio_guard.py:1213`-`:1215`: the brace rule holds only for a brace with spaces around it.**
   - **Input and wrong result:** each of these passes, and real PowerShell runs each with the block ended at the
     brace (checked in Windows PowerShell 5.1 with a harmless stand-in):
     `try { & "<i>"} catch {}`, `if ($a) { if ($b) { & "<i>" }}`, `try { & "<i>" }catch{ }`,
     `try { & "<i>" -I} catch { }`, `try { & "<i>" -} catch {}`, `if ($a) { & $env:DESK_PY}`,
     `{ & "<i>" }.Invoke()`.
     The launcher has the same gap, as the 0edcea7d review's Nice-to-have 2 said: `if ($a) {python x.py}`,
     `Get-ChildItem *.py | % {python $_}`, `try { python} catch {}`.
   - **Size:** of 56 forbidden commands in four glued-brace shapes, 25 are refused and 31 pass. The count is the
     same at 0edcea7d, so this is no regression. The same commands with spaced braces: 308 of 308 refused.
   - **Mechanism:** the parser splits words on spaces, so `}}`, `}catch{`, `-I}` and `"<i>"}` are one word each. Line
     1214 looks for a word that is exactly `}`.
   - **Smallest fix:** in `_form_commands`, for PowerShell only, put a space on each side of every `{` and `}` that
     is outside quotes and is not part of `${name}`, before the text is parsed. One pass serves both readers. Add
     the lines above as tests.
   - **Cost of skipping:** a launcher, or the interpreter with `-` or with no program, written in a one-line block
     with a brace glued to it, still runs. That is the hang and the full disk the brief exists to stop, in that
     spelling only. If it is not folded, file one backlog item for both halves, since Nice-to-have 2 is not filed.
2. **`tools/test_atrio_guard_forms.py:543`-`:548`: three behaviours of the new here-string code have no test.**
   Each mutation below leaves all 480 tests green. Each line is decided rightly by the head and wrongly by the
   mutant (run by me):
   - the scan made quote-aware (`_subexpressions` swapped for `_substitutions`), `tools/atrio_guard.py:1118`:
     `$t = @"` / `say "hi, it's $(python x.py)` / `"@` must be refused;
   - only the first `$( )` kept, `:1132`: `$v = @"` / `$(git status) and $(python x.py)` / `"@` must be refused;
   - a nested `$( )` not read, `:1189`: `$t = @"` / `outer $( "x $(python y.py)" ) end` / `"@` must be refused.
   - **Smallest fix:** add the three lines to the parameter list at `:543`.
   - **Cost of skipping:** a later edit can undo any of the three and no test fails. Each lets a launcher inside an
     expandable here-string run.
3. **`tools/atrio_guard.py:1214` and `:1118`: the delta adds false refusals of the kind backlog item 83 holds.**
   - **Input and wrong result:** these pass at 0edcea7d and are refused at the head as "the interpreter with no
     program", though nothing is run:
     `if ($a) { $env:DESK_PY }`, `$p = if ($a) { $env:DESK_PY } else { $env:PY }`, `if ($a) { 'x'; $env:DESK_PY }`,
     and in an expandable here-string `Using $($env:DESK_PY) here` and `$( 'python' )`.
     The same two in an ordinary string are refused at 0edcea7d already. `& "<i>" "}"` is refused too.
   - **Smallest fix:** none in this lane. Add these shapes to item 83; its fix (in PowerShell a quoted word or a
     variable is a program word only after `&`) removes them.
   - **Cost of skipping:** a rare honest line is refused with a clear reason, and the agent rewrites it. None of my
     264 ordinary near-misses in spaced blocks and here-strings is refused.

## Nice to have
1. **`tools/atrio_guard.py:1106`:** no test holds the `[ \t]*` after a here-string's opener (older than this delta).
   With it removed, all tests pass, and `$a = @'  ` / `it's` / `'@` / `python x.py` passes instead of being refused.
   One test line. Cost of skipping: an opener followed by a space could stop being read, unnoticed.

## Evidence
All of it is mine, built from the brief and the three folds, with a temporary profile in the shape of the lane's
draft line (the three launchers; a placeholder interpreter path and six variables with `"script": "-"`). In these
runs the guard read that temporary profile, never the real one.

- **The hook, run as `.claude/settings.json` runs it** (`<interpreter> -I tools/atrio_guard.py session`, the hook
  JSON on stdin, one process per case): 130 cases, 0 not as expected. 28 of the 68 forbidden ones pass at 0edcea7d.
  ```
  ok   fold1/block-end        refuse PowerShell REFUSED-form/no-program "try { & \"C:\\Tools\\Py314\\python.exe\" } catch { }"  [base: pass]
  ok   fold1/block-near-miss  pass   PowerShell pass                   "try { & \"C:\\Tools\\Py314\\python.exe\" -c \"print('}')\" } catch { }"  [base: pass]
  ok   fold1/bash-brace       pass   Bash       pass                   "\"C:\\Tools\\Py314\\python.exe\" }"  [base: pass]
  ok   fold2/expandable       refuse PowerShell REFUSED-form/launcher  "$v = @\"\nVersion: $(python --version)\n\"@"  [base: pass]
  ok   fold2/literal          pass   PowerShell pass                   "$t = @\"\nNot run: `$(python x.py); it's escaped\n\"@"  [base: pass]
  ok   fold3/empty            refuse PowerShell REFUSED-form/launcher  "$a = @'\n'@\npython x.py\n$b = @'\ntext\n'@"  [base: pass]
  ok   fold3/empty-near-miss  pass   PowerShell pass                   "$a = @'\n'@\n$b = @'\npython x.py\n'@"  [base: pass]
  brief/launchers          expect refuse 12 of 12 as expected
  brief/stdin              expect refuse 15 of 15 as expected
  brief/near-miss          expect pass   30 of 30 as expected
  fold1/block-end          expect refuse 14 of 14 as expected
  fold1/block-near-miss    expect pass   11 of 11 as expected
  fold2/expandable         expect refuse 12 of 12 as expected
  fold2/literal            expect pass   9 of 9 as expected
  fold3/empty              expect refuse 6 of 6 as expected
  fold3/empty-near-miss    expect pass   4 of 4 as expected
  TOTAL 130 cases, 0 not as expected
  ```
- **Every caller,** the same 130 cases through the hook:
  ```
  session, worker sub-agent          forbidden:  68 of  68 refused by the forms rule, 0 by another rule, 0 passed | near-misses:  62 of  62 passed, 0 refused by the forms rule, 0 by another rule | crashes 0
  subagent, worker sub-agent         forbidden:  68 of  68 refused by the forms rule, 0 by another rule, 0 passed | near-misses:  62 of  62 passed, 0 refused by the forms rule, 0 by another rule | crashes 0
  session, reviewer sub-agent        forbidden:  68 of  68 refused by the forms rule, 0 by another rule, 0 passed | near-misses:  54 of  62 passed, 0 refused by the forms rule, 8 by another rule | crashes 0
  session, unnamed sub-agent type    forbidden:  68 of  68 refused by the forms rule, 0 by another rule, 0 passed | near-misses:  62 of  62 passed, 0 refused by the forms rule, 0 by another rule | crashes 0
  role atrio-tl, the TL's window     forbidden:  68 of  68 refused by the forms rule, 0 by another rule, 0 passed | near-misses:  62 of  62 passed, 0 refused by the forms rule, 0 by another rule | crashes 0
  session, the TL's window (seat)    forbidden:  68 of  68 refused by the forms rule, 0 by another rule, 0 passed | near-misses:  62 of  62 passed, 0 refused by the forms rule, 0 by another rule | crashes 0
  session, a window with no seat     forbidden:   0 of  68 refused by the forms rule, 0 by another rule, 68 passed | near-misses:  62 of  62 passed, 0 refused by the forms rule, 0 by another rule | crashes 0
  worker, profile without the key    forbidden:   0 of  68 refused by the forms rule, 0 by another rule, 68 passed | near-misses:  62 of  62 passed, 0 refused by the forms rule, 0 by another rule | crashes 0
  ```
  The reviewer's 8 are `git commit` lines its own rule refuses. A window with no seat is refused nothing, as at
  the earlier heads; it is outside this delta.
- **An oracle corpus:** 26 PowerShell and 17 Bash commands, each in every context (35 and 11). The expectation is
  the requirement: refuse exactly when the shell runs the command and the command is a forbidden form.
  ```
  PowerShell:run expect refuse          308 cases; as the oracle says: head  308, base  170
  PowerShell:run expect pass            264 cases; as the oracle says: head  264, base  264
  PowerShell:text expect pass           234 cases; as the oracle says: head  234, base  234
  PowerShell:glued expect refuse         56 cases; as the oracle says: head   25, base   25
  PowerShell:glued expect pass           48 cases; as the oracle says: head   47, base   47
  Bash:run expect refuse                 72 cases; as the oracle says: head   72, base   72
  Bash:run expect pass                   81 cases; as the oracle says: head   81, base   81
  Bash:text expect pass                  34 cases; as the oracle says: head   34, base   34
  base -> head: {'pass->refuse': 138, 'refuse->pass': 0, 'same': 959}
  ```
- **Random texts, 0edcea7d against 5d3d2dad** (40,000 texts, both tools; no Bash decision differs):
  ```
  {'same': 79855, 'pass->refuse': 145, 'refuse->pass': 0, 'odd': 0}
  ```
- **Fuzz at the head:** `20000 texts x 2 tools: 1858 refused, 0 not a plain answer, slowest call 0.0013s`. A text of
  4,000 unclosed openers takes 0.147 s (0.100 s at 0edcea7d).
- **Real PowerShell 5.1,** a function `Mark` standing in for the program, so no interpreter and no launcher ran:
  ```
  1  bare brace      : RAN[0 args: ]
  2  glued brace     : RAN[0 args: ]
  3  option glued    : RAN[1 args: -I]
  4  double brace    : RAN[0 args: ]
  5  glued catch     : RAN[0 args: ]
  7  launcher glued  : RAN[1 args: x.py]
  RAN[1 args: after-empty-single]
  9  empty single    : length 0, b=text
  11 expandable      : Version: RAN[1 args: in-expandable] and it's fine
  12 literal         : Version: $(Mark in-literal)
  13 escaped         : Escaped: $(Mark escaped)
  14 closer mid-line : write me'@home|still inside
  15 nested          : outer x RAN[1 args: nested] end
  ```
  So the three folds match the real grammar, and lines 2 to 7 are Should fix 1.
- **Mutations** in a copy of the head, the lane's test file run after each (the control run passes, 480): 23
  applied, 19 killed.
  ```
  M0 no mutation (control)                                               survived 480 passed in 4.98s
  M1 the brace rule off                                                  KILLED   1 failed, 479 passed in 4.44s
          by test_a_brace_after_the_interpreter_is_not_its_program
  M2 the brace rule in Bash too                                          KILLED   1 failed, 479 passed in 4.43s
          by test_a_brace_is_still_an_argument_in_bash
  M7 no kind runs its subexpressions                                     KILLED   3 failed, 477 passed in 5.02s
  M9 the body required again (the base's pattern)                        KILLED   3 failed, 477 passed in 4.81s
  M12 a backtick no longer escapes $( in a here-string                   KILLED   1 failed, 479 passed in 5.16s
  M13 the here-string's subexpressions found with quotes respected       survived 480 passed in 4.92s
  M14 only the first subexpression of a here-string kept                 survived 480 passed in 4.78s
  M15 a subexpression nested in a here-string's subexpression not read   survived 480 passed in 4.73s
  M19 spaces after the opener are no opener                              survived 480 passed in 4.93s
  M21 only the @' kind is a here-string                                  KILLED   1 failed, 479 passed in 61.02s (0:01:01)
  M22 a value that starts with $ read as a program                       KILLED   1 failed, 479 passed in 4.55s
  M23 only the first block of a command read                             KILLED   1 failed, 479 passed in 4.97s
  M24 an assignment inside a subexpression not read                      KILLED   2 failed, 478 passed in 5.44s
  ```
  The other killed ones are M3 to M6, M8, M10, M11 and M16 to M18. Two more that I wrote are not counted: one did
  not apply, and one was a change with no effect.

  The survivors' killing lines, head against mutant:
  ```
  M13 subexpressions found with quotes respected expect refuse head: REFUSED-form/launcher  mutant: pass                   "$t = @\"\nsay \"hi, it's $(python x.py)\n\"@"
  M14 only the first subexpression kept          expect refuse head: REFUSED-form/launcher  mutant: pass                   "$v = @\"\n$(git status) and $(python x.py)\n\"@"
  M15 a nested subexpression not read            expect refuse head: REFUSED-form/launcher  mutant: pass                   "$t = @\"\nouter $( \"x $(python y.py)\" ) end\n\"@"
  M19 spaces after the opener are no opener      expect refuse head: REFUSED-form/launcher  mutant: pass                   "$a = @'  \nit's\n'@\npython x.py"
  ```
- **The rest:** the two guard copies are one blob; `_strip_here_strings` has one caller, and it is updated; the
  delta adds no import, no character outside printable ASCII, no machine path and nothing private; the commit
  message says what changed and why; no governing, CEO-gated or board path in the delta or in the branch.

## Tests
- `tools/test_atrio_guard_forms.py` at the head: `480 passed in 5.40s` (459 at 0edcea7d).
- Full suite at the head, `skills tools`: `3519 passed, 13 skipped in 1666.31s (0:27:46)`. 10 skips are the
  differential tests that need git history, which an export has not; 3 are names git refuses on Windows.
- That run was in an export with a git index I made in my scratch folder. A first run in a bare export gave 17
  failed and 9 errors. Of the 13 I opened, 12 were `git ls-files` failing outside a git repository and one was
  a count of 0 files. None is in the second run.

**Read.**
- `skills/atrio/STANDARD.md` §4 step 2, §5 and §6; the brief with ruling `cto/3`; the lane file; both earlier reviews;
  backlog items 74 and 83; the machine's rules.
- `git diff 0edcea7d..5d3d2dad` in full, the commit message, and `git diff --stat main...5d3d2dad`.
- In `tools/atrio_guard.py` at the head: `_parse_words`, `_flat_words`, the whole forms section (`:916`-`:1229`),
  the three entry rules that call it, and `main`.
- `tools/test_atrio_guard_forms.py`: its helpers and the 21 new tests.

**Not checked.**
A live hook in a real window (the TL's); PowerShell 7 (the grammar was run in Windows PowerShell 5.1 only); the
branch merged onto the current main (main is 92 commits past the merge base, and none of them touches the lane's
eight files); non-Windows systems; the profile reader and the earlier folds beyond the regression samples above.

**Verdict:** PASS-WITH-MINORS, at `5d3d2dad4ccd4d86c9c381a366525eda3a456e82`.
