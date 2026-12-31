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
Built (`a35b5f5a`); main merged in as `bad1b5fb`. A fresh reviewer looks at it while every gate runs. Then one fix round if needed, the sim gate on deb19, and it lands with `contact_hits` off.

## Evidence
By the coder on `a35b5f5a`, before main's new riding was merged in (programs and figures in `gpc21:/scratch/agent2/horse-and-sword/U-KITSXOCYJXDH3JOO-coder1/`), contact on, box 1.15 / 1.10 / 0.65 m, means of 8 re-seeded battles, before and after:
- Crush of 20 s: dead 77 and 155; blows that start inside anybody but the foe struck at 70.6 and 48.8 %; hits 9.1 and 13.3 %. Battle of 2 minutes: dead 258 and 399; 55.2 and 33.3 %; hits 16.0 and 23.1 %.
- The gain comes from overheads in place of thrusts: thrusts are 0.4 % of the blows in the crush now, 5 % on foot and 20 % of riders' in the battle. Of those still begun 17 to 47 % start inside somebody who moved during the wind-up.
- Tried and dropped: asking about the overhead too (same dead, three times the searching); carrying people on foot on by their speed (45 % of their thrusts inside comrades, not 21); carrying no horse on (44 %, not 26); other radii (no difference); no box (143 and 334 dead).
- Waiting 5 ticks where nothing fits: 155 and 426 dead, 9.1 and 19.6 % wasted, but the crush begins 23,539 blows in place of 41,839 and people stand and wait. The owner's call, on the sheet of Task 7c.
- Tick on deb38: crush 5.906 to 6.033 ms at one thread, 2.188 to 2.191 at four; battle 2.109 to 2.151 and 1.185 to 1.189.
- Contact off: main's digests in crush, bench and coop, main's net:hash. 25 breakages, each caught by a test.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] decision: whether a blow fits is asked in the strike phase, once everybody has moved, and the overhead is the last resort that is not asked about
- [ ] learning: carrying people on foot on by one tick's movement makes the forecast of where they stand worse, for horses it helps
- [ ] backlog: half the riders' overheads still start inside a comrade; one in five overheads on foot in the battle starts inside the very foe struck at; feints in a crowd become late overheads; the judge of players' blows in `core/net/fight.pmr` still uses the wider search
