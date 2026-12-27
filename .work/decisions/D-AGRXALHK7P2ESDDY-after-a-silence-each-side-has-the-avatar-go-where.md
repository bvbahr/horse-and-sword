---
status: accepted
date: 2026-12-26
read_if:
  - you change what a host does with inputs that waited, or what a client does while its inputs are not taken
  - you change what happens when a silent host is back
refs:
  - core/net/room.pmr#catch_up
  - core/net/uplink.pmr#made_in
  - core/net/predict.pmr#passed
  - core/net/beat.pmr#turn
---

# D-AGRXALHK7P2ESDDY After a silence each side has the avatar go where the other had it go

## Context
A player who held a key while the host fell silent was thrown back by up to 14 m when it was heard again. Their own screen had the avatar go on for a moment, or for as long as the host was still heard, and the host had not.

## Decision
Both sides come to the same place from what each already knows. A host that stood still takes the avatars, and only them, through the inputs their players made meanwhile, no more of them than the ticks it stood; the battle itself goes on from where it stood (D-VEGHZUKPX6ACK7Q5). A client whose words do not reach the host reads from the host's own word that the avatar went on without them, drops the inputs the host will never take, and has the avatar stand when the host does.

## Why
A larger teleport distance or a smoothed step would only hide that the two disagree, and a blow struck in that moment would be judged from another place than the player saw. The inputs were in the host's socket all along, and the host's word already names the last one it took, so nothing new has to be sent. The numbers on the inputs are the client's to name, so they may not decide how far an avatar goes at once.

## Consequences
- The host sets such an avatar on in one tick, a rider by some metres, past whatever stood in its way. The others see it go there (D-FDPOV2PUHQMFUUE6).
- A host whose ticks come unevenly late answers the hand a little later than one that never makes anything up.
