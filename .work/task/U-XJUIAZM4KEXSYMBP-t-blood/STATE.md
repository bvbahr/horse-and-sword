---
phase: finalize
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
- One that fell gets one pool, under the trunk of its own body where that comes to lie (`pose::lies_at`); so a rider bleeds and the mount it was thrown from has stains but no pool.
- The stain takes the three top bits of an instance's surface byte, which were free: the surface codes end at 29.


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
The owner's sheet is `/scratch/agent2/horse-and-sword/U-XJUIAZM4KEXSYMBP/sheet/`, 1920x1080, from the build of 7aed684 with the content of that commit; an `-on` and an `-off` of one number are the same moment and camera. On 7aed684 `mise run check`, `smoke`, `net:hash` (ends in 0x657a9f6485ec381b) and `save:resume` pass.

1. Drops, splats, pools and stains all show in battles (`1-` to `4-`, `6-`), on severed parts too; a fallen rider lies in a pool (`5-`, a staged fall). Every number is in `content/render/blood.json`; `client/blood_test.pmr` holds that a kill throws away from its blow, that one who lay there gets a pool and throws nothing, also when first seen from too far for one, and that 5,000 hits a frame stay within the rings. Before the corpses were merged, a client that came back to a crush after 45 s saw pools and stains and no spray (`shots/late-join-first-frame.png`).
2. The key (F4 then, F5 now) pressed in a client of a served battle over UDP: the first press left whole bodies and no blood at all, the second brought back the cuts and the blood that lay there (`7-f4-*`). `--violence off` starts the same way (`*-off`).
3. gpc21, 1920x1080, 4x MSAA. Whole runs with the switch on and off in turn differ by less than they scatter (melee GPU p50 on 1.90, 1.95, 1.95 ms, off 1.99, 2.02, 1.69 ms), since the GPU's clock wanders. So a scaffolded build showed blood in every other frame of one run; means over each quarter of the run, on less off:
   - melee (1,000): GPU +0.05, +0.09, +0.17, +0.10 ms on about 2.0 ms
   - crush (5,000), two runs, 2,048 pools: GPU +0.07 to +0.08, +0.37 to +0.41, +0.25 to +0.28, +0.14 to +0.15 ms on 1.4 to 4.0 ms
   - crush with the 4,096 pools now in content, while others used the GPU: +0.02 to +0.64 ms on 1.9 to 5.0 ms in two runs, so an upper figure and not a clean one
   - CPU, an indication on a host under load 14 to 46: throwing and sending 0.01 to 0.02 ms in the melee, 0.05 to 0.13 ms in the crush; posing and submitting up to 0.08 ms more
   Measured before the corpses were merged. Not measured: the merged build, the integrated Iris Xe, and the off state against a build from before this task.
4. The owner judged the look on the sheet of 2026-12-22 (drive-calls/2026-12-22b-gore on the shelf): the amount of blood is right as it is, the spray was to be stronger. Applied: 16 to 34 drops of a hit and 70 of a kill, where it was 9 to 22 and 36, each about twice as large, in a ring of 4,096, so that the most hits a frame shows still take over two frames to fill it. The cost of the larger spray is not measured; the render gate of s-m2-gates runs with it.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] learning: whole bench runs cannot resolve a GPU cost under about 0.3 ms on gpc21, as the clock wanders between runs; showing the pass in every other frame of one run can
- [x] backlog: a bench option that shows a pass in every other frame and prints the two halves
- [x] backlog: measure blood on the Iris Xe in the crush, and tune the ring sizes for it
- [x] backlog: stains strongest near the wound; the client knows neither where a blow landed nor has a free bit in an instance's meta word left to say it
