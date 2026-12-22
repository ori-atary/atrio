# Draft: the release note of v2.7.2 (brief `atrio-20261219-1`, ruling `/cto/21` (b))

**A draft for the CTO, by the Team lead, 2026-12-22. Nobody has approved it and nothing is released.** It becomes the top section of
`skills/atrio/RELEASE.md` in the cut, after the CEO's choice on the signing. Text in [square brackets] is open. It is written for the
choice "ship signed on Linux only"; the last section says what changes if gate 1 is mended first.

---

## Release 2.7.2

**What this release is.** A correction release that changes the context gauge, so the hand-over cycle was run live again for it. **It is
signed on Linux (Ubuntu under WSL 2) and not on Windows 11:** two signing runs on Windows did not pass every check. "The signing", below,
says what happened. The signature is `board/reviews/signing-v2.7.2-linux-20261222.md` in the ATRIO repository. The release holds
everything of release 2.7.1 below. The suite at the last merge before this note: [6163 passed, 5 skipped, at `7f109de`; to be read again
at the cut].

**What you get.**
- Everything release 2.7.1 gives, below.
- A gauge that no longer goes quiet (lane Gauge272):
  - A gate judges a large read on the newest size it can know, and says so when that size is an estimate. On Linux the gauge could read
    the window's size one reply late, so both context lines came late and a read could pass that did not fit.
  - A file is sized at 2 bytes a token, where it was 3. A read that would just have fitted can now be refused. Read it in parts.
  - A window that passes its context lines before its boot is finished is told so, and gates 2, 4 and 5 act there.
  - A state that cannot be saved, or a state file that cannot be read, is now said. Before, both passed in silence.
- Gate 1 sees a decision committed after the state file's own commit in one shell call within the same second (lane CIGate1). Release
  2.7.1 named this defect. Still open: a state file written in that second but not committed.
- The guard judges a command given to the Monitor tool as it judges one given to Bash (lane Monitor149).
- The spend tool goes on past a transcript line with a field of the wrong type, and finds the gauge's state folder where
  `ROLEOPT_STATE_DIR` names it (item 127).
- The board and record checks give truer reasons and read a refresh line with Markdown around it (items 79, 84 and 117).
- [PR 12, a stricter test that the tools' own git calls run in a clean environment (item 125), if it is merged before the cut.]
- In the gauge, switched off: `{seat}` in a role's `state_file` setting, for several Team leads side by side. No ATRIO text sets it up yet.

**The signing, said plainly.** A signing run is one live session that fills a window past its lines, hands over, is compacted and boots
again. A checker then judges 15 points. All four runs were made on 2026-12-22 with Claude Code 2.1.354 and Claude Opus 5.6.

| Run | Result | What happened |
|---|---|---|
| Linux, first | 12 of 15 | Both context lines came one reply late, and a read that did not fit was let through. The gauge was mended. |
| Linux, second | **15 of 15, signed** | It was named a trial before it started, and was counted as the signing after its result was known. |
| Windows, first | 14 of 15 | The window was compacted twice where the check expects once. After its boot the role read a large file again that had been refused before. There was room by then, so the gauge was right to allow it. The test's instructions had not ruled it out. |
| Windows, second | 13 of 15 | One sentence was added to the instructions: do not try a refused step again. The Linux runs had no such sentence. The window was compacted once, as expected, but its last turn ended with an out-of-date state file. See the first known defect. |

In all three later runs every one of the 25 test decisions was right. Between the two Linux runs no pass condition was loosened; one search
text of the checker was made stricter. [The causes of the two Windows results were checked by a second reader: to be confirmed by the CTO.]

**What changed for a project.**
- Nothing in your files changes until you run `/atrio` and give your word item by item, as for any release.
- The gauge's hooks run the installed copy, so the gauge's changes above reach your role windows when you install this release.
- A project keeps its own copy of the guard and of the checks: run `/atrio` after you install to compare them.

**Known defects.**
- **Gate 1 does not guard a turn that goes on after its block.** When it stops a turn because the state file is out of date, and the role
  then makes one more record in that same turn, the turn can end with the state file behind. The gauge logs this as a `gate miss`. The
  standard states the limit (§8, gate 1). It can happen on any system. [It is planned for the next release that is signed.]
- **The guard's three quoting forms are still open.** Release 2.7.1's note said they would be fixed in v2.7.2. They are not: the work moved
  to v2.8. They are Bash's unquoted backslash escapes (`rm -rf .cla\ude`), quoted `GIT_` names in front of a helper's git, and
  PowerShell's backtick-escaped quote. [The outside review's three further forms: to be settled with the CTO.]
- **One sentence of the standard is not exact.** §8 says gate 5 never refuses a read of the state file. During a boot it does not refuse
  the installation profile either.

**The limits.** The limits of release 2.7 stand, below, and also:
- **Not signed on Windows 11,** the only system ATRIO is used on every day. Release 2.7's signature there is for the older gauge.
- **What the Linux signature does not cover:** it was one session with no window open and one role. It did not show gate 2 holding a
  compaction, refusals by gates 3 and 6, an idle compaction, a resume, a state file too long to be shown whole, messages between
  roles, or Linux outside WSL. macOS has tests only.
- **No release carries the plugin files yet,** this one included. The repository can build them; they are not ready to ship.

**How to upgrade.**
- On the machine: in your ATRIO clone run `git pull --tags`, then `<python> install.py`. Run `<python> install.py --dry-run` first to
  read the plan. To go back, run `<python> install.py --release v2.7.1`.
- In a project: run `/atrio` in it, as for any release.

---

## If gate 1 is mended first (not part of the note)

- The first paragraph, "The signing" and "The limits" are written again from two new runs, one on each system. The table stays, with the
  new runs added: the failed ones are told either way.
- The first known defect becomes a line under "What you get". The third goes too, if §8's gate 5 clause (item 155) rides with it.
- The Linux signature named above no longer holds, because the mechanism changes.

## To check at the cut

- The suite's count, and a green public check at the cut's commit.
- The README's platforms line and `docs/facts.md` say the same as this note.
- That nothing of the gauge, its hooks, their setup text or STANDARD §8 differs from `7f109de`.
