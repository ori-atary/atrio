# The intake: the questions and the shape of the study's guess

`/atrio` reads this page at the intake. `SKILL.md` holds the case, the budgets, the stop rule and the rhythm; this
page holds the questions, their order and the shape of a guess. The charter's fields are in `charter.md`.

## The rules of asking

- Look a fact up in the repository before asking it. Ask only what the study marks inferred or absent. A field the
  study marks stated is not asked: it shows on the one page, for the human to strike or edit.
- Every question carries a recommended answer. "Yes" accepts it. "Skip" and "I don't know" are always allowed, and
  either one makes the field an Unknown.
- Say how many questions remain: "question 4 of at most 8". The most comes from the budget for the case in `SKILL.md`.
- Where an answer changes the next question, ask one question and wait. Where it does not, ask up to three together.
  Never show every question at once.
- Write the human's answer in the human's words. Never write a guess as a fact. A field with no answer is written as
  "Unknown: to be settled by the role named, by the milestone named (the backlog id)", and each Unknown becomes one
  backlog line of its own.

## The study's guess

For each field of the charter the study returns one row, in this shape:

| Field | The guess | The evidence (file and line) | How it knows |
|---|---|---|---|
| the charter field's name | one line, in plain words | the file and line it rests on, or "none" | stated, inferred or absent |

- stated: the repository says it in words.
- inferred: it follows from what is there. Ask it, with the guess as the recommended answer.
- absent: nothing says it. Ask it.

## The questions

Ask them in this order. Each shows its words, its recommended answer and the charter fields its answer fills.

### 1. Purpose and users

- Ask: What is this project for, and who will use it? Name the real people or roles, and who it is not for.
- Recommended answer: the study's guess from the README and the code, in one sentence for each part.
- Fills: What it is; For whom.

### 2. What "working" means

- Ask: What are two to four things a user could see or do that would tell you it works?
- Recommended answer: the study's guess from the tests, the examples and the issue titles, written as things a user
  can observe.
- Fills: What "working" means.

### 3. What is off-limits

- Ask: What must never break? Which areas does no one touch? Which data never leaves?
- Recommended answer: the study's guess from the hard rules, the licence, the secrets and the production paths it
  found; with nothing found, "nothing yet" and an Unknown.
- Fills: Off-limits.

### 4. What comes first

- Ask: What is the first milestone, and which three to five items make it?
- Recommended answer: the study's guess from the open issues, the roadmap and the last commits; on an empty folder,
  the first Architect consult and a remote with a required check.
- Fills: What comes first.

### 5. The meaning of P0 to P3

- Ask: What puts an item at each level in this project?
- Recommended answer: the study's proposal from the issue labels and the release rhythm, marked as a proposal.
- Fills: the profile's section on P0 to P3. The charter cites it and never repeats it.

### 6. Who decides merge, push and release

- Ask: Who decides a merge, a push and a release: you, or a role you name?
- Recommended answer: the CEO decides all three until the CEO says otherwise.
- Fills: the profile's line of authority, cited from the charter and never repeated; the CEO's line of People.

## Added by the case

### A team repository

- Ask: Who else commits here, and which rules come from the organisation?
- Recommended answer: the study's list of authors in the last 90 days and the code-owners file it found.
- Fills: People.

### The empty folder

- Ask: Shall I start a git repository with a first commit, and where will the remote be?
- Recommended answer: yes to the repository; the remote the human names, or none yet, which makes "a remote and a
  required check" the first backlog item.
- Fills: What comes first.
- Ask: Which stack do you wish for, where will it run, and what may it cost?
- Recommended answer: none: the choice is the Architect's first consult. Write the answer as a constraint or a wish,
  never as a decision.
- Fills: Off-limits; an Unknown for the Architect's first consult.

## What is not asked

The Unknowns and the Changes of the charter are not asked. Unknowns come from the stop rule and from the stack answer above. Changes starts as
"None yet." and gains a dated line, naming its decision file, each time the CEO's recorded word changes the charter.
