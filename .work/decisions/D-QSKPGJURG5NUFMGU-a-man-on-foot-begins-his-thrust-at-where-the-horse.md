---
status: accepted
date: 2027-01-01
read_if:
  - you change when a soldier on foot strikes at a horse, or how a charge ends
  - you look for riders, or add a search that every man on foot would make
refs:
  - core/battle/sim.pmr#note_coming
  - core/battle/sim.pmr#horse_met
  - core/battle/brain.pmr#meet_reach_margin
---

# D-QSKPGJURG5NUFMGU A man on foot begins his thrust at where the horse will be, and the horses are put where he looks

## Context
A thrust on foot falls 0.45 s after it is begun, and a horse at a gallop goes 3.4 m in that time. A man who waited for the horse to be within reach always struck where it had been, so spears stopped only slow horses and a gallop into a line was free. The owner wants a rider to have to think first (drive-calls/2026-12-26g-spear-and-blow, `foot-spears`), told that charges get much weaker for it.

## Decision
A man on foot who could begin a blow in this tick begins it at a horse that will be within his reach and his arc as the blow falls. It comes before any other foe, and it takes him from nothing he is bound to: a blow drawn back, a guard he has committed to, a withdrawal, the leash of his formation.
Each fast rider is put on the lists of the cells about the place where it will be, and a man looks only at the list of his own cell.
How much of his reach a man counts on is content, for each brain.

## Why
Riders are few and men on foot are many, and a man chooses his foe only now and then among those near him, which sees a gallop too late. A search that starts from the riders costs by the number of riders. Going through the bodies about each rider, one rider after the other, cost 0.054 ms a tick in the thick of `coop` at 4 threads; putting the riders on lists that the men read as they steer, all at once, costs 0.019 ms and plays the same battles.
Counting on the whole reach has the thrust fall short when the horse slows or swerves a little, so a man counts on a share of it.

## Consequences
- Ridden head on at a gallop, 120 of 120 horses are stopped by a line of spears, and as many by forks, whoever rides them (before: 26 and 21 for soldiers, none for players).
- In `coop` men on foot stop three times as many horses, both sides end with far fewer riders, and the east, which won six battles of six, wins four. Nothing was tuned for it.
- A world has room for every agent to ride and be on every cell of its box, 2.5 MB for 5,000, because tests and content may make anybody a rider.
