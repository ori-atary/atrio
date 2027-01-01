---
brief: T-38
branch: issue/T-38
head: 5e9dbecafd6da74a9539a5cc83c470300369712e
round: 1
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: a4cf91f4092adb6fb
began: 2027-01-01T20:50:25Z
ended: 2027-01-01T20:53:39Z
---

**What changed.** The mends of my findings on 011d7fd0. I read only that difference. All five must-fixes are gone at the root, and I found nothing that a mend broke. The whole test file is green on Windows: 35 passed.

**My must-fixes**
1. **The dead "To go back" line: gone.** The line now names the program in its own release folder, which stays. In a made-up repository I walked the printed lines from 2.10 to 2.11, back, then to 2.8 and forward again. Each program named was there, and each line did what it said. The program also reads which release the machine runs from the link now; with that taken out, a test turns red.
2. **A path with a space in PowerShell: gone.** The title above the line says to put `& ` before it. I ran the printed form that way in PowerShell, with a space in the config folder's path, and it started. The new test runs the line in PowerShell on Windows and in `sh` elsewhere. With the hint taken out, a test turns red.
3. **`get` through a linked config folder, and the wrong way out: gone.**
   - *Link:* the installer now gets the folder by the name its links hold. `get` worked forward and back through a linked folder. With the mend taken out, a test turns red.
   - *Words:* a stop now says to clear first what the installer names. The `.partial` folder stands in the program's head and in `docs/adopting.md`, and a test walks that way out to its good end.
4. **A password in git's settings: gone.** No part of the other address is shown any more, as agreed with the Architect in the dated line of the design. The test uses a password with a slash, a plus, an equals sign and an `@`, and a token in the path.
5. **Protections without a test: gone.** I took out the certificate check, the installer's time limit and the handling of a temporary folder that stays, one at a time. Each turned a test red.

**My point 6, the plugin's README: gone.** It names the script and says truly that it stops in a plugin before it asks. The file is in `area` on `main`.

**Point 7** stays with the Architect, after the merge.

**Key results.** All three are true as before, and the words after a stop now lead out.

**Should fix, new**

8. `docs/adopting.md` says the trial with GitHub fetched `v2.8` over `v2.7.2` and went back, "each time by the line it had printed". The same page says that no release up to `v2.8` has the program. The trial's scratch folder shows how it was possible: the program lies in the `v2.7.2` folder there, put in by hand. The sentence is not wrong, but it should say so in one clause.

**Also seen.** The branch joins with today's `main` without a conflict. The new lines hold no machine path and nothing personal.

**To be open about.** While I looked for the traces of that trial in the shared temporary folder, I opened one small script that reads a log of the plain session. I saw only the script, nothing from the log or that version, and did not go into its folder.

**Not checked**
- Linux and macOS, and the public check's result for this head.
- GitHub itself with this head: my trial with it was on the earlier one.
- A real cut in the middle of the installer.
- The comparison with the plain session's version.