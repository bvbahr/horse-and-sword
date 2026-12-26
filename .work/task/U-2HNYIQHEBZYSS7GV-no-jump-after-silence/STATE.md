---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2026-12-26
success_criteria:
  - 'A silence of 8 s, on foot and mounted, with the key held through: the avatar is never moved by more than the teleport distance (2 m) in one step, or the owner has seen it and does not mind'
  - On an ordinary link the prediction misses by no more than before
---

# task/no-jump-after-silence

## Purpose
A player who waits out a silence of the host with a key held should find their fighter where they left them when it is back, not metres off.

## Scope
In: what the host and the client each take the avatar to have done around a silence, whether the host stood still or the link was cut.
Out: a larger teleport distance, a smoothed step, and any change of the wire's or the save's version; if the cause cannot be mended without one, that comes back as a proposal.

## Context & constraints
- D-X7UDGXGBNMTM4BTB, D-VEGHZUKPX6ACK7Q5, D-CJHKOA7RONOCTFXD and D-SXE6KA5N5FPAX3WO say what each side does in a silence.
- a-spear-stops-a-horse waits for the owner and changes core/net/predict.pmr too.

### Origin
Promoted from backlog: B-WUXBNCQX4YML3ZIQ A key held through a silence of the host throws the avatar back when it returns

### Why
A rider who keeps the key held from before the host falls silent until it is back is set back 3 to 5 m in one step when it returns (3.75 m on main a3ee9ea, 3.3 and 4.9 m in two runs with U-FAHYSKF3HN4FPYEN). A player who waits out a silence with the key held is thrown about at the moment they have to fight again.

### Done-when
- A silence of 8 s, on foot and mounted, with the key held through: the avatar is never moved by more than the teleport distance (2 m) in one step, or the owner has seen it and does not mind

### Notes
- Measured once by the review of U-FAHYSKF3HN4FPYEN (2026-12-26), at 8 s of a stopped host, no other delay: gpc21:/scratch/agent1/horse-and-sword/scratch/look-about-review/ (T1b).
- No test covers that client/main.pmr hands the camera's asks through `controls::unheard` and tells the host the look from before the silence; a later change there can freeze the view again unnoticed.


## Next
Merged; close.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- 03c1666, by its author (raw output and tools gpc21:/scratch/agent1/horse-and-sword/scratch/no-jump-after-silence/): the held key at 8 s, five runs each of a stopped host and a link cut one way or both, mounted and on foot, moves the avatar by 0.00 m (main: rider 4.01 m stopped, 14.06 m unheard; foot 7.45 m unheard); 164 runs of all ways 0.12 m at the most; 26 on the commit itself 0.00 m. net:hash unchanged; bench:net p99 and worst misses unchanged, one median 0.022 to 0.023 m; 18 losses of 0.1 to 0.2 s never have the avatar stand. check, check:traps, smoke, save:resume pass.
- 03c1666 merged with main, by an independent reviewer (gpc21:/scratch/agent1/horse-and-sword/scratch/no-jump-after-silence-review/): the held key at 8 s, three runs each way, moves the avatar by 0.00 m (main 3.80 stopped, 13.56 rider unheard, 7.45 foot unheard); a one-way loss of 0.3 to 1 s at 100 and 300 ms round trip 0.00 m (main up to 7.22 m); each of the five rules taken out fails a test; check, check:traps, smoke, save:resume, net:hash 0x62f4b749f8746e51 pass. Nothing above low; two are mended before the merge: a client could hold a woken host with a number far ahead, and a host whose every tick is late answered the hand 34 to 97 ms later. Not seen: two clients on one host, rewound blows, a machine that was suspended.
- db78e39, the two low findings mended: 64 going inputs after a stall of 18 ticks set a rider on by 4.5 m (15.5 before), a number of 2^31 - 1 named at four wakes costs 0.002 ms and moves nothing, and a host of 34, 70 and 100 ms ticks answers in 87, 119 and 134 ms, as main does. The reviewer's look at the fixes: no honest input cut at hitches of 480 to 2500 ms and clocks 3 % off (miss 1.2 ticks at the most), jump 0.00 m riding, each new test fails without its bound. check, check:traps, smoke, save:resume, net:hash 0x62f4b749f8746e51 pass on db78e39, whose code is main's after the merge.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: after a stall the avatars go where their players' own screens showed them, while the battle goes on from where it stood (D-AGRXALHK7P2ESDDY)
- [x] both decisions corrected: D-VEGHZUKPX6ACK7Q5 no longer holds in 'goes on from where it stood' for the avatars, and D-X7UDGXGBNMTM4BTB leaves out that a client also stands once the host's words show it went on without its inputs
- [x] backlog (B-I3VP5JHKYIUL2YBR): what the others see when a host wakes: a rider set on by up to 4.7 m and a footman by 1.3 m in one tick, a footman pressed against a block 1.15 m inside it, with a-spear-stops-a-horse a rider through spears; after a one-way loss of 400 ms the avatar brakes twice
