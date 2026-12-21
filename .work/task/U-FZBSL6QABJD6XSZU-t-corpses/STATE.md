---
phase: execute
parent: U-RZFZBSQMAH5J23SH
owner:
  - BR
  - claude
created: 2026-12-21
success_criteria:
  - A killing blow severs the head or a limb by content odds per blow kind, and every client draws the same severing for the same kill
  - 'One switch per player, on their own client, turns all violence off at once, corpses already lying included: bodies whole, no blood'
  - Far detail tiers draw a corpse for no more than the fallen body costs now
  - The owner judges the look on a sheet with shots, close and from the follow camera
---

# task/t-corpses

## Purpose
The fallen lie as the soldiers they were, a killing blow can sever the head or a limb, and one switch turns all graphic violence off.

## Scope
In: near corpses in their own unit's body, with a topple, varied lying poses and severed parts (content/render/corpses.json); the mounted unit's answer; the cheap far corpse; the violence switch (flag, key, controls card, `Stage.violence`); the `gore` scenario for shots.
Out: blood (t-blood) and what the host says of a kill (t-killing-blow); blows that wound without killing.

## Context & constraints
- The client only draws: nothing here reaches the host, and a severing is a pure function of the agent's number and the blow kind.
- An agent of 100,000 must keep fitting the setup arena at 46 blocks each (client/scenario_test.pmr), severed parts included.
- Posing a corpse must stay cheap: poses that are held are worked out at load (L-5REH3S6WUC66HPSC), far tiers carry no rig (L-L2VHVQYJHXXB5LYR).
- `gore` in content/render/scenarios kills each unit with each blow kind, and with none known, from several sides; its camera sees each group from the follow camera's distance as it falls, then close. The order of its formations numbers its agents so that every cut shows; change an odds and check that it still does.
- Every kind that may fall is named in content/render/corpses.json with its far kind; units, avatars and the stub's `fall` are refused at load without it. A severing is `corpses::severed(corpses, agent, blow)`, which t-blood can ask too.
- A mounted kind falls as two: the horse on its side, the rider thrown clear beyond its back; only the rider is severed.


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
