---
brief: T-11
branch: issue/T-11-r2
head: 8c241d20595e525e231256f1e858a723019ded69
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: ad84ca8a3b1a9d53d
---
**What this change does.** Two commits replace one sentence of `docs/tasks.md` (now lines 26 to 29), as `T-11/cto/5` ruled. **Stage 1: pass.** Only that file changed (4 lines in, 2 out), no code.
**The must-fix of 9e0aa7c4 is resolved.** The "only the CTO's window" promise is gone; the page says what `new` refuses and that it is no lock.
**Must fix:** none. **Should fix:** none.
**Nice to have**
1. `docs/tasks.md:28`, "with `--project` naming a checkout that holds none": a plain subfolder does it too. In the main checkout, a Team Lead's session with `--project board --folder tasks` wrote T-3. The general clause before it covers this, so nothing is false. Smallest fix: "a folder" for "a checkout". If skipped, a reader may think the main checkout is always covered.

**Each statement, tried on the head** (scratch repositories, made-up seat files and session ids, 20 runs of `new`)
- Plain `new` refuses another role's window: true. Team Lead and Architect were refused; the Team Lead also from a subfolder, and with no CTO seat file there. The CTO's session wrote T-2.
- It refuses a linked worktree: true, for the CTO's session too.
- The check reads the seat files of the project it runs for: true. `--folder` alone, pointed at another repository or a clone, still refused the Team Lead. From a repository without seats, `--project` naming the main checkout refused as well. The page is right to leave out the ruling's "or `--folder`"; the second commit message says why, and is true.
- In a clone no role is refused: true for a fresh clone (Team Lead and Architect both wrote). Once a CTO seat file was put in that clone, the Team Lead was refused, which fits "reads the seat files of the project".
- `--project` naming a checkout without seat files refuses no role: true, it wrote T-2.
- The folder must be there: true, a missing one was refused.

**Tests, on Windows:** `test_docs_release_true.py`: 3 passed. `test_atrio_tasks.py -k "page or only_the_cto or worktree or seat"`: 13 passed, 158 deselected; this includes the one test that reads the page.
**Public record:** no machine path, session id or private text in the difference or the two commit messages.
**Assumed:** "in a clone" means one where no role has taken a seat yet.
**Not checked:** the rest of the page and the program (read at 9e0aa7c4), the full suite, the public run, Linux and macOS. "Used from its first commit" is unchanged text and was not tried again.