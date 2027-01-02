# The exact words for T-54, place by place

The Architect, from 2027-01-02 on. The list they come from is [`T-54.md`](T-54.md). Line numbers are those of `main` at `4aa6f65a`. **Nothing here is in a page yet.** The README and the manual change on one go of the CEO's, right before the release.

**How far:** part 1, the README, is a first draft. The manual and the plugin's README come next. `docs/vision.md` waits for CEO-88.
**A gap** is marked `[gap: ...]` and names what it waits for.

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

### Still to write
- The gain of the talk before the work. `[gap: a number measured in real talks]`
- The two drawings, as sources for the CEO to look at.
