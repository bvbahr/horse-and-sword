---
status: accepted
date: 2026-12-31
read_if:
  - you change how a rider chooses or keeps the side he passes a foe on
  - you add something to a soldier that must last from one tick to the next
refs:
  - core/battle/sim.pmr#takes_on_right
  - core/battle/sim.pmr#meets_in_s
  - core/battle/riding_in_test.pmr
---

# D-A3VI6XUEU5STYCN4 The side a rider passes on is read from the line he charges along, and kept nowhere

## Context
A rider who strikes beside the horse passes with the foe on the hand he strikes with, where he rides straight at them (the owner, 2026-12-30). To hold to that through a charge, the side he chose was first kept in a field of its own. It steered him and was in the digest, but nobody had put it in the save, and it needed clearing whenever his foe changed.

## Decision
The side is worked out anew on every tick from the line he charges along, which is saved already: the nearer side of that line stays his side, and only where he rides straight at the foe does the hand decide. The place he makes for is where the foe will be when they meet, counted with the speed at which the two close.

## Why
What is worked out from saved state cannot be missing from a save, cannot go stale when the foe changes, and needs no rule for when it ends. Counting only his own speed put him 50 degrees off against a foe who rides to meet him.

## Consequences
His line may cross the foe's place by a degree or so and back while the foe steps about; that costs him nothing measurable. A rider who strikes over the horse's nose has no such side and does not look ahead, as before. Only a few charges in a hundred of a big battle ride straight at a man, so there the foe is on the sword's side about half the time, as chance has it.
