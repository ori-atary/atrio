---
date: 2026-12-17
kind: direction
---
# The benchmark epic is the CTO's to orchestrate, with a TL of its own, starting now

**The CEO's words** (2026-12-17, about 19:11 local, in the CTO's window), after the CTO's advice on who builds the
benchmark and on running it in WSL:
> Hey, you know what? You're the CTO. I'm gonna let you manage and orchestrate the work. You understand well what's my
> vision for the benchmark and how important it is for the product success for people to adopt that Trio standard and
> work with it and make it helpful and eventually something to change the culture of working with AI, so people not
> only get efficient workflow but also understand and make their workings, routines and culture healthy, sound, and
> let them understand what they make decisions on. [...] Tell me if you need a separated team leader session which you
> will dedicate only for the benchmark environment preparations, local WSL environment, the driver, learning all the
> benchmarks we're going to do [...] you will have a team leader only for that. [...] So you're the CTO of the
> organization, so I'm gonna trust you.

**What it decides:**
- **The CTO orchestrates the benchmark epic** (backlog item 42), inside the accepted design
  (`2026-12-17-benchmark-design-accepted.md`) and the standing envelope. The CEO's own gates stay his: the pilot's
  and the main run's sizes, and publication.
- **A TL of its own, the bench TL,** in its own Claude Code session and in the benchmark's own repository. It holds no
  seat here and writes nothing in this repository. It reports to the CTO only. The standard speaks of one trio per
  project and is silent on a second TL under one CTO; this decision covers it, and the Architect may propose a line.
- **The driver's build moves ahead of v2.7** (it was after v2.7 and Linux, consult `atrio-20261217-2` part 7). It
  runs in parallel and takes no lane, reviewer or Architect time from v2.7. The runs themselves still wait for the
  frozen tag on Linux.
- **The machine is a WSL distribution on this desk,** as point 4 of the accepted design says, isolated from the
  Windows side; a dedicated server is reconsidered if the pilot or the main run needs days.
- **Who it compares:** the same model in every arm, as accepted (point 2); the CTO's reply of the same hour explains
  why to the CEO. A study of the standard in other tools is a later backlog item, not this epic.
