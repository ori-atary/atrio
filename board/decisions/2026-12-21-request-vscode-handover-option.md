---
date: 2026-12-21
kind: decision
---
# The CEO's request: a real hand-over option in the VS Code panel

**The CEO's words** (2026-12-21, 00:13 local, in the CTO's window, after asking how to force a hand-over and being told
`/compact` or a fresh window): "the vs code should make that an option rather then "message" button with a window
that sincerly ask - first prepare to reset, and then the save before reset. also the prepare to reset is not clear,
should be also yes or no box with considerations. and save beofre reset == handover should verify that a preaparation
was done. thats for the atrio-vscode".

**What it asks of `atrio-vscode`:**
- **A per-role hand-over action,** not a "message" button. It runs in two steps.
- **Step 1, prepare to reset:** a plain yes/no box that states the considerations:
  - what the role is doing now (a merge or a hold in flight, unsent messages);
  - its context reading against its lines;
  - that the window will compact and boot again in place.
- **Step 2, save before reset (the hand-over):** offered only after the panel has verified that step 1 was done. It
  reads the gauge's state to see the role's `handed-off` mark, and that its state file is committed and pushed. Only
  then does it offer `/compact` or a fresh window.
- **What stays the same:** the panel still sends nothing by itself. The CEO confirms each step.

Backlog item 144. It goes to the vscode TL as its next brief, sized first.

**Addendum (00:17 local), the CEO's words:** "and also - not being able to press on prepare to reset or save before reset
(if the one before did not take place or marking with green v, which explain done) and then the next option only
becomes available to click with how it looks, if the one before done. and instead of the message button , to have
"compact-roleopt" same button set for each. you can manually do it before the short step or when ever you want. aslong
as you follow the steps. pressing compact or save while tasks run hard if you are team leader, will always pop you up
and saying hold your horses, you go workers, let them finish , or or somthing like that. (professionaly written of
course)"

**What it adds:**
- **One button set per role, named "compact-roleopt",** in place of the message button. The steps run in order:
  prepare to reset, save before reset (the hand-over), compact.
- **Each step is disabled until the one before is done.** A done step shows a green tick and says what was done.
- **Any time:** the CEO may run the set whenever he likes, before the short-step line or later, as long as the steps
  run in order.
- **A warning for the TL:** when save or compact is pressed while its workers, reviewers or a merge are running, a
  plainly worded notice says so (the live agents, a merge or hold in flight) and advises letting them finish first.
