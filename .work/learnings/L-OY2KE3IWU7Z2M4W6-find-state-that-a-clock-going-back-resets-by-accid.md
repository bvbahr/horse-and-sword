---
date: 2026-12-30
read_if:
  - you change a clock, a loop or a restart in the client
refs:
  - client/run_clock_test.pmr#test_the_bodies_of_a_watched_battle_outlast_its_scene
---

# L-OY2KE3IWU7Z2M4W6 Find state that a clock going back resets by accident by comparing with a run whose clock does not

## Observation
Glides and settling were put right only because the clock of a watched run happened to go back at the end of its scene; an observer's replay, where it did not, carried them into the next battle. It showed when the same battle was drawn twice, once in a scene that ends and once in one that does not, and the frames were compared.

## Why it matters
A clock that jumps back hides missing resets, and no test of a single run finds them. Comparing a run with one that has no such moment finds all of them at once, whatever the state is.
