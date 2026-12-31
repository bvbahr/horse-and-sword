---
phase: execute
parent: U-52SSQNBTD6VKASUS
owner:
  - BR; agent2's lead
created: 2026-12-31
success_criteria:
  - With contact_hits on, a soldier does not begin a thrust whose drawn-back hand or weapon lies inside a comrade or any other body or shield than the foe he strikes at; he takes the overhead where that fits, held by a test for each side and behind, on foot and mounted
  - Whether a blow fits is asked of the same code that rules a blow blocked for starting inside, not of a second rule beside it
  - 'What it does is measured with contact on, before and after, over at least four seeds: the dead and the share of blows that start inside, in the 20 s crush and in the ordinary battle of 2 minutes'
  - 'With contact_hits off nothing changes: net:hash and the digests of three battles are main''s'
  - One thread and four give the same digests, a battle saved in mid-blow plays on the same, and the crush's tick on deb38 with contact on is measured against before
  - mise run check, net:hash, save:resume, pomar check for linux, macos and windows, fmt, line starts, reuse, dp check and smoke pass; the sim gate stays within its limits
---

# task/thrusts-that-fit

## Purpose
In a crowd soldiers chop overhead or thrust where a thrust fits, as the owner decided (D-ENMXGY6ZVKDLQPSP). Today the choice only asks whether anybody stands near, and takes the thrust and the overhead alike: in the 20 s crush 21,546 of 22,966 thrusts start inside a comrade, who stands where the drawn-back hand goes, and are blocked, while 3,909 of 19,040 overheads hit.

## Scope
In: how a soldier picks his blow when cramped (`is_cramped` and its three callers in `core/battle/sim.pmr`, the picks in `core/battle/melee.pmr`), its tests, and the figures.
Out: turning `contact_hits` or `cramped.side_m` on for good; the rule that a blow which starts inside is blocked (settled); soldiers' spacing; the player's blows; balance, which the owner judges on Task 7's sheet.

## Context & constraints
- First part of Task 7 of the slice's PLAN.md, split off so that it runs beside `U-AVSPG63QZWPSWJMM`.
- Branch `thrusts-that-fit` from main, in `gpc21:/scratch/agent2/horse-and-sword/thrusts-that-fit`.
- The figures so far, one run each, are on the shelf's `drive-calls/2026-12-30-contact-in-a-crush/` (`figures.md`, and the patch that counts).

## Next
With a coder.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
