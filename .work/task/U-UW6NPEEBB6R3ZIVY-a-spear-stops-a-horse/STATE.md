---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2026-12-26
success_criteria:
  - A thrust of a spear, fork or lance that lands on a horse or its rider against the way they are riding takes their whole speed in that tick; one from behind or from the side does not
  - The same for a player's horse and for a player's own thrust, as host and client foresee it
  - The horse is seen to stop, and those behind it do not ride through it
  - 'A battle with riders before and after is reported: how many live, how often they are stopped, how long it lasts; nothing is tuned for it'
  - The owner has seen it in the game
---

# task/a-spear-stops-a-horse

## Purpose
A rider runs on through the spear that struck him, which robs spears of what they are for and the player of a reason to fear or trust them.

## Scope
In: the rule, for soldiers and players alike; the horse seen to be stopped, rearing with the kinematics that exist (the involuntary half of B-G77JELBPD5FO6JU7)
Out: braced pikes and couched lances (B-3G3MYWJ3FFC35SHS), how riders choose their way (U-YSXROH2DZUKYP4PQ), a player's own rearing, tuning

## Context & constraints
Whether a thrust that a shield stops halts the horse too is asked on drive-calls/2026-12-26c-slashes (question stopped-thrust); built as only a hit until the owner answers. Brief: gpc21:/scratch/agent1/horse-and-sword/scratch/drive/brief-spear-stops-horse.md.

### Origin
Promoted from backlog: B-HI47ET454WA53Y3D A spear that meets a rider head on stops the horse dead

### Why
A rider runs on through a spear that has struck him. The owner on drive-calls/2026-12-25j-weapon-lengths (2026-12-26), riders: "a spear hit in the opposite direction of travel should stop a horse(man) dead in their tracks".

### Done-when
- A thrust of a spear, fork or lance that lands on a horse or its rider against the way they are riding takes their whole speed in that tick; one from behind or from the side does not
- The same for a player's horse and for a player's own thrust, as host and client foresee it
- The horse is seen to stop, and those behind it do not ride through it
- A battle with riders before and after is reported: how many live, how often they are stopped, how long it lasts; nothing is tuned for it
- The owner has seen it in the game

### Notes
Goes with the riders' step of s-weapon-lengths (U-YSXROH2DZUKYP4PQ, step 5), which makes them ride out of a fight: a stopped rider stands among spears and has to get away from a stand. A blow that a shield stops does not count as a hit, unless the owner says otherwise. How a horse shows it (rearing, or down on its haunches) is a look for the owner. Later the speed the two meet at can also say how deep the spear goes.
- Open, for the owner's next dert sheet (with the clips of the slashes): does a thrust that the rider's shield stops halt the horse too, or only one that hits? Built as only a hit until they answer.


## Next
Delivered and merged to main at ae9d0c2; ready to close. Follow-up 0.9 s player horse stand tracked in B-TLVAT4YFSSOJ3UIO.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- 9d73cab, by its author (raw logs gpc21:/scratch/agent1/horse-and-sword/scratch/spear-stops-horse/): a rider met head on goes from 7.48 m/s to 0 in that tick, from the side, from behind or guarded he does not; nearest rider behind a stopped one 1.63 m, none rode through; battles on five seeds: army_personas 90 to 91 s, co-op 101 to 102 s, tactical_flank 105 to 108 s, winners unchanged, a stop lasts about 1.1 s. A player's horse goes back up to 0.47/0.89/1.44 m at 0/100/200 ms, worked off within 0.38 s, no snap. Missed: the rear comes down 0.137 m a picture (bound 0.122); unproven: the cost of a tick, noise above the 1 % bound.
- 9d73cab merged with main, by an independent reviewer: check, save:resume, smoke pass, net:hash 0x9794cfeb499a165c on 1 and 4 threads; three places land a blow and all are right; the player's horse thrown back 0.47/0.89/1.44 m, repeated exactly; co-op on five seeds 101.5 s against 100.7 s, same winner; a tick +0.10 % over 20 pairs, inside the noise of -1.5 to +1.3 %.
- 5deb953 (fixes 02636e5, 28a4753, 5deb953) merged with main, by the same independent reviewer (gpc21:/scratch/agent1/horse-and-sword/scratch/spear-stops-horse-review/): check, check:traps and save:resume pass, net:hash 0x9794cfeb499a165c on 1 and 4 threads; no false rear in co-op at 1x, 2x and 4x, 226 of 228 true stops rear at 1x and 2x, 244 of 245 at 4x; pictures of 100 ms bring no false one; the horse of a player who let go turns at most its pivot, 2.83 degrees a tick, in 25 of 25 stops; client and host agree in 300 of 300 ticks; each of five rules taken out fails one test. Smoke passed by the author only. Nothing medium or above is left.
- The owner on drive-calls/2026-12-26c-slashes (2026-12-27), stopped-thrust: no — a thrust stopped by the rider's shield does not stop the horse (matches what is built).

- The owner on drive-calls/2026-12-26g-spear-and-blow (2026-12-27): horse-stop=good, own-horse-stands=stand (0.9 s player horse stand recorded in B-TLVAT4YFSSOJ3UIO). Merged to main at ae9d0c2 (`mise run check` passed: 294 core + 211 client tests; `net:hash` 0x9794cfeb499a165c agreed on 1 and 4 threads; `save:resume` passed 300/300 ticks across all scenarios).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: a horse whose player holds no key is never turned by its velocity, for the crowd that pushes it would spin it and its rider's arc with it (core/battle/melee.pmr#step) (D-E22YCOJGAHQXU3YE; also recorded D-2YLXXFG42LOA5CWF for stopped-thrust=no)
- [x] learning: what a body does in a battle that can be watched faster or slower is timed by the battle's clock, or every horse brakes four times as hard at 4x (client/idle.pmr#step_track_horse) (L-UKYQZ5SWCLH2U5RZ)
- [x] backlog: with the key held a stopped player's horse still snaps round when others push it, 2 of 25 staged stops, 114 degrees at most (goes away if it stands, question own-horse-stands) (B-TLVAT4YFSSOJ3UIO)
- [x] backlog: a player's own thrust stops the rider a round trip late, about 1.2 m further on at 100 ms; about one stop in 45 draws no rear (B-BCEEBWD2S6O2XQL2)
