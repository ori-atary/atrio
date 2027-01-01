---
brief: T-42
branch: issue/T-42
head: a8c76ba273d397ee0cb2b040a6cbafada4585376
round: 2
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: ad39656e399e178a8
---

Findings 7, 8 and 9 are gone, and the mends broke nothing in what I tried. One small point is new, for the CTO's list.

**Finding 7: gone at its root.** I read every line after the record is written, in `in` and in `back`: only printing follows, and what `back` prints is put together before. I made each end fail for real and ran the same line again.

- **The end of `in`:** with the working copy's local settings held open by another handle, the run stopped with a `NOTE`, the record still "moving".
  - The same line again finished: 0 old and 8 of our gauge entries, and the copy's file gone.
  - In a second project, `back` right after that stop gave the old state file for file.
- **The end of `back`:** I locked the bytes of a text that `back` had kept aside, so its last reading failed.
  - The run stopped with a `NOTE`, the record still "backing", although the files were already as before the move.
  - `in` at that point said that the way back is under way.
  - With the lock released, the same line finished, named the kept text, and the files were as before `start`.
- **Taken out, each turns its test red:** the old order at the end of `in`, the old order at the end of `back`, and the new check in `in`.

**Finding 8: the words are mended.** The stop for a deleted branch now names one place, the branch that took the work in, pulled first, and a test holds the sentence. I read it only; the two cases went well from that place at the earlier head. The stop I proposed beside it is on the CTO's list and not judged here.

**Finding 9: gone.** I followed the new words in a project whose git held the local settings: the ignore line and `git rm --cached` in one commit, then the variable.
- The file stayed on the disk, and `git check-ignore` held.
- `start` ran and `in` finished with 0 and 8 gauge entries; git did not hold the file.
- `back` gave the state before `start`, file for file.

**Small point, for the CTO's list**

10. The guide (`docs/adopting-existing-roles.md`) still says that the move takes the local settings out of git. By section 9 this now happens in a commit of its own before `start`, so `back` does not put the file into git again. One clause in the guide would say so.

**Not checked**

- Linux and macOS.
- A failure of the record's own write at either end.
- The whole suite at this head.