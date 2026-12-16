# Request: three levels of autonomy, switched by the CEO

**Asked by:** the CEO, 2026-12-16. **Kind:** a request for a change to the standard, its templates and a command, for
the CTO to rank and the Architect to shape. **Status:** proposed. Nothing in the ATRIO repository changes until the CTO
decides and the CEO gives his go. The backlog lines it asks for are at the end of this page.

## What the CEO asked for, in his words

- "you should add ability for autonomous, and like we should have a toggle between fully autonomous, where you assume
  you are AFK, or you want it to run autonomously even if there are very, very big decisions. You just want it to
  run."
- "should we do just binary like autonomous or not, or do we want also almost autonomous?"
- "the default level where you are the CEO, getting decision, getting grasp, exactly like my vision, and the
  autonomous, completely autonomous, and something in between."
- "we need the autonomous option anyway for ... the benchmark. So I suggest designing it properly and not just for
  the benchmark. Perhaps it's some command that we can add, and of course it should be a button on the VS extension."

## What ATRIO 2.6 says today (read on main)

- **Principle 1** (README, "The five principles"): "Autonomous in execution, never in intent. The organisation acts on
  its own within delegated authority. Direction and governing rules stay with you." In `docs/vision.md`: "Product
  direction, strategic commitments and governing rules remain with the human. Agents may question these decisions and
  propose alternatives, but they cannot independently redefine them."
- **Principle 5**: "Human involvement should become more meaningful, not merely smaller." In `docs/vision.md`: "The
  organisation should preserve the human's ability to understand, challenge and influence consequential product and
  engineering decisions."
- **Authority** (STANDARD §2): the CEO holds "Direction, major commitments, new designs, policy, the governing rules",
  and his recorded go is needed for "Production release or deploy, destructive migrations, irreversible acts,
  credentials, spend beyond the AI budget". The CTO holds "Scope, order, priorities, budget within the CEO's grant".
- **Intake** (§4 step 1): the CTO asks for a brief's decisions together, "each with its options and a recommended
  default", and "A default is a recommendation: it takes effect by the CEO's answer". What the CTO may decide itself
  "it decides and records; it does not ask".
- **Spend** (§2 I7, §10): "Spend stays inside the grant" is "policy only: interactive sessions have no spend
  ceiling". Spend is read from the harness. The CTO may raise a lane's grant once per milestone by at most half.
- **Records** (§13 rule 3): the CEO has no file of his own; the CTO records his words, with their time, before any role
  acts on them.

So 2.6 has one level, the one the CEO calls "exactly like my vision": every decision of the first two rows of §2 waits
for his answer. There is no way to say "I am away, carry on".

## The ask, part 1: three levels

| Level | Who answers a decision that §2 gives the CEO | What waits |
|---|---|---|
| **Lead** (default) | the CEO, as today | the lanes that need the answer are held; other work continues as today |
| **Delegate** | the CTO, by the rules below, for a decision that is small and reversible; the CEO for a big one | only the big decisions wait; they queue on the CEO's page and the lanes that do not need them keep moving |
| **Autonomous** | the CTO, for every decision, taking its own recommended default | nothing waits on the CEO; the run cap (part 4), when one is set, is the only stop |

Rules the Architect is asked to weigh:

1. **A level changes who answers a decision, never what a guard allows.** The invariants of §2 (I1 to I8) and every
   guard hold at every level. A role that may not write a file in Lead may not write it in Autonomous.
2. **The default is unchanged.** At intake the CTO already writes each decision with options and a recommended
   default. In Lead the CEO answers. In Delegate the CTO takes the default for a small decision. In Autonomous it
   takes the default for every decision. No new reasoning step is invented: the default the CEO would have seen is
   the one that is taken.
3. **Every decision taken without the CEO is recorded before it acts**, as any ruling is (§13 rule 3), and goes on
   the decision log (part 3).
4. **The level is the CEO's word.** Only the CEO sets it, the CTO records it like any of his words, and a role reads
   it at boot and after every hand-over (§8).
5. **Coming back.** When the CEO moves the level back to Lead, the CTO's first message to him is the decision log
   since the level changed, before any new question.

## The ask, part 2: what is "big" in Delegate

A proposal, for the CTO to settle. A decision is big, and waits for the CEO in Delegate, when any of these holds:

- it cannot be undone, or undoing it costs more than a short fix (§2 "irreversible acts", "destructive migrations");
- it goes over budget: spend beyond the CEO's grant, or a grant raise beyond what §10 lets the CTO make;
- it touches main in a way the standard gives to the CEO: a governing or CEO-gated path (§2 I6), a release or a
  deploy, credentials;
- it is public: anything a person outside the project sees, such as a release, a public interface, a published page
  or post;
- it sets direction: a major commitment, a new design or policy (§2 first row).

