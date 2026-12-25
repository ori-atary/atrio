# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-25 03:16 UTC: **compacted and booted again in place (handed over 01:11); lane Wait is merged, the row of short merges begins.** The directive `board/decisions/2026-12-25-directive-atrio-2-10.md` rules (read it again: changed at 02:36, 02:47 and 02:51 local): normal work goes through to the merge, ATRIO's own rules and releases need the CEO's second yes; finish what is in work, start nothing new beside briefs `atrio-20261225-1` and `-2`. Until the CEO's short window I write no code. The engine is not adopted. Seat generation 3.

**OWED by 06:00 UTC (08:00 local) on 25 December: one line to the CTO on the meeting window, requests 1 and 2 and the merges (`-2/cto/2`). The CEO sleeps; what needs the CEO waits.**

**NEXT, in this order:**
1. **The row of merges** (point 6), one after the other with `--on-github`, short2 merged at 42ea4d38; short150 runs since 03:02 UTC. Short1 was refused (red on macOS), mended at 0e2ade2135a2f9abce8f4652af4afdbcb51c9742; PASSED WITH MINORS there (recorded); its public run is still to be read; it goes last. **The order now: short150, short186, GuardFit, the tag, request 1, request 2, Asks1, Meeting, short1; the meeting window as soon as it is proven.** The other waiting heads have green runs (read 02:44). The waiting branches do not conflict, tried in pairs; short186 holds short2, request 2 holds short150. Look at `git log origin/main`, the lane file of `atrio-20261223-1` and `gh run list`. CTO and Architect hold everything outside `board/` until "released". Lane Wait is merged at f6500bc0, "released" sent (`-5/tl/12`).
2. **Request 1 of `atrio-20261225-1`** (the guard): PASSED at 12bb28b60a1a9a670b4f73d91f7231fa8d8df487 (LOCAL), live try 9 of 9. Its records are private: `<private>/team-engine/request1-review*`. Just before its merge (`--local-branch`, after GuardFit and the tag) push `request1-review3-12bb28b6.md` as `board/reviews/issue-atrio-20261225-1-build-12bb28b6-a55afa26.md`, the two older ones after it. The CTO still gets a pointer to `request1-review2-private.md`; one line to the CTO, who asks the CEO for the short window.
3. **Request 2** (verdict by program): PASSED both rounds at a8c185fee5201cff8391bc4ae21ab113b8eea29e (one filed, one named in the lane file): merge after short150, with the tag of point 6 first. Every record from now by `.worktrees/atrio-20261225-1-verdict/tools/record_review.py <id>`.
4. **Brief `atrio-20261225-2`, the meeting window,** before requests 4, 3 and 5: rounds 1 and 2 FAIL (52ab423a, 5015519b; the second recorded, text `<scratchpad>/rev-mw2.txt`); mended by plainer rules at 4411821ea1758fff957bdd4e1a4855c73bec6348 on `issue/atrio-20261225-2-meeting` (aa4ea37ad46f819d6, ended). **START FIRST after the boot:** a THIRD reader of the whole, told of no finding (prompt: `<scratchpad>/tl/briefs/review-mw3.md`); its public run read; page text `<private>/team-engine/words-210/atrio-meeting.md` compared once more; what only the proof can confirm: also in ae7236fabec060c6d's report, the PROOF (script ready, not run: `<scratchpad>/glive/proof.py <commit> <name> full|noprogram|nodeny|broken|timeout|meeting`; no benchmark run before 08:00 local, `-1/cto/10`), parts 1 to 5 of `designs-210/6-meeting.md` by me alone (capped form, scratch project, CEO-41 yes, never beside a benchmark run), merge, one line to the CTO.
5. **Requests 4, 3, 5** (designs there): by me once request 1 is on `main` and the short window has opened it (CEO-37 yes); two rounds each. 4 and 5: one live hand-over test on their joined head, Linux sign-in (CEO-40 yes), the bench asked first. No second yes needed for the five (`/cto/8`). All must hold with several Team leads, `tl-<name>` (`/cto/9`).
6. **Merges, serially:** `tools/merge.py <branch> <full head> --brief <id>`, with `--on-github` once Wait is in; a Merging line first, CTO and Architect told (nothing outside `board/`), "released" after. **2.9 gets no release (CEO-36); before the first 2.10 change merges, the tag `before-2.10` on `main`** (the installer takes only `v<numbers>`).
   - brief `atrio-20261223-1`: short150 22e6e7dd2d533534e08af9272c3397a6b0ffcffd, then 186 (`issue/atrio-20261223-1-short186`) 04e2f9a89e6ff3dd36ac73fe00136f83af6f4adb;
   - brief `atrio-20261223-4`: `issue/atrio-20261223-4-asks1` PASSED at e4092372bb5fa4325688ad94c8a044b7a05a610e (recorded); tell the CTO (he moves the waiting asks into files in one go);
   - brief `atrio-20261223-6`: `issue/atrio-20261223-6-meeting` 49ef4708ffe5bce161086cb839cfd2d260eb6a23 (Wait's list of known skips takes its node skip; it changes the roadmap page's `check.py`, as 73 does: join them);
   - brief `atrio-20261223-3`: GuardFit c856b77ec5c601db2e70ccd3cfeb338753ab4ef7, LOCAL (yes, `/cto/50`): live checks done, the difference read, nothing private in it; `--local-branch --on-github`; a go record if the tool asks;
   - Retro 3bbb7036c0779073c25aa8f32b2b9eea02da6cc5: with the CEO's go, after one run from an installed copy.
   The panel in VS Code reads nothing that Asks1, Meeting or the log break (lane file of `atrio-20261223-4`).
