# CTO state

Written only by the CTO, rewritten in place (STANDARD §8, and whenever a piece of work ends); history is in git. This
file is public: name a file outside the repository by a placeholder, never a machine path, and never another
project's internals.

Last event covered: 2026-12-17 09:16 local, handing over in place at about 384k tokens (59 % of the 650k window; the
gauge still reads a 967k capacity "from legacy", item 54). Seat generation 4, this window since 2026-12-16 23:16.
`main` at e212cc8 (G2 merged). Releases: v2.6 tagged; v2.6.1 next (G2 alone, on the CEO's go after its live check).

## Decisions and where each is recorded (`board/decisions/`)
- Earlier ones stand (this file's git history, and `board/decisions/` by date).
- 2026-12-16: the start request (item 89) and the roadmap skills (item 90): `2026-12-16-roadmap-page-description-and-start-request.md`;
  the design's grant 20M / 30M `2026-12-16-grant-consult-atrio-20261216-1.md`; the charter design and v2.7's grant 90M /
  135M `2026-12-16-charter-design-and-grant-v2-7.md` ("yes, yes").
- 2026-12-17:
  - `-allowed-text-five-characters.md`: option B, the Architect's view, applied by his `/atrio` window at 1821d1c.
  - `-grant-raise-atrio-20261215-1.md`: G2's ceiling raised to 56M.
  - `-publish-report-then-bugs-and-benchmarks.md`: the report, then the bugs beside the benchmark epic.
  - `-grant-consult-atrio-20261217-2.md`: the benchmark design, 13M / 19.5M.
  - `-benchmark-design-accepted.md`: all eight points. Point 8 stands: the gates inside the envelope are the CTO's;
    the pilot and main-run sizes are the CEO's. "No limit" inside a run, with a safety stop after the smoke run.
  - `-standing-token-envelope.md`: **the CTO grants and raises without asking**: up to 200M per item, up to twice an
    item's first grant, under 1B a week. A weekly line to the CEO. Lower by about a quarter each week until a stop
    signal. In the profile: b83037d. The §10 sentence is in v2.7's lane S.
  - `-delete-replaced-branches.md`, `-keep-logo-change.md`, `-go-logo-and-quick-start.md` (go at 4efaa3b6).
- `/atrio` window records: `.claude/atrio_record_2026-12-16.md`, `.claude/atrio_record_2026-12-17.md`.

## Work in flight (brief ids)
- **`atrio-20261215-1` (G2, item 74, v2.6.1):** merged e212cc8 (3622 passed). The TL is running its live check: a worker
  probes the guard's refusals, and the CTO's gauge reading was sent (`/cto/8`). Next:
  - the TL's report;
  - the CTO measures and accepts against the 56M ceiling;
  - the CEO's go on the v2.6.1 tag;
  - the CTO tags it, as for v2.6.
- **`atrio-20261217-5` (the CEO's logo and quick-start, item 97):** merging under the TL's hold, go bound at 4efaa3b6.
  Accept on the report.
- **`atrio-20261216-2` (v2.7, item 89, the new start):** lane T opens now that G2 is merged; then S and K; drills on
  the assembled tree; then the CEO's gos on S and K. S also carries the §10 envelope sentence (`/cto/2`). **Tell the
  CEO when v2.7 is released and what it brings** (his ask).
- **`atrio-20261217-4`:** the TL deletes 22 replaced branches after a check, after the merges.
- **Consults with the Architect:**
  - `atrio-20261217-6`, context lines for any window: drafted, waiting to push. It carries:
    - the CEO's rule: 55 / 60 / 65 %, plus fixed token minimums counted back from the real fire point;
    - his principle: each role and sub-agent compacts on its own clock, announced and acknowledged;
    - the TL's drain before its hand-over, which he accepted (the CTO's middle road).

    Its tests, about 14M, are a later brief.
  - `atrio-20261217-2`, benchmarks: answered (f56ef36) and accepted.
- **Benchmark epic (item 42, P1):** gate 1 `atrio-20261217-3` accepted (a role can run headless, send, receive; the
  driver resumes it after a compaction). Next:
  - the driver brief, after v2.7 and item 48's Linux half, opening with the probe "does an idle resumed role boot
    again";
  - then the 3-task smoke run (about 110M, the CTO's gate);
  - the pilot and main-run sizes are the CEO's.

  **Keep the CEO updated on the epic** (his ask).
- **Ranked and waiting:**
  - 94, P1: decisions in one shape, a glossary and dates. The next brief after v2.7.
  - 95, P2: autonomy levels; an Architect consult first.
  - 96, P3: recommend the extension.
  - 98, P3: the minors of `-17-1`.
  - 92, P1: the class-time text check.
  - 83, P1: the guard's PowerShell reading. Before the first adopter runs workers.
- **Then:** the first adopting project's M2 with the new start; Linux and macOS (item 48) also gate the benchmarks.
- **The CEO's page:** "ATRIO road to publication", his roadmap artifact, updated 2026-12-17 (slug in the artifact
  host). Refresh at big moments, from a plan rebuilt from the records with the `roadmap-page` skill.
- **Directions to carry:** strategic items, no side quests; other projects by placeholder; README.md,
  docs/vision.md and docs/diagrams/ are his; tokens only; few questions to him (the envelope).

## Messages received, not yet handled
- None.

## Messages sent, not yet acknowledged
- `atrio-20261215-1/cto/8`, the gauge reading to the TL. An ack is not needed; the report follows.
- The hand-over line to the TL and the Architect.

## Message ids handled since the last hand-over
- All acked through: `20261215-1/cto/7`, `20261216-1/cto/4`, `20261216-2/cto/2`, `20261217-1/cto/1`, `-17-2/cto/3`,
  `-17-3/cto/2`, `-17-4/cto/1`, `-17-5/cto/2`, `-17-6/cto/5`, `seat/cto/11`.
- **Next ids:** `20261215-1/cto/9`, `20261216-1/cto/5`, `20261216-2/cto/4`, `20261217-1/cto/2`, `-17-2/cto/4`,
  `-17-3/cto/3`, `-17-4/cto/2`, `-17-5/cto/4`, `-17-6/cto/7`, `seat/cto/12`.
- Received last: `20261215-1/tl/3`, `20261217-3/tl/report`, `20261217-1/tl/report`, `-17-6` acks to `/architect` on
  `/cto/5`.

## Messages drafted, not sent

## Files outside the repo
- The CEO's private requests, in the installation folder's `private/requests/`: the start request and the benchmark
  plan (2026-12-16).
- Measuring scripts, in the installation folder's private area, each run with <PY> -I.
- The roadmap page's plan and filled page: this session's scratch folder. They don't survive; rebuild from the
  records.

## Honest misses
- 2026-12-17: four requests from the CEO's extension work sat unseen on `design/` branches since 2026-12-15 and 16
  (now items 94 to 97). Cause: the boot read the board, never the open branches.
- 2026-12-17: I pushed board records a minute after the CEO said his `/atrio` window was live.
- 2026-12-16/17: rulings and holds sent before they were written, four times; times typed without the clock, four
  times. Each was corrected forward.
- 2026-12-15: I accepted brief `-8` without checking its Definition of Done line by line.
- Older: this file's history.

## Lessons
- Read the Definition of Done line by line against the report before accepting.
- Measure a brief's use at each merge, the TL window included.
- A Fable review costs about 11M, not 5M. A long headless run re-reads its system prompt on every call.
- Other projects are named only by placeholder, everywhere tracked.
- Before writing a go: read each path's class, and bind `head:` to `git log -1 -- <gated path>` on the branch.
  Byte-check against the CEO's own commit.
- Forecast in hours of running work read from git; estimate by parts, review rounds included.
- A FAIL is re-run with a corrected brief, never argued into a PASS; set the stop rule before the round.
- A file that gains a protected class, or a setting a test pins, can stop every merge (item 92).

- A TL that does a long check in its own window pays its whole context on every request (brief `-17-4`, 3.5x). Brief such work for a sub-agent.

## Local procedures
- Write a ruling, scope or hold into the brief first, then send it.
- Time: `date -u -d '+2 hours'` in the very command that writes a time; never type one.
- Shared checkout: commit only own paths (`git add -- <path>` for new files), then
  `git fetch -q origin && git rebase -q --autostash origin/main`, then push.
- During a merge-tool run (a TL hold) or a CEO `/atrio` window: no push to `main`. The TL allows board-only pushes
  during its own runs when it says so.
- A go record carries `branch:`, `head:` and `paths:`, quoting the CEO's words.
- No lowercase program name `claude` in a shell command line (the guard refuses it); use the file tools for such text.
- At boot, list the remote branches not merged into `main`. A branch that is not a lane's is a request or a stray:
  read it and rank it.
- Fencing: check `.claude/atrio/seats/cto.json` names this session before a brief, a ruling or a go.
- The window is 650k; hand over by about 390k tokens, whatever the gauge's capacity says until item 54 lands.
- Run `atrio_check.py --record` on every brief and decision before pointing to it.

## Checklist
- [ ] Boot after the compaction: the guard test, the seat, reconcile, check in with the TL and the Architect.
- [ ] G2's live-check report; measure and accept; ask the CEO for the v2.6.1 tag; tag it.
- [ ] Accept `-17-5` (the logo) on its report.
- [ ] The weekly envelope line to the CEO (first due about 2026-12-24); lower a step.
- [ ] Consult `-17-6`'s answer to the CEO as one clear table, when it is pushed.
- [ ] v2.7 carries the compaction rules (`2026-12-17-compaction-rules-in-v2-7.md`; `-16-2/cto/3`, `-17-6/cto/6`): the TL re-estimates, and the CTO sets the grant at no more than 180M.
- [ ] v2.7: the drills, the CEO's gos on S and K, acceptance, and the release news to the CEO.
- [ ] The private item's discovery.
