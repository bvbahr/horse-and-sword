---
status: accepted
date: 2026-12-21
read_if:
  - you change the stance, the torso turn, the blow arc, or what the host trusts from a client's steer or blow
refs:
  - core/net/fight.pmr#judge_blows
  - core/battle/sim.pmr#steer_agent
  - content/battle/melee.json
  - content/net/net.json
---

# D-MH5F4IX5YALQHA3Y The host holds the strafe stance and bounds a blow's facing

## Context
D-2TVDGNTQUKDEOZSP gave footmen a slower stance that faces the camera and riders a torso turn around the horse's heading. The first build enforced both only on the client, and believed the facing and the hold time a client sent with its blow, so a changed client could strafe at full pace, strike behind it or cut its wind-up.

## Decision
The stance pace, the torso turn and the turn speed above which a body takes its heading are battle content inside the digest, and the sim applies them, so the host and the prediction run the same rule. The judge believes a blow's facing only within trust_deg of the facing the steers gave at the release, and for a rider clamps it again to the torso turn. The press is the Cock the host took; a blow with none, under a guard or held past the limit misses. The cooldown counts from the release.

## Why
The host is authoritative (PILLARS.md): what a client sends is a claim, bounded as position already is by trust_m. Keeping the values in battle content lets mods change them without letting a render mod change the rules.

## Consequences
A client that strays from the shared rules gets misses, not advantage. Other players see a cocked blow from the press, so a feint shows at once.
