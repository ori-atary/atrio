---
brief: T-38
branch: issue/T-38
head: 011d7fd0646b993312ad858eb934f244f71349be
round: 2
stage: 2
verdict: FAIL
must_fix: [1, 2, 3, 4, 5, 6, 7]
ceo_only: [3]
reader: a5fe0c79ff055f981
began: 2027-01-01T20:20:46Z
ended: 2027-01-01T20:44:06Z
---

The change adds `skills/atrio/atrio_fetch.py`: `look` names the newest numbered release and shows its note, and `get <tag> <commit>` installs exactly that release with the release's own installer. It should be there: it is what CEO-64 and the cut ticket ask, in the right place, and only files in `area` are touched. It fails on seven points that must be right before the merge; the first three carry the weight.

**Key results**
- **1: true.** I installed the head as a made-up `v2.7.9` into a scratch config folder and ran the program through that folder's link against the real repository. It named 2.8 with the commit the real tag leads to and showed only the section "Release 2.8". The config folder was byte for byte the same afterwards and the temporary folder was empty.
- **2: true.** I ran `look`'s two git commands by hand against GitHub and counted: one commit, one tag, 69 trees (file names) and one blob, the note. `get` then installed the real `v2.8` with its own installer. `get before-2.10 <its commit>` was refused.
- **3: true.** With no way to GitHub (a dead proxy), both commands ended in under 3 seconds with exit 4 and one sentence; nothing changed and nothing was left behind.
- **Done line "can be used by hand, and `docs/adopting.md` says how": not yet.** It works by hand in Git Bash; the page's lines do not run in PowerShell (finding 5).

The 31 tests pass here. I took 16 checks out in two runs and 13 turned a test red. Of the three that did not, one is finding 7; `GCM_INTERACTIVE` and the slow-line limit each stand beside a check that is held. No old test was changed.

**Must fix**
1. **A config folder reached through a link: `get` never installs.**
   - Where: `installed()` and `get()` hand the installer the folder's real path, but the installer knows its own links only by the path as it was spelled at the first install.
   - Seen: with a junction on Windows, the installer reported two conflicts and "Nothing was changed". The program then said "The same command once more goes on from there"; the second run ended the same way. The installer's own words point to `--replace`, which `get` cannot pass.
   - Reach: by the same code path this applies to a symlinked `~/.claude`; I did not run that.
   - Mend: give the installer the folder as the existing link spells it, and add a test with a linked config folder. The "once more" sentence is also printed after a failed check or a conflict, where a repeat cannot help.
2. **The go-back line cannot be run after `get` to a release without the program.**
   - Where: `command()` names the program behind the config folder's link.
   - Seen: after the real `get v2.8`, the printed line ended in "can't open file". Every release out today lacks the program, so going back from 2.10 always prints a line that cannot run.
   - Mend: name the program in its own release folder, which stays. Add a test that runs the printed line as a program from a release folder; no test runs it from one today, because the made-up releases do not carry it.
3. **A secret in a rewritten address is printed.**
   - Where: `releases()`, the cut `//[^/@]*@`.
   - Seen: `https://someone:Qx7/aB+9z=@example.invalid/` is shown whole; with an `@` in the secret its end is shown.
   - The test's secret is the word `secret`, which `docs/trust.md` rules out ("a slash, a plus and an equals sign").
   - Mend: name the setting and where to look, never the value; give the test a secret of real shape.
4. **`plugins/claude-code/README.md`, "It sends", is not reached.** It still says "No ATRIO script imports a network library or contacts any other address". The ticket's `area` has named this page since 22:40; the head is from 22:20.
5. **`docs/adopting.md`: the two command lines that name the program do not run in Windows PowerShell 5.1.** They begin the program's path with the tilde sign for the home folder; Python gets the sign as written and cannot open the file. With the home folder's variable in place of the tilde, and the whole path in double quotes, the line runs in both shells; I tried both.
6. **Three refusals name no way out**, which `docs/trust.md` asks for in the same sentence:
   - the rewritten address (a machine that turns GitHub's https into ssh meets it at every `look`);
   - "the release … moved";
   - "it is not known how ATRIO came onto this machine".
7. **The forced certificate check has no test.** With `-c http.<address>.sslVerify=true` taken out of `git()`, all 31 tests stay green. The line works: I checked it against a machine setting that switches the checks off. One assert in `test_git_is_never_let_ask_for_a_sign_in` holds it.

**Should fix**

8. With a space in the interpreter's path, the printed line is a parse error in PowerShell (tried). The test's name and commit 8f6d456f say "runs in either shell".
9. "Claude Code renews its plugins itself: type /plugin" asserts a harness behaviour that `docs/harness-facts.md` does not carry. That page says auto-update is off for a marketplace that is not official. This touches the profile's hard rule on harness facts.
10. `installed()` names the release the program lies in, not the one the links lead to. Run from the `v2.7.9` folder with the links on 2.8, it said "2.7.9 stays". `docs/notes/fetch.md` sends people down that road, and the mend of finding 2 makes it the usual one.
11. `_writable` and `Folder` are a third copy of `_force_rm` and `Scratch` in `tools/merge.py` (also `_again` in `tools/atrio_plain.py`); no test holds them equal.
12. The fixture builds its world anew for each of the 31 tests, with setups of 6 to 12 seconds here. The file took 2 to 3.3 minutes.

**No finding, for the Architect's pass after the merge:** in `docs/architecture.md`, section 3, the row "The installer's command line" gets a reader, `atrio_fetch.py get`, in every release that is out. In `docs/INDEX.md`, the row for T-38 still says "nothing built".

**Not checked**
- Linux and macOS: I found no branch `issue/T-38` at GitHub, so the public check has not run on this head.
- The whole suite; as second reader I ran only `skills/atrio/test_atrio_fetch.py`.
- A symlinked config folder on Linux or macOS, and PowerShell 7.
- A tag that really moves at GitHub, and a time limit against GitHub.
- The gauge under an open role window, and anything in a live `/atrio` window.
- The plain session's version and the other reader's findings; I looked at neither.

The head joins with `main` as it is now without a conflict.