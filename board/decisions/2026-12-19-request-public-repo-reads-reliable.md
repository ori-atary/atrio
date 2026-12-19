---
date: 2026-12-19
kind: decision
---
# The CEO's request: make the public repository read as reliable as the work behind it

**The CEO's words** (2026-12-19, morning, a written request to the CTO after an outside read-only review of the
repository's history): "I don't want it to look like a big AI slope, but something that should sell reliability and
trustworthy." Priority: "before the v2.7 tag is announced to colleagues, and in any case before the v3 launch." Form:
"a request for a brief. The CEO asks for the outcome and its plan; the CTO decides how it is built and by whom."

**Default, recorded:** keep this repository public and keep its history; fix how the history reads. Never rewrite
`main`'s history, force-push `main`, or move or delete a tag.

**The outcome asked:** a stranger on launch day sees a short, readable `main` (product changes, one commit each, a
plain subject); a green badge from a public check that runs the suite, and a `main` only that check's pass can change;
a GitHub Release with plain notes for every tag; no stale branches; the board still public, one link from the README.

**The fixes, as ranked by the review:** 1, move the board's records off `main` (A an orphan `board` branch, B a
separate public repository, C batch the commits); 2, a public check with a badge; 3, protect `main`, after fix 1; 4,
GitHub Releases for every tag; 5, one commit per lane (squash); 6, delete merged and `ceo-trio` branches. Evidence of
done: under 10% record-only commits on a fresh day's `main`; a green public badge; a direct push refused by GitHub;
a Release per tag; no merged or `ceo-trio` branch left; a stranger's two-minute verdict recorded in their words.

**The CTO's reading** (checked on `main`, 2026-12-19 10:20 local): the review's facts hold. Since 2026-12-17, 547 of
751 non-merge commits change only `board/`; 45 remote branches, 12 under `ceo-trio`; no workflow; tags `v2.6` and
`v2.6.1` with no Release. Three points the review did not see:
- Gate 1 makes every role commit and push its state file before each turn ends. It is a main driver of the record
  commits, so option C means changing the gate, and option A moves the gate's target.
- Branch protection that requires a check refuses a direct push. The merge tool pushes its merges directly, so fix 3
  needs the merge road to land through pull requests, not only fix 1.
- Running the suite on Linux waits on backlog item 48 (ATRIO on Linux). The public check starts on Windows runners.

Backlog item 137. The brief follows the v2.7 tag; the CEO's choices on its first steps are asked separately.
