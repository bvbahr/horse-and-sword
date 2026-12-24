---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - claude
created: 2026-12-24
success_criteria:
  - No scenario shows a tabard with a cross, a heater shield or a flag with a cross, and no body with them is left in content/render/bodies.json
  - Every man in those scenes wears parts the owner has already approved; nothing new is drawn
  - The bench scenes keep their number of soldiers and lights, and the frame cost of gfx_bench_5k stays within run-to-run noise of main, or the difference is told
---

# task/test-scenes-in-period-kit

## Purpose
The bench and test scenes are what we judge light, cost and look by, and some still show soldiers the owner has since replaced.

## Scope
In: the soldiers, torchbearers and flags of the render scenarios, and the bodies only they used.
Out: anything newly drawn, the battles' own troops and banners, poses.

## Context & constraints
- Look is the owner's: only parts they have already approved are used.
- The branches dropped-blow, own-arms, s-arms-length and ui-scale change content/render/poses.json, banners.json, options.json and cameras/, so those files stay as they are here.

### Origin
Promoted from backlog: B-IO2WCEZXQMONWG7K Test scenes still show the old gear with crosses

### Why
The kit of around 830 has no crosses or knightly gear (D-3VOD47REEAKK7P5Z). The owner was told on drive-calls/2026-12-22h-period-kit that the flag would be changed too.

### Done-when
- No tabard, heater shield or flag with a cross is left in any scenario

### Notes
- Kinds levy_spearman, levy_swordsman, torchbearer and rider_torchbearer, in gfx_bench_1k, gfx_bench_5k, gfx_bench_5k_night, idle_discipline, tod_hamlet and tod_lights_closeup.
- The bannerman's flag of the stub scenes (idle_closeup).


## Next
A coder works on the branch period-scenes; then a review, with the pictures before and after.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
