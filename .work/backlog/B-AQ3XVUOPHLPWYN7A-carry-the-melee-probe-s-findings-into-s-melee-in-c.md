---
created: 2026-12-20
---

# B-AQ3XVUOPHLPWYN7A Carry the melee probe's findings into s-melee-in-client

## Why
TODO: the need or problem, and who has it.

## Done-when
- each point above is built, decided or dropped in s-melee-in-client

## Notes
For M1 slice 4 (s-melee-in-client), from s-melee-probe (U-WDUVTI55U5M7NN5V) and the owner's answers on drive-calls/2026-12-20e (D-FGZVB444O5T66XOK):
- A held guard per agent: each agent holds a guard in the world, set by input for avatars and by draws for agents, and `resolve` judges everyone by `w.guard[victim]`; today `agent_guard` is a per-blow oracle that ignores the avatar's direction, and avatars take a separate branch. A decision to make in the slice.
- A person cannot read one of four directions and block within a 200 ms wind-up (the window seen is 100-134 ms at the low end; choosing takes about 300 ms); the probe's 0 late blocks come from a bot answering in the first frame. The wind-up length goes on the owner's feel sheet, and the landing-based budget lets it grow.
- The host judges with the attacker where it stands at the judging tick, a few ticks behind the player's screen, so about 6 % of own blows that looked like misses are judged hits; the blow should carry where the attacker stood on their screen, trusted within a bound (co-op only, D-56PH74KVVMEHJP6V). rewind.pmr also needs a bounded guard history, and facing and guard state.
- Wind-up, direction and guard are not in the snapshot codec (the probe sends them beside it), so snapshot size and the host's snapshot time under melee are unmeasured.
- An avatar has no wind and swing state of its own in the sim.
- A telegraph can show a different target than the one hit after a retarget (`sim.pmr` `seek` fixes the target at the wind-up's start, `target_of` can change it before the landing).
- D-D4FZG3W2Q7WUFBOS's exceptions cover tests of the draws' determinism and the v3 save round trip of wind and swing.
