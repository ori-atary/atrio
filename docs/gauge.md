# The gauge: how a role outlives its window

A window's memory fills up, and Claude Code then compacts it: what was said becomes a short summary. A role must never meet that unprepared. So the gauge, `skills/compaction-roleopt/roleopt_gauge.py`, reads at each prompt and each tool call how full the window is, and says what to do. How it is built, and how it can fail: `docs/gauge-failures.md`. Who holds a seat: `docs/seat-files.md`.

## The lines
| Line | At | What you do |
|---|---|---|
| Short-step line | 280,000 tokens | begin nothing longer than 50,000 tokens. Cut larger work up, with a commit or a record between the parts |
| Hand-over line | 330,000 | stop, and run `/<project>-<role>-oldtonew` |
| Compaction | about 366,000 | nothing: the same window begins again as the same role |
| The setting, `--autocompact` | 400,000 | stands in `LOCAL.md` for each seat |

The gauge counts down from the setting: 34,000 to the compaction (measured: Claude Code compacts about that far below it), 36,000 for writing the hand-over and as a reserve, 50,000 for the longest step.

## The cycle
1. **Work.** Whenever a piece of work ends, bring your state file up to date: a window that stands idle may be compacted with no warning.
2. **Hand over** at the line. The page `-oldtonew` says what to write.
3. **Go on** from the file, in short steps. Nobody waits for the compaction.
4. **Begin again.** The gauge shows the head of your state file. The file is the record, the summary only a pointer. Read it to its end, look at git, then run `booted`.

## What it holds
| Moment | What the gauge does |
|---|---|
| A turn ends | holds it once while files of yours are not committed, and names them. Above 200,000 tokens it also asks for the state file, if you committed on `main` since. During a start it holds the turn until `booted` |
| Claude Code wants to compact in the middle of a turn, past the short-step line, and you have not handed over | holds it back, ten times at most. The compaction of a window that stands idle it never holds |
| `handed-off` | refuses a state file that is missing, too old, too long, without its parts or not committed |
| You start an agent past the short-step line | refuses it: for a Team Lead until the hand-over, for the others until the state file is new. Before `booted`: for everyone |
| You read a large file between the two lines | refuses more than fits before the hand-over line: read it in parts. The state file is always let through |
| `booted` | refuses until the seat is yours and the state file and `LOCAL.md` were read |

At the end of a turn it asks once for each thing and then lets go. **A fault in the gauge never stops the work.** It sees that a file is new and has its parts, not that it is true: that is yours. Its log lies outside the repository, and a shell could change it: it stops slips.

## When your agents are still running
Each has a memory of its own, and they live on through your compaction. From the short-step line a Team Lead starts no new one and asks those that run to end their step, commit and report (`/atrio-tl-oldtonew`). Hand over when all have ended, or at the line, or after 40 minutes, whichever comes first. Do not stop one for the hand-over: a stopped one cannot go on. What it committed counts; an answer that did not arrive does not.

## Another model or project
Begin with these numbers. They were measured on windows of 1,000,000 tokens, 2026-12-10 to 18 (`docs/consults/atrio-20261218-3.md`). The setting must be at least 293,000, or there is no room to work between two hand-overs. If the model's window ends close above the setting, do not switch on the holding back of the compaction: ten times holding cost about 44,000 tokens.
