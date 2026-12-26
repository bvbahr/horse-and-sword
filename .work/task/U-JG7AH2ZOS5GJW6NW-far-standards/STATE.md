---
phase: finalize
parent: U-JM45EQVSSFFE54JJ
owner:
  - claude
created: 2026-12-25
success_criteria:
  - At the far camera the standards of a side's formations tell them apart in shots
  - The frame gate holds
---

# task/far-standards

## Purpose
At the far camera a standard is a few pixels, so the player cannot tell which company is which. The owner chose a larger cloth there.

## Scope
In: the size of the cloth, and what carries it, in the middle and far forms of every body with a standard.
Out: the standard seen near, the arms on it, a cloth that leans back or grows step by step with the distance (offered to the owner beside this and not chosen), and how a selected company is shown (U-ZQOZBEGQFTJID5JH).

## Context & constraints
- Sizes are content (content/render/bodies.json). The near form ends at 75 m and the middle one at 200 m; at the far zoom most companies are in the middle one.
- That camera looks steeply down on a hanging cloth: 10 to 20 pixels wide and 3 to 6 tall before this.
- The owner was told that it may be seen to jump in size where one form gives way to the next.
- The branch selected-standard changes how the cloth is drawn when selected; both go to the owner on one sheet.

### Origin
Promoted from backlog: B-YGALW57P4MCRZEBE A larger cloth for standards at the far camera, so their devices read

### Why
A player who commands from above cannot tell their companies apart but by where they stand.

### Done-when
- At the far camera the standards of a side's formations tell them apart in shots
- The frame gate holds

### Notes
The owner picked tier-cloth on drive-calls/2026-12-20o-banners (far): at the far camera a standard is too small to tell devices apart, and its far detail tier should draw a larger cloth. From s-banners-avatars (U-CRQIJIOCENWV4TLN). The size is content; the render gate must still hold.


## Next
Merged by the branch of U-ZQOZBEGQFTJID5JH and harvested; close.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- 2026-12-25, 6d221a8, the worker's own figures: the cloth of the middle and far forms is 3.2 x 2.1 m (riders 2.9 x 1.9), twice today's; at the far zoom it covers 41 to 52 x 11 to 12 pixels against 21 to 25 x 6, where colours need 28 x 9 to be told apart and devices 42 x 14. So colours tell the companies apart by day and most devices nearly do; at night no size does. mise run check, smoke, net:hash and save:resume pass. The 2 % bound on the frame is not shown: the blocks drawn are as many as before, and gpc21 is too noisy to say more.
- 2026-12-25, the lead's look at the pictures: at twice the size a purple or dark cloth over a red company is still easily overlooked at the whole far picture, and a flag at 80 m looks twice as large as one at 70 m.
- 2026-12-25, an independent review of 6d221a8: nothing that blocks; the cloth stands clear of heads and spears, the pole holds it, the culling box and the shadow follow. A body that crosses 75 m back and forth jumps each time, as the harvest says.
- The owner on drive-calls/2026-12-25a-standards (2026-12-26): twice the size beyond 75 m, with the jump, as built.
- 2026-12-26, merged into selected-standard as 73dc574; the cloth of the rabble's and the levies' bearers, whose places had changed on main, has the doubled size too. Checks as noted in U-ZQOZBEGQFTJID5JH.
- The frame comparison of both units together is in U-ZQOZBEGQFTJID5JH: at most 0.7 % on the frame. Both criteria hold: by day the colours tell a side's companies apart at the far zoom, and the owner took the size.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] backlog: a form that changes at 75 or 200 m changes back at the same distance, so a body on the edge may flicker between two (B-NBNYWXNF7XVXGQGC)
- [x] backlog: at night a standard cannot be read from the far camera at any size of cloth (B-NBNYWXNF7XVXGQGC)
- [x] learning: from the far camera a hanging cloth is limited by its height and not its width, since that camera looks steeply down (L-VXVBWVJJ3QIYXZGQ)
