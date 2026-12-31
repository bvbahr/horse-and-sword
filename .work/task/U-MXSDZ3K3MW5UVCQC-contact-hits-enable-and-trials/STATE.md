---
phase: execute
parent: U-52SSQNBTD6VKASUS
owner:
  - BR; agent2's lead
created: 2026-12-31
success_criteria:
  - contact_hits is on and the cramped radii are set in the content, and every test and staged scene passes with them, none by switching contact off where it plays a fight of the shipped game
  - 'What it does is measured against the game with it off over at least four seeds: the dead, how blows end and how long a duel lasts, in the crush, the battle, the four tiers and one against one, on foot and mounted, and bench:trials is run both ways'
  - The owner has seen a duel and a crowd before and after, in first person and from outside, with the open questions on one reviewed sheet, and has said that it may go in
  - The sim gate on deb19 stays within 8.0 ms at p99, the frame gate within its limits, and bench:net within 3.0 Mbit/s
  - mise run check, net:hash (its new value written down), save:resume, pomar check for linux, macos and windows, fmt, line starts, reuse, dp check and smoke pass
---

# task/contact-hits-enable-and-trials

## Purpose
Switch on blows that land on the first thing the drawn weapon touches (`contact_hits` in `content/battle/melee.json`), show the owner what that does to fights and what it leaves open, and put it in the game on their word.

## Scope
In: the two values in `content/battle/melee.json`; tests, staged scenes and trials that stood on blows decided before they land; the measurements both ways; films and one sheet for the owner; two small mends of tests left by the review of `U-KITSXOCYJXDH3JOO` (a rider's lance in the far-end case of `strikes_test.pmr`, and the places in `test_the_weapon_in_the_hand_is_the_one_that_has_to_fit`).
Out: aiming a player's blow at the crosshair (B-3KDWCCLV7T4LXUMF); another movement for the thrust; signs of a stopped blow outside first person. If the owner wants one of these first, it becomes a task of its own.

## Context & constraints
- Builds on `U-KITSXOCYJXDH3JOO` and `U-AVSPG63QZWPSWJMM`; starts from main once the first has landed and takes the second in when it lands.
- Settled by the owner: D-ENMXGY6ZVKDLQPSP, and on 2026-12-30 that a blow which starts inside a comrade is blocked (`starts-inside-comrade: as-decided`). They were promised clips and full trials before it is switched on, and told that the pace can be tuned afterwards.
- Fights become much slower, which is the main thing to judge. Killed of 5000, off and on (one run on 2026-12-30, off; 6 to 8 seeds on 2026-12-31, on): crush of 20 s 1194 and 155, battle of 2 minutes 1147 and 401. One against one takes 20.9 s off and 52.6 s on (medians of 40): 16 hits are needed either way, but 23 % of the swings hit in place of 68 %.
- Open for the owner: whether that pace is right, and if not what gives (how much a hit takes, or how often a guard is up); whether a soldier whose blow has no room strikes overhead all the same (built) or waits; that thrusts all but vanish from crowds; what the slice's PLAN lists under "Known before Task 7".
- No compatibility is owed to saves, digests or balance.

## Next
A coder works on branch `contact-on`, which starts from the reviewed `thrusts-that-fit`: switch it on and mend what stood on the old way, then measure and film both. Then a review and the owner's sheet.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
