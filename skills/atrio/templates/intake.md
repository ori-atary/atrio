# The intake: the questions and the shape of the study's guess

`/atrio` reads this page at the intake. `SKILL.md` holds the case, the budgets, the stop rule and the rhythm; this
page holds the questions, their order and the shape of a guess. The answers fill the project file (`PROJECT.md`), the
trust page (`docs/trust.md`) and "Hard rules" of the profile (`.claude/atrio/PROFILE.md`).

## The rules of asking

- Look a fact up in the repository before asking it. Ask only what the study marks inferred or absent. A field the
  study marks stated is not asked: it shows on the one page, for the CEO to strike or edit. One question is always
  asked, stated or not: what the organisation demands (4).
- Every question carries a recommended answer. "Yes" accepts it. "Skip" and "I don't know" are always allowed, and
  either one makes the field an Unknown.
- Say how many questions remain: "question 4 of at most 8".
- Where an answer changes the next question, ask one question and wait. Where it does not, ask up to three together.
  Never show every question at once.
- Write the CEO's answer in their words. Never write a guess as a fact. A field with no answer is written as
  "Unknown: <what is not known>, to be settled by <the role>", one line each under **Open** in the project file. An
  Unknown of question 4 stands under "Hard rules" of the profile instead, in the words given there.

## The study's guess

For each question below the study returns one row, in this shape:

| Field | The guess | The evidence (file and line) | How it knows |
|---|---|---|---|
| the question's name | one line, in plain words | the file and line it rests on, or "none" | stated, inferred or absent |

- stated: the repository says it in words.
- inferred: it follows from what is there. Ask it, with the guess as the recommended answer.
- absent: nothing says it. Ask it.

## The questions

Ask them in this order. Each shows its words, its recommended answer and what its answer fills. The first five are
about the project. The last four are those of the trust page, which the CEO helps to write once: an answer there is
a line that a change can be held against, with the place that shows it.

### 1. Purpose and users

- Ask: What is this project for, and who will use it? Name the real people or roles, and who it is not for.
- Recommended answer: the study's guess from the readme and the code, in one sentence for each part.
- Fills: the project file, Background.

### 2. What "working" means

- Ask: What are two to four things a user could see or do that would tell you it works?
- Recommended answer: the study's guess from the tests, the examples and the issue titles, written as things a user
  can observe.
- Fills: the project file, So what.

### 3. What is off-limits

- Ask: What must never break? Which areas does no one touch? Which data never leaves?
- Recommended answer: the study's guess from the hard rules, the licence, the secrets and the production paths it
  found; with nothing found, "nothing yet" and an Unknown.
- Fills: the project file, Assumptions and principles.

### 4. What the organisation demands

- Ask: What does the organisation around this project demand? What is forbidden, what must be reused, which existing
  services, tools or standards should we know about, who must approve, and where is it written down?
- Name a few examples with it: sign-in, shared libraries, logging and monitoring, approved stacks, where things are
  built and run, engineering standards.
- Always asked, also where the study marks it stated: a rule may stand in no code.
- Answers to pick: "No organisation restrictions", and the matter of restrictions is closed; the rules and what is on
  offer, each with the place where it is written; "I don't know", which is written as Unknown, never as no
  restrictions. Something on offer can be named beside the first answer too: say so when you show the three.
- Recommended answer: what the study found, each with its place; with nothing found, "I don't know".
- Where neither the repository nor the CEO has said in words whether the project is public, this stands with the
  question, word for word and with no guess beside it: "I can't tell whether this project is public. Unless you say that
  it is private, I treat it as public." A remote that is a folder, or no remote, says nothing about it, and neither does
  a "yes" to your recommended answers: then it is treated as public.
- Keep apart what is demanded and what is on offer. What is only there to be used, or recommended, is on offer and
  never becomes a hard rule. Where the answer does not say which it is, write it as on offer, and whether it must be
  used as an Unknown.
- An Unknown here reads: "Unknown: <what is not known>. It stops no other work. Before a decision that depends on it,
  look in `<board>/decisions/` whether it is answered; if not, find it out or ask the CEO. Its answer is written here
  only in an `/atrio` window, on the CEO's word."
- In a public project write only the place where a rule stands, never its text, and the place in words that give
  nothing away: no internal address, server name, file path or document number, but for example "the company's security
  policy; the CEO has it". A rule that is written nowhere: only that there is one, and that the CEO is to be asked. The
  same holds for what is on offer, and for every file: the trust page and the record too.
- In a public project "Hard rules" always begins with these words, whatever the answer was: "This project is public:
  ask the CEO about the organisation's rules and services as a private question, so that their words stay in the private
  folder. In the project's files and commits write only what follows for the work and the place, in words that give
  nothing away." Where you cannot tell whether it is public, they begin "This project may be public".
- Fills: the profile, Hard rules, with what is demanded; the project file, What the code does not show, with what is on
  offer. Each of its lines says that it is on offer, and either that it is not demanded or that this is an Unknown under
  "Hard rules". The three roles read both pages at their start, so nothing else is written into both.

### 5. What comes first

- Ask: What should be done first, and what would you name next?
- Recommended answer: the study's guess from the open issues, the roadmap and the last commits; on an empty folder,
  a remote and a first design by the Architect.
- Fills: the project file, Now what. The CTO makes the tickets, not this window.

### 6. Testable

- Ask: What may a test never fake here, which faults must be tried too, and where must the tests be green?
- Recommended answer: the study's guess from the tests and the pipeline it found.
- Fills: the trust page, 1. Testable.

### 7. Mergeable

- Ask: What does good code of this project do, and what does it never do, that a new builder would get wrong?
- Recommended answer: the study's guess from the conventions it sees in the code and the contributing page.
- Fills: the trust page, 2. Mergeable.

### 8. Trustworthy

- Ask: Before a finished task is accepted, what must have been seen beyond the tests, and what is the way back?
- Recommended answer: it is tried once the way a user would, and the way back is to take the merge back.
- Fills: the trust page, 3. Trustworthy.

### 9. Risky

- Ask: Where would a fault reach far: sign-in and secrets, money, personal data, stored data, the road to production?
- Recommended answer: the study's list of those paths; with nothing found, none.
- Fills: `risky` in the values; the trust page, 3. Trustworthy.

## Added by the case

### A team repository

- Ask: Who else commits here?
- Recommended answer: the study's list of authors in the last 90 days and the code-owners file it found.
- Fills: the project file, Assumptions and principles.

### The empty folder

- Ask: Shall I start a git repository with a first commit, and where will the remote be?
- Recommended answer: yes to the repository; the remote the CEO names, or none yet, which makes "a remote" the first
  line under Now what.
- Fills: the project file, Now what.
- Ask: Which stack do you wish for, where will it run, and what may it cost?
- Recommended answer: none: the choice is the Architect's first design. Write the answer as a constraint or a wish,
  never as a decision.
- Fills: the project file, Assumptions and principles; an Unknown for the Architect.
