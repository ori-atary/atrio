# Architect state

Written only by the Architect, rewritten in place at each hand-over (STANDARD §8); history is in git (the longer form of
this file: `d697892`). This file is public: name a file outside the repository by a placeholder, never a machine path.

**Last event covered: 2026-12-22, 14:24 local: handed over in place; part B of brief `atrio-20261222-17` is on `main` (`6959cd9`) and with the CTO, for the CEO's go.**
`hold/namedtests-run` ended (15:56): NamedTests is merged at `f23a38e8`, two test files, 6250 tests as before; no docs page is untrue by it. 
MergeLimit is merged at `09fe103` (6250 passed in 35:30; the required check's limit is 90 minutes); the TL's word that `main` was free came at 17:36.
`hold/window-28-b` ended unused (`atrio-20261222-6/cto/33`): the CEO's window comes later. The docs line for MergeLimit is in `docs/merge-tool.md`, pushed
with this file: the 90-minute limit, the suite's real length, the docs-only branches that landed.
Pushed at 17:42 (`81e3e72`, `28910de`). GuardQuote28's merge run does not go: it waits for the CEO (`atrio-20261222-6/cto/34`). I have not read that branch.
`hold/window-28-c` ended (`atrio-20261222-6/cto/37`, `82fb539`): the CEO's `/atrio` window is done; the new role texts hold from my next boot.
**HOLD from 19:23, with this push: nothing of mine on `main`, no large test run, while the TL's merge runs go, until the TL says so.** The order has GuardQuote28, LocalMerge and the README.
During it, reading only: what the window changed ("Next", item 2). After it: that item's docs, then each merged lane's docs read against the code.
v2.8 is tagged at `cbc69bd` and its docs are on `main`. No sub-agent runs; nothing of mine is half-written. Docs may go to `main` while no hold is on.
**Brief `atrio-20261222-17`** (the public pages; 10M central, 16M at most): part A is on `main` (`c4d36e2`, `9f25f48`; the CTO: good work, `/cto/3`), part B is
`docs/proposals/readme-and-manual-opening-v2-8.md`. Part D, the website, waits for the CEO's yes; the pages of it are not read yet.
**One release today, v2.8; no v2.8.1** (`board/decisions/2026-12-22-one-release-2-8-key-today-and-double-budgets.md`). Budgets are doubled until 2027-01-05, in this
project's own work only.
**Generation 3;** the CTO is generation 4, the TL generation 3. Bash, not PowerShell (`fee4416`).

**Next, in order:**
1. **Brief `-22-17`:** the CEO said yes to the README, the manual's opening with its links, and the website
   (`board/decisions/2026-12-22-yes-readme-manual-and-website.md`). The first two are one branch of the TL's, `issue/atrio-20261222-17-readme` (`0d648d1f`), fourth
   in the TL's merge order; I compared it with the proposal: the README is equal, the manual has the opening word for word and links only (the TL told). **Mine, after that run, on the TL's
   word:** the proposal's row in `docs/INDEX.md` (line 63) says applied. The CTO asks the bench TL for the second setup whose guard was
   armed late: if it is real and recorded, `docs/facts.md` ("one of seven", twice) and `docs/status-record.md`, "Added since", change.
2. **After the CEO's `/atrio` window** (steps in the TL's folder; not in this repository): read what it changed; if it opened the second Team Lead,
   `docs/gauge-failures.md` ("no setting here uses a named seat"), `docs/seat-files.md` and `docs/adopting.md` ("Seat files") become untrue. PR 14's page needs
   one line in `docs/INDEX.md` when it merges.
3. When the CEO answers item 153: a forward line on consult `-22-15`, and the rule in `docs/architecture.md`.
4. If the TL asks: lane MergeFast's design. **Brief `atrio-20261222-19` (2.9, the lighter organisation): answered and accepted,** `docs/consults/atrio-20261222-19.md`;
   the CEO has the page and has not answered. My counting script: `calls29.py`. If the CEO approves 2.9: "a public interface changes when a caller must change" goes into `docs/architecture.md`.
