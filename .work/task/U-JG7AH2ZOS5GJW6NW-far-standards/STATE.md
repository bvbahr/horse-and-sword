---
phase: execute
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
Being built on the branch far-standards; then a review, and the sizes go to the owner beside the selected standard.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
