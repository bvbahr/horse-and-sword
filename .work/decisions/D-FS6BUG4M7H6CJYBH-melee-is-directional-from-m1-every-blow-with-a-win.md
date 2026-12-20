---
status: accepted
importance: structural
date: 2026-12-20
read_if:
  - you are designing or changing melee, blows, blocks or agent fighting
  - you add a weapon or a ranged attack
refs:
  - content/battle/units.json
---

# D-FS6BUG4M7H6CJYBH Melee is directional from M1, every blow with a wind-up and a direction

## Context
Sheet drive-calls/2026-12-20c, answer `melee-model`: the lead recommended one blow with a wind-up and a block stance, leaving directions until play asked. The owner chose directional instead: "i feel it's most worth going for this from the get-go - it's important to see early the implications of it. the next after that is ranged weapons - e.g. javelins, bows and arrows, and best case we can make it very realistically plausible wrt where they hit and if shields take the hits or not".

## Decision
From M1 on, melee is directional. Every blow in the sim, the agents' included, has a wind-up and a direction, under one rule with no special case for avatars. The set of directions and which block direction stops which blow are content, rejected at load if bad. The wind-up shows its direction to everyone, and a block is a held stance with a direction. An agent picks a direction from content weights through the sim's RNG and reads an incoming blow's direction with a chance set in content.

## Why
- The owner wants the implications of direction seen early, and ranged weapons next rely on the same question of where a hit lands and what stops it.
- One rule for every blow keeps the sim free of an avatar branch, and gives the avatar's block meaning against agents and agents a defence against the avatar.
- Direction as content lets play, not code, settle how many directions there are.

## Consequences
- Each of 5,000 agents gains melee state (wind-up and direction); M1's gates check what that costs, and a miss is a risk the milestone carries.
- Input mapping, the direction count and telegraph legibility are feel calls on the owner's early sheet.
- Ranged weapons follow M1 (B-SBNZEFSBKX2VOGZY).
