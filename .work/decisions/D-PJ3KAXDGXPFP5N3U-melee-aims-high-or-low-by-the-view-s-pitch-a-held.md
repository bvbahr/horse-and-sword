---
status: accepted
importance: structural
date: 2026-12-20
read_if:
  - you change melee aims, blow kinds, weapons or the melee controls
  - you change how soldiers pick a blow or read a guard
refs:
  - core/battle/melee.pmr#aim_at
  - core/battle/melee.pmr#struck_at
  - core/battle/melee.pmr#pick
supersedes:
  - D-3U5QR3BGKJDHHMYP
  - D-WOWQJTKSWEBSLYAT
---

# D-PJ3KAXDGXPFP5N3U Melee aims high or low by the view's pitch, a held button guards, and a weapon offers a blow kind per aim

## Context
The owner played M1's melee and stopped none of 19 blows: four directions read from bars and guarded with arrow keys could not be read in time. On drive-calls/2026-12-20-melee-feel they asked for two blows, an overhead chop and a forward thrust, aimed by looking slightly up or down, a 300 ms wind-up and a guard that drops; on drive-calls/2026-12-20h-after-m1, soldiers that read the guard they face; on drive-calls/2026-12-20n-blow-poses, a spear's overarm and underarm thrusts.

## Decision
A blow or a guard has one of two aims, high and low, taken from the view's pitch against a threshold in content. A weapon offers a blow kind at each aim it can strike, and which guard stops a kind is content; the sim and the wire carry only the aim, and the kind is the attacker's weapon's offer there. A weapon asked for an aim it lacks strikes the one it offers; the host takes a blow at an aim the weapon does not offer as a miss, and a save or a judge holding one is refused at load. The guard is held on one button and drops when it is let go. Soldiers strike, by a chance in content, the aim the guard they face leaves open, and otherwise any aim their weapon offers.

## Why
- Two aims read from the body and the view, where four read only from bars.
- Aiming by the view needs no keys beside moving, turning and ordering.
- Keeping the kind out of the wire and the save keeps their layouts, and the attacker's weapon already decides it.
- A soldier that sees the open aim punishes a stale guard, which is what the owner asked soldiers to do.

## Consequences
- Protocol and save are version 8: the layouts are unchanged but their aims mean the new two.
- Poses are keyed by aim until t-chop-thrust-bodies keys them by blow kind (D-7CAS6HOYCL2TESCZ).
- The threshold, the chances, the wind-up and the weapons are tuning, the owner's feel call.
