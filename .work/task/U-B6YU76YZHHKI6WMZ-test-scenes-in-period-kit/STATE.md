---
phase: finalize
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
Merge into main, then close.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- No cross, tabard, heater shield or old flag in any of the 42 scenes, and no body with them in content/render/bodies.json: every scene shot before and after by the coder and again by an independent reviewer (fable), who found nothing high, one thing at medium (idle_discipline had the same men on both sides) and four below; the medium one and two of the others are mended in d12ba86.
- Every man wears parts already approved: torchbearers the swordsman's and the rider's kit, bearers the battles' standard bearer, the restless side of idle_discipline the rabble. The arm with the torch is the old one in mail, still without a hand. Tents and the gatehouse fly a company's arms in place of the flag with a cross; the owner is told, with pictures.
- Benches: 1000/0, 5000/0 and 5000/40 soldiers/lights before and after; the most blocks in a frame 47,610 against 47,758 (gfx_bench_5k), 50,646 against 50,731 (night), 18,368 against 18,450 (1k); median frame of five rounds 5.19 against 5.18 ms on gpc21, with about 30 % between rounds of one build.
- 17 battle scenes are the same to the pixel and crush_1k to 4 pixels, with the host stepped by the frame (coder's trial build); ai_battle and coop_players were not compared.
- On the tree merged into main: mise run check, net:hash (the same hashes as before), save:resume and smoke pass.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] backlog: the arm that holds the torch has no hand → B-7LTRSZ4IG7Q5BRGU
- [x] decision: the rabble stands in for the levy as the restless side → a line in D-FWWZRFA3A4RE5KW7
