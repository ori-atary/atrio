---
date: 2026-12-27
kind: decision
brief: none
---
# Directive: live decisions

**The CEO's final word,** 2026-12-27, about 00:07 local, in the CTO's window, to the whole summary below, shown there as the last thing but one:

> ship it
>
> it should be i guess the vscode version 0.9
> and also it should be usefull as a mechanism (same flow) for the future plugins (claude code and codex)

**How the CTO reads the two additions:** neither changes what is built, so the summary was not shown again, and the CEO was told so.
- The new version of the VS Code extension is 0.9.0.
- The flow must not depend on VS Code: a decision is a file in the project, one program makes, changes, closes and reopens it, and the extension only reads. So a plugin for Claude Code or Codex can use the same files and the same program. The plugins themselves are not part of this.

The summary, word for word:

---

# Executive summary: Live decisions

## Background
You want the open decisions in VS Code to be live: updated, dropped when they no longer matter, and brought back when they do. You called this a core competency of ATRIO. A test in a real VS Code, with a made-up project, showed that the list already changes by itself, mostly within a second. This summary closes the gaps that the test found.

## Principle
- The list shows only what still needs you. What is settled or dropped leaves it, and stays readable under the closed ones. (my reading of your words)

## What
**Objective:** you can trust the list of open decisions in VS Code: it follows the records within seconds, and the records are kept clean.

**What gets built**
1. **Bringing back.** One command for the CTO opens a closed decision again under its old number, with the reason and how it had ended. If you had already answered it, your old answer stands until you give a new one. Today this is done by hand, and one slip can hide the decision from you.
2. **Three small repairs in VS Code.** A decision that is open again always counts. An old question in a work order no longer shows once its answer is written there. A dropped decision says why, also where you had already answered it.
3. **What changed since you last looked.** Each decision is marked as new, changed or back until you open it. Dropped ones stand in one line, "dropped since you last looked", until you open that. (added by the CTO; it is the largest piece, and you can strike it alone)
4. **Keeping the list clean.** Whenever a task is accepted or you decide something, the CTO goes through the open decisions and drops or updates what no longer fits. One sentence on the CTO's page says so. (added by the CTO)

**Key results**
1. In a real VS Code, a decision that is changed, dropped and brought back shows correctly within ten seconds without reloading, also when you had already answered it. Yes or no.
2. When you come back to VS Code after decisions have changed, you see at a glance which ones are new, changed, dropped or back. Yes or no, by you.
3. In the planned week of real use, you find no decision in the list that was already settled or no longer mattered. Yes or no, by you.

**Definition of done:** the command and the new version of the extension are finished and tested, you have that version installed, the sentence stands on the CTO's page, and the docs are true.

## So what
You stop reading old questions, and you notice at once when a new one needs you.

**What it can't promise:** a program can't know that a question no longer matters. The CTO has to see that. Point 4 makes it a duty, and key result 3 measures it. Your answers still reach the CTO by copy and paste.

## Now what
- After your "ship it" it becomes two tasks: the command in ATRIO, a small one that comes after the status command, and the new version in VS Code, built by its own Team Lead at the same time. The bug test and the work for your other projects keep their order.
- You see the sentence for the CTO's page once in an `/atrio` window, together with the one for the status command. The new version of the extension is published only after your yes.
- Installing it can reload VS Code and end the open Claude windows, so we choose a quiet moment.
- **Not now:** answering in VS Code without copy and paste, messages on your phone, the extension in your other projects.
- **Open:** nothing.
