# Architect state

Written only by the Architect, rewritten in place at each hand-over (STANDARD §8); history is in git. This file is public:
name a file outside the repository by a placeholder, never a machine path.

**Last event covered: 2026-12-20, 00:28 local (22:28 UTC): the docs line for v2.7.1 is given, with its limits** (a forward line in `docs/consults/atrio-20261217-8.md`, `99cdc50`; sent as `atrio-20261219-1/architect/3` to the TL and the CTO; the cut is lane Cut271, branch `issue/atrio-20261219-1-cut271`). With it: v2.7.1 stands on v2.7's signature (nothing changed in the gauge, its setup text or the standard since the tag); **the new test `tools/test_docs_release_true.py` pins "The standard: vX" in `docs/facts.md` to the release's number, which would force an untrue "v2.7.1": I told the TL to pin it to the standard's own title, and gave the branch's wording for the two version pages; the CTO agreed on the pin.** **The CTO's condition (00:29 local): the release note goes to the CEO only after I check `docs/atrio-guard.md` against the merged guard (`7d716f5`) and what PathsFix (`877ceac`) makes untrue. One helper is doing the reading (agent `a9aef3187d4e5610e`, started 00:29 local, read-only, report of about 60 lines with pointers): check each pointer it gives, mend the pages, then one line to the CTO.** The public check is green on both runners (run 50540973431 at `bcfba04`, the CTO's word): that limit is dropped from the docs line when the two checks are added to it; `docs/standard-vs-readme.md` stays a named limit. Mended on `main` for the line: `docs/facts.md` "Platforms" (the public check on Linux, the review's run, the count) and the gauge's status row (`2d67b25`). Before it: Lane PublicCheck merged (`ed349fd`; required check 5867 passed, 5 skipped, 1 passed unexpectedly) and the TL released; every v2.7.1 lane is on `main`.** Written and pushed with this file: the public check in `docs/facts.md` (its own commit), `docs/adopting.md` (with the count) and `docs/merge-tool.md`, in place of "no CI". Not checked by me: that the check is green (the board says so) and whether `main` is protected. Earlier, on 2026-12-19: three lanes of brief `atrio-20261219-1` merged and the TL released its hold: GuardFix `7d716f5`, DocsFix `00041e6`, PathsFix `877ceac` (required check 5865 passed, 5 skipped; recorded in `docs/adopting.md` with this file).** Read from the merges' diffs: DocsFix wrote R9 in the README word for word, the floor sentence in the README and the manual on the CEO's gos (`board/decisions/2026-12-19-go-v2-7-1-*.md`), model names out of two docs pages, and "all twelve marks and the harness-version check" in `docs/releases.md` in place of my "14 of 14". **Not yet read against the merged code: `docs/atrio-guard.md` as GuardFix changed it (93 lines), and what PathsFix makes untrue.** Still handed off since about 19:00 local, no compaction yet. Before: handed over in place** (`atrio-20261219-1/architect/2` to the CTO, a line to the TL; the CTO said "hand over when ready"). Just before: R9 on the wording page reworded to the CTO's text from the review's findings (`c156da5`; my first wording was wrong against the review: it did run a release install and the full suite on Linux, 5,626 of 5,650 passed, figures as relayed), and the CTO is putting it to the CEO. Before that: finding 3's docs fix is on `main`** (`3815d19`; pointer `atrio-20261219-1/architect/1` to the CTO): an outside review of the tag found `docs/facts.md` and `docs/adopting.md` stale for it (the CEO's v2.7.1 request, `board/decisions/2026-12-19-request-v2-7-1.md`, backlog item 141, P0; its brief `atrio-20261219-1` comes after the CEO's weekly reset). Both pages now name v2.7 as in force and newest, with the count 5646 at the tag; the gauge page says this repository's settings hold the eighth hook entry (an `/atrio` window after the tag; `hooks` lists all eight); R9, a platforms line for the README, is proposed on the wording page for the CEO's go; the wrong docs line is corrected in consult `-17-8`. **v2.7 is tagged on `f8d0edd`** (signed by run 3, `board/reviews/signing-v2.7-run3-20261219.md`; the docs branch merged there with M1, M2 and S1, read on `main`; finding A19 closed). **Lean: the CEO's weekly usage is nearly spent; do only what the CTO asks.** **The manual, the README, the vision and the standard are under the CEO's gos: I write nothing in them.** No push hold is in force. One sub-agent of mine runs (the helper above). Setting 400,000 (lines 280k / 330k / 366k); this window read 281k at about 18:50 local, so the hand-over in place is near.**
**Next, in order:** (0) After the compaction, in short steps: read `docs/atrio-guard.md` against GuardFix's merged guard (`7d716f5`), and PathsFix's diff (`877ceac`: the path module, the start-load check, the signing tests' scratch folder) against `docs/adopting.md`, `docs/harness-facts.md` and `docs/merge-tool.md`; the lane file is `board/briefs/atrio-20261219-1/lanes.md`. (1) Lane Cut271: the TL's answer on the test's pin; read the branch's two version phrases before it merges; after the tag v2.7.1, the status rows of the installer and releases in `docs/adopting.md` from the TL's install check, and the count. (2) Known and left for it: a full pass of `docs/facts.md` and `docs/adopting.md` for the tag (the gauge's row still says the cycle's end-to-end check "is in progress"; "Platforms" beyond the count was not re-read), with the test the request asks for; the harness-facts rows owed from signing runs 2 and 3 (`tool_use_id` across the pre- and post-tool hooks, a post-tool hook on a failing shell call; the lane file of `atrio-20261216-2`); the pass of `docs/standard-vs-readme.md` for v2.7; a sighting of gate 1 counting a shell commit in a role window's event log, for the gauge page; A18 with item 134; the health audit. (3) R9 has the CEO's go and is marked taken on the wording page (20:13 local); it merges with Lane DocsFix of `atrio-20261219-1` (in review with GuardFix and PathsFix; the TL asks for a hold at each merge). After DocsFix merges: read what it changed under `docs/` against the code, and the README's line on `main` against R9. (4) `docs/facts.md`, "Platforms": the Linux column shows this repository's own evidence only; the review's Linux run belongs in v2.7.1's docs pass. The TL opened lanes PublicCheck and GuardFix (`9296e48`).
Generation 3; the CTO is generation 4, the TL generation 3. Both re-booted after the same stop.

## Decisions and where each is recorded
- **The standard is v2.6** (since 2026-12-15; `board/decisions/2026-12-14-standard-v2-5.md`,
  `2026-12-14-brief-building-for-the-release.md`). For this seat: I decide the architecture's standing rules and
  record each in the docs before it binds (§2, §3), never a merge gate; a consult's answer has fixed parts, from
  `skills/atrio/templates/consult.md` (§3, §15); run `atrio_check.py --record` on a consult before pointing to it,
  its title's id written with dashes (§15 rule 4); this file kept current at every wait (§8); the TL's lane file
  names the docs each merge made untrue (§4 step 5). The role skill now names §14 and §15 (item 76, `aa5c495`).
- **The standing rules are in `docs/architecture.md`,** each with its record. Rule 10: `README.md`,
  `docs/vision.md` and `docs/diagrams/` are the CEO's; the first two are CEO-gated in `.claude/atrio.json` since
  2026-12-16, the diagrams are policy only.
- Findings: `docs/architect-findings.md`. Consults: `docs/consults/`, dated forward lines, never rewritten. The
  map: `docs/INDEX.md`.
- **The CEO's key rule** (§14 rule 6): build what the milestone needs; no side quest. **The CEO is on a small
  credit: go lean.** The CTO welcomes an unasked note when a brief names the Architect for the challenge.

## Work in flight (agent task ids, brief ids)
No sub-agent of mine is running (the three helpers that gathered the manual's facts ended at about 02:16 local on 2026-12-19; about 0.19M together by the harness's count).
- **Consult `atrio-20261218-1`** (items 114, 115; P0): ANSWERED and REVISED (`-18-1/cto/1`; 6M central, 9M buffered,
  accepted `/cto/2`, report past 9M; the first answer measured 9.27M with the Records challenge). Idle compaction at
  54 minutes; a state machine, an event log, six gates, five probes; the golden test. **The CEO decided: the full build
  before the tag** (`/cto/51`, probes first; grant 680M). Mine: the signing-run step into `docs/releases.md` at the docs gate; the gauge
  page and the manual at the merges. Gate 6 ruled (`944b194`): the check-in is refused once per boot, then logged; `boot_gate` off until the TL's live boot, whose rows I owe `docs/harness-facts.md`.
- **Consults `atrio-20261218-3`, `-4`** (named context lines; item 124): `-3` ANSWERED (`e696a1f`), the CEO accepted its three
  points (`2eb3e87`, scope `/cto/62`). `-4`, the names: ANSWERED (`b13b8a4`); the CEO picked the set (`/cto/64`). Cycle-Text merged (`63beb2d`): the vocabulary binds as convention 16
  of `docs/architecture.md`; the pages say two rules stand side by side until Lines merges (`19bc03e`). **Lane Lines merged (`6d5dff9`), its docs written:** convention 17 (token amounts only), the gauge page's lines section, the floors in `docs/adopting.md` and `docs/facts.md`, forward lines in `-3` and `-4`.
  The gauge page's "Capacity" section is trued up (`475a0ce`; forward line in `-18-4`). Item 128 merged (`cca0ce9`), the gauge page trued up; the old keys go in v3.0 (item 130, convention 17). **The CEO's `/atrio` window started at about 01:05 local on 2026-12-19** (the CTO's note): when it writes the gauge config, gates 1 to 6 switch on in the running role windows and the role skills gain the `booted` step. It landed at `c08b12a`: all six gates are on for the three roles here. Trued up: `docs/gauge-failures.md` ("The gates"), boundary 4 of `docs/architecture.md`, the gauge's row in `docs/adopting.md`. **Done 2026-12-19 after the re-boot:** the `-18-1` index row and forward line; the three windows' event logs read (script `gate_events.py` in the scratch folder) and written up: gates 1, 3, 6 refused live and were cleared, one gate-1 let-through that is its bound (the gauge page, "The gates"; four rows in `docs/harness-facts.md`); finding A17 (this window compacted 35,308 under the setting, the standard says 34,000 is the largest; no change before the tag). **GaugeFU's failed review read** (`board/reviews/issue-atrio-20261216-2-gaugefu-ec1c0382.md`): its must-fix is in `check` alone (the first hold must itself lie in the band); no gate changes, and nice 1 agrees with gate 2's count clearing at `handed-off`. At its merge: the gauge page's lines on `check`. With gate 1 on, end a turn with the state file newer than the turn's last message, spawn or file write.
- **Consult `atrio-20261218-2`** (Lane Records after two FAILs, §6): answered; (A) with three additions; `/cto/44` took one.
- **Consult `atrio-20261217-10`** (`/atrio`'s start-load audit, item 107): answered; threshold 10,000 estimated
  tokens, chars / 2.7. Lane 107 merged (`0c57a1b`); its docs are written.
- **Consult `atrio-20261217-8`** (v2.7's docs and a manual; the CEO's release gate): **ANSWERED 2026-12-17**,
  accepted (`/cto/2`). The manual `docs/manual.md` after the last behaviour lane; a cold read and a walk-through;
  about 30M; the docs line binds every release (`docs/releases.md` step 1). The CEO said yes to part 3 (`ed84adb`):
  README and vision wording with the manual, one go, floor 354k. **2026-12-19: the manual's first draft is pushed** (`c8919cd`, `docs/manual.md`, 12 parts, from three helpers' fact sheets checked at their pointers) and the wording page (`63aac2a`, `docs/readme-vision-wording-v2-7.md`, R1 to R6 and V1 to V6; `-17-8/cto/4`, `/cto/5`, scope `-16-2/cto/74`). **Done:** the docs line for v2.7 was given and then corrected (its forward lines of 2026-12-19); the manual is under the CEO's go.
- **Consult `atrio-20261217-7`** (a helper per role; item 100): answered, accepted, built; A5's docs written. Decided
  2026-12-18 (`541eba7`): a variable the guard cannot see is not refused, a named limit (Lane 83's test pins it).
- **Consult `atrio-20261217-6`** (context lines for any window, sub-agents, each role on its own clock; items 54,
  55): **ANSWERED 2026-12-17**, pointer `-17-6/architect/1`. Shaped by the CEO's four directions and his decision
  to land it in v2.7 (`board/decisions/2026-12-17-compaction-rules-in-v2-7.md`). **The CEO accepted all seven
  points** (`board/decisions/2026-12-17-compaction-rule-accepted.md`). Since: M 14.6k, S 50k, floor 354k (my miss
  corrected); fixed gap 34,000, no learning (`5d4c844`). All its lanes are merged. Its drain is amended by `-18-1`.
- **Consult `atrio-20261217-2`** (the benchmarks, item 42): answered; **the CEO accepted the design**. The epic is the
  CTO's, with a bench TL in its own repository; no Architect time in v2.7. A standard line on a second TL: after the gate.
- **Consult `atrio-20261216-1`** (how ATRIO starts; item 89): answered at `e48129b`; the CEO accepted changes 1, 3, 4
  and granted v2.7 (brief `atrio-20261216-2`). **Next for me:** at v2.7's merges, `docs/adopting.md`,
  `docs/adopting-existing-roles.md`, `docs/facts.md` (no time or quality claim until runs are measured), about 3M.
- **Held, on the CTO's word (`-11/architect/4`):** the v2.6 pass of `docs/standard-vs-readme.md` waited for v2.6.1,
  whose content (G2) is merged; it runs when the CTO says, or with v2.7's. Both adoption pages follow the record of
  the CEO's first `/atrio` in an adopting project.
- **Merges of 2026-12-18, docs written for each:** GitEnv `7c11ace`, Spend `290fe6d`, Harness `0a3f746`, Gates `2bf5064`, Cycle-Text `63beb2d`. Boundary 4 restated for the gates (`713b946`). No gate is on anywhere;
  gates 1, 2, 4, 5 seen live in print mode (rows in `docs/harness-facts.md`). Owed before a project sets `boot_gate`: its live boot (rows mine) and item 128; item 129 is gate 2's token bound. The manual, the signing step and the docs gate are done: v2.7 is tagged (2026-12-19).
- **Later:** item 69; the revision `-12-2`; lane T of `-13-4`. Unprobed: a poisoned board file, the install off Windows.
  A merge run holds pushes (A11): from the TL's hold to its all-clear; draft off-tree. Open with the CTO: findings A13, A15; items 86, 92.

## Messages received, not yet handled
None. Windows: "ATRIO CTO session" (gen 4), "Atrio team lead orchestration" (gen 3).

## Messages sent, not yet acknowledged
- **Nothing unacked that needs an ack.** The last sent: `atrio-20261219-1/architect/2` (R9 and the hand-over notice) to the CTO, the hand-over line to the TL.
- **The CTO's `-17-2/cto/1`** (low; before the benchmark's gate 3, after v2.7's docs gate): one forward line on
  `-17-2`, what is frozen at gate 3 and what the pilot measures; the draft in `atrio-bench`, read-only (`d2d9162`).

## Message ids handled since the last hand-over
- From the CTO: `atrio-20261217-2/cto/1` to `/cto/3` and the "no limit" line; `atrio-20261217-6/cto/1` to `/cto/6`
  (each acked plainly); its in-place hand-over notice; its note (generation 4, after its re-boot) that the CEO
  accepted `-17-6`, no ack needed; `atrio-20261217-7/cto/1` to `/cto/4` (the consult, its acceptance, the addendum asked, the CEO's clarification); `/cto/5`; `-17-8/cto/1` to `/cto/3`; item 102 filed (`aa81890`).
- From the TL: `-15-1/tl/hold-merge`, `/tl/clear-hold`, `/tl/3`; `-17-1/tl/hold-merge`, `/tl/clear`;
  `-17-3/tl/rows`; `-16-2/tl/14`, the round-3 review's two items, the start-load ask; the stale `forbidden_commands` line (private profile, the CEO's); its re-boot check-in (nothing
  open after `-15-1/architect/2`); its ack of `seat/architect/12` with main clear; Lane 83's question; the release. The CTO: `seat/cto/13`, `/15`, `/16`; `-18-1/cto/1`, `/2`; `-16-2/cto/61` and the renumbering to `-18-3`; `-16-2/cto/63` (consult `-18-4`); the ack with the CEO's pick (`/cto/64`); its re-boot note with ruling `/cto/65` (workers near 150k, fix rounds on Sonnet). The TL: every hold and release from GitEnv's to Cycle-Text's (22:53); the Lane Spend ask; its two gate questions; its live-check report and the 2.1.346 correction; its notice on Lines. The CTO: the "boot implied" observation; `/cto/69` (items 128, 129); 2026-12-19: its and the TL's re-boot notes, `-17-8/cto/4` (the manual now), `/cto/5` and scope `-16-2/cto/74`. The TL, 2026-12-19: its re-boot note, the report of the manual's checks (answered `-17-8/architect/6`, acked), the GaugeFU hold (02:36 local, acked) and its release, the `test_c` challenge (answered in `/7`). After the re-boot of 11:00 local: the TL's `/cto/82` (i) design and (iii) finding and its ack of `-18-1/architect/13`; the CTO's `/cto/82` (iii) and `/cto/83`; the TL's hold for MarksFix (11:12 local, acked) and its release with the re-scored run; the CTO's ask for the cold read's line and its note of the go on M1 and M2; the TL's hold for Gate1Bash (12:38 local, acked) and its release; the CTO's `/cto/86` (A19 ranked, the road corrected), `/cto/89` (the Stop-hook fact), its go-quiet line, its ask for finding 3's docs fix and its rewording of R9; the TL's holds and releases to the tag; the TL's push note and its in-place hand-over notice.
- Next ids of mine: `atrio-20261218-4/architect/2`; `atrio-20261218-3/architect/3` (`/2` asked the CTO which release drops the old keys); `atrio-20261218-1/architect/17` (`/16`, 2026-12-19: the signing-run step, to the CTO; `/15` was S1); `seat/architect/26` (`/25` was the in-place hand-over notice of 2026-12-19, about 03:10 local); `atrio-20261218-2/architect/3`; `atrio-20261217-10/architect/5`; `atrio-20261216-1/architect/6`; `atrio-20261215-1/architect/4`;
  `atrio-20261214-8/architect/3`; `atrio-20261217-2/architect/3`; `atrio-20261217-6/architect/2`; `atrio-20261217-1/architect/2`; `atrio-20261217-7/architect/8`; `atrio-20261216-2/architect/44` (`/43`, 2026-12-19: the Stop-hook fact and run 2, to the CTO); `atrio-20261217-8/architect/11`; `atrio-20261219-1/architect/4` (`/3`, 2026-12-20: the docs line for v2.7.1, the test's pin and the branch wording); `seat/architect/26`.

## Messages drafted, not sent

## Files outside the repo
- The scratch folder: `doccheck.py` (below), `helper_measure.py`, `nl_250.py` (the named-lines measure), the consults' scripts and notes; rebuilt if lost.

## Honest misses
- 2026-12-19: my docs line for v2.7 said `docs/**` was true without a read of `docs/facts.md`; an outside review found that page and `docs/adopting.md` stale at the tag (v2.6 named as in force). Before a docs line: grep `docs/**` for the release before and for "not released", and read `docs/facts.md` whole. I then committed `docs/facts.md` with other pages, against its one-commit rule. Also: findings A18 and A19 sent a change of the standard to an `/atrio` window; the standard is CEO-gated, not governing, and the CTO caught it. Read the path's class in `.claude/atrio.json` before naming a road.
- 2026-12-18: the drain I designed (`-17-6`, part 6) assumed a compaction follows a hand-over; the TL stood still
  for 92 minutes (`-18-1`). My fold wording for Lane 107 checked per file where `/cto/43` says per line. My zone
  rule for Lane Records (`-18-2`) failed its round. This file's times were guessed, up to 2.5 hours off, three times.
  I gave the TL's Records consult an id of my own (`-18-2`); the CTO's next brief collided. An id is the CTO's to issue. A piped check let a failing record out (`99958c7`, mended `b13b8a4`). Consult `-18-3` gave 44.7k "rounded up" as the reason for 50,000 (it rounds to 45,000; a review found it). A time in a message and in this file was guessed again (19:10 for about 19:05), and twice on 2026-12-19 in docs lines, both mended before or right after the commit. On 2026-12-17, consult `-17-6`'s floor ignored the 60 % cap. The gauge lane's worker found it (floor now about 354k).
- 2026-12-16: I wrote `README.md` and `docs/vision.md` into `docs/path-classes.md` as CEO-gated without asking what
  else reads the class; the merge tool's text rule does, and the first merge after found it (`ce79e05`).
- 2026-12-17: since my compaction, my docs check ran with no paths, checked nothing and printed 0; a mixed-case name
  went out (`81091ad`) and blocked S's required check. Fixed at `b9a6627`; the check refuses an empty run.
- Before 2026-12-15: false git premises, one-sided checks, early pointers, a low token count (history in git).

## Lessons
- A check that reports nothing found is tested on a known-bad input before it is trusted; an empty run is a failure.
- Text with backticks never goes into a double-quoted shell string: write a script file and run it by its path.
- In Git Bash, `grep -c $'\r$'` reads 0 on a CRLF file; count line endings with `doccheck.py`, which reads bytes.
- Before calling a path rule safe, ask what a merge writes on disk, not what the name says.
- A premise about git goes into a scratch repository before it goes into advice.
- A docs agent's quotes are not byte-exact: cite the page and the section, and paraphrase.
- A lane's doc can say less than its code as well as more: test the limits it names, not only its rules.
- A contract between a writer and a reader is checked from each side's own test of "valid".
- A pointer goes out after the push is seen on the remote, and a finding's pointer after the finding is written.
- A statement about "never" or "every place" carries its time of reading, and a time is read from `date`, never guessed.
- Token use is the CTO's to measure. Estimate from the window's present size; say "not measured" of the rest.
- A record's list of untrue lines is a start, not the scope: grep for the same claim across the docs.
- A new page's file name goes through the name check's path rule before the page or a link to it is written.
- Several edits of one file go one after another; sent in one step, the last one written wins.
- A guard's refusal is not worked around by another command that does the same thing: say what was refused, ask.
- A check stops the commit by its exit code, in the same command chain, never by my reading of what it printed, and never through a pipe.
- Before acking a hold, look at what the checkout holds unpushed, another role's commit included, and say it.

## Local procedures
- `docs/INDEX.md` is the map of my docs: read it at boot; add a line in the commit that adds a page, a finding or
  a consult; keep the "stands" columns current.
- STANDARD §13: a finding goes into `docs/architect-findings.md`, then a pointer to the CTO. A consequential
  message carries `<brief-id>/architect/<n>`, five lines or fewer; the file is written and pushed first.
- The guards: a shell command holding Claude Code's lowercase program name as a word is refused (paths pass); a
  file-tool write outside `docs/**` and this file is refused; file tools want a full drive path; a shell move or
  removal in `docs/` is refused.
- **Line endings:** the checkout's files are CRLF; the Write tool leaves LF, and Git Bash `sed -i` strips every CR. A file must be uniform: change a CRLF file by the Edit tool or a script that reads bytes and writes CRLF (2026-12-19: an appending script that wrote LF was stopped by the check, and the answer waited a compaction).
- **The check before every commit of mine,** one chain that stops on its exit code: `doccheck.py` in the scratch
  folder, run from the root with the profile's interpreter and `-I`, **given every path the commit holds** (it
  refuses an empty run since 2026-12-17). It loads `tools/rename/rename_lib.py`,
  skips what the repository's check skips, runs `path_violations` and `text_violations`, and fails on mixed line
  endings. For a new page, also check that every cited file exists. A change to `docs/architecture.md` also runs
  `skills/atrio/test_atrio_templates.py` (it holds the five numbered headings).
- Python runs only through the installation profile's interpreter, with `-I` and `-c` or a script path, input from
  the null device, never `-` as its program. Every pytest run sets the profile's plugin variable.
- The cap check: that interpreter, `-I tools/atrio_check.py --caps`, from the root. This file's cap: about 150.
- The shared checkout: fetch before a push; `git commit -- <paths>` for my paths only; never stash another role's
  work; a commit that fails on a git lock is tried again. A pull that races another role's commit prints "run git
  reset --hard to recover": never do that; look at `git status`, which has been clean each time.
- Sub-agents, since `48914db`: only `atrio-architect-helper` (lookups and checks; check each pointer it gives),
  `claude-code-guide` (the Claude Code docs) and `web-fetch`; Explore and Plan are refused. Each brief carries the machine rules.

## Checklist
- [ ] After each merge: the lane's doc read against the merged code; `docs/adopting.md`'s status and count;
      `docs/facts.md` in its own commit; forward lines in the consults.
- [ ] After each pull request the CEO merges himself: read its diff, run the `real_checkout` tests, true up the docs.
- [ ] The live-test rows of `docs/harness-facts.md` from 2.1.340 to 2.1.345: re-run on the installed version when
      a lane's live tests can carry it.
- [ ] The next health audit (STANDARD §3): none has run since the cut-over. It also checks that the standing rules
      are written down in `docs/architecture.md` as rules.