Everything else that reaches the CEO today, such as a call of taste between options inside the brief's scope, is
small: in Delegate the CTO takes the default, records it and moves on. The project profile may add its own lines to
"big", never remove these.

## The ask, part 3: the decision log, "Decided without you"

- **One entry per decision taken without the CEO,** in the decision file the CTO already writes (`board/decisions/`),
  with a fixed line: `**Decided without the CEO:** <level>, <date and time>`.
- **Each entry holds** the question, the options, the one taken and why, what it cost, and whether and how it can be
  reversed. It uses the shape asked for in `docs/requests/ceo-decisions-and-glossary.md` (feature, effect, What,
  So what, Now what) when that request is accepted, so the CEO reads both kinds of decision the same way.
- **The CEO's page** (`templates/BOARD.md`) gets a section "Decided without you", listing the entries he has not yet
  reviewed, newest first, by id.
- **Review.** The CEO answers each with Keep or Reverse. The CTO records his word. Reverse opens a backlog line or a
  brief to undo it, ranked like any other; it never rewrites the record (§13 rule 5).

## The ask, part 4: a run cap that stops even Autonomous

**The CEO's concern, first.** ATRIO already budgets per task: each brief and each part of it is planned with an
estimate and an allowed margin of overrun, and the CTO holds it (§10). So what does one cap over a whole run cap? In
his words: "what do you cap? ... if I run on autonomously, then what do I cap? The general work?" And: "what if I give
a ridiculously low amount, like only 1 million tokens for a huge task that takes a lot of time? Will it just try to
manage it with what I gave him?"

The proposal answers it this way:

- **The run cap is a stop line, not a budget.** The per-task budgets stay exactly as they are: planned, sized and held
  by the CTO as in §10. The cap only says when the whole run stops. The organisation never shrinks, cuts or degrades
  a task's work to fit under the cap.
- **Where it applies:** Delegate and Autonomous only. In Lead the CEO approves the work, as today, so no run cap is
  needed.
- **Setting it:** either "No limit" or "Stop at <n> tokens". There is no fixed default, since projects differ too much.
  The first time the CEO moves away from Lead he is asked to pick one, and No limit is a valid answer. After that the
  last choice is remembered and offered again.
