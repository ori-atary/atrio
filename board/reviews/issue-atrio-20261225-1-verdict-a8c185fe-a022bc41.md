---
brief: atrio-20261225-1
branch: issue/atrio-20261225-1-verdict
head: a8c185fee5201cff8391bc4ae21ab113b8eea29e
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: a022bc41b46f3b0f3
---
**What this change does.** A new command takes a reader's own last answer from the transcripts and writes it as a verdict file for the merge tool, or refuses and says why.

**Value and place:** yes. It is one new tool with its tests and two docs pages. It imports the merge tool's own reading and the compaction check of piece 150. No old test and no other tool is touched.

**Must-fix:** none.

**Should-fix**
1. `tools/record_review.py`, `check_public`: the header is searched too, and the reader cannot mend the header. For a branch whose name has the word home or users between two hyphens, every answer is refused on the `branch:` line, and the message says to ask the reader again. Seen on a made-up branch. The extra round is wanted elsewhere, but here no round helps, so only a record by hand is left. Smallest fix: leave the branch's value out of the folder rule (not out of the name rule), or say this case in the message and in `docs/merge-tool.md`.

**Nice-to-have**

2. The machine's user name passes when an escaped line break stands right before it, as in a pasted Python string: the `n` of `\n` counts as a letter beside the name. Names in other forms that also pass: a tilde with another user's name, a Linux media mount, the flattened form without its first hyphen or with underscores. I judge none of these ordinary in a review.
3. One refusal is held by no test: "cannot be read to its end" in `last_answer`. It is reached only when the file changes between two reads. Without it nothing is written either.
4. `docs/merge-tool.md` line 228 is 165 characters long; the paragraph was not wrapped again.
5. A machine whose user has a general name outside the short list (`ubuntu`, `test`) would refuse each answer that holds the word.

**Request 2, line by line**
1. Met: one command, the reader's id, the reader's own last answer. The bytes were as the reader wrote them, plus the agreed `reader` line, also with mixed line ends and a Unicode line separator.
2. Met: no reader, compacted, no header, head absent or not the branch's, record there already: each refuses with its reason.
3. Met: unknown compaction, a missing or unreadable meta file, an unlisted folder and a fault of git all refuse. No half record was seen, nor a leftover folder or temporary file.
4. Met: the merge tool's own loader read a committed record with no change by hand.
- Additions: the two rules for names are met as written, with point 2 as their edge. A later message, after the answer or between its lines, refuses. `must_fix` takes numbers only, and the refusal says so.

**My scenarios,** on a made-up repository through the command line
- Six runs at once for one reader: one wrote, five refused, one file, no temporary file.
- FAIL with `[1, 2]`, committed: read back by the merge tool as FAIL with 1 and 2.
- Refused, nothing written: a message queued after the answer with other records behind it; one between its lines; an API error last; an answer cut at the token limit; a compaction after the answer; the reader's type in another case; the machine's user name in another case; a head that only the remote main holds; a head of a later branch.
- `reviews` being a file: exit 1, no traceback, nothing left.
- About 30 ways to write a name: the ordinary path forms, in JSON, tables, bold and quotes, are refused.
- Real transcripts of this project, counts only: 298 readers, 295 with a finished answer, each of one text block. Of 26 answers with a header, the name rules refuse 6 and the `must_fix` rule 2.

**Tests:** `test_record_review.py` 245 passed; `test_atrio_templates.py` 85 passed. I undid 32 parts one at a time in a copy: 31 made a test fail, the one left is point 3.

**Docs and commit messages:** true where I checked them. I found no machine path, session id or user name in the difference.

**Assumed:** the compaction check of piece 150 is right, as it was reviewed on its own.

**Not checked:** the full suite; `test_merge.py`; Linux and macOS, where the file is put in place by a hard link; the command on a real reader, since it would write into the main checkout; other versions of Claude Code. I came across no earlier finding.