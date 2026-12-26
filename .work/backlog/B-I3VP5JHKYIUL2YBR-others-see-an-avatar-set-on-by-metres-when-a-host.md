---
created: 2026-12-26
---

# B-I3VP5JHKYIUL2YBR Others see an avatar set on by metres when a host wakes

## Why
When a host that stood still wakes, each avatar goes at once to where its own player already saw it. On its player's screen nothing moves; the others should see a rider set on by up to 4.7 m and a footman by 1.3 m in one tick, in the middle of the fight that has just begun again.

## Done-when
- Two clients on one host, the mover seen by the other as the host wakes after 8 s: a clip shows how it looks, and the other's body goes there without a jump that stands out, or the owner has seen it and does not mind
- An avatar set on does not end inside a block of men

## Notes
- Measured on the host only, by the review of U-2HNYIQHEBZYSS7GV (gpc21:/scratch/agent1/horse-and-sword/scratch/no-jump-after-silence-review/): a footman pressed against a block lands 1.15 m inside it. Once a spear stops a horse (U-UW6NPEEBB6R3ZIVY), a rider set on goes through the spears.
- After a one-way loss of 400 ms the avatar brakes twice, for about 3 ticks.
- Rewound blows and a machine that was suspended have not been tried.
- As on main before it: a second hitch while the host still makes up the first, or one of a host that is always late, has the avatar miss about 9 ticks (2.5 m riding). A host whose ticks come 20 and 40 ms apart answers the hand 11 to 14 ms later than before.
- No test covers that client/main.pmr hands the camera's asks through controls::unheard and tells the host the look from before the silence.
