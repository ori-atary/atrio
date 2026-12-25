# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-25 05:13 UTC: **booted again after the compaction; three agents and the merge of short186 run.** The directive `board/decisions/2026-12-25-directive-atrio-2-10.md` rules (read it again: changed at 02:36, 02:47 and 02:51 local): normal work goes through to the merge, ATRIO's own rules and releases need the CEO's second yes; finish what is in work, start nothing new beside briefs `atrio-20261225-1` and `-2`. Until the CEO's short window I write no code. The engine is not adopted. Seat generation 3.

**The line owed by 06:00 UTC is sent (`-2/tl/5`). Still owed: one line when the meeting window is on `main`. The CEO sleeps; what needs the CEO waits.**

**NEXT, in this order:**
1. **The row of merges** (point 6), one after the other with `--on-github`, about 15 minutes each: short2 and short150 are in; **Asks1 (b49ac73f), short186 (bc1cfbf4) and GuardFit (cc706d37) are in, the tag `before-2.10` is set; the MEETING WINDOW runs since 05:07 UTC** (GitHub's limit of questions can hold it for half an hour: the tool waits by itself). GuardFit is pushed at c856b77e (`atrio-20261223-3/cto/2`: that branch alone; hard line 1, no open guard gap in a push, stands for all others; the tool takes no `--local-branch` with `--on-github`). short186, request 1, the meeting page (49ef4708) and the meeting window bring a skip that Wait's list (`tools/test_known_skips.py`) lacks: Three stand rebased with the lines on branches `<old name>-r2`: short186 29942ebdcf8840fdd49f1555387483d9aed10cca (PASSED, recorded), the meeting page b50f277d5775ac5bb4ded546697ae02749a7c8d7 (PASSED, recorded), request 1 3ca97dd0d54992f911f8cdd31b58ef02e32e8739 (local); a short look runs at each (request 1's is done: private record). **Then: Meeting, the log (run green), request 2 last (it conflicts in one table cell of docs/architecture.md with main, the log and the meeting window: rebase it ONCE at the end as `-r2`, short look; request 1 waits, point 2), short1 (`issue/atrio-20261223-1-short1` 0e2ade2135a2f9abce8f4652af4afdbcb51c9742, PASSED, recorded; public run green); the meeting window as soon as it is proven, and the tag `before-2.10` on `main` just before it (it is the first 2.10 change).** The other heads have green runs and do not conflict. Before each: a Merging line pushed. Few board pushes in a merge's last minutes, and no commit unpushed then. "Released" to CTO and Architect after the row.
2. **Request 1 of `atrio-20261225-1`** (the guard): **WIDENED by one small piece (`-1/cto/11`), same branch, one merge, ALL LOCAL until the merge, the full suite too; the way is the Architect's (`/architect/4`, `<private>/team-engine/request1-gap-answer.md`); BUILT at 0043b04ca648f62434afb6d91548fe3cf70a8695 (part B alone on top of a5ebe78f28c128450ec7fc041f7def6d33431bb5, can be taken off); two readers FAIL there (private records); mended at **2aadc29cc91614f0f05ae15103e0019a310c81ab**; two fresh SHORT looks since 05:01 (`<scratchpad>/tl/briefs/review-req1-short.md`): B says FAIL, one must-fix of five lines with a tried fix (PRIVATE: `<private>/team-engine/request1-review-2aadc29c-af7379b5.md`); **NEXT after the boot: a fresh Opus agent mends it with A's findings (frame: `<scratchpad>/tl/briefs/req1-mend5.md`), one fresh short look, then the merge with the FULL SUITE HERE, no `--on-github`**; **live try 18 of 18 right**; records go to `<private>/team-engine/` ONLY (never `rec.sh`); then my live try (as Team lead and worker: a deeper worktree, `git init` inside one, a normal write), then the merge with the full suite here; the meeting window stays ahead** (why: `<private>/team-engine/request1-gap-note-3ca97dd0.md`). PASSED at 12bb28b6 and, rebased, at 3ca97dd0; live try 9 of 9; to merge as `issue/atrio-20261225-1-build-r2` (LOCAL). Its records are private: `<private>/team-engine/request1-review*`. Just before its merge (after GuardFit and the tag; push the branch only if its reader found no open gap shown) push the record of the new head, the three older ones after it. Then one line to the CTO, who asks the CEO for the short window.
3. **Request 2** (verdict by program): PASSED both rounds at a8c185fee5201cff8391bc4ae21ab113b8eea29e: merge last in the row. Every record from now by `.worktrees/atrio-20261225-1-verdict/tools/record_review.py <id>`.
4. **Brief `atrio-20261225-2`, the meeting window,** before requests 4, 3 and 5: three rounds FAIL (recorded), mended at 2cb9cd26a00177791a850e9ac9f360361af34dca on `issue/atrio-20261225-2-meeting-r2`; both readers FAIL there on the same ONE narrow point (recorded); mended at 6eb051795bd4d6974d2de53532fe421727ce1e7d; two SHORT looks there: one FAIL (one more odd pattern), one PASS (recorded); mended at 32f1c16ddfa23573801b6f69b6842750956332f8 (strict pattern rule, WebSearch's `mode`); **PASSED there (recorded)**; all six proofs held on 6eb05179; and on 32f1c16d noprogram, full, meeting: **THE PROOF HOLDS**; its merge runs (tag set); then one line to the CTO; the public run read; page text `<private>/team-engine/words-210/atrio-meeting.md` compared once more; what only the proof can confirm: also in ae7236fabec060c6d's report, the PROOF (script ready, not run: `<scratchpad>/glive/proof.py <commit> <name> full|noprogram|nodeny|broken|timeout|meeting`; no benchmark run before 08:00 local, `-1/cto/10`), parts 1 to 5 of `designs-210/6-meeting.md` by me alone (capped form, scratch project, CEO-41 yes, never beside a benchmark run), merge, one line to the CTO.
5. **Requests 4, 3, 5** (designs there): by me once request 1 is on `main` and the short window has opened it (CEO-37 yes); two rounds each. 4 and 5: one live hand-over test on their joined head, Linux sign-in (CEO-40 yes), the bench asked first. No second yes needed for the five (`/cto/8`). All must hold with several Team leads, `tl-<name>` (`/cto/9`).
6. **Merges, serially:** `tools/merge.py <branch> <full head> --brief <id> --on-github`. **2.9 gets no release (CEO-36); before the first 2.10 change merges, the tag `before-2.10` on `main`** (the installer takes only `v<numbers>`).
   - brief `atrio-20261223-1`: short186 04e2f9a89e6ff3dd36ac73fe00136f83af6f4adb, then short1 (point 1);
   - brief `atrio-20261223-4`: `issue/atrio-20261223-4-asks1` PASSED at e4092372bb5fa4325688ad94c8a044b7a05a610e (recorded); tell the CTO (he moves the waiting asks into files in one go);
   - brief `atrio-20261223-6`: the meeting page, `issue/atrio-20261223-6-meeting-r2` (it changes the roadmap page's `check.py`, as 73 does: join them);
   - brief `atrio-20261223-3`: GuardFit c856b77ec5c601db2e70ccd3cfeb338753ab4ef7, ready;
   - Retro 3bbb7036c0779073c25aa8f32b2b9eea02da6cc5: with the CEO's go, after one run from an installed copy.
   The panel in VS Code reads nothing that Asks1, Meeting or the log break (lane file of `atrio-20261223-4`).
7. **Larger piece A** FAILED its first reading (recorded, seven must-fixes) and is **cut in two**: the search for private text alone on `issue/atrio-20261223-1-private` (task `<scratchpad>/tl/briefs/private-search.md`), then two readers; the old tests: the Architect answered (`/architect/301`: name every changed old test, run none; `<private>/team-engine/larger-a-answer-2.md`), the CTO's yes: `/cto/51`; ranks BEHIND the meeting window, brief `-20261225-1` and the log; after ten merges one line to the CTO on finds and cost. The whole as it was: `issue/atrio-20261223-1-premerge` BUILT at 0ad3cd8ca0864e4ec6a3befca7b79160cca30a68 (a7ef49914beadc5ac, 262k tokens: do not wake it); its public run still to be read. Challenge for the readers: an hour for a change of the merge tool's own tests. This machine's private list is written and tried (config folder, `atrio/private-text.txt`; unseen by worker and readers).
8. **Larger piece B,** the log of decisions: made smaller by the ruling `/cto/2` of its brief, built at fbfb5b7e on `issue/atrio-20261223-6-log2` (on Asks1's old head; joins the new one); PASSED WITH MINORS there (recorded); all mends done at 71d9589ce55ae408c6b1ad117188db6b1ffaadb6; PASSED WITH MINORS there (recorded); read its public run 51717408132; merges after Asks1; then `atrio_log.py write` on `main`.
9. **Short piece 73:** two FAILs (6fda6445, 7e2886a9); a half-done mend lies uncommitted in `.worktrees/atrio-20261223-1-short73`. After the above a fresh worker: one table for all fields that the page's script reads, empty values not skipped, no browser for the altered-plan comparison; then a third reader; fails that too, it is not merged.

**The parked engine (nothing starts on it, NO branch of it is ever pushed; backup `<private>/team-engine/backup-20261224/`):** There 0d3ecb9b41e702d9af024eb16d2cde9dd2dfef45, Never 505dc40bffeaa1022252d0d08732eff019fc23a4, Reply 44ea8c57 and 4c5d45ba, Owed 2298b6d1 or later, Delivery 23a238a56d655b16c404a43af318f395cc315942. No engine test on Windows. `<scratch>/step0` stays UNTOUCHED.

## Decisions and where each is recorded
- Lanes, contracts, minutes: `board/briefs/<brief>/lanes.md`. Workers Sonnet 5.6 medium, reviewers Opus 5.6 high; Opus for a worker after a failed round or a risky piece.
- **Never pushed:** every engine branch, request 1's branch until GuardFit is in and it was read for open gaps, GuardQuote28 (e68c2105), GuardGaps171 (8d5005af). No detail of a guard gap and no benchmark figure in anything pushed. No lab run spends on the benchmark's key.
- **One headless browser at a time,** time limit, its whole process tree ended and seen gone: in every agent's task (`common.md`).
- Keep the 12 local `ceo-trio` branches and `.worktrees/atrio-20261216-2-spend`.

## Work in flight (agent task ids, brief ids)
- **Draining since 05:03 UTC** (short-step line): no new sub-agent; hand-over when the two have ended, at 330,000 tokens, or by 05:43 UTC. The two: abee82f5cdc7ce044 (reader, `issue/atrio-20261225-1-build-r2`, local), a50f6a1b39abf1f6f (worker, `issue/atrio-20261223-1-private`).
- b240vic6k, the merge of the meeting window. abee82f5cdc7ce044, short look A at request 1's small piece (2), never pushed. An older gap beside it: `<private>/team-engine/request1-gap-note-0043b04c-*.md` and `request1-mend5-report.md` (told to the CTO, `-2/tl/5`). The meeting window's proof is done, outputs `<scratchpad>/proof/b-<variant>.txt` and `c-` (full, nodeny, broken, timeout HELD; noprogram held but for the reader's wall, its judge crashed on a script fault, mended: run it again on the last head; meeting held, but WebSearch was refused), folders `<scratch>/atrio-meeting-proof/` (full first; ALL ended by 05:55 UTC). a50f6a1b39abf1f6f, the private search (7).
- For a quiet PC or `--on-github`: PR 14's merge run (its verdict stands); PR 11 at f0d628ba0821d570c7d432ee1c85d5b77359194e (correct its text on the worktree removal).
- Not started, by the directive, only when the CTO says so: PR 16's review (df53066f5f8c91589f523300e9b2285e11531d27); PR 13; MergeFast's page; brief 6's "Left for the backlog"; old worktrees. A signing run: `<scratchpad>/signing-prep.md`.

## Messages received, not yet handled
- None.

## Messages sent, not yet acknowledged
- None.

## Message ids handled since the last hand-over
- `atrio-20261225-1/cto/1` to `/11`, `/architect/1` to `/4`; `atrio-20261225-2/cto/1`, `/2`, `/architect/1`; `atrio-20261223-6/cto/2`; `atrio-20261223-3/cto/2`; `atrio-20261223-5/architect/3`, `/4`; `seat/architect/65`, `/66`, `/68`, `/71`, `/73`; `seat/cto/stop-1`, `-2`, `/52`, `/53`; `atrio-20261223-1/cto/26` to `/51`, `/architect/299` to `/301`.
- Mine, up to: `atrio-20261225-1/tl/10`, `atrio-20261223-3/tl/2`, `atrio-20261225-2/tl/5`, `atrio-20261223-1/tl/308`, `atrio-20261224-3/tl/21`, `seat/tl/57`, `atrio-20261223-6/tl/1`, `atrio-20261223-5/tl/12`, `atrio-20261223-4/tl/8`, `atrio-20261222-21/tl/8`, `atrio-20261222-6/tl/52`, `atrio-20261222-17/tl/6`.

## Messages drafted, not sent
- None.

## Files outside the repo
- Keep, never publish: `<scratch>/atrio-guardquote28-private/`, `gg171-*`, `gq28-*`, `atrio-linux-*`, `atrio-signing-v272-*`, `atrio-named-*`. `.claude/settings.local.json.bak-*` is not mine.
- `<scratchpad>/tl/briefs/`: the frames. `<scratchpad>/tl`: `mem.py`, `close_edges.py [kill]`. `<scratchpad>`: `lane.py <brief> "<text>"`, `last.py <agent id> <file>`; a compaction: `.worktrees/atrio-20261223-1-short150/tools/atrio_spend.py compacted <id>`.

## Honest misses
- Twice in one night I typed the interpreter with `-`; the guard refused it. Short1 was sent to its merge with a red public run that nobody had read: read the run of each head before its merge.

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
