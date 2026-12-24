---
status: accepted
importance: structural
date: 2026-12-20
read_if:
  - you change how the avatar moves, faces or strikes in melee
  - you change whom a blow can hit or what a guard stops
refs:
  - client/controls.pmr
  - core/net/rewind.pmr#nearest_enemy
---

# D-2TVDGNTQUKDEOZSP Cocked blows and a raised guard face the camera, strafe, and act within a front arc

## Context
The owner's playtest (2026-12-20): "WASD become strafing when having cocked a strike (or actively guarding) ... always faces where the aim is ... so that not only blocking is possible but also dodging while attacking". The calls were settled on the sheet drive-calls/2026-12-20q-strafe (reviewed three times); before it the avatar faced where it walked, a click struck, and every blow and guard ignored direction.

## Decision
- The strike button draws a blow back on press and keeps it cocked while held; release swings it, and it lands at the later of the wind-up after the press (450 ms since there are four ways, 300 before; content) and 200 ms after the release. The way of the blow is the one picked last before the release, so a cocked blow can feint; how it is picked is D-4M2QJZLUTD2U3WPN's. The owner played it so and kept it (drive-calls/2026-12-23a-four-ways-playtest).
- A cocked blow drops after 5 s with no cooldown. Raising the guard drops a cocked blow, and strike does nothing while the guard is up.
- While cocked or guarding, a footman faces where the camera looks and WASD moves it relative to that, at 0.8 of a run (its own content value). On horseback there is no strafing: the horse turns to where it goes and the rider's arc follows the camera only as far as a torso can turn (clamped, content).
- Every blow, the avatars' and every soldier's, hits only within a front arc of its striker (120 degrees, content). A soldier's arc is taken as it faced when its wind-up began; an avatar's at the release, so a cocked blow is aimed by turning (the owner, sheet drive-calls/2026-12-21b-strafe-arc). A raised guard stops only blows from within a front of its own: as wide as that arc with a shield, half as wide without one (the owner, sheet drive-calls/2026-12-22f-four-aims; both content).
- One wind-up for everyone for now, and soldiers keep defending by dice; they do not read a cocked blow.

## Why
- A cocked stance gives the player time to move while threatening, which is what makes dodging and attacking one act.
- The 200 ms after release keeps the host's verdict on screen within the melee budget of D-FGZVB444O5T66XOK; a shorter swing would show blows land before the verdict can come back.
- Arcs on blows and guards are what make facing, flanking and stepping aside matter at all; without them only leaving reach dodged anything.
- The owner keeps one wind-up because attributes and skills per actor are expected later (a veteran faster than a levy), which is where differences between fighters belong.

## Consequences
- Each avatar's facing and cocked state go to the host and into snapshots, so other players see a strafing avatar face where it looks: a new protocol and save version.
- Soldiers' blows now miss what is beside or behind them, so the battle's kill pace and the determinism hash change; the kill pace may need retuning.
- The owner is open to replacing arcs with real contact between weapon and body later (B-OWVAOEYG3K3XGGDS); this decision is the step before that.
