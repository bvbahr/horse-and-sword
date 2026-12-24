---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR
  - claude
created: 2026-12-24
success_criteria:
  - Trial fights show what an arm's length between fighters does to the fallen and to a battle's length
  - The owner has seen the two side by side and chosen
---

# slice/s-arms-length

## Purpose
The owner chooses between today's press, where fighters stand chest to chest, and fighters who keep an arm's length, having seen a battle of each.

## Scope
In: the ways of keeping men apart, tried and measured; the one that does it at the least cost to the rest of the fight, behind values in content; two battles for the owner, alike but for that, with the fallen and the length of each.
Out: switching the game over, which waits for the owner's choice, with whatever balance it then needs; ranged weapons; horsemen, unless the way chosen changes them.

## Context & constraints
- A formation places its men, a fighter closes on his foe up to a share of his weapon's reach, and overlapping bodies push each other apart (core/battle/sim.pmr#steer_agent). Nothing gives ground, and nothing keeps those behind from pressing on.
- A player's client predicts its own avatar by the same step and pushes (core/net/predict.pmr), so a rule that moves avatars has to be known there too.
- The steps between the tiers were tuned on today's press: 100 retainers to 177 levies, 100 guards to 155 retainers, 100 levies to 155 rabble.
- A trial battle ends by the game's own rule, with sides swapped and several seeds (L-BVZMMVXKEBYLNDCQ), and its figure holds only for the combat it was run in (L-5CV3Z6RFD5GP4DI7).

### Origin
Promoted from backlog: B-JD6DGF6WOHYWYBYL Fighting men stand chest to chest, where no blade has room

### Why
Half the sword's stopped blows are struck from less than 80 cm, which is two bodies touching. A 90 cm blade has no room there, so chops and stabs go through the shield however they are posed, a stopped one cannot be shown stopping, and a stab is hard to see coming.

A longer reach does not part the men: with the sword's reach at 1.1, 1.4 and 1.6 m the median distance is 80, 80 and 85 cm in crush_1k (coop 78 cm at 1.1, 101 at 1.4), as the press behind pushes them together. At a metre and more a stopped cut reads: the blade is in the man in 2 to 4 % of stopped sword blows, against 22 to 52 % closer in (U-WHTJLQCFA5OJYVJM, step 4).

Keeping a distance changes the fight itself: who is in reach, how fast a line gives way, how long a battle lasts.

### Done-when
- Trial fights show what an arm's length between fighters does to the fallen and to a battle's length
- The owner has seen the two side by side and chosen

### Notes
- Ways to try: a fighter with a foe closer than an arm's length gives ground if there is room behind; those behind stop pressing on a man who fights; or both.
- The owner on drive-calls/2026-12-23c-guard-grip-cuts (2026-12-23): try it, and show them both side by side: two battles, with the fallen and the length of each. Nothing changes in the game until they have seen it. Before the playtest.


## Next
Built and measured on the branch s-arms-length (0729ca5, pushed, off main). Left: an independent review (brief: gpc21:/scratch/agent1/horse-and-sword/scratch/drive/brief-arms-length-review.md), then the owner's sheet with the two battles side by side. The branch stays off main until they have chosen.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- The trial on the branch (0d1133a to 0729ca5, 2026-12-24), by its author's measure, not yet reviewed: a company with arms_length_m (1.05 m) gives ground to any nearer foe, and a man out of reach waits behind a comrade nearer the foe. four_tiers, mean of 8 battles (4 seeds, sides swapped), today then arm's length: median distance of a sword blow 0.80 and 1.05 m; under 80 cm 48.3 and 0.0 %; stopped 11 and 21 %; fallen 60 s after the first 566 and 328, in the end 664 and 663; length from the first fallen 73 and 130 s (coop 130 and 254, crush_1k 48 and 79). Retainers against levies 177 and 221, which leaves 150 to 200. Men who tremble 7.0 and 3.3 %, but 9.4 and 13.2 in crush_1k. The largest cause of today's press is comrades pushing a man already in reach. With the rule off net:hash is main's. check, net:hash, save:resume and smoke pass. Pictures, clips and logs: gpc21:/scratch/agent1/horse-and-sword/scratch/arms-length.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