- **A hard minimum (the CEO's decision, 2026-12-16).** A cap can't be set below 10 million tokens. If the next queued
  task's planned budget plus its allowed overrun is higher than that, the higher number is the minimum. In his words:
  "it's ridiculous to tell him run autonomously, not holding the wheel, and then saying so low budget." Handing over
  the wheel and then starving the organisation makes no sense. A high floor costs nothing on a small run: the cap is
  a stop line, not a budget, so a run that needs less simply ends when its work is done.
- **Two stop rules, whichever comes first (the CEO's decision, 2026-12-16).** The token cap above is one. The other
  is scope, based on the work rather than tokens:
  - **Tokens:** No limit, or Stop at <n> tokens (with the minimum above).
  - **Scope:** until the queue is empty, or until a chosen task or milestone is done.

  "Done" means merged to main. ATRIO deploys nothing today, so deploy stays out of this rule and is left to the CTO.
  No limit with "until the queue is empty" is the CEO's "infinity": the run goes on until all queued work is merged,
  or until the Claude plan's usage runs out (open question 7).
- **Before the run starts,** the CTO compares the planned budgets of the queued tasks with the cap and says up front
  how many whole tasks fit, by id.
- **A cap too low for the work** (the CEO's example: a small cap on a huge task): the CTO runs only whole tasks that
  fit, in priority order (§14 rule 1). It never starts a task it cannot finish within the cap, and it reports what was
  left and why. If no task fits, nothing starts and the CEO is told so.
- **The CTO checks spend against the cap** at each decision it takes without the CEO, at each lane start and at each
  hand-over, reading spend from the harness (§10), never from an estimate.
- **On hitting the cap, or when the scope is done:** the work in flight finishes its current step, the CTO writes a
  short summary (what was done, what was left, spend against the cap), the level drops back to Lead, and the
  organisation waits for the CEO.
- **Overrun past a task's allowed margin** is a decision, as it is today, and the level decides who takes it: in Lead
  it goes to the CEO; in Delegate it is a big decision (part 2) and queues for him; in Autonomous the CTO takes its
  recommended option and records it in "Decided without you" (part 3).
- **Honest strength (principle 3).** Like I7 today, the cap is a policy held by the CTO's checks, not a ceiling the
  harness enforces, so a run can go slightly over before it stops. The standard should say so in the same words it
  uses for I7.

## The ask, part 5: a command, and where the level is kept

- **A command** for the CEO to set the level. Proposed name: `/atrio-mode` (`/atrio-mode lead`,
  `/atrio-mode delegate <cap or none> <scope>`, `/atrio-mode autonomous <cap or none> <scope>`), or a mode of
  `/atrio`. The CTO picks the final name.
  With no argument it prints the current level, its cap, spend against the cap and the open log entries.
- **Where the level is kept** (proposal, the Architect decides): one line at the top of the CEO's page,
  `**Level:** <Lead|Delegate|Autonomous>, cap <n> tokens or no limit, until <the queue is empty | task or milestone
  id>, since <date and time>, set by the CEO (<decision id>)`,
  backed by its decision file. The roles read it at boot and at each hand-over; ATRIO for VS Code reads it from the
  same line. One place, one writer (the CTO, §13 rule 1).
- **Alternative,** if the Architect wants it machine-readable: a small file such as `board/level.json` with the same
  fields, written by the CTO beside the decision file. The check (`atrio_check.py`) would then test that the page and
  the file agree.

## The ask, part 6: ATRIO for VS Code (a later step, in its own repository)

Kept light here; the build happens in the extension's repository after the standard decides.

- A three-way switch in the sidebar, Lead / Delegate / Autonomous, with the current level always visible at the top
  of the sidebar and in the status bar.
- The switch never writes to the project (the extension's README promises it never does). It sends the command to
  the CTO's window through the same confirmation as any message the extension sends, and the CTO records it.
- Beside the switch, the run cap (part 4): "No limit" or "Stop at <n> tokens". Choosing No limit greys out the number
  box. The first switch away from Lead asks for one; after that the last choice is offered.
  The number box shows the minimum (part 4) and won't accept less. Beside it, a scope picker: until the queue is empty,
  or until a chosen task or milestone is merged.
- A "Decided without you" list beside "Needs you", read from the log, each entry with Keep and Reverse buttons that
  send the CEO's answer the same way.

## The ask, part 7: the benchmark

- The planned ATRIO benchmark runs unattended, so it needs Autonomous with a cap: no run can wait for an answer.
- Delegate against Autonomous on the same tasks is an extra comparison the benchmark can make: what the queue of big
  decisions costs in time, and what the log shows the CEO would have reversed. This request makes no claim about the
  result.

## Open questions for the CTO

1. **Principle 1.** It says the organisation is "Autonomous in execution, never in intent", and that direction and
   governing rules "remain with the human". Autonomous, as the CEO asks for it, lets the CTO take decisions of intent
   while he is away. Is Autonomous a delegation the CEO grants by his own word, for a time and a cap, which keeps the
   intent his because he chose it and reviews every decision after? Or does the principle's wording need to change,
   which is a CEO-gated change? (The CEO called this the fifth principle; on main the text about direction is
   principle 1, and principle 5 is the one about meaningful involvement, which the decision log serves.)
2. **Hard lines in Autonomous.** Should anything stay the CEO's even then? Candidates: the governing files (I6),
   credentials, a production release or deploy, anything public, spend beyond the cap. The CEO's words ("even if there
   are very, very big decisions") point to none; a short list would keep the most damaging acts for his return.
3. **A time box.** Should Delegate and Autonomous end by themselves at a set time, or only by the CEO's word or the
   cap?
4. **Milestones.** In Autonomous, does the CTO accept a milestone and start the next, or stop at the milestone and
   wait (§14 rule 5 gives strategic acceptance to the CEO)?
5. **Lower roles.** Do the Architect and the TL need to know the level, or only the CTO, since only the CTO answers
   for the CEO?
6. **Names.** Lead, Delegate and Autonomous are proposals; the CTO may prefer others.
7. **No limit and the Claude plan.** With No limit, a run still ends when the Claude plan's usage runs out. What does
   ATRIO do then today: does the CTO notice, record where the work stopped and leave a clean state for the CEO? This
   request has not checked it.

## Non-goals

- No change to any invariant or guard, at any level.
- No change to Lead: it stays exactly today's behaviour and the default.
- The extension never writes the level or the log.

## Acceptance

- The standard names the three levels, who answers at each, the rules for "big", the log and the cap, with the cap's
  honest strength.
- `templates/BOARD.md` has the Level line and the "Decided without you" section; a decision file template or the
  existing one has the "Decided without the CEO" line.
- The command sets and prints the level, and the check reads the level's record.
- Every role's boot reads the level, tested where boots are tested.

## The backlog lines asked for

Proposed for the CTO, who issues the numbers and the ranks (STANDARD §13 rule 2, §14 rule 2):

| # | P | Item | Size |
|---|---|---|---|
| (next) | (CTO) | **Three levels of autonomy** (the CEO, 2026-12-16; this request, parts 1, 2, 5): Lead, Delegate, Autonomous; who answers at each; what is "big" in Delegate; a command to set the level and one place it is kept. | M |
| (next) | (CTO) | **"Decided without you" log and a token cap** (the CEO, 2026-12-16; this request, parts 3, 4): every decision taken without the CEO recorded and listed on his page for Keep or Reverse; a run cap in tokens (or No limit) that stops even Autonomous: a stop line, not a budget; only whole tasks that fit are started. | S |
