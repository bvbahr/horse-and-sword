---
phase: finalize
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
- An agent of 100,000 must keep fitting the setup arena at 48 blocks each (client/scenario_test.pmr), 44 of a barded horse and its rider and the four a cut shows.
- Posing a corpse must stay cheap: poses that are held are worked out at load (L-5REH3S6WUC66HPSC), far tiers carry no rig (L-L2VHVQYJHXXB5LYR).
- `gore` in content/render/scenarios kills each unit with each blow kind, and with none known, from several sides; its camera sees each group from the follow camera's distance as it falls, then close. The order of its formations, with standing soldiers behind the camera to take up numbers between them, numbers its agents so that every unit shows every cut; change an odds and check that it still does.
- Every kind that may fall is named in content/render/corpses.json with its far kind; units, avatars and the stub's `fall` are refused at load without it. A severing is `corpses::severed(corpses, agent, blow)`, which t-blood can ask too.
- A mounted kind falls as two: the horse on its side, the rider thrown clear beyond its back; only the rider is severed.


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Severing by odds, the same everywhere: client/corpses_test.pmr draws 20,000 kills of each blow kind, twice from separately loaded content, within 0.006 of the odds in corpses.json; a thrust severs nothing, and a blow kind the file leaves out is refused.
- The switch: client/pose_test.pmr poses 40 chopped corpses of each unit, toppling and at rest, whole without violence. In the served crush_1k the same bodies lie whole with `--violence off` and cut with it on. The key, F5 since Alt+F4 closes the window, was pressed both ways in a running client by t-blood.
- Far tiers: the same test holds a far corpse to 2 blocks; in the dead field below mid and far take the blocks they took before (means 7,314 and 1,605).
- Served battle (crush_1k): the fallen lie away from the enemy that faced them, and topple as they fall, so `from` and `since_s` are what the poses take them for.
- Posing 5,000 agents, 4,100 of them dead, p50 along the gfx_bench_5k path: 1.45-1.76 ms before, 3.51-3.66 ms after, since a near corpse is now a whole body; the same field standing takes 4.9 ms or more. Standing itself measures about 5% above before, by rank of six runs each on a host loaded 20 to 38, where one binary differs from itself by up to 15%.
- `mise run smoke` passes. Shots: /scratch/agent2/horse-and-sword/U-FZBSL6QABJD6XSZU/shots/.
- The owner judged the look on the sheet of 2026-12-22 (drive-calls/2026-12-22b-gore on the shelf). Applied: a chop severs 10% of those it kills (head 5, arm 3, shield arm 2) where it severed 62%; an overarm, not asked about, 2% where it severed 14%, since it would else sever more often than a chop; an underarm takes a leg from 5% (2.5 each) where it took one from 12%, as the owner said in chat once chops were rarer than that; the cut faces are darker with a bone in the middle, its colour, width and how far it stands out in corpses.json.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] backlog: drop B-T7NXEIAZQVBAPCZK, a fallen horseman now lies with its horse
- [x] backlog: measure standing pose cost before and after t-corpses on a quiet host, as about 5% more was seen on a loaded one
- [x] learning: on a loaded host one client binary's pose p50 differs from its own by up to 15%, so interleave runs and compare ranks
