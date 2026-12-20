---
status: accepted
importance: structural
date: 2026-12-20
read_if:
  - you are designing or changing melee, blows, blocks or agent fighting
  - you add a weapon or a ranged attack
refs:
  - content/battle/units.json
  - core/battle/sim.pmr#seek
  - core/battle/sim.pmr#resolve
---

# D-FS6BUG4M7H6CJYBH Melee is directional from M1, every blow with a wind-up and a direction

## Context
Sheet drive-calls/2026-12-20c, answer `melee-model`: the lead recommended one blow with a wind-up and a block stance, leaving directions until play asked. The owner chose directional instead: "i feel it's most worth going for this from the get-go - it's important to see early the implications of it. the next after that is ranged weapons - e.g. javelins, bows and arrows, and best case we can make it very realistically plausible wrt where they hit and if shields take the hits or not".

## Decision
From M1 on, melee is directional. Every blow in the sim, the agents' included, has a wind-up and a direction, resolved one way, with no special case for avatars; only the source of the choice differs: input for an avatar, a weighted draw for an agent. The set of directions (four by default) and which block direction stops which blow are content, rejected at load if bad. An avatar's player chooses the direction during the wind-up. The wind-up shows its direction to everyone, and a block is a held stance with a direction. An agent reads an incoming blow's direction with a chance set in content.

## Why
- The owner wants the implications of direction seen early, and ranged weapons next rely on the same question of where a hit lands and what stops it.
- One way of resolving a blow keeps the sim free of an avatar branch, and gives the avatar's block meaning against agents and agents a defence against the avatar. Between agents the direction comes down to a block-chance roll; it matters for what players see and for fights with avatars.
- Direction as content lets play, not code, settle how many directions there are.

## Consequences
- The sim gains randomness, which it has none of today (no clock, no random numbers). Every draw, the direction pick and the read chance, is a pure function of the battle seed, the tick and the agent id, so it does not depend on how agents are split across threads and is stable for the state hash. A shared RNG stream is never used.
- Each of 5,000 agents gains melee state (wind-up and direction), and every agent's wind-up and direction goes into every snapshot. M1's gates check the sim cost, the snapshot size against 3 Mbit/s a player, and the host's snapshot time; a miss is a risk the milestone carries.
- Wind-up length, the agents' read chance and direction weights, and the kill pace against today's cooldown-only melee are the owner's balance calls; the defaults are placeholders.
- Input mapping, the direction count and telegraph legibility are feel calls on the owner's early sheet.
- Ranged weapons follow M1 (B-SBNZEFSBKX2VOGZY).
