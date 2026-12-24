# Three short pieces: the requests

Written by the CTO, 2026-12-24, for `atrio-20261223-1/cto/46`. Each worker gets its part unchanged, with the machine's
rules, and nothing else about the way of working. Public repository: no personal data, no machine path, no secret, no
other project's internals in code, tests or commits; commits are written for an outside reader, without attribution
lines. Standard library only. All tests stay green.

## Request 186: the installer never takes a user's own link for ours

**Why.** Someone who installs ATRIO may have made links of their own in the same skills folder, for example a second
name for a skill, or a link that reaches our folder through another link of theirs. Today the installer can take such a
link for one it made, and remove or remake it. A stranger's work must never disappear because it looks like ours.

**True at the end**
1. `--uninstall` removes only links that the installer itself made. A link that the user made stays, also when it ends
   at one of our skills in the end, whatever its name.
2. The same holds where the installer remakes a link to a skill that is still present, and where it takes away a link to
   a skill that is gone.
3. Each link that stays although it reaches one of our skills is named in the output with one plain sentence that is
   true: what it is, and that it was left.
4. Where the installer cannot tell whose link it is, it leaves the link and says so.
5. All of this holds on Windows (directory junctions) and on Linux and macOS (symbolic links).

**Must stay.** A normal install, update, way back and uninstall work as today, for installs made by every released
version: a link that an older version of the installer made is still ours. `--dry-run` says exactly what would happen.
The other messages stay true; the docs that describe this say what the installer now does.

**Left open, yours to decide, and say what you chose:** how a link is known as ours. Take the simplest way that does not
need a new file, if there is one; if there is none, say why.

## Request 150: one command that tells whether an agent was compacted

**Why.** A review counts only if the reviewer's memory was not cut while it read. The standard has the Team Lead look
for that before it records a verdict (STANDARD §5). Nobody holds it today, and it is done by a script that only one
person has.

**True at the end**
1. One command, given an agent's id, says how often that agent was compacted, in one line that a person understands.
2. Its exit code tells the three cases apart: never compacted; compacted at least once; not known.
3. "Not known" covers every case where it could not really look: no transcript found, more than one that fits, a file it
   cannot read or read to its end. It never says "not compacted" there, and says which case it was.
4. It takes more than one id in one call, and then gives one line for each. The exit code is the worst case among them.
5. It only reads. It prints no content of a transcript and no machine path unless asked for the path.

**Must stay.** The merge tool and the review records work as today: nothing refuses a merge because of this command yet.
Nothing in the standard or in a role's text changes; those are the owner's.

**Left open, yours to decide, and say what you chose:** a command of its own or a new word of a tool that stands
already. Look first at what reads compactions today (`tools/atrio_spend.py`) and do not write that reading twice.

## Request 73: the roadmap page's small faults

**Why.** The page builder draws the road for an owner. Five small faults were found at its review and left.

**True at the end**
1. A plan with a wrong shape (a `today` item or a lane that is no object, a title that is a number) gets a plain
   sentence that names the place, never a traceback.
2. The check refuses a page that would load something from another host by `<body background=...>`, by
   `<link imagesrcset=...>`, or by CSS `image-set()`, as it refuses the other ways already.
3. The spend ceiling no longer looks like a step that the owner has to take. Someone who sees the page for the first
   time can tell the two apart, in the light and in the dark theme.
4. The editing mode that nothing uses is gone, if nothing uses it. Show how you know.
5. What is already mended is left alone, and you say which it was.

**Must stay.** The three example plans fill and pass the check, and look as today but for point 3. A plan that was valid
yesterday is valid today. The page still loads nothing from the network.

**Left open, yours to decide, and say what you chose:** how the ceiling looks instead. Look at the three examples in a
browser, in both themes, before you call it done.

---

# Two larger pieces: the requests

Written by the CTO, 2026-12-24, for `atrio-20261223-1/cto/48`. The same rules hold as at the top of this file. Each
piece goes whole to one fresh worker.

## Request A (core): what a merge must not let through, checked before it

**Why.** Two kinds of fault pass a green test run. A change can break what stood before and mend the old test with it,
so that nothing is red. And a text that must never be public (another project's inside, a person's data, a machine's
path) can stand in a change that is otherwise right. Once it is merged and pushed here, it is public for good.

**True at the end**
1. Before a merge, the tests of the integration branch as they stood there run against the new code. An old test that
   fails, or that the change took away or weakened so that it no longer runs, is named, one line for each.
2. An old test may change for a good reason. Then the merge goes on only where the review of that very head says so for
   that test, by name. A silent change never passes.
3. The lines that the change adds, its file names, its commit messages and its branch name are searched for private
   text. What counts as private comes from a list outside the repository, so the list itself is never published. A hit
   stops the merge and says where it stands, without printing the private text into any tracked file or commit message.
4. Without such a list the search says plainly that it did not look. It never says "clean" there.
5. The merge tool runs both by itself, and each can be run alone beforehand by whoever builds or reviews.
6. A project that adopts ATRIO and uses the merge tool gets both. A project whose tests cannot be run for single files
   gets a plain sentence on what was not checked, and its merges go on as today.

**Must stay.** Every refusal, exit code, lock and record of the merge tool as it is today; the merge pushes exactly what
was tested. No merge gets faster by checking less. A hung or killed run leaves nothing on the integration branch.
`docs/merge-tool.md` says what the tool now does.

**What to know.** This is the road by which every change reaches every project on a machine: treat it as core. A design
of about ten lines goes to the Architect before the first line of code. The parked team engine holds one form of both
checks; learn from it, and do not take over what only the engine needs.

**Left open, yours to decide, and say what you chose:** how a weakened old test is recognised, and where the review's
word on a changed test stands. Take the form that is hardest to pass by oversight.

## Request B: one log of every decision

**The owner's wish,** from his request of 2026-12-23
(`board/decisions/2026-12-23-request-status-skill-panel-and-decision-log.md`): one log of every decision of the project,
which he calls core. Today there are about 200 files and no list.

**True at the end**
1. One command finds any decision by a word, by the request it belongs to, or by its date, and shows in one line each
   what was decided and in which file it stands.
2. A person who was not there can read the log of a month from top to bottom and understand what was decided and why it
   was asked, without opening a file.
3. A program writes the log. Nobody keeps it by hand, and running it twice changes nothing.
4. What the program guessed is marked as a guess; what it did not find is shown as missing.
5. A decision that git does not track is never written into the log, not even its name. The one who runs it is told.

**Must stay.** No old decision file changes. The merge tool and the board's check work as today. Where a project has
none of the new fields, everything works as before.

**What to know.** The brief `atrio-20261223-6` holds the design, the hard lines and the checks for this lane: its lane A,
with points 2, 3, 4 and 8 of its Definition of Done. They hold here. It is built on the passed head of the asks program,
whose files it shares.

**Left open, yours to decide, and say what you chose:** how the one line is made for old files that have no summary.
