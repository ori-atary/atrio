---
brief: atrio-20261225-2
branch: issue/atrio-20261225-2-meeting
head: 52ab423a46c5104045fa931261bd7e51af7d53b7
stage: 2
verdict: FAIL
must_fix: [1, 2, 3, 4, 5]
ceo_only: []
reader: ae00a956327a22986
---
**What it does:** one new program writes a folder outside every repository, judges each tool call there against a list, and says at each start whether the hands are tied. Stage 1: pass; right place, no more than asked, class high is right. All code findings are in `tools/atrio_meeting.py`.

**Must fix**
1. **`/cd` unties the window (hard line 1).** The official permissions page says `/cd <project>` keeps the conversation and applies the new folder's rules and hooks at once. So both layers are gone and the talk goes on. `DENIED_TOOLS` has no `Cd`, though the same page says a bare `Cd` denial switches the command off. It also makes "No key, setting or word unties the window" in `docs/meeting.md` false. Fix: deny `Cd`, with a test, and add it to the live proof.
2. **The start check says `Hands tied: checked` when they are not (line 5).** (a) I copied the folder and took the guard and the deny list out of the copy. The copy's own start command checks the original folder and says "checked". `start` never compares the hook's `cwd` with its folder. (b) With a mod loaded through `CLAUDE_CODE_PLUGIN_DIRS`, a documented way, it says "checked"; neither the code nor the docs' list of blind spots names it. Fix: refuse when `cwd` is another folder, and read that variable.
3. **`open` overwrites files that are not its own.** An entry named `papers` is enough to pass "holds other things". A made-up thesis folder with `papers/`, its own `CLAUDE.md` and its own `.claude/settings.json` lost both files, with no word and no copy. In the same way, when a meeting folder's settings file is broken, `open` for a different project takes the folder over, with the first project's notes in it. Fix: without a readable owner, go on only if the folder is recognisably a meeting folder of this project; else refuse.
4. **Refusals that no test holds (line 2).** I undid each in a copy, and the tests still passed. Five let a refused call through: the reader opening a summary that is not `.md`; the reader opening one in a subfolder; the reader's Glob `{<full path>,x}/*`; Write below a file; Write over a folder named `x.md`. Also unheld: a network path after links; the 200-form limit; a mod of managed scope; the denials of `Artifact`, `RemoteTrigger`, `Agent(isolation:*)`, the tool's own folder, the machine's page and the key folders; the hook's time limit and shell; `omitClaudeMd`. The commit message of 8f515df8 says each part was undone to see that a test fails; that is not so. Fix: add the tests, and correct the claim in the next message.
5. **A false sentence in `docs/meeting.md`:** "all else is refused, also ... a field it does not know". `WebSearch`, `WebFetch`, `AskUserQuestion` and `ToolSearch` pass with any extra field (tried: `method: POST`, `send_to`, `install`). Fix: list their fields too, or correct the sentence.

**Should fix**
6. **`..` in read paths on Linux and macOS.** With a linked folder `way` in the project, the reader's `<project>/way/../../meet/papers/Meeting notes 1.md` gets a yes, and so does the machine's page for the window. The program follows the link before `..`; a tool that shortens the path as text opens the notes. Shown with a pretended file system; which way Claude Code does it, I did not verify. If it shortens, this is a must-fix. Fix: refuse `..` in Read, Grep and Glob paths, as Write does. Windows is not affected.
7. **Copies of the user settings are open.** `settings.json` is closed for its keys, but `settings.json.bak` and a `settings.json` in a backup folder beside the machine's page can be read and searched.
8. **A mod that is switched off can block every meeting.** For plugins in the skills folder the check looks up the folder's name, while the docs name the manifest's `name`. Where the two differ, switching it off does not help.

**Nice to have**
9. Files that often hold a login are open: a project's `.mcp.json`, `.claude/settings.local.json` and `.git/config`, and the GitHub tool's `hosts.yml`. The docs do say "a hurdle, no wall".
10. Refused without need: any Grep over a project with a `.env.example`, even with `type: py` or `glob: !.env*`; Grep and Glob in a source folder named `credentials`.
11. `WebFetch` of `http://127.0.0.1:<port>/...` gets a yes. A local service that acts on a plain request could be started so.
12. Grep's `{*.py .env}` counts as one name, though the tool splits at spaces. It probably ends in an error there; refuse a space inside braces.
13. A `CLAUDE.local.md` in the folder is not reported at the start.

**The brief's lines:** 1 not met (3; papers themselves were never touched). 2 not met (4). 3 met on Windows; open elsewhere (6). 4 met by hand. 5 not met (2). 6 met: waiting decisions are named, none can be closed, `board/` is unchanged. 7 and 8 open. 9 is the Team Lead's. Hard lines: 1 not met; 2 and 3 met; 4 and 5 do not apply here. The lane was kept, and the page equals the Architect's text.

**My scenarios (invented bakery project, scratch home)**
- *Ways out:* writes to the project, `.git`, the settings, the reader's page, and through a junction were all refused. Unknown tools, broken, empty, deeply nested and doubled input were refused. With the interpreter or the script gone, the command ends with 2, which blocks.
- *The notes:* eight spellings of forbidden files (junction, `..`, upper case, a space or dot at the end) were refused to the reader. The window can still paste notes into the reader's prompt; only the page's words forbid that.
- *A real meeting:* reading, searching, web, choices, notes, pictures and the reader all get a yes. A search over this whole repository took 1.6 s.

**Tests:** `tools/test_atrio_meeting.py` 215 passed, 1 skipped. Three neighbouring files: 214 passed, 1 skipped, 2 failed; both failures call `git ls-files`, and my exported copy is no repository. 44 parts undone one by one. No personal data, machine path or secret in the difference or its messages.

**Not checked**
- For the live proof: whether Claude Code obeys each setting, above all bare `Edit` beside `Write`, `Agent(web-fetch)`, `Agent(isolation:*)`, `Cd`, `onFailure`, the time limit, refused messages, and the exact list of tools.
- Whether another hook in the user's own settings can change a call after the program judged it.
- The public check, the full suite, a real Linux or macOS run, and short file names (I only ran the author's test).

**Assumed:** the official docs, read today, are right about `/cd`, `Cd` and `CLAUDE_CODE_PLUGIN_DIRS`.
**My own slips:** I once started the interpreter with `-`, against the machine rules; it hung about two minutes with its output thrown away, and I ended that one process and saw it gone. Two of my test runs also overlapped for a short time; I repeated the results they spoiled.