# Retro input: v2.7 (brief atrio-20261216-2)

Kept by the CTO while v2.7 runs, for the retro after its tag (the CEO, 2026-12-18: "document stuff so the retro that
will take place after 2.7 will lead to an effective learning curve and estimation quality should improve").
Each line points to the record that holds the detail. The TL's lane file (`lanes.md`, beside this file) and the
Architect's findings keep their own facts; this file only gathers them.

## How it is kept

- **At every merge:** the TL's lane file gives the lane's estimate (central, buffered) and its measured spend; the CTO
  copies the pair into the table below, with the rounds it took.
- **At every miss:** the CTO adds one line under "Misses": what was said, what happened, the cause, the record.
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
| The CEO's `/atrio` window (helpers) | (its brief) | four times its figure | 1 | `.claude/atrio_record_2026-12-18.md`, finding 6 |

## Misses, and their causes

1. **The role windows were never counted.** Every grant and estimate counted the TL's lanes only. The three role
   windows were over half of each day's spend, and the 1B-a-week envelope passed without news. Cause: the measure
   read the TL's side only. Record: `2026-12-18-smaller-role-windows-and-carry-on.md`.
2. **A window's cost grows with its size.** Each request re-sends the whole context (about 0.5M at 550k), so a big
   window is a cost, not only room. Cause: the gauge's lines were set for room, not for cost. Record: the same.
3. **"Passed" was reported as "works".** The compaction cycle passed its tests and failed live on idle compaction,
   which no test had sat through. Record: item 114; the CTO's state, "Lessons".
4. **An ETA was given with no warning in place** (00:40 on 12-18, missed by five hours when the windows ended).
   Record: item 110; the CTO's state.
5. **A ready step was buried.** The `/atrio` window was ready at 05:42 and stayed "when the CTO says it is ready" on
   the board. Record: the CTO's state.
6. **CEO-gated wording composed away from the ruling** cost Lane 107 three rounds: a rewrap that joined two steps,
   and per file where the ruling said per line. The fix adopted: the TL writes the sentences, the worker pastes them
   (`/cto/47`).
7. **Time zones cost Lane Records two rounds** before the simplest rule was chosen (`/cto/48`).
8. **A test run emptied the main checkout's index** (`GIT_DIR` inherited). Record: `docs/architect-findings.md` A16;
   items 120 and 121.
9. **Design and reading steps overran most:** the probes' designer 3.5x, the `/atrio` window 4x, the benchmark's
   phases 4x to 6.5x. The runs themselves stayed near their figures.

## Questions for the retro

- What share of a release's spend is role windows, and how is it estimated before the work starts?
- Which window size gives the lowest cost per merged lane, once the smaller windows have run a day?
- Why do design and reading steps overrun while runs do not, and what brief shape keeps them on figure?
- How many review rounds does a lane of each kind take, and should an estimate carry them from the start?
