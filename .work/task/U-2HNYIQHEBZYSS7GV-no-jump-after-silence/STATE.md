---
phase: execute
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
In review (brief gpc21:/scratch/agent1/horse-and-sword/scratch/drive/brief-no-jump-after-silence-review.md); merged when nothing at medium or above is left. It meets a-spear-stops-a-horse in core/net/predict.pmr.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- 03c1666, by its author (raw output and tools gpc21:/scratch/agent1/horse-and-sword/scratch/no-jump-after-silence/): the held key at 8 s, five runs each of a stopped host and a link cut one way or both, mounted and on foot, moves the avatar by 0.00 m (main: rider 4.01 m stopped, 14.06 m unheard; foot 7.45 m unheard); 164 runs of all ways 0.12 m at the most; 26 on the commit itself 0.00 m. net:hash unchanged; bench:net p99 and worst misses unchanged, one median 0.022 to 0.023 m; 18 losses of 0.1 to 0.2 s never have the avatar stand. check, check:traps, smoke, save:resume pass.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] decision: after a stall the avatars go where their players' own screens showed them, while the battle goes on from where it stood (against D-VEGHZUKPX6ACK7Q5)
