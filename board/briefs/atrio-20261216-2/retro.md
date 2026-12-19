# Retro input: v2.7 (brief atrio-20261216-2)

Kept by the CTO while v2.7 runs, for the retro after its tag (the CEO, 2026-12-18: "document stuff so the retro that
will take place after 2.7 will lead to an effective learning curve and estimation quality should improve").
Each line points to the record that holds the detail. The TL's lane file (`lanes.md`, beside this file) and the
Architect's findings keep their own facts; this file only gathers them.

## How it is kept

- **At every merge:** the TL's lane file gives the lane's estimate (central, buffered) and its measured spend; the CTO
  copies the pair into the table below, with the rounds it took.
- **At every miss:** the CTO adds one row under "Findings": what happened, why, now what, with its record.
- **At every milestone:** the forecast against the measured total, role windows included.
- **Measured the same way each time:** every session of this repository's transcript folder, each message once, the
  four usage fields (backlog item 122 makes this a tool; until then the TL's helper script).

## Estimates against measured (tokens)

| What | Estimate (central / buffered) | Measured | Rounds | Record |
|---|---|---|---|---|
| v2.7, the grant as first given | 360M (`/cto/18`) | | | the brief |
| v2.7, the grant as raised | 450M (`/cto/29`); 585M (`/cto/37`); 680M / 800M (`2026-12-18-persistence-full-build-and-grant.md`) | TL side 613M at Lane Log's live test; with the role windows about 1.1B (all sessions since 12-16 less the benchmark: about 1.2B) | | `2026-12-18-smaller-role-windows-and-carry-on.md` |
| The CTO's forecast to the tag | 655M, then 661M (12-18 morning) | 1.4B to 1.55B forecast at midday, role windows counted | | this file |
| Benchmark ground (`atrio-20261217-9`) | its phases A and B overran 4x and 6.5x | 182.7M at close | | its acceptance |
| Drill 4 | 6M | 6.92M | 1 | `lanes.md` |
| Consult `atrio-20261218-1` (items 114, 115) | 7M / 10M | 9.27M with the Records challenge | 1 and a revision | `seat/architect/3` |
| Lane Probes | 5M / 8M | 7.0M (designer 5.3M against 1.5M; P5 1.18M against 0.55M) | 1 | `lanes.md` |
| Lane Log | 15M / 22M | 17.6M at its merge (1.17x), 357814f | 2 and a fold | `lanes.md` |
| Lane Records | (`lanes.md`) | rounds 2 to 4 with their reviews: 14.7M | 4 | `lanes.md` |
| Lane 107 (start load) | (`lanes.md`) | (`lanes.md`) | 5 and a fold | `lanes.md` |
| Lane 83 (guard) | (`lanes.md`) | its last three agents: 20.8M | 2 and a fold | `lanes.md` |
| Consult `atrio-20261218-3` (named lines) | 7M / 10M granted; the Architect's 5M / 8M | | 1 | `docs/consults/atrio-20261218-3.md` |
| Consult `atrio-20261218-4` (names with meaning) | 5M / 8M granted; the Architect's 4M / 6M | | | `board/briefs/atrio-20261218-4.md` |
| The CEO's `/atrio` windows, smaller role windows | no figure given | about 14M (`-18-2`), about 3.5M (`-18-3`) | 1 each | their records |
| The CEO's `/atrio` window, the gates live (`-19`) | 12M / 18M, on a plan the TL trialled first (`/cto/72`) | about 4.0M (0.33x): Edit by Edit, read only what it wrote | 1 | `.claude/atrio_record_2026-12-19.md` |
| Lane GitEnv (item 120) | 6M / 9M | 17.8M at its merge (2.96x central), 7c11ace: build 13.0M, review 4.8M, the TL window not in it | build, review | `lanes.md` |
| Lane Gates | 27M / 40M | 57.7M (2.1x) at its second review (PASS WITH MINORS), with a fix round (4M/6M) and a delta review (3M/5M) to come | | `lanes.md` |
| Lane Harness | 15M / 22M | 45.0M at its merge (3.0x central), 0a3f746: build 26.6M, review 5.0M, fix round 10.5M, delta review 2.1M, the two-call fix and the rebase check 0.8M | build, review (FAIL), fix, delta review, two refused merges | `lanes.md` |
| Lane Spend (item 122) | 3M / 5M (re-priced 12.5M / 18M under `/cto/65`) | 3.0M at its merge (1.0x central), 290fe6d: Sonnet build 1.8M, review 1.25M, no full suite | build, review | `lanes.md` |
| Lane Cycle-Text | 8M / 12M (`/cto/52`); 9.5M / 14.5M with item 124's text; fix rounds 12M | 47.6M at its merge (5.0x the first central), 63beb2d: draft and review 30.7M, three fix rounds with their reviews 16.9M (one from the TL's own wording) | draft, review (FAIL), three fix rounds, the CEO's go | `lanes.md` |
| All sessions since 12-16, every window | the forecast 1.4B to 1.55B | 1,592.4M at GitEnv's merge. Re-priced by `/cto/65` (calls times context carried): sub-agents 157M / 230M to the tag (Spend 12.5M/18M, Lines 20M/30M, Harness fix 6M/9M, Cycle-Text fix 9M/13M, Gates' rest 36M/50M, Docs' text 13.5M/20M, Signing 50M/75M, drill 4 10M/14M); the TL window 80M to 120M; the CTO and Architect windows about 60M to 100M (the CTO's guess). Total at the tag about 1.9B, up to 2.05B | | `/cto/65`, the TL's ack |
| Lane Lines (item 124's gauge part) | 5M / 8M; re-priced 20M / 30M (`/cto/65`) | 37.1M at its merge (1.24x the re-priced central), 6d5dff9: build 16.7M (under), full review 15.2M, rebase and fix 4.0M, delta review 1.2M | build, review, fix, delta review | | `lanes.md` |
| Lane HarnessFU (the signing run's files) | 6M / 9M | 39.6M at its merge (6.6x central), b5ce880: build, a split review, two fix rounds (two FAILs, the first on three faults that would have sunk the signing run) | build, review (FAIL), fix, review (FAIL), narrow fix, delta review | `lanes.md` |
| The signing run, first try (`/cto/80`) | 28M / 42M | about 10.3M; 9 PASS, 4 FAIL, 2 NOT EXERCISED (rescored 11 / 2 / 2 by the fixed tool): gate 1 missed a decision committed from the shell | 1 | the lane file |
| Lane MarksFix (the signing tool) | 1M / 1.5M, then 2.5M with marks 5 and 11 | about 0.42M at its merge, 9627ab9 | build, fix, two reviews | `lanes.md` |
| Lane Gate1Bash | 4M / 6M, then 5M with the hook list | about 0.55M at its merge, 4544098 | two builds, review (FAIL), fix, delta review, two merge refusals on record form | `lanes.md` |
| The CEO's `/atrio` window (helpers) | (its brief) | four times its figure | 1 | `.claude/atrio_record_2026-12-18.md`, finding 6 |

## Findings: what happened, why, now what

The form is the CEO's (`2026-12-18-retro-skill.md`). "Now what" names a principle or a system fix (a rule, a check, a
tool, a coded gate), not a one-off patch. A "now what" marked *proposed* is for the retro to accept or change.

| # | What happened (gap, facts, record) | Why (reason, conclusion) | Now what (lesson, action) |
|---|---|---|---|
| 1 | The role windows were never counted. Every grant counted the TL's lanes; the role windows were over half of each day, and the 1B-a-week envelope passed without news. `2026-12-18-smaller-role-windows-and-carry-on.md` | The measure read the TL's side only, and no one checked the measure against the whole. | Spend is measured over every session, by a tool, at every merge (item 122). *Proposed:* an estimate states the role windows as its own line. |
| 2 | A big window costs more per request, not only room: about 0.5M per request at 550k. Same record. | The gauge's lines were set for room, never for cost. | Window size is a cost setting; it is chosen from measured cost per merged lane (400k now, read again after a day). |
| 3 | "Passed" was reported as "works": the compaction cycle passed its tests and failed live on idle compaction. Item 114; the CTO's state, "Lessons". | No test sat through the event that happens most in real use (idle). Tests checked the parts, not the live cycle. | Every pass report carries a "not checked live" line; a core mechanism is signed by a live run (item 115) on each release that touches it. |
| 4 | An ETA (00:40 on 12-18) was missed by five hours with no warning. Item 110. | The ETA assumed windows keep running; nothing watched it. | *Proposed:* an ETA is given with what it assumes, and a miss is told when it happens, not when asked. |
| 5 | A ready step was buried: the `/atrio` window was ready at 05:42 and the board still said "when the CTO says". The CTO's state. | The board was updated by memory, not on the event. | The board's "Next for the CEO" is refreshed at every event that changes it (records rule, `/cto/42`); *proposed:* a check that flags a stale "Next" line. |
| 6 | Lane 107 lost three rounds to CEO-gated wording composed away from the ruling. `/cto/47` | The worker reworded what the ruling fixed; the ruling was a meaning, not the words. | For CEO-gated text the TL writes the sentences and the worker pastes them (adopted, `/cto/47`). |
| 7 | Lane Records lost two rounds to time zones. `/cto/48` | The simplest rule was not chosen first. | *Proposed:* a lane's design names the simplest rule first and justifies any step past it. |
| 8 | A test run emptied the main checkout's index (`GIT_DIR` inherited). `docs/architect-findings.md` A16 | Tools inherit the caller's git environment; only the merge tool dropped it. | One shared git helper drops inherited `GIT_` variables (item 120); the guard refuses setting them (item 121); worker rule `/cto/57`. |
| 9 | Design and reading steps overran most (probes' designer 3.5x, the `/atrio` window 4x, the benchmark's phases 4x to 6.5x); runs stayed near figure. | Reading cost scales with what is read and how often, and estimates priced only the output. | *Proposed:* estimates price reading separately; a brief names what may be read. |
| 10 | The CTO's prepared text for the CEO's second `/atrio` window (smaller windows) was wrong in two places: it missed the per-model value in the user settings and the launch lines' flag, and the CTO told the CEO the launch lines stay as they are. The window cost about 14M for two small writes, against no figure. `.claude/atrio_record_2026-12-18-2.md`, findings 5 and 6 | The plan was written from the gauge's view, without the harness-facts rows on how the setting is resolved; and no figure was given because it looked small. | *Proposed:* a plan for a window that changes harness settings cites the harness-facts rows it rests on; every window gets a token figure, however small it looks. |
| 11 | Four lanes opened on 12-18 ran 2x to 3.2x their central figures at the same time (GitEnv 17.8M against 6M, Harness 41.5M against 15M, Cycle-Text 30.7M against 9.5M; Gates near its buffer at phase 1). The total passed the midday forecast within hours. `/cto/65` | Each Opus worker ended at 200k to 300k context over 100 to 150 calls, and every call re-reads that context; the estimates priced the work and the rounds, not the context carried. Workers also ran the full suite each time. | *Proposed:* an estimate is calls times the average context carried, plus reading and rounds; a worker's context is capped per step (a fresh narrow worker), and the model is matched to the step. The window-size principle the CEO is weighing (size follows the largest unbroken unit of work) applies to workers too. |
| 12 | Lane Harness's merge was refused twice on 12-18 with nothing wrong in its own code: first by Lane GitEnv's raw-git scan, merged after Harness branched (two git calls in `tools/signing`); then, after the TL merged main into the branch, because the merge tool demands a linear branch. Each cost a round and a wait of about 30 minutes for every role. `lanes.md`, 2026-12-18 | A lane that lands a new check makes every open branch fail it, and nothing told the open lanes; the TL's way to bring a branch up to date was not the one the merge tool takes. | *Proposed:* when a lane adds a check, the TL runs it on every open branch at that merge; a branch is brought up to date only by a rebase, and the merge tool says so in its refusal. |
| 13 | Lane Gates' merge was refused at once because `skills/compaction-roleopt/SKILL.md` is CEO-gated and had no go; the lane was opened as a gauge lane and the path was not flagged. The CEO's go came after the build and both reviews. `lanes.md`, 2026-12-18 | A lane's paths were classed at the end, by the merge tool, not at its opening. | *Proposed:* a lane's opening line names every CEO-gated path its plan touches, and the CTO asks the CEO's go on the wording before the merge window, not at it. |
| 14 | Under `/cto/65` builds came in on or under their new figures (Spend 3.0M against 3M; Lines' build 16.7M against 20M), but one full review of Lines cost 14.3M, about three times the earlier reviews (4.8M to 5.0M). `lanes.md`, 2026-12-18 | The levers capped the workers' context, not the reviewers'. A full review reads the whole lane and its connected code in one growing context. | *Proposed:* a review is priced like a build (calls times context carried), and a large lane's review is split by part across fresh reviewers, each near the same cap. |
| 15 | The CEO's `/atrio` window of 12-19 pushed a record that quotes two pytest commands in a form a governance test forbids under `.claude/`; main failed that test from c08b12a, and the next merge (GaugeFU) was refused. `/cto/77` | The window ran the gauge's tests, not the full suite: the test is a real-checkout test and runs only on the whole tree. A dated record was treated like an instruction file. | *Proposed:* a governing window ends with the full suite on the tree it pushes; a check judges history and instructions by different rules. |

## Questions for the retro

- What share of a release's spend is role windows, and how is it estimated before the work starts?
- Which window size gives the lowest cost per merged lane, once the smaller windows have run a day?
- Why do design and reading steps overrun while runs do not, and what brief shape keeps them on figure?
- How many review rounds does a lane of each kind take, and should an estimate carry them from the start?
