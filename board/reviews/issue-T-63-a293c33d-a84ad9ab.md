---
brief: T-63
branch: issue/T-63
head: a293c33d9dc42e2a3b32f52d67391e3f8a4e7f07
round: 2
stage: 2
verdict: FAIL
must_fix: [1]
ceo_only: []
reader: a84ad9ab04198229b
began: 2027-01-02T12:41:48Z
ended: 2027-01-02T12:53:55Z
---

The change lets `/atrio` run `atrio_fetch.py look` beside its first answer and ask one question to fetch a newer release. It also makes a renewal (section 6) ask what the organisation demands and settle its Unknown, and says in section 4, step 6 that this Unknown stands under "Hard rules" only.

It should be there: it is what CEO-64 allows, in the place the design and the CTO's answers name, and no larger. The one must-fix is in the tests; I found no fault in the page's words that must be right before the merge.

Everything below is by reading; nothing was run.

**Key results**
1. **True by reading, not seen live.** With exit 0 the question takes the place of `drift`'s question. Before it come at most three points, every warning, and the sentence on the other projects. The release is fetched only by the line `look` printed, on a yes.
2. **True by reading, not seen live,** with the CTO's dated exception for a machine between two releases. Exit 4, a call cut at 60 seconds and every other stop lead to one sentence and then on. A no leads to `drift`'s own question.

My own check was to hold every ending of `look` and of `main()` in `skills/atrio/atrio_fetch.py` against the page's branches. Each ending lands in a branch; findings 2 and 5 are the two places where the branch's words do not fit.

**Must fix**

1. **Rules of the page that no test holds** (`skills/atrio/test_atrio_charter.py`). The design asks for "a test on the page for each of these sentences, red without it", `docs/trust.md` asks that each new rule is broken once, and the change is risky. Each of these can be deleted from `skills/atrio/SKILL.md` with the suite still green:
   - **The condition for "It is also the newest release there is."** The test holds the sentence, not "Only where `look` says that this machine has the newest release and `drift` that the project is as new as the machine". Without it the page allows the sentence at any exit 3, also for a plugin or a checkout, where it is untrue. `Never "up to date"` is held by no test either.
   - **"Where the newest release is offered, this waits, and comes with `drift`'s question after a no."** This is the design's "what is new is said once".
   - **"newer here": "the offer of the newest release comes first."** This is question 7 of the ticket.
   - **"Do nothing else in this window"** after a line of `look` (question 4), and "give the call 10 minutes".
   - **Lesser, same kind:** "After a no to a missing skill, go on"; "run `drift` again: the question may come then"; in section 6, "once" and "An Unknown that is answered is replaced".

   Smallest mend: add these strings to the `holds` calls that are there.

**Should fix**

2. **The "could not find out" sentence is said where the question is never asked** (`skills/atrio/SKILL.md`, "Without an offer"). The list "It is not asked" stands under "It names a newer release" only. So with no network in a project on an old ATRIO, the CEO hears that this machine needs the older release and then "I go on with the one on this computer". Mend: one clause that nothing is said in those cases without an offer either.
3. **`skills/atrio/RELEASE.md`, the new point under "What you can do with it already".** It leaves out that a machine that runs from a checkout or as a plugin is never asked. Today no release carries the program and a checkout gets exit 3, so nobody can do it "already". `docs/adopting.md` says it exactly. Mend: "where the installer installed a release; not from a checkout or as a plugin".
4. **Section 6, the Unknown in a public project.** "Also at the private questions" names no place; they lie under `atrio/private/asks/<project>/` in the config folder. The rule that a public project's files get only the place of a rule, never its words, is reached only through "as … question 4 of the intake say". Mend: name the place, and add "in a public project only the place where it stands".
5. **The fixed sentence after a line that failed between two releases** says "This computer stands between two ATRIO releases". `get` can fail and still report the release whole, or one skill missing. The advice (new window, `/atrio`) stays right. Mend: say that sentence only where `get`'s last lines still say so.
6. **A near copy with nothing holding the two together.** What a yes does to the other projects stands in `OTHERS` in `skills/atrio/atrio_fetch.py` and as a quoted sentence on the page. The Architect's first point was this very drift. Mend: a test that holds the three facts (own rules until `/atrio`, commands and gauge for all, a project from before 2.10) in both.

**Outside the ticket's area, for the Architect after the merge**
- `docs/architecture.md`, the row on `atrio_fetch.py`: it names the commands and exit codes as what `/atrio` reads, "once T-63 is built". The page now goes by the sentences `look` prints, so a change of those words reaches the page.
- `docs/INDEX.md`, the rows for T-18 and T-38, still say "built, but for T-63".

**Before the merge, no finding at this head**
- `docs/adopting.md`, the new status row, says the question "has not been seen live". That is true now and becomes untrue with the live tries.

**Old tests, area, public text**
- No old test was changed, removed or switched off; the diff only adds nine tests.
- All four files are in `area`, none under `not`.
- The diff and the eight commit messages hold nothing personal, no machine path and no secret.

**A line proposed for `docs/trust.md`, first part:** "A test on a page holds a rule's condition, not its sentence alone."

**What I did not check**
- Any run: the suite, the nine tests red without the change (taken from the start message), and the live tries.
- Windows and macOS.
- What the harness does to a call at its time limit; `docs/harness-facts.md` has no row on it. The 60 seconds and the 10 minutes rest on that, and `get`'s own limits add up to about 13 minutes.
- Whether an armed project's guard lets the printed `get` line through.
- Whether the plugin build carries the program.
- `install.py` beyond its outline.
- The other reader's findings, and anything under `board/reviews/`.