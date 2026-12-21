---
phase: execute
parent: U-RZFZBSQMAH5J23SH
owner:
  - BR
  - claude
created: 2026-12-21
success_criteria:
  - A hit throws blood particles, and blood leaves decals on the ground and stains on the bodies, all bounded and tuned by content
  - With the violence switch off nothing of it is drawn, also what was already there
  - The added GPU and CPU time is measured on gpc21 in a melee and in the crush, beside the same build with violence off
  - The owner judges the look on a sheet with shots, close and from the follow camera
---

# task/t-blood

## Purpose
Hits throw blood, which stays on the ground and on the bodies as long as content says.

## Scope
In: drops in the air, splats and pools on the ground, stains on the bodies of the hurt; their content, `content/render/blood.json`; what in `client/served.pmr` notices a hit that did not kill; reading `Stage.violence`.
Out: where the switch comes from, its key and its card line (t-corpses); how the fallen lie (t-corpses); what fills `AgentView.fell` (t-killing-blow); anything that changes the battle.

## Context & constraints
- The battle must not change: the client draws only, from chances of its own seed, so shots repeat.
- The host sends no hit between others. A loss of health between two states at most a second apart is a hit; a fall is told by `AgentView.fell`.
- The scene colour's alpha is the markers' coverage (L-SRB5OQJZGYQRVMMU): blood writes none.
- Every blood program is drawn in the warm-up frame, violence on or off (L-7ZBFZI4MQ6T2SKDZ).
- The stain takes the three top bits of an instance's surface byte, which were free: the surface codes end at 29.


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