7. **Larger piece A,** the checks before a merge: `issue/atrio-20261223-1-premerge` BUILT at 0ad3cd8ca0864e4ec6a3befca7b79160cca30a68 (a7ef49914beadc5ac, 262k tokens: do not wake it); its public run still to be read. Challenge for the readers: an hour for a change of the merge tool's own tests. Now I write this machine's private list (`atrio/private-text.txt` in the config folder; form: `docs/merge-tool.md` of that branch), unseen by worker and readers; two readers, up to three rounds.
8. **Larger piece B,** the log of decisions: two rounds failed; made smaller by the ruling at the end of `board/briefs/atrio-20261223-6.md` (`/cto/2`) and built at fbfb5b7ef8b50ee8efb6fddd062cf750425fcd05 on `issue/atrio-20261223-6-log2` (on Asks1's old head 8df22098; joins cleanly with the new one); public run 51707709475 still to be read; PASSED WITH MINORS (recorded); ac46e69dc54e79a1b mends three small points, then a short look at the new head; a must-fix after that: both columns go, only the finding is merged; merges after Asks1; then `atrio_log.py write` on `main`.
9. **Short piece 73:** two FAILs (6fda6445, 7e2886a9); a half-done mend lies uncommitted in `.worktrees/atrio-20261223-1-short73`. After the above a fresh worker: one table for all fields that the page's script reads, empty values not skipped, no browser for the altered-plan comparison; then a third reader; fails that too, it is not merged.

**The parked engine (nothing starts on it, NO branch of it is ever pushed; backup `<private>/team-engine/backup-20261224/`):** There 0d3ecb9b41e702d9af024eb16d2cde9dd2dfef45, Never 505dc40bffeaa1022252d0d08732eff019fc23a4, Reply 44ea8c57 and 4c5d45ba, Owed 2298b6d1 or later, Delivery 23a238a56d655b16c404a43af318f395cc315942. No engine test on Windows. `<scratch>/step0` stays UNTOUCHED.

## Decisions and where each is recorded
- Lanes, contracts, minutes: `board/briefs/<brief>/lanes.md`. Workers Sonnet 5.6 medium, reviewers Opus 5.6 high; Opus for a worker after a failed round or a risky piece.
- **Never pushed:** every engine branch, GuardFit, request 1's branch, GuardQuote28 (e68c2105), GuardGaps171 (8d5005af). No detail of a guard gap and no benchmark figure in anything pushed. No lab run spends on the benchmark's key.
- **One headless browser at a time,** time limit, its whole process tree ended and seen gone: in every agent's task (`common.md`).
- Keep the 12 local `ceo-trio` branches and `.worktrees/atrio-20261216-2-spend`.

## Work in flight (agent task ids, brief ids)
- ac46e69dc54e79a1b: above; told at 03:14 UTC to finish its phase, push, report in their last commit message and end (drain; branches in points 4, 7, 8). After the hand-over it is resumed, or a fresh one goes on from the branch.
- For a quiet PC or `--on-github`: PR 14's merge run (its verdict stands); PR 11 at f0d628ba0821d570c7d432ee1c85d5b77359194e (correct its text on the worktree removal).
- Not started, by the directive, only when the CTO says so: PR 16's review (df53066f5f8c91589f523300e9b2285e11531d27); PR 13; MergeFast's page; a live test of Monitor and the hook; brief 6's "Left for the backlog"; old worktrees. A signing run: `<scratchpad>/signing-prep.md`.

## Messages received, not yet handled
- None.

## Messages sent, not yet acknowledged
- None.

## Message ids handled since the last hand-over
- `atrio-20261225-1/cto/1` to `/10`, `/architect/1` to `/3` (one point more, it stands in design 5); `atrio-20261225-2/cto/1`, `/2`, `/architect/1`; `atrio-20261223-6/cto/2`; `atrio-20261223-5/architect/3`, `/4`; `seat/architect/65`, `/66`, `/68`, `/71`; `seat/cto/stop-1`, `-2`, `/52`, `/53`; `atrio-20261223-1/cto/26` to `/50`, `/architect/299`, `/300`.
- Mine, up to: `atrio-20261225-1/tl/7`, `atrio-20261225-2/tl/2`, `atrio-20261223-1/tl/306`, `atrio-20261224-3/tl/21`, `seat/tl/54`, `atrio-20261223-6/tl/1`, `atrio-20261223-5/tl/12`, `atrio-20261223-4/tl/8`, `atrio-20261222-21/tl/8`, `atrio-20261222-6/tl/52`, `atrio-20261222-17/tl/6`.

## Messages drafted, not sent
- None.

## Files outside the repo
- Keep, never publish: `<scratch>/atrio-guardquote28-private/`, `gg171-*`, `gq28-*`, `atrio-linux-*`, `atrio-signing-v272-*`, `atrio-named-*`. `.claude/settings.local.json.bak-*` is not mine.
- `<scratchpad>/tl/briefs/`: the frames. `<scratchpad>/tl`: `mem.py`, `close_edges.py [kill]`. `<scratchpad>`: `lane.py <brief> "<text>"`, `last.py <agent id> <file>`; a compaction: `.worktrees/atrio-20261223-1-short150/tools/atrio_spend.py compacted <id>`.

## Honest misses
- Short1 was sent to its merge with a red public run that nobody had read: read the run of each head before its merge.

## Lessons
- After the second FAIL on one place, change the rule: fewer exceptions, not more forms.
- `git fetch`, `git log origin/main..main`, then the push in its own call; `[skip ci]` only on board-only pushes; commit by named path in a call of its own.
- Never name the start program in a shell command: the Write tool. State file last (gate 1), stamp from `date -u`.

## Local procedures
- Nobody but the merge tool asks GitHub's API: 60 unsigned questions an hour for this whole address, `gh` is not installed.
- Test runs in parts under four minutes; a worker's last commit message holds its hand-over; an agent idle over five minutes above 200,000 tokens is not woken but for a small rest; a worker reads only the output whose id it was given.
- Per piece in the lane file: minutes of talk, work, look and waiting; what the reader found, and whether it mattered.

## Checklist
- [ ] v2.8's final spend told.
