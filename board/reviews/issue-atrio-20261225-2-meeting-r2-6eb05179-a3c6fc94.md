---
brief: atrio-20261225-2
branch: issue/atrio-20261225-2-meeting-r2
head: 6eb051795bd4d6974d2de53532fe421727ce1e7d
stage: 2
verdict: FAIL
must_fix: [1]
ceo_only: []
reader: a3c6fc9475c7b9ad1
---
**What this change does.** A Grep file pattern counts as names only when it is made of plain signs. It also covers folders that cannot be listed, repositories in or around `papers/`, macOS copy names, and folders inside another meeting's folder.

**Stage 1:** pass. Right place, right class, no more than asked.

**Must fix**
1. `tools/atrio_meeting.py:393`, `_glob_names`: **a pattern part that begins with `!` is skipped without the new check of its signs, and a closed file opens.**
   - Reproduction: a made-up folder with `.env` and `a.md`, and `Grep` with `glob` = `!\}\{,*.md`. The program says nothing, so the call passes; run through the command line. The reader for gaps goes through the same code.
   - The real Grep of my session, same call, output `content`, printed the line in `.env`. In a second folder it also printed `server.key`, `.ssh/config.py` and `src/deep/.env`. With plain `*.md` it printed `a.md` only.
   - Cause (inferred from the results): the program splits at the comma and sees `*.md`. The tool seems to take the whole as one pattern that only takes files away, so it reads every file.
   - Not new: 2cb9cd26 lets the same pattern pass.
   - Smallest fix: skip a `!` part only if it is wholly plain, `re.fullmatch(r"![\w.*?/{},-]+", one)`; any other falls through and counts as `*`. I tried this in a copy: the form is refused, `*.md,!read.md` and `!{q,r},*.md` still pass, and the test file gives 458 passed, 2 skipped.
   - Add the form to the test table as "all", for the window and the reader. No test holds it now.
   - `docs/meeting.md:64-65` ("A part that begins with `!` only takes files away") is untrue for this form; mend it too.
   - Cost of skipping: layer 1 alone would stand between the meeting and the keys.

**Should fix:** none. **Nice to have:** none.

**The contract, as far as reading can tell**
- Line 1: met. `open` wrote the folder and wrote it again; it refused a place inside another meeting's folder, through a junction too, and left nothing there.
- Line 2: **not met**, by must-fix 1.
- Line 3: met. Writing holds to `papers/`, and no form I tried gave the reader the notes. Must-fix 1 does open key files in the project to the reader.
- Line 4: met for what the difference touches.
- Line 5: met. `checked` on a good folder; `NOT tied` with `.git`, `.hg`, `.svn` or `.jj` in `papers/` and with `.git` around the folder; `checked` again once it was gone.
- Line 6: not touched by the difference; the code reads the page and writes nothing.
- Hard lines: no word that unties, nothing in `.claude/atrio.json`, invented project in the tests. No change to the contract seen.

**Evidence**
- Searches: about 60 forms through the program; the doubtful ones, about 25, also through the real Grep. Only must-fix 1 showed a closed file. `!x\,*.md`, `![a,*.md` and `![a,*.md,!]` pass the program too, but the real tool gives an error.
- `type`: py, js, ts, md, css, html, rust and go read exactly the endings the program lists. A pattern of `--files` is taken as text, and a type `-uuu` is an error.
- Reader and Glob: `..` in every brace form is refused. `[.][.]/...` and `?./...` pass the program, and the real Glob found nothing. The notes are refused by path and by folder; the summary passes.
- Usual searches pass: `*.md`, `src/*.ts`, `*.{ts,tsx}`, and a clean folder with no pattern or `type: py`. `**/*.py` is refused only where a closed `.py` file lies. The hint `*.md` was true with the real tool.
- Folders: a junction and a shut folder are passed over, and the real Grep did not enter them. A folder whose name ends in a dot, and a path over 260 signs, are refused.
- Nothing opened against 2cb9cd26: 800,000 checks of random names lost no closed name, and 200,000 random patterns loosened nothing.
- `tools/test_atrio_meeting.py` at the head: `458 passed, 2 skipped in 23.67s`.
- No machine path or personal data in the difference or its commit message.

**Assumed:** the Grep and Glob of my session are the ones a meeting gets.
**Assumed:** the design's list closes key files for Grep as `docs/meeting.md` says; I did not open the private design.
**Not checked:** a live meeting, and whether layer 1's rules alone would stop must-fix 1 (the proof's).
**Not checked:** macOS, Linux, and a Windows with long paths off.
**Not checked:** a user's own ripgrep settings file, the full test suite, the public run.
**Not checked:** the parts of the program outside this difference, beyond what is named above.

**In one line:** with this head, Definition of Done lines 1, 3, 4, 5 and 6 are met as far as reading can tell, and line 2 is not, because of must-fix 1.