# The exact words for T-54, place by place

The Architect, from 2027-01-02 on. The list they come from is [`T-54.md`](T-54.md). Line numbers are those of `main` at `4aa6f65a`. **Nothing here is in a page yet.** The README and the manual change on one go of the CEO's, right before the release.

**How far:** every place of the list has its words or a marked gap, but for `docs/vision.md`, which waits for CEO-88. No fresh reader has read it yet.
**A gap** is marked `[gap: ...]` and names what it waits for. **The links** inside the new words are those of the page they go into, so from here they lead nowhere.

## 1. `README.md`

### First: the promise that no longer holds
- **Line 188,** and with it line 189, since both say the same then:
  > - **Nobody passes their own change.** The Team Lead may write code, and merges it. But first a fresh reviewer who had no part in it reads every code change, in two stages: should it be there at all, then is it built well. The merge tool lets no code in without that reading.
- **Line 62:**
  > | **Reviewers and workers** | Started per task. A fresh reviewer reads each code change before it merges, and two read a risky one. `[gap: the smallest tasks, T-71]` A worker builds a task that is too large for the Team Lead's own window, in a git worktree of its own. |

### The roles and the flow
- **Line 59:**
  > | **CTO** | Your one point of contact. Thinks with you, turns what you decided into tasks, and checks the result against what you wanted. Writes no code. |
- **Line 61:**
  > | **Team Lead** | Takes the next task, builds it in a git worktree, has it reviewed, and merges it. |
- **Line 100,** new behind "you talk to your CTO":
  > Nothing you say is an order until you answer the summary it shows you with `ship it` or `do it`. "Stop" always counts, at once.
