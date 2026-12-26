---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2026-12-26
success_criteria:
  - 'Two clients on one host, the mover seen by the other as the host wakes after 8 s: a clip shows how it looks, and the other''s body goes there without a jump that stands out, or the owner has seen it and does not mind'
  - An avatar set on does not end inside a block of men
  - In a battle with no stall every view is as it was
---

# task/wake-seen

## Purpose
When a silent host is back, the players fight on at once. A comrade who jumps some metres on the screen in that moment, or stands inside the enemy's ranks, spoils it for the others as the old jump did for the one who rode.

## Scope
In: how one player's screen shows another's avatar as the host wakes, and what becomes of an avatar set on into men.
Out: what the host and the avatar's own player make of the silence (D-AGRXALHK7P2ESDDY), and any change of the wire's or the save's version.

## Context & constraints
- It is looked at first; a cure is built only if it stands out, and one for the men in the way only on a proposal.
- steps-back-at-a-halt, own-blow-told, fallen-from-their-pose and a-spear-stops-a-horse wait for the owner and touch the same client files.

### Origin
Promoted from backlog: B-I3VP5JHKYIUL2YBR Others see an avatar set on by metres when a host wakes

### Why
When a host that stood still wakes, each avatar goes at once to where its own player already saw it. On its player's screen nothing moves; the others should see a rider set on by up to 4.7 m and a footman by 1.3 m in one tick, in the middle of the fight that has just begun again.

### Done-when
- Two clients on one host, the mover seen by the other as the host wakes after 8 s: a clip shows how it looks, and the other's body goes there without a jump that stands out, or the owner has seen it and does not mind
- An avatar set on does not end inside a block of men

### Notes
- Measured on the host only, by the review of U-2HNYIQHEBZYSS7GV (gpc21:/scratch/agent1/horse-and-sword/scratch/no-jump-after-silence-review/): a footman pressed against a block lands 1.15 m inside it. Once a spear stops a horse (U-UW6NPEEBB6R3ZIVY), a rider set on goes through the spears.
- After a one-way loss of 400 ms the avatar brakes twice, for about 3 ticks.
- Rewound blows and a machine that was suspended have not been tried.
- As on main before it: a second hitch while the host still makes up the first, or one of a host that is always late, has the avatar miss about 9 ticks (2.5 m riding). A host whose ticks come 20 and 40 ms apart answers the hand 11 to 14 ms later than before.
- No test covers that client/main.pmr hands the camera's asks through controls::unheard and tells the host the look from before the silence.


## Next
Under independent review (brief gpc21:/scratch/agent1/horse-and-sword/scratch/drive/brief-wake-seen-review.md); then merge, record, close.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- 1026513 on wake-seen (client/set_on.pmr, 65 lines beside tests): on the other's screen a rider hopped 2.8 to 3.1 m in one frame at the wake and a footman 0.4 to 0.5 m; now both go over evenly within avatar.set_on_ms (500), the rider at 11 m/s at most, the footman at 5 (16 wakes). 3.6 million views without a stall are the same bit for bit. Pressed against a block, 23 runs: at worst 0.16 m deeper than the usual press for 4 ticks, nobody thrown, no more health lost, so nothing is built for it. check, check:traps, smoke, save:resume and net:hash pass. Stills in gpc21:/scratch/agent1/horse-and-sword/scratch/wake-seen/pictures/.
- Independent review: may be merged as it is, nothing above low, and the owner need not look. 16 wakes of its own: rider 9.5 to 13.2 m/s, footman 4.4 to 5.3, in place within 0.5 s, no slide and no turn; three battles without a stall over links with 5 to 15 % loss, and stalls of 0.3 and 0.45 s: none taken for one that was set on. check, check:traps, smoke, save:resume and net:hash (0x62f4b749f8746e51) pass on the merge, whose code is the branch's. The second criterion is met by the crowd: no avatar stayed inside a block.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: an avatar a woken host has set on goes to its place on the others' screens in set_on_ms, and only there
- [x] backlog: at a wake every body steps with the view clock and then stands for about 0.3 s, with the review's low findings and the notes above