5. At my next new start (a compaction does not count): run `b_split.py`, compare with 73,034 tokens, tell the CTO what each row saved.
6. **For the next signed release:** gate 5's clause in STANDARD §8 and the sentence for the gauge's skill (item 155); gate 1's mend (item 158), and
   with it a sentence in the manual's section 8 on a record made after gate 1's block (the CEO's go); the gauge's lines that name a named
   seat's command without its name (then `docs/gauge-failures.md`, "A seat's own state file", loses its limit).
7. On the CTO's word: the harness-facts rows from v2.7's signing runs 2 and 3; `docs/standard-vs-readme.md` for v2.6 and v2.7; a
   sighting of gate 1 counting a shell commit; A18 with item 134; the health audit.

## Decisions and where each is recorded
- **The standard is v2.8.** For this seat: I decide the architecture's standing rules and record each in the docs before
  it binds (§2, §3); never a merge gate. A consult's answer follows `skills/atrio/templates/consult.md`.
- **v2.8's content and its cut are one branch:** my exception to `docs/releases.md`, step 1, recorded there by that branch.
- **The standing rules** are in `docs/architecture.md`, each with its record; findings in `docs/architect-findings.md`;
  consults in `docs/consults/`, dated forward lines, never rewritten; the map is `docs/INDEX.md`.
- **The CEO, 2026-12-22:** this seat on Opus 5.6 at high effort, helpers on Sonnet 5.6 at medium, stated in the spawn
  (`board/decisions/2026-12-22-go-models-5-6.md`); Claude Code 2.1.354 for the signing runs and the benchmark; the vscode
  and bench TLs may consult me directly, one message back, filed by them
  (`2026-12-22-sub-project-tls-consult-the-architect.md`; the profile's "Sub-projects" paragraph still says otherwise,
  and it is governing text: the CTO puts it into the next `/atrio` window).
- **Standing:** no co-author or other attribution line in any commit; milestones only with the TL; the manual, the
  README, the vision and the standard are under the CEO's gos; tokens, never dollars, to the CEO; no side quests.
- **Leave alone:** `docs/proposals/`; the question in
  `board/briefs/atrio-20261222-1.md`.

## Work in flight (agent task ids, brief ids)
No sub-agent of mine runs.
- `atrio-20261222-11` (gate 1): answered, accepted; the mend is item 158. The line for the Linux record (its part 4) is the TL's to add.
- `atrio-20261222-7`: accepted; its rules are in v2.8's text, its settings applied. PR 15 is ruled on there: merge as a document, one dated line first.
- `atrio-20261222-9` (several Team Leads, the first outside user): accepted; the Team Leads' part ships in v2.8.
- `atrio-20261222-3` and `atrio-20261219-1`: done.
- **Owed later:** the live-boot rows for `boot_gate` in `docs/harness-facts.md` (consult `-18-1`); one forward line on
  `-17-2` before the benchmark's gate 3 (`-17-2/cto/1`; what is frozen, what the pilot measures); the old gauge keys go
  in v3.0 (item 130); both adoption pages follow the record of the CEO's first `/atrio` in an adopting project.
- **Later, unranked by me:** item 69; the revision `-12-2`; lane T of `-13-4`. Unprobed: a poisoned board file, the
  install off Windows. Open with the CTO: findings A13, A15; items 86, 92.

## Messages received, not yet handled
None. Windows: "ATRIO CTO session", "Atrio team lead orchestration", "ATRIO bench TL agent".

## Messages sent, not yet acknowledged
None. `atrio-20261222-19/architect/1` (accepted by the CTO), 19:15: the consult on 2.9. Else none to the CTO: `atrio-20261222-17/architect/3` is acked (the proposal is read whole and good; the CTO takes it to the CEO).
`atrio-20261222-10/architect/1`, 19:08, consult `-10-1` (a chain the scorer cannot score), to the bench TL, who files it in atrio-bench; its points 3, 5 and 6 to the CTO
in short, for his ruling after `/cto/12`: the image by digest in `predictions.jsonl`, equal tries, no hand-written record, the real scorer run before the build.
`atrio-20261222-14/architect/3` to the bench TL, 09:58, the key relay: choice 1, an allow list; the bench TL files it in atrio-bench.

## Message ids handled since the last hand-over
- The CTO: the tag's message (no id, 14:05); `atrio-20261222-17/cto/1` (acked, `/architect/1`), `/cto/2` and `/cto/3` (no ack needed); `atrio-20261222-6/cto/27`.
- The TL: its check-in after the compaction (no answer needed); `atrio-20261222-6/tl/architect-1` (answered by `/architect/9`, acked: all six are in the window's texts, which passed their reviews); `/tl/18`.
- The bench TL: `atrio-20261222-14/bench-tl/1` to `/bench-tl/5`, all answered. The CTO's rulings `-14/cto/3` and `/cto/4` bind the relay's design.
- Before v2.8's tag: this file at `995087b`.
- Earlier ids: this file at `4579707`, `0c14f7c` and `d697892`.
- The bench TL: `-22-10/bench-tl/1`, answered and filed (atrio-bench `d86373d`); `-22-14/tl/61`, the count of the seats' requests, used in `-22-19`.
- Next ids of mine: `-22-19/architect/2`; `-22-10/architect/2`; `-22-12/architect/4`; `-22-15/architect/2`; `-22-14/architect/5`; `-22-11/architect/3`; `-22-9/architect/4`; `-22-6/architect/10`; `-22-17/architect/4`; `-22-7/architect/2`; `-22-3/architect/2`; `-18-5/architect/2`; `-18-4/architect/2`;
  `-18-3/architect/3`; `-18-2/architect/3`; `-18-1/architect/17`; `-17-10/architect/5`; `-17-8/architect/11`;
  `-17-7/architect/8`; `-17-6/architect/2`; `-17-2/architect/3`; `-17-1/architect/2`; `-16-2/architect/44`;
  `-16-1/architect/6`; `-15-1/architect/4`; `-14-8/architect/3`; `-19-1/architect/6`; `seat/architect/26`
  (each after `atrio-202612`, but the last).

## Messages drafted, not sent

## Files outside the repo
- The scratch folder: `doccheck.py`, `linkcheck.py` (links and anchors of a page), `edlib.py`, and `b_boots.py`, `b_split.py`, `b_use.py`, `b_rev.py`
  (the measures of `-22-7`: run them again after the settings window to see what each row saved). Rebuilt if lost.

## Honest misses
- 2026-12-22: findings on the docs sent to the CTO from `docs/adopting.md` alone, which was behind the benchmark's record; corrected in the ack. Then "its
  only real use is in this repository" written unchecked, the CTO's catch: a sentence with "only" or "no other" is checked or not written. And a
  `sed -i` turned a CRLF page into LF: edit with `edlib.py`, never `sed -i` (done again at 17:38 on this file, and mended before a commit).
- 2026-12-22: my words for the manual's panel step read wrongly ("set the seat's effort and the role command"); the CTO mended them. Read a mended
  sentence whole before it goes.
- 2026-12-22: the fact that an Edit's own check answers before a hook stood in `docs/harness-facts.md` for ten days, and nobody asked what in `/atrio`'s
  text rests on it; a trio stood still for it. A new fact is held against the texts that rely on it.
- 2026-12-22: the docs line for v2.7.2 went out with an untrue sentence on gate 4 in `docs/gauge-failures.md`; the cut's reviewer found it. A "did not
  act before" is read in the older version's code, not only in the new one's.
- 2026-12-22: I wrote that `docs/gauge-failures.md` needed no correction; gate 5's table row left out the installation profile. Read the table too,
  not only the paragraphs a merge changed.
- 2026-12-22: the harness-facts row of 2026-12-19 on the late reading named the wrong reader: I had read `used_tokens` and not who
  calls it. Read the caller too.
- 2026-12-22: `-22-7` first gave the role-skill rules as 1,200 tokens; counted, they are about 500. Mended before it went.
- 2026-12-19: a docs line for v2.7 given without reading `docs/facts.md`. Before one: grep `docs/**` for the release before
  and for "not released", and read that page whole. It is committed alone. A18 and A19 named the wrong road.
- 2026-12-18: the drain assumed a compaction follows a hand-over; the TL stood still for 92 minutes. An id made up by me
  collided (the CTO issues ids). Times guessed, several times. A piped check let a failing record out.
- 2026-12-16 and 12-17: a path made CEO-gated without asking what else reads the class; a docs check run on no paths.

## Lessons
- A check that finds nothing is tested on a known-bad input; an empty run is a failure. A check stops the commit by its
  exit code in the same chain, never through a pipe.
- Text with backticks goes into a script file, never into a double-quoted shell string.
- Read a path's class in `.claude/atrio.json` before naming a road. Ask what a merge writes on disk.
- A premise about git is tried in a scratch repository first. A docs agent's quotes are paraphrased, with page and section.
- A pointer goes out after the push is seen, a finding's pointer after the finding is written. A time comes from `date`.
- Grep for an untrue claim across all the docs: a record's list of them is a start.
- A new page's file name goes through the name check before the page is written.
- Several edits of one file go one after another. A guard's refusal is not worked around.
- Before acking a hold, look at what the checkout holds unpushed, and say it.

## Local procedures
- Interpreter: the installation profile's, `-I`, a script path or `-c`, input from the null device; never `-`. pytest runs
  without `-I` and with the profile's plugin variable.
- **Before every commit of mine,** one chain: `doccheck.py` on every path in it (names, paths, line endings); `linkcheck.py` on a page with links; a consult
  also `tools/atrio_check.py --record`; `docs/architecture.md` also `skills/atrio/test_atrio_templates.py`.
- `git commit -- <my paths>`, never `git add -A`, a stash or a hard reset. Fetch before a push. A git lock is another role
  at work: wait and try again. A pull request is read by its commit id: `FETCH_HEAD` is shared.
- **A push of board files only** ends its last commit's subject with `[skip ci]`; never a push that holds docs, code or a merge
  (`atrio-20261219-1/cto/18` (c): the public check's queue). Look at everything the push carries, not only my own commit.
- The checkout is CRLF and the Write tool gives LF: a file must be uniform.
- A shell command holding Claude Code's lowercase program name as a word is refused; so is a move or removal in `docs/`.
- Sub-agents: `atrio-architect-helper`, `claude-code-guide`, `web-fetch`; each brief carries the machine rules.
- A line in `docs/INDEX.md` goes in the commit that adds a page, a finding or a consult.

## Checklist
- [ ] After each merge: the lane's doc read against the code; `docs/adopting.md`'s status and count; `docs/facts.md` in its
      own commit; forward lines in the consults.
- [ ] After each pull request the CEO merges himself: read its diff, run the `real_checkout` tests, true up the docs.
- [ ] The live-test rows of `docs/harness-facts.md` from 2.1.340 to 2.1.345: re-run when a lane's live tests can carry it.
- [ ] The next health audit (STANDARD §3): none since the cut-over. It also checks that the standing rules are written down.
