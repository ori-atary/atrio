---
brief: T-38
branch: issue/T-38
head: 5e9dbecafd6da74a9539a5cc83c470300369712e
round: 2
stage: 2
verdict: FAIL
must_fix: [13]
ceo_only: []
reader: a5fe0c79ff055f981
began: 2027-01-01T20:50:28Z
ended: 2027-01-01T20:54:56Z
---

All seven of my must-fixes are gone at their root, but one mend left a new fault: a damaged marker in the release the links lead to is no longer refused (13). It is narrow, and about two lines and a test mend it.

**My must-fixes on 011d7fd0**
1. **Linked config folder: gone.** `as_installed` hands the installer the folder as its links spell it. My own trial with a junction now installs `v2.10`, and a second `get` passes too. The new test for it passes.
2. **Go-back line: gone.** Each printed line names the program in its own release folder. I ran the head again as a made-up `v2.7.9` against the real repository:
   - `look` and `get v2.8` by the printed line worked;
   - the go-back line then started, and stopped only because my made-up release is not at GitHub, with the sentence that says so.
3. **Secret in a rewritten address: gone.** No part of the other address is shown for any of my six shapes. The design carries the Architect's dated line for this on `main`.
4. **The plugin's page, "It sends": gone.** It names the one program that asks GitHub, and says it stops before asking in a plugin. That is how the code reads.
5. **The two command lines in `docs/adopting.md`: gone.** They use the quoted home-folder variable, the form I tried in both shells last time.
6. **Refusals without a way out: gone.** All three name one, and the tests walk two of them to a good end.
7. **The certificate line: held by reading.** The assert stands in the loop over every network call. I did not take the line out again to see it turn red.

Should-fixes 8, 9, 10 and 12 are mended as told. For 10 I saw "This machine has ATRIO 2.8" from the program in the `v2.7.9` folder. For 12, the 14 tests I picked ran in 29 seconds.

**Must fix, broken by a mend**

13. **A damaged marker in the release the links lead to is not refused.**
    - Where: `installed()`, the new lines that read the running release through the link (`ad.origin(runs)`). The check `number(tag)` stands above them and no longer covers this value.
    - Input: the program run from another release's folder (the road every printed line now takes), while the marker of the linked release is missing, is no JSON or has no tag.
    - Seen: `look` ends in a traceback (`TypeError`, tuple against `None`). `get` goes on, installs and says "ATRIO 2.10 is installed; nknown stays beside it".
    - Why it counts: `docs/trust.md` asks that a broken setting refuses, and the same check refused for the program's own marker on the old head.
    - Reach: narrow. The installer always writes the marker, so it takes damage by hand. No data is lost and the pinned release is still the one installed.
    - Mend: run the check after the tag is replaced, so the stop "it is not known how ATRIO came onto this machine" covers it, and add one test with such a marker.

Nothing else that the mends changed broke in what I ran.

**Not checked**
- The whole test file: I ran 14 picked tests, all green. The other 21 I did not run on this head.
- Taking the new checks out (`as_installed`, the certificate assert, the read through the link) to see a test turn red.
- The page's new sentence that it "fetched `v2.8` over `v2.7.2` and went back, each time by the line it had printed". Neither real release holds the program, so that needs the program put into the scratch folder by hand. The Team Lead knows how it was done; I could not see it.
- A symlinked config folder on Linux or macOS, and PowerShell 7.
- Linux and macOS as a whole, and whether this head has been through the public check.
- The other reader's findings and the plain session's version; I looked at neither.