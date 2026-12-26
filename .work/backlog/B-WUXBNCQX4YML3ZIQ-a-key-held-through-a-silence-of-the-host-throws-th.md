---
created: 2026-12-26
---

# B-WUXBNCQX4YML3ZIQ A key held through a silence of the host throws the avatar back when it returns

## Why
A rider who keeps the key held from before the host falls silent until it is back is set back 3 to 5 m in one step when it returns (3.75 m on main a3ee9ea, 3.3 and 4.9 m in two runs with U-FAHYSKF3HN4FPYEN). A player who waits out a silence with the key held is thrown about at the moment they have to fight again.

## Done-when
- A silence of 8 s, on foot and mounted, with the key held through: the avatar is never moved by more than the teleport distance (2 m) in one step, or the owner has seen it and does not mind

## Notes
- Measured once by the review of U-FAHYSKF3HN4FPYEN (2026-12-26), at 8 s of a stopped host, no other delay: gpc21:/scratch/agent1/horse-and-sword/scratch/look-about-review/ (T1b).
- No test covers that client/main.pmr hands the camera's asks through `controls::unheard` and tells the host the look from before the silence; a later change there can freeze the view again unnoticed.
