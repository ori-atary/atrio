---
name: atrio-status
description: Shows the CEO of the ATRIO repository on one page where the work stands, what happened today and which decisions wait, read by a program from the project's records. Use when the CEO runs /atrio-status, or asks "where are we" or "what do you need from me".
---
# /atrio-status
Only in the CTO's window; in another one say so and stop. You look nothing up and write nothing for it.
1. `<PY> -I tools/atrio_status.py page --out <a file in your scratch folder>`. If it refuses, tell the CEO why, in one line.
2. Publish the file as a private page, at the link that the program names, if it names one. Where that cannot be done, give the file's path.
3. `<PY> -I tools/atrio_status.py shown <the file>`, with `--link <the link>` behind it only where the page was published.
4. In the chat two lines and the link: where we are, and how many decisions wait. Nothing that the page does not say.
If something on the page is wrong, mend the record it came from, never the page. Pasted answers: `tools/atrio_asks.py take`.
