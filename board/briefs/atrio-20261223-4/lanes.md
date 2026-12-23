# Lanes of brief atrio-20261223-4: one list of everything that needs the CEO

The design directive and the form of an ask are the Architect's, in the installation's private folder; the workers' briefs name them. D1 to D19 are the directive's lines.

- **Asks1** (part P1): `issue/atrio-20261223-4-asks1`, from `main`. Class high: what it takes down as the CEO's answer can authorise work.
- **Asks2** (part P2, the start text of the CTO's window) and **Asks3** (part P3, requests that can be read, lanes that name them): side by side, on Asks1's reviewed head. Asks2 needs no signing run for its merge, only tests and one capped live start of a new window; the release that carries it is signed (`atrio-20261223-4/architect/1`).

### Contract: lane Asks1
- Serves: 179
- Challenge: IDs in the board's bullets only, as today, was the smaller road; refused, because an answered bullet goes, and a closed ID could then not be told from an unknown one. A page for each old backlog item: refused, nobody reads them.
- May touch: `tools/atrio_asks.py` (new), `tools/atrio_check.py`, their tests, the shipped copies in `skills/atrio/tools/`, `skills/atrio/atrio_adopt.py` (its list of shipped files), and the lists and pages in `docs/` that must name a new tool. No `.claude/` path, no standard, no role skill, no template (that is Asks3), no gauge (Asks2).
- Requires: the form of an ask and of the answers message; the directive's lines D1 to D10 and D15 to D19.
- Ensures: 1. The five commands of D1 and no others, each with tests. 2. An answers message changes nothing before `--write`; with it every entry that holds is recorded with the words unchanged, and each bad entry (unknown, closed, another revision, no such letter, given twice, a cut message, another project) is refused with its reason and nothing is guessed. 3. The directive's whole proof as one test in a throwaway project: five open asks, three answered in one turn, two left in the line, bullets equal to the files. 4. Words that look like an amount of money are not written before the CTO says where. 5. `atrio_check.py --board` reports what D8 names, and says nothing where the program is absent; where the asks' folder exists it also prints the reminder as one line `asks`. 6. The merge tool and the board's check are not disturbed by the two new subfolders, shown by a test.
- Invariants: the program commits nothing, starts no background work and never overwrites an ask; the rules of an ask stand in one place; old records stay valid.

## Lane states

- 2026-12-23 13:14 UTC Lane Asks1: the narrow mend stands at cfd20ab88a476ecec972a09005527c1a9aedb1a4, pushed; M1, M2, S1, S2, N1, N2, N3, N5; its public check 51335710561 is green on the three systems. A fresh reviewer reads the round.
- 2026-12-23 12:20 UTC Lane Asks1: FAIL at 42da9bdd, record board/reviews/issue-atrio-20261223-4-asks1-42da9bdd.md, no compaction. Two small must-fixes: amounts in common spellings pass the money stop (M1), and an answer is taken for an option whose text changed without a new rev (M2). A fresh narrow worker mends both, with S1, S2, N1, N2, N3 and N5. N4 goes to the backlog; N6 (the check's 5 seconds against git's 10) goes into lane Asks2's brief. The public check of the head is green on the three systems.
- 2026-12-23 10:31 UTC Lane Asks1 is built and pushed at 42da9bdd: 256k tokens at its end, two hours. Its first two heads were red on the public check for one test that lists the record forms; mended. Two additions to the design: `check --write` and `take --hold`. A fresh reviewer reads it.
- 2026-12-23 08:33 UTC The contract has one line more: the board check prints the reminder, so that the gauge takes it from there (`atrio-20261223-4/architect/1`).
- 2026-12-23 08:29 UTC Brief taken (`atrio-20261223-4/tl/1`). Lane Asks1 runs, one worker; it shares no file with the engine. It shares the record check with lane GuardFit's second part: whichever lands second is laid on the first. Estimate for P1: 2M tokens, two hours with its review, my guess.
