# Lanes of brief atrio-20261217-4

**Challenge.** One lane, fast class, run by the TL itself: a read-only check of the 22 listed branches, then the
deletion of the ones that pass. No code, no worker, no review and no merge. Per the CTO's word, a branch fails when a
head that a record cites is held only by it, or only by it and other branches in the list. A failed branch is kept.

## The check
**The method.** It was run by a script in the TL's scratchpad on main at 69b69f8, after `git fetch --prune`.
- **"Cited":** every 7- to 40-character hex token in the tracked `.md` files under `board/` and `docs/` on main.
- **"Held only by the listed branches":** reachable from them, and from no other remote branch or tag (`git rev-list` of the 22,
  `--not` the 8 other remote branches and the tag). That gave 86 commits, 32 of them cited.
- **"Kept by another":** when a cited commit lies on several listed branches, keeping one of them keeps the commit.
  So a branch passes only if every cited commit it holds is also on a branch that is kept.

**The two `vscode-cto-panel` branches,** against the extension's public repository (`ori-atary/atrio-vscode`, main at
eddde1f). It was cloned read-only into scratch, and nothing was installed. The repository's CHANGELOG says the
extension began here as the "CTO panel" and moved out with its history.
- `feature/vscode-cto-panel` (head 52c9d20, 5 commits): its tree `extensions/vscode-cto-panel` at 52c9d20 is
  `ea63337`, the very tree of the extension repository's commit ba7d839 ("CTO panel: the README, what to check on
  Windows, lessons and reviews"). Its four "CTO panel" commits are in that history under new ids. **Pass.**
- `design/vscode-cto-panel` (head 2e28b77, 2 commits): its one file `docs/requests/vscode-cto-panel.md` is blob
  `9cfcd8f`, the same blob as the extension repository's `docs/design-request.md`. **Pass.**

**The result, by branch.** Each cited commit is listed by the files that cite it, in short.

| Branch | Result | Why |
|---|---|---|
| `design/vscode-cto-panel` | pass | no cited commit; its file is in the extension repository |
| `feature/vscode-cto-panel` | pass | no cited commit; its tree is the extension repository's ba7d839 |
| `issue/atrio-20261214-11-standard` | **keep** | 9d42ddc, db5e4e0, e73d585 (its head): -11's lane file and reviews, the backlog |
| `issue/atrio-20261215-1-guardforms` | pass | no cited commit; replaced by `-r2`, merged at e212cc8 |
| `issue/atrio-20261215-2-readme` | **keep** | 62a314f (its head), 0969f53, 7b33d69, bea7cff, ef131ea: the README go, picks, reviews |
| `issue/ceo-trio-20261211-1-claude-md` | **keep** | 33df433 (its head), 37f9bf8: two decisions and two reviews |
| `issue/ceo-trio-20261211-2-atrio-skill` | **keep** | c6bf79f (its head), 7b3b7da, 51d9fa2: brief 2, its reviews, the backlog |
| `issue/ceo-trio-20261211-2-persistence` | **keep** | 5210f91 (its head, "lane P parked"), 0376e28: the TL state, brief 2 and 4's lane files |
| `issue/ceo-trio-20261211-4-governing` | pass | no cited commit (8 uncited commits) |
| `issue/ceo-trio-20261211-4-governing-2` | **keep** | 80fc4a7 (its head): its review and brief 4's lane file |
| `issue/ceo-trio-20261211-4-governing-3` | **keep** | 9436e34 (its head), 0b2cd9f, 19d0678, a1e8ce2: the governing go, the cut-over record |
| `issue/ceo-trio-20261211-4-governing-tests` | **keep** | b04e0c8 (its head): a review |
| `issue/ceo-trio-20261211-4-rehearsal` | **keep** | e46fb97: brief 4's lane file |
| `issue/ceo-trio-20261211-4-rehearsal-2` | **keep** | 195f581, 66446e9, ba23785: brief 4's lane file, consult n4 |
| `issue/ceo-trio-20261211-4-rehearsal-3` | **keep** | c8daf52: brief 4's lane file |
| `issue/ceo-trio-20261211-4-rehearsal-4` | pass | no cited commit |
| `issue/ceo-trio-20261211-4-rehearsal-5` | pass | its only cited commit, 6539f99, is also on `rehearsal-6`, which is kept |
| `issue/ceo-trio-20261211-4-rehearsal-6` | **keep** | b21c66a (its head): the cut-over records, a decision |
| `issue/ceo-trio-20261211-4-rename-script` | pass | its cited 03575e3 and 878e4b4 are also on `rename-trial-3`, which is kept |
| `issue/ceo-trio-20261211-4-rename-trial` | **keep** | 6d7c54c (its head): brief 4's lane file, consult n4 |
| `issue/ceo-trio-20261211-4-rename-trial-2` | pass | its cited 03575e3 and 878e4b4 are also on `rename-trial-3`, which is kept |
| `issue/ceo-trio-20261211-4-rename-trial-3` | **keep** | 8d615af (its head), 03575e3, 878e4b4: consult n4, reviews |

**8 pass and 14 are kept.** No branch in the list has a worktree. Six of the eight have a local branch here, which goes
with the remote one.

## Lane states
- 2026-12-17: checked (above). Before the deletion: 30 remote branches and 59 local ones.
- 2026-12-17: **the 8 that passed are deleted** on GitHub, and their 6 local branches with them. Nothing had a worktree.
  Counts: remote branches 30 to 22, local branches 59 to 53. After the deletion, all 32 cited commits are still on a
  remote branch (`git branch -r --contains`, one by one).

## Report
- **Definition of Done:** met. The check for each branch is above, the two `vscode-cto-panel` branches included. The
  8 that passed are deleted, remote and local. The 14 that failed are kept, with the reason for each. The counts are
  above.
- **Merged:** nothing; there was no code.
- **Cost:** the TL window only, **7.0M measured** from 07:34 to 07:47 UTC (transcript, all four fields), against 2M
  central and a 3M ceiling. That is past 1.5x. A first line here said about 1.5M; it was a guess, corrected forward
  by the measure. The span also holds the TL's state file and three messages on other briefs, so this brief's own
  share is about 6M. The cause: each request of this window re-reads about 250k tokens of context, and the check took
  about 25 requests. A sub-agent on Sonnet would have cost less than this window.
- **Docs made untrue:** none.
- **Findings outside the lanes:**
  - **The 14 kept branches stay until their cited commits live elsewhere,** for example under archive tags. That
    choice is the CTO's.
  - **For item 87's rest, if the merge tool is to delete merged branches:** a merged branch's commits are on main, so
    deleting it loses nothing. A replaced, unmerged one (`-r2` lanes) needs this check first.
  - **This check misses commits cited only by short ids under 7 characters,** and records outside `board/` and
    `docs/`.
- **Not done:** nothing.
