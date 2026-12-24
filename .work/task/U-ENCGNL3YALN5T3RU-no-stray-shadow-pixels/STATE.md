---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - claude
created: 2026-12-24
success_criteria:
  - Pictures drawn with and without the bodies out of view are equal, where today they differ
  - The look is as it was but for those pixels, shown by pictures of the shipped scenes before and after
  - A frame costs no more than before, by interleaved runs
---

# task/no-stray-shadow-pixels

## Purpose
A body's outline is to carry its own light. Today single pixels on it take the shadow of a place metres away, and the picture depends on bodies nobody can see.

## Scope
In: where the shaders read the shadow map for the ground, the bodies and the blood (client/shaders.pmr, `light_clip`).

Out: the shadow map itself, its softness and bias, and every other look.

## Context & constraints
- The look is the owner's; this mends a fault and changes nothing else that can be seen.
- What is read off neighbouring pixels (`fwidth`, `dFdx`) must not be fed by what is interpolated within the covered sample.
- How bodies out of view are left out: client/pose.pmr#Rig, D-T35VGH4NM46SFMPL.

### Origin
Promoted from backlog: B-YRLAFGWJLIHIY6SF Single pixels on a body's edge take the shadow of a place metres away

### Why
On the edge of a body seen side-on, a sample of the picture is covered while the pixel's middle lies off the face, and the place where the shadow map is read is carried on along the face to a point metres away. The pixel then takes the shadow of whatever stands there. It shows as single wrong pixels on silhouettes, at most 10 of 255 off and up to 15 in a row, in 5 of about 14,200 pictures compared, and as a difference between two builds of which one draws fewer bodies out of view.

### Notes
- Found by the review of the cheaper frame (2026-12-24), which tried `centroid`: gore and sunbreak come out equal then, and so do 3,530 other pictures. Patch, pictures and tools: gpc21:/scratch/agent1/horse-and-sword/scratch/frame-cost-review/evidence.

## Next
A coder tries the mend on the branch stray-shadow-pixels; the lead looks at the pictures before it is merged.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- With and without the bodies out of view: 0 of 12,800 pairs of pictures differ in gore, sunbreak, dusk and evening, where main differs in 10 of 10,280, by up to 154 of 255 in one pixel; 0 of 8,280 more at low sun, dawn, night and through the day.
- The look: 733 pairs of pictures of all 51 scenes at 1920x1080. 0.2 to 0.4 % of the pixels differ, 98 % of them where the picture changes sharply; the lead looked at the pairs that differ most: thin dark lines along a crest of the ground are mostly gone, and the crowds and shafts cannot be told apart by eye.
- Cost: the crush, 10 runs each, alternating, on gpc21's card at load 19 to 74: GPU median 4.63 against 4.73 ms, frame median 12.34 against 12.11 ms (p 0.47), within the 0.3 ms set before.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
