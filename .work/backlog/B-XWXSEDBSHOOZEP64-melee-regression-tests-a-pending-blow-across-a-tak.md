---
created: 2026-12-20
---

# B-XWXSEDBSHOOZEP64 Melee regression tests: a pending blow across a take-over, and a sturdier unoffered-aim room test

## Why
TODO: the need or problem, and who has it.

## Done-when
<!-- Optional. Write one observable outcome per line, starting each with "- ". -->

## Notes
From t-chop-thrust-rules (U-SMQ7EKOGTAEC3OTN)'s verifications: no test covers a seat's pending blow landing after the seat took over a soldier (core/net/fight.pmr judge_blows, Pending.striker), which once panicked the host; a room test with a short take_over_ticks would. core/net/room_test.pmr's unoffered-aim test sets offers[1] = -1 on shipped rules but leaves the weapon's `offered` count at 2, so it would reach pick's panic if it ever stepped the sim.
