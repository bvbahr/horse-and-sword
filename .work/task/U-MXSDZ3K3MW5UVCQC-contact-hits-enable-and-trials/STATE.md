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
awaiting: owner
awaiting_since: 2026-12-31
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
Hold: The owner holds the drive (2026-12-31)

Stopped partway through Part A (tests mended with contact on); the pace settings, the cost, the trials and the films are not begun. Branch `contact-on`, `fdc2da78`, pushed, not ready to merge. When the drive goes on, in this order:
1. The guards that let their own blow through (Evidence). A new pose for the low guard is the owner's to see; whether another guard may answer the lance's low thrust can be looked into before. Both change how often blows land, so they come before any film or pace figure.
2. The 33 tests of core, 2 of the client and 1 of the trials that still fail. Four of core's fail on or fit the guards' fault, two are restaged and still fail, and 27 (`fight_test`, `room_test`, `save/battle_test`, `save/host_test`) nobody has looked into, so more faults may be among them.
3. Then the rest of the brief: smoke and scenes, pace, "wait when no room", cost, films, review, the owner's sheet.

For the owner's sheet, first: the big battle does not end; nearly every blow on foot is an overhead; a rider's guard does not save the horse.

## Evidence
By the coder, not reviewed. Scripts and logs in `gpc21:/scratch/agent2/horse-and-sword/U-MXSDZ3K3MW5UVCQC-coder1/`; the lead has held the guards' table against the raw log (`logs/guards_staged.txt`).
- Contact on (`contact_hits`, `cramped` 1.15 / 1.10 / 0.65 m), 4 seeds on deb38, seconds until one side has lost 60 %, median, off and on: crush 52 and 283, four_tiers 123 and 310, coop 236 and 483. `bench` (2500 against 2500, 1000 riders): 273 off, and on none of 4 decided in 600 s, each side having lost 48 to 51 %.
- Overheads among the blows begun on foot: 30 to 38 % off; on 99 % in the crush, 89 % in four_tiers, 93 % in coop, 94 % in bench. Blows on foot that begin inside somebody, on: 74, 73, 68 and 53 %.
- The right guard lets some thrusts through. 207 places each, 1.0 to 3.2 m ahead and up to 0.4 m to either side, hits without a guard and with the right one: a spear's low thrust at a shield on foot 8 and 63 (the shield at rest takes 66, the guard 15); a lance's low thrust 128 and 132 (guard 4); a spear's high thrust at a rider 30 and 41 (guard 0), of which 28 meet the horse both times. A sword's high blow on foot: 52 and 2.
- Why: the low guard lowers the shield, and these thrusts come in above it. Against the lance's low thrust the high guard stops 109 and lets 13 through; against the spear's the best is the left guard, 67 and 28.
- In two minutes each of four_tiers, crush_1k and coop, low spear thrusts at the right guard on foot: 31 hits, 10 stopped by the guard, 2 by the shield.
- Tests on `fdc2da78`: core 559 pass, 33 fail.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] learning: a guard that answers a blow by the table need not cover it by contact, so guard poses are checked against every blow and weapon; `dev/fit_arms` could hold that check
