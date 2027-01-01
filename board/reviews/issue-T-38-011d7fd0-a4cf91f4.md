---
brief: T-38
branch: issue/T-38
head: 011d7fd0646b993312ad858eb934f244f71349be
round: 1
stage: 2
verdict: FAIL
must_fix: [1, 2, 3, 4, 5]
ceo_only: [4]
reader: a4cf91f4092adb6fb
began: 2027-01-01T20:20:45Z
ended: 2027-01-01T20:35:43Z
---

This replaces my answer of a moment ago. The last trial has ended and adds a line to finding 5. Finding 6 is now a should-fix: nobody who believes that sentence does the wrong thing.

**What it does.** `atrio_fetch.py look` names the newest numbered release and shows its note. `get <tag> <commit>` clones exactly that commit and runs that release's own installer. It should be there: it follows CEO-64 and the design, sits in the right place and builds no second installer. All five files are inside `area`, and no old test was changed.

**Key results**
1. **True.** Against the real repository with a scratch config folder on v2.7.1, `look` named 2.8 and showed only what is new since 2.7.1. The folder stayed the same, byte for byte.
2. **True.** With the commit check in `clone` taken out, a test turned red. I then got v2.8 from GitHub and went back to v2.7.1. Only `vX.Y` or `vX.Y.Z` names are offered.
3. **True as to "nothing is half changed", in what I tried.** Against a server that demands a sign-in, `look` stopped with one line. The sign-in helpers I had configured were not called, while plain git did call them. Of three `get` at once, one installed, two stopped, and the links were right. What it says after a stop is often wrong: finding 3.

**Must fix**
1. **The printed "To go back" line is dead after going back to v2.8 or older.**
   - *Where:* `command()` uses `abspath(__file__)`, the path through the skills link.
   - *What happens:* I ran `get v2.8` from a release that carries the program, then ran the line it printed: "can't open file … atrio_fetch.py". The link now leads to v2.8, which has no such program. `docs/notes/fetch.md` and `docs/adopting.md` know this; the program prints the line all the same.
   - *Mend:* print the program's real path in its release folder, which stays. Run the printed line in a test.
2. **The printed line does not run in PowerShell when a path has a space.**
   - *What happens:* a quoted first word gives "Unexpected token '-I'" there; I tried it. A space in the Windows user name or in Python's folder is enough. `docs/adopting.md` says to run the line as `look` printed it. The limit stands only in a comment, and the test "runs in either shell" has no space and never starts PowerShell.
   - *Mend:* where there is a space, print the PowerShell form (`& "…"`) as well, and test it.
3. **`get` can never succeed where the config folder is reached through a link, and after a stop it gives the wrong way out.**
   - *Link:* `installed()` resolves the path and hands the installer the real folder. The installer then does not know its own links: "CONFLICT … not known to be a link this installer made". I installed v2.8 through a linked config folder; `get` failed twice, while the installer run from the clone with the folder's usual name worked. *Mend:* pass the folder as the link was made with.
   - *Broken off while copying:* a `<tag>.partial` folder stays, and every later `get` stops at it. I put such a folder there and ran it twice.
   - *The words:* in both cases it ends with "The same command once more goes on from there", which is not so. The head of the program and `docs/adopting.md` ("run the second line again") promise the same. *Mend:* say that what the installer names must be cleared first, name the `.partial` folder on the page, and test both stops.
4. **A password in git's settings can be printed.**
   - *Where:* `releases()`, when an `insteadOf` setting changes the address. The pattern stops at a slash or at the first `@`.
   - *What happens:* `someone:ab/Cd+e9=@host` is printed whole; `someone:p@ss/w0rd+x=@host` shows everything after the first `@`. By the same pattern, a token in the path would show too. `docs/trust.md` asks for made-up secrets with a slash, a plus and an equals sign, and for the name and place of a setting, never its value. The test uses the word "secret".
   - *Mend:* say that an `insteadOf` setting changes the address and how to list it, without the value. Test with such a secret.
5. **Protections that no test holds.**
   - With `http.<url>.sslVerify=true` taken out, all 31 tests stay green. It is what keeps the certificate check on where git's settings switch it off.
   - With the handling of the installer's time limit taken out, the two installer tests I ran stay green, and no other test names it.
   - With the handling of a temporary folder that cannot be removed taken out, the 13 tests of `look` and `get` that I ran stay green.
   - *Mend:* one test for each.

Findings 1 to 3 have one root: what the program prints as a next step was not walked to its end.

**Should fix**

6. `plugins/claude-code/README.md` says: "No ATRIO script imports a network library or contacts any other address." This script is built into the plugin and is made to contact GitHub. As a plugin it stops before that, so nothing is sent today. One sentence that names it would keep the page exact. The file is outside `area`.
7. `docs/architecture.md` names neither the program in its module map nor its commands and exit codes among the interfaces, though T-63 will build on them. It is outside `area`, so this is for the Architect after the merge.

**Side effect of my trial.** My own comparison run of plain git opened the machine's sign-in helper twice. I ended those two processes, which my runs had started. The program under review did not open it.

**Not checked**
- Linux and macOS, and the public check's result for this head.
- A real cut in the middle of the installer: I made the leftover folder by hand.
- A machine without Claude Code on its path.
- The gauge under an open window.
- The comparison with the plain session's version.