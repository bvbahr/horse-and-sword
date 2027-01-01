---
date: 2027-01-01
read_if:
  - you make an arena in something that happens more than once in a run
  - you start a thread that needs memory of its own
refs:
  - client/main.pmr#Rounds
  - client/seek.pmr#Desk
---

# L-5KI6JC43QXP6JNEQ Pomar gives an arena back only when the process ends, and a process may have 1024 of them

## Observation
Since the game comes back to its screen, one process plays many battles and waits for many joins. An arena made for each ends the process at the 1024th. `free_all(release = true)` empties one and gives its memory back to the system, but never the arena itself.

## Why it matters
No single round shows it. What a round or a try needs is made once in the run and emptied before the next, and a thread that serves many tries is kept and asked again.