- **Lines 115 to 117:**
  > When tasks share no files, the CTO may ask you for a further Team Lead, three at most ([how](https://github.com/ori-atary/atrio/blob/main/docs/manual.md#5-the-three-windows)). Several have worked side by side in this repository since January 2027, and nowhere else yet.
- **Line 186,** its second and third sentence:
  > You talk to your CTO in plain words. It turns what you decided into tasks, and the Team Lead builds them one after the other.
- **Line 192:**
  > - **Process that scales with risk.** Each task has a size, and one where a fault would reach far is marked risky. A small change gets one short reading; a risky one gets a design first and two reviewers. `[gap: the smallest tasks, T-71; how much time it takes, T-55]`
- **Line 201,** its second sentence: "A small request gets a short ticket."
- **Line 215:** "tickets, decisions and every review verdict", in place of "the ranked backlog, briefs, decisions and every review verdict".

### Setting it up
- **Line 71:**
  > **You need:** Claude Code 2.1.340 or later, Git 2.29 or later, Python 3.13 or later, and on Windows, Git Bash.
- **Lines 95 to 98** `[gap: the question for the newest release, T-63]`:
  > `/atrio` first says where your project stands. Then it studies the project and asks you what the repository cannot answer, and always what the organisation around it demands. Each question comes with a recommended answer. Before it writes, it shows you one page that names every file. On your yes it sets up the three roles and their board, checks the result, and gives you the three commands to launch your CTO, Architect and Team Lead.
  >
  > A project that already has roles of its own can be brought over, and back ([how](https://github.com/ori-atary/atrio/blob/main/docs/adopting-existing-roles.md)).

### The hand-over
- **Lines 139 and 140:**
  > - **At the hand-over line** it reaches a safe point and rewrites its state file: work in flight, what it waits for, decisions, lessons. Then it works on in short steps.

### The limits
- **Lines 224 to 229** are written anew with the signing. `[gap: signing]` This sentence then takes the place of "planned to fix":
  > One limit is open: when a turn has been held once because something was not yet written down, it is not held again for what comes after that. The state file can then be one decision behind until the next turn ends.
- **Line 233:**
  > - **Spending:** there is no ceiling. ATRIO can report what was used; nothing stops it.
- **Line 221** `[gap: the first real projects, T-53]`. **Line 234** stays until T-55 and the CEO say otherwise.

### With the cut
Lines 15, 24, 32, 33, 194 and 246: the number, the badge, the links to the tag; the sentence "not released yet" goes.

### Waits
The gain of the talk before the work. `[gap: a number measured in real talks]` The two drawings: part 4.

## 2. `docs/manual.md`

### Part 4, lines 84 to 117, anew
Its heading stays. `[gap: T-59 must be merged; the question for the newest release, T-63]` The sentence with the numbers 6, 8 and 15 stays as it is, since `test_manual_numbers.py` reads it.

> 1. **Open a window of its own** on your project, not one of the three. Use the most capable model tier you can keep for the whole sitting, at high effort: a sitting that ends halfway is the main risk. Type `/atrio`. Only you can start it; a model cannot.
> 2. **It first says where the project stands:** is ATRIO here, and is it as new as the one on this machine? Then it offers the one next step and waits for you. What follows is the road of a project that has no roles yet. A project with roles of its own goes another way: [`docs/adopting-existing-roles.md`](adopting-existing-roles.md).
> 3. **It asks two things that decide the rest.** Does your branch take a push, or pull requests only? Then the roles work on a branch beside it, and a person brings that one over. And it says whether the guard can be armed: where your project has a `PreToolUse` hook of its own it can't, and then nothing but their pages holds the roles back, and a person merges by hand.
> 4. **It studies the project,** reading only, and marks each thing it concludes as stated, inferred or absent. A guess is never written as a fact.
> 5. **It asks you what the repository cannot answer.** Five questions are about the project:
>    - what it is for, and who uses it;
>    - what "working" means;
>    - what is off-limits;
>    - what the organisation around it demands and offers. This one it always asks, since such a rule may stand in no code. "No organisation restrictions" is an answer too;
>    - what comes first.
>
>    Four more are for the page that says what makes your code trustworthy: what a test may never fake, what good code of this project does, what must have been seen before a task is accepted, and where a fault would reach far.
>
>    Every question shows a recommended answer, and "yes" accepts it. "Skip" and "I don't know" are always allowed: the field becomes an Unknown, and stays visible as one. Each question says how many remain. *(The sentence with the numbers.)* The four on trust are not counted in these. How long a sitting takes is not measured yet.
> 6. **One page before anything is written:** your answers as they will stand, who decides what, every file with each line that changes, and the push to your remote, where there is one. You confirm it or change it. Before your yes, only one machine-local setting may be written, on a yes of its own; `/atrio` may then ask you to open a new window and type `/atrio` again.
> 7. **What it writes:** the rules and the programs, as your project's own copy; the pages of the three roles and their agents; the board with the project file and your page; the project's profile; and under `docs/` the pages on architecture, trust, words and the gauge. Then it arms the guard and checks it. [`docs/adopting.md`](adopting.md#what-a-project-gets) names every file.
> 8. **The report** has four parts: installed and verified, installed but unverified (with what will verify each), unavailable, and policy only. Look for the guard in it. With it come the three launch commands.
> 9. **Close the window.** Its authority ends there. Then talk to your CTO.
>
> Run `/atrio` again at any time: it says where the project stands, takes a newer release, puts a lost piece back where git holds it, or makes a change that you name to the rules' own files (part 11).
>
> More: [`skills/atrio/SKILL.md`](../skills/atrio/SKILL.md); [`skills/atrio/templates/intake.md`](../skills/atrio/templates/intake.md) (the questions, word for word).

### The other places, in the page's order
- **Lines 8 to 11,** the box. `[gap: the first real projects, T-53]` Its last two sentences, "2.10 is not released yet" and the one after it, go with the cut.
- **Lines 23 and 24,** first sentence `[gap: the smallest tasks, T-71]`:
  > Each change of code is read by a fresh reader before it merges, and a risky one by two. The smallest tasks have one reader at every place, unless somebody calls them risky.
- **Line 36:**
  > - **Git 2.29 or later.** On Windows, Git for Windows: the hooks run in its Git Bash.
- **Line 65:** the example of a tag, `v2.7`, becomes `v2.10` with the cut.
- **Lines 157 and 158,** the last sentence:
  > Open an `/atrio` window: it says what is missing, and puts it back where git holds it.
- **Lines 160 to 169,** the whole paragraph:
  > **A further team lead,** three at most. The CTO asks you when tasks share no files, and says what for and for how long.
  >
  > - **Open:** a new window with the TL's launch line. Type `/<p>-tl second`, later `/<p>-tl third`, and nothing else behind the command. A project that 2.10 set up needs nothing more. The first TL keeps working as before; all take from one queue, and a program sees to it that no two take the same task or the same files.
  > - **Close:** when the CTO says so. Keep the first TL's window.
  > - **Know:** merges run one at a time, so one team lead may wait for the other's. `[gap: whether a signing run has seen a second team lead, signing]`
- **Lines 191 to 193** `[gap: the CEO's window, item 253]`:
  > - **What the CTO brings you:** a page you open, with one or two lines in the chat: what was built and why, the result first, what it means for you, what is not done. If it is not what you meant, say so; the CTO does not ask each time. After the last task of an epic the whole is tried as one, and you get one report on it.
- **Line 219,** its beginning. The words that `test_manual_numbers.py` reads stay together, so the test needs no change:
  > - **Your page** is `<board>/BOARD.md`, about 60 lines, kept by the CTO. If your project already had a `BOARD.md` at its root, that one is your page. It says which epic you are in, what is in work, (and on as today)
- **Lines 314 and 329,** "Design" and "Risky", stay as they are, also with T-71: one of the smallest tasks is then simply not marked risky, unless somebody calls it so.
- **Line 319,** "Charter", goes. In its place:
  > - **Project file:** `<board>/PROJECT.md`: what the project is, what is decided, what is open. The CTO keeps it.
  > - **Trust page:** `docs/trust.md`: what makes your code trustworthy. You help to write it once; its third part changes only on your word.

### Part 11, lines 292 to 301
First, above the steps:
> **A project on 2.8 stays on 2.8 for now.** Nothing moves it to 2.10 yet. Its roles read the rules that are installed on the machine, and those of 2.10 do not fit its pages and its board. So while one of your projects is on 2.8, do not install 2.10 on that machine. If it has happened: in the clone, `<python> install.py --release v2.8`, then close that project's role windows and open them again. Going back changes the machine for every project. One that is on 2.10 by then would run with the older gauge, which does not fit its state files: so of two such projects one has to wait.

Then the steps:
> 1. **Read the release note,** [`skills/atrio/RELEASE.md`](../skills/atrio/RELEASE.md), newest first.
> 2. **The machine,** in one of two ways. *Without the clone,* once the machine has a release newer than v2.8: `<python> -I "$HOME/.claude/skills/atrio/atrio_fetch.py" look` shows what is new and prints the line that installs it; to stay as you are, do nothing. *With the clone:* `git pull --tags`, then `<python> install.py --dry-run` to read the plan, then `<python> install.py`. Either way the new release is put beside the old one and the links move. `[gap: the question in /atrio, T-63]`
> 3. **Each project:** run `/atrio` in it, in a window of its own. It says whether the project is older than the machine, and what is new. On your yes it shows one page with every file it would change, and each line of yours that would go. A change that you made to the project's rules is kept: where the release changed the rules too, it stops and asks you. A project never moves because the machine did.
> 4. **Close and reopen** the windows that were open during the move.
> 5. **The way back:** the line that `get` printed at its end, or in the clone `<python> install.py --release <the earlier tag>`. The earlier release is still on disk, so only links change: they are remade, and our link to a skill that release does not have is removed (a link not known to be ours stays).

And below them, new:
> **A project with roles of its own** comes to 2.10 by another road, in one move that you type and that one command takes back: [`docs/adopting-existing-roles.md`](adopting-existing-roles.md). `[gap: the first real move, T-53]`
>
> **A branch that takes pull requests only:** the roles work on a branch beside it, and a person brings that one over: [`docs/merge-tool.md`](merge-tool.md#a-branch-that-takes-pull-requests-only).

*One sentence of today's step 1 goes:* "Each release's section ends with 'How to upgrade'". The section on 2.10 has no such end yet; it is T-56's.

## 3. `plugins/claude-code/README.md`
Code by class: a reader, no go. It is read by people who install a release, so it goes in with the others.
- **Line 17:** "**Git 2.29 or later,** and on Windows, Git for Windows: the hooks ATRIO writes run in its Git Bash."
- **Lines 22 to 24** `[gap: which systems have a signed cycle, signing]`:
  > **Platforms.** Real use is on Windows 11 only. On Linux, in WSL 2, one session has run the whole hand-over cycle and `/atrio` has set up a practice project, both without a window; no role window has been open there. On macOS nothing has run live. The public check runs the test suite on all three, and installs this plugin and runs its setup steps in a scratch project, with no model. No session with a model has run from this plugin.
- **The first row of the table of commands:**
  > | `/atrio:atrio` | The CEO's own command. It first says where the project stands. A project with no roles it sets up; one with roles of its own it brings over, and one command takes that back; one that it set up it brings to a newer release, or puts a lost piece back. In any project with roles it makes your change to the rules' own files. The model never starts it by itself. |

## 4. The two drawings
Sources only, for the CEO to look at; `docs/diagrams/` is the CEO's. **Not drawn yet:** the script that draws them fetches a program from the network. The colours at the end of both files stay.

**`organisation.mmd`:**
```text
flowchart TD
    CEO["CEO (Human)"]
    CTO["CTO<br/>Thinks with you, accepts"]
    ARCH["Architect<br/>Designs what is risky or hard"]
    TL["Team Lead<br/>Builds and merges"]

    CEO <--> CTO
    CTO <--> TL
    CTO <-->|Consultation| ARCH
    ARCH <-->|Consultation| TL

    subgraph Execution["Started for one task"]
        R1["Fresh reviewer<br/>Every code change"]
        R2["Second reviewer<br/>Risky changes"]
        W["Worker<br/>A task too large for<br/>the Team Lead's window"]
    end

    TL <--> R1
    TL <-.-> R2
    TL <-.-> W

    class CEO human
    class CTO,ARCH,TL leader
    class R1,R2,W agent
```
Its text for those who do not see it (README, line 111):
> ATRIO organisation chart: the human CEO works with the CTO; the CTO works with the Team Lead and consults the Architect; the Architect and the Team Lead consult each other; the Team Lead builds, and starts a fresh reviewer for every code change, a second one for a risky change, and a worker for a task too large for its own window.

**`work-flow.mmd`:**
```text
flowchart TD
    A["CEO and CTO: Think together<br/>Nothing starts"]
    B["CTO: Summary of what you want"]
    C["CEO: The final word<br/>ship it, or do it"]
    D["CTO: Tasks, each with a ticket"]
    X["Architect: Design, one page"]
    E["Team Lead: Builds and tests"]
    F["Fresh reviewer: Stage 1<br/>Should it be there, is it safe"]
    G["Fresh reviewer: Stage 2<br/>Good code of this project"]
    H["Merge tool: Tests on the joined code"]
    I["CTO: Is it what you wanted?"]
    J["CEO: One report"]

    A --> B --> C
    C -->|Not yet| A
    C -->|Final word| D
    D --> E
    D -->|Risky or hard| X
    X --> E
    E --> F
    F -->|Findings| E
    F -->|Pass| G
    G -->|Findings| E
    G -->|Pass| H
    H --> I
    I -->|Something is missing| D
    I -->|Accepted| J

    class A,C,J human
    class F,G review
    class B,D,X,E,H,I leader
```
Its text (README, line 123):
> ATRIO work flow: the CEO and the CTO think together, and nothing starts; the CTO shows a summary, and the CEO gives the final word; the CTO makes tasks from it; the Architect designs what is risky or hard; the Team Lead builds and tests; a fresh reviewer reads in two stages; the merge tool tests the joined code and lets it in; the CTO holds the result against what the CEO wanted, and the CEO gets one report.

## 5. New: "What ATRIO needs to know"
A page of its own in `docs/`, with one line in `docs/README.md` (CEO-75). It is a guide and no form: no project fills it in, `/atrio` does that by its questions. `[gap: T-59 must be merged]`

> # What ATRIO needs to know
>
> ATRIO works by what stands in your project. This page shows each thing it needs, and where that stands. You fill in nothing here: `/atrio` asks, and writes each answer in its place.
>
> **What nobody knows is written down too,** as an Unknown. An Unknown is no permission, and it stops no other work. Before a decision that depends on it, the role finds it out or asks you.
>
> | What | Why | Where it stands | Who keeps it true | Who reads it, and when |
> |---|---|---|---|---|
> | What the project is for, and for whom | or the right thing is built for the wrong people | `<board>/PROJECT.md`, Background | the CTO | the three roles, at each start |
> | What "working" means | so that "done" can be seen | the same page, So what | the CTO | the same |
> | What must never break or leave | a builder can't guess it | the same page, Assumptions and principles | the CTO | the same |
> | What the organisation demands | such a rule may stand in no code, and is then broken without anyone knowing | `.claude/atrio/PROFILE.md`, Hard rules | you, in an `/atrio` window | the three roles, at each start; the reader, at each change |
> | What the organisation offers | or it is built a second time | `<board>/PROJECT.md`, What the code does not show | the CTO | the three roles, at each start |
> | How it is built and tested, and what must not run on this machine | so that a test does no harm | `.claude/atrio/PROFILE.md` | you, in an `/atrio` window | the three roles, at each start |
> | What makes the code trustworthy | so that builder and reader measure by the same | `docs/trust.md` | the Architect; its third part only on your word | the builder, before the first line; the reader, at each change; the CTO, before accepting |
> | The borders between the parts, and the conventions | or each change draws them anew | `docs/architecture.md` | the Architect | the Architect, at each start; the reader, at each change |
> | Where a fault would reach far | there two readers look, and a design comes first | the list `risky` in `.claude/atrio.json` | you, in an `/atrio` window | the merge tool and the program for the tasks |
> | What was decided, in your words | so that nobody asks or guesses a second time | `<board>/decisions/` | nobody changes it; a new line corrects it | the CTO; the reader, at each change |
> | What the last one learned at a place in the code | the next one starts without it | `docs/notes/` | whoever finds a line untrue takes it out | the Team Lead, before building there |
> | Your machine, and how you want to be told things | it belongs to you and not to the project | `atrio/LOCAL.md` in your Claude Code folder, never in the repository | you | the three roles, at each start |
>
> ## One example, filled in
> Made up: a rowing club lets its members book boats with a small web app. Two people build it, in a private repository.
>
> | What | What stands there |
> |---|---|
> | For what, for whom | Members book a boat from their phone. Not for guests. |
> | What "working" means | A member books in under a minute. No boat is ever booked twice for the same hour. |
> | What must never break or leave | Phone numbers never leave the club's server. |
> | What the organisation demands | The sign-in of the club's association must be used; its handbook says so, and the treasurer has it. A new paid service needs the treasurer's yes. |
> | What it offers | The association has a mail service. On offer, not demanded. |
> | An Unknown | "Unknown: how long bookings may be kept. It stops no other work. Before a decision that depends on it, look in `board/decisions/` whether it is answered; if not, find it out or ask the CEO." |
> | How it is built and tested | `npm test`. Never against the real booking list. |
> | What makes the code trustworthy | The clock is never faked when two bookings meet. Before a task is accepted, somebody has booked a boat on a phone. |
> | Borders | Only the booking part writes bookings; the pages ask it. |
> | Where a fault would reach far | Sign-in; the table of bookings. |
> | What was decided | 3 May: no payments in the app. |
> | What the last one learned | "The association's sign-in gives no e-mail address: ask for it once." |
>
> **If your project is public,** the rules of your organisation don't go into it: only the place where a rule stands, in words that give nothing away.

*Checked against* the setup's questions and the role pages as T-59 leaves them (`origin/issue/T-59`), and the standard. *Not checked:* whether a stranger understands the page; that is for the fresh reader of T-54.

## What is still missing here
`docs/vision.md` (CEO-88); the marked gaps; the gain of the talk before the work, which waits for a measured number. The warning for a project on 2.8 stands in the release note already; `docs/adopting.md` gets it with step 1 of the list.
