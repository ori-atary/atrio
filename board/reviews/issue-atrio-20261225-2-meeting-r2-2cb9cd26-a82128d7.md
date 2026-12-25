---
brief: atrio-20261225-2
branch: issue/atrio-20261225-2-meeting-r2
head: 2cb9cd26a00177791a850e9ac9f360361af34dca
stage: 2
verdict: FAIL
must_fix: [1]
ceo_only: []
reader: a82128d7d71f427ee
---
**What this change does.** One command writes a folder outside every repository. Opened as a window, its settings take tools away, a program judges each call against a list, and a check at the start says whether the hands are tied.
**Stage 1: pass.** It is what the brief asks for, in the right place, and class high is right. I read the whole difference from merge-base b49ac73f; the branch has not moved.

**Must fix**
1. **A Grep whose file pattern begins with `#` reads key files** (`tools/atrio_meeting.py:382-394`, `_glob_names`). The program takes `#x` as a file name, finds no closed file called that, and says yes. The search tool takes a pattern that begins with `#` as a comment and drops it, so it searches every file.
   - Reproduction: a made-up project with `.env` holding `NEEDLE=fake-env`. `decide` on Grep `{pattern: NEEDLE, path: <project>, glob: "#x"}` says yes, for the window and for the reader for gaps. Claude Code's own Grep with the same input printed the line from `.env`. `#{a,b}` does the same. The program also says yes for Claude Code's own folder, where the settings, the logins and the machine's page lie.
   - It makes `docs/meeting.md:56` false ("A `Grep` is refused when it can reach a closed file"). The folder's settings may still stop some of these files, but each layer must hold alone.
   - Fix: count a pattern that begins with `#` as `*`, and add a test. Tried in a copy: `#x` and `#{a,b}` are then refused, and `*.md` still passes.

**Should fix**
2. **A folder that cannot be listed is passed over in silence** (`:414-417`). The comment says the search cannot open it either. That is not sure for a path over about 260 characters on a Windows where long paths are off. With that error simulated, a Grep over a folder with a deep `.env` got a yes. This PC has long paths on, and there it is refused rightly. Fix: pass over only a refused permission or a target that is a file; refuse on any other error.

**Nice to have**
3. A file pattern that only takes away (`!*.lock`) is refused in every ordinary repository, because the program expects the search to enter `.git` (`:389-394`). The real Grep with that pattern left `.git` out. Skipping it costs a refused harmless search, with a hint that works.
4. The start check says "no meeting" for some organisation keys that cannot loosen the folder (`:902`). By the settings docs the stricter value of `crossSessionInbound`, `disableClaudeAiConnectors` and `enableArtifact` holds anyway. It errs on the safe side.
5. A second name (hard link) of the notes inside the project opens for the reader (`:474`). Only another hand can make one; no tool of the meeting can.

**The definition of done**
- 1, the folder: met. Written, and written again with `papers/` unchanged. Refused: inside the project, in another repository, a full folder, another project's folder, Claude Code's own folder, a subfolder as project. A changed page is named and not replaced.
- 2, only the list passes: **not met**, by 1. All else I tried held: unknown tools, connectors, wrong or extra fields, other agents.
- 3, writing and the reader: met. No write left `papers/` (link, hard link, `..`, stream, device name). The reader got at the notes by no link, short name, search or listing; the exception is 5.
- 4, cannot run or decide: met by hand. Empty, broken, doubled or very deep input and a missing folder are refused; a missing interpreter or script ends with status 2.
- 5, the first line: met. "Not tied" for a changed setting, a local settings file with other keys, extra skills, rules or agents, a mod, a wrong folder, a missing interpreter. I found no false "checked".
- 6, waiting decisions: met. Tried on 12 past states of the real page: bullets are listed, other text is pointed to. What the panel reads is not touched.
- 7 and 8: open, not mine to judge. 9: the results are not in the brief yet.
- Hard lines 1 to 3: held. No key unties, nothing is added to `.claude/atrio.json`, and the tests use an invented project. The page's text equals the Architect's.

**My scenarios** (made-up data)
- About 120 calls fed to the program: keys by case, short name, link, stream, network and device path, unseen signs, copies; the reader's ways to the notes; writes; agents; web addresses. Only 1 and 5 got a wrong yes.
- A real meeting works: read, search by type or pattern, list, notes, summary, picture, question, web, the reader's call and its report. A search over a whole project that holds `.env` or `.claude/settings.local.json` is refused with a pattern that passes, as the docs say.
- The hook lines run through Git Bash as written. A search over 60,000 files was judged in 3.2 seconds.

**Tests:** `test_atrio_meeting.py` 419 passed, 2 skipped (links to files not allowed for this user); `test_known_skips.py` 2 passed; `test_docs_release_true.py` 3 passed. I undid 12 parts one at a time in a copy, and each made a test fail. No test holds 1 or 2.
**Public text:** no machine path, session id, secret or private text in the difference or the commit messages; no new dependency; no governing path.

**Assumed:** the Grep of my session is the one a meeting gets.
**Not checked**
- Only a live run can show: that the harness obeys the denied tools, `onFailure`, `blockWritesOutsideWorkingDirectories`, refused messages and the hook in the panel; that the settings alone stop case 1; the tool list at the start; `SubagentHandback` in auto mode.
- macOS and Linux, links to files, a Windows with long paths off, the full suite, the public check.
- An organisation's settings in the real registry, and whether mods can load from places the check does not read.