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
