---
phase: execute
parent: U-KS2HU2KWGHG3G3DG
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - Under M0's link (8 players, 100 ms round trip, 20 ms jitter, 1 % loss) the net bench reports, on deb19, own blow input to its result shown at p50/p99 and enemy blow shown to block accepted at p50/p99, against the 200 ms budget
  - The melee rules (directions, four by default; which block stops which blow; wind-up; agents' direction weights and read chance) are content, rejected at load if bad
  - 'Every draw is a pure function of battle seed, tick and agent id: the state hash is the same at 1 and 4 threads'
  - It runs as a mise task; the numbers and the command are in Evidence
---

# slice/s-melee-probe

## Purpose
Measure directional melee under option a (own swing predicted, hits and blocks rewound to the player's view tick) inside the net bench, before anything builds on it; slice 4 ports it (D-FS6BUG4M7H6CJYBH, D-FGZVB444O5T66XOK)

## Scope
In: the melee rules as content (content/battle/melee.json) and as one way of resolving a blow in core/battle (melee.pmr, `sim::land`) that agents use in the sim today; the net bench's `melee` model (bench/net/melee_run.pmr) with its mise task `bench:melee`; the host's rewind history (core/net/rewind.pmr).
Out: the client (slice 4), damage to avatars and their death, a human's reaction time, putting the wind-up into the real snapshot codec, the avatars' own wind-up state in the sim (an avatar's blow lives in the bench host), balance.

## Context & constraints
The bench's clients and host are a bot per remote avatar and a host that plays the battle in a crush (content/net/scenarios/melee.json, battle `crush`: 5000 agents, front-rank avatars, so every avatar is under blows from the first seconds). Option a only (D-FGZVB444O5T66XOK). Wind-ups and verdicts ride the 20 Hz snapshot cadence in datagrams of their own over the same link.
Judged against the 200 ms budget: the verdict's way back to the client (input to verdict at the client), and for a defender the wind-up shown to the guard accepted. The result is *shown* at the later of the blade's landing (the wind-up after the input) and the verdict, so at a 200 ms wind-up it shows at exactly 200 ms when the verdict is in time.

## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->
Done and awaiting review. Slice 4 ports it: the avatar's blow, guard and wind-up into the shared tick and the client.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
`mise run check` passes. Measured with `mise run bench:melee` (= `bench-net --model melee --scenario melee --seeds 5`, release build, virtual link clock, so the numbers are the same on any host; the run is repeatable byte for byte), on deb19 (i5-7500, 4 cpus, quiet: load average 0.37 0.21 0.17 before, 0.65 0.30 0.20 after; binary and content under /home/agent1/scratch/horse-and-sword/U-WDUVTI55U5M7NN5V/). M0's link: 8 players (7 remote avatars), 100 ms round trip, 20 ms jitter, 1 % loss; 4 directions, 200 ms wind-up, 30 Hz ticks, 20 Hz snapshots, client shows 116 ms behind (50 up + 66 interpolation). 5 seeds pooled:

- own blow, 931 blows (547 hit, 264 stopped, 120 missed): input to the host taking it p50 63, p99 96 ms; to the host's verdict p50 75, p99 96; **input to the verdict at the client p50 131, p99 187, worst 203 ms** (1 of 931 over 200); input to the result shown, the blade landing or the verdict, the later: p50 200, p99 200, worst 203 (1 verdict after the blade). Within 200 ms at p99, by 13 ms.
- defence, 10488 wind-ups shown at avatars: **reaction window as seen: p50 200, p1 134, least 100 ms** of the 200 ms wind-up (the first snapshot that holds it, up to 50 ms late, and a lost one); **wind-up shown to the guard accepted by the host p50 84, p99 118, worst 151 ms** (7186 guards). Within 200 ms at p99 with 82 ms to spare, with a bot that reacts in the first frame; a human's reaction time comes out of the window, not out of this.
- blows at avatars, judged 200 ms after they land (`melee.hold_ms`): 7762, 2767 stopped, 4995 hit; 80 of those hits a guard in time by the view tick would have stopped had the host waited longer than 200 ms. A bot has one guard up against several attackers' directions, so most hits are right.
- the melee rules are rejected at load: wind_up_ms 120, read_chance 1.5, a guard that names no direction, all weights 0, a direction with no guard, a repeated id and an unknown key each refuse with the key named (tried by editing a copy of content/battle).
- hash at 1 and 4 threads, `mise run bench:battle` on deb19: crush 600 ticks digest 0x4da2a381e8c25bdc and bench 3600 ticks 0x96a3d2be1d9003e4, equal at both thread counts (and equal to gpc21's). The digest now holds each agent's wind-up and direction. Draws are `melee::pick` and `melee::agent_guard`, functions of seed, tick and agent id.
- touched in shared code: core/battle/content.pmr (Content.melee, loaded), world.pmr (melee, wind, swing; digest), sim.pmr (seek: a blow now winds up and lands W ticks later, cooldown still counts from its start so the rate is as before; `target_of` split out of seek; `land`; resolve leaves blows at avatars to the host), core/save/battle.pmr (version 3 carries wind and swing), core/net/content.pmr (Melee section, budgets.melee_ms), core/net/snapshot.pmr (`is_due_at`, which `is_due` now calls).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] decision: the host judges a blow at an avatar `hold_ms` (200) after it lands, so a guard raised in the last moment of the player's view counts; the cost is that damage to an avatar lands 200 ms late. A shorter hold means more blocks arrive too late (1.6 % of blows at avatars at 200 ms), a longer one delays the hit. The owner's feel call, with the wind-up length.
- [ ] backlog: the wind-up, direction and guard are not in the snapshot codec; the probe sends them beside it, so the snapshot size and the host's snapshot time under melee (M1's second risk) are for slice 4 or 9 to measure.
- [ ] backlog: the bench composes the tick from the sim's phases itself (march, grid, steer, a look at the blows, resolve) because it must see blows at avatars before `resolve` clears them; the headless host's one tick function should give the host that look, and take this copy away.
- [ ] backlog: avatars take no damage in the probe, and an avatar's own wind-up is not in the sim; slice 4 gives the avatar the same wind and swing state agents have.
- [ ] learning: friction, language: pomar has no `|=` (`set a[i] |= x` is refused with "expected = after set target" and a second, unrelated message about lambdas); write `set a[i] = a[i] | x`.
- [ ] learning: performance, our design: with a 200 ms wind-up the verdict's p99 of 187 ms is 13 ms inside the budget, and its largest stage is the 20 Hz snapshot cadence (up to 50 ms of waiting); sending verdicts in the next datagram out, not the next snapshot, is the first thing to try if a worse link or a longer view lag is ever asked of melee.

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 melee rules are content (content/battle/melee.json) and every blow, agents' included, goes through core/battle/melee.pmr and sim::land; the hash matches at 1 and 4 threads
- 2026-12-20 the net bench's `melee` model (mise run bench:melee) plays the probe over the simulated link
