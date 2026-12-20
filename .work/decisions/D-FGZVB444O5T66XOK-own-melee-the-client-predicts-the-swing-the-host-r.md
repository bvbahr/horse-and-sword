---
status: accepted
importance: structural
date: 2026-12-20
read_if:
  - you change melee netcode, input timing or lag compensation
  - you judge a melee latency measurement
refs:
  - content/net/net.json
  - core/battle/sim.pmr#resolve
---

# D-FGZVB444O5T66XOK Own melee: the client predicts the swing, the host rewinds hits and blocks, a result within 200 ms at p99

## Context
Sheet drive-calls/2026-12-20c, answers `melee-latency` (predict-rewind-both) and `melee-budget` (approve-200). Options were a client that swings at once with the host rewinding, one that the host judges at the present tick, one that also predicts the result, and waiting for the host (about 233 ms). The owner added no comment.

## Decision
The client starts the own swing at once. The host rewinds hits to the tick the blade lands as the player saw it, the land tick minus the view lag, and judges blocks at the player's view tick too. A blow's result shows within 200 ms at p99 under M0's link (8 players, 100 ms round trip, 20 ms jitter, 1 % loss). If slice 1's probe misses it, the fallback is avatars out of melee at first.

## Why
- Without rewinding, a target moves up to about 0.6 m on foot and over 1 m on horseback in the 116 to 150 ms the view lags, against a reach of 1.1 to 1.7 m, so blows that looked like hits miss.
- Judging blocks at the view tick is what makes directional play fair: the defender is judged against the telegraph they saw, so their upload eats nothing of the window.
- Favouring the player both ways hurts only human opponents, and the game is co-op only (D-56PH74KVVMEHJP6V).
- Predicting the result as well would show reversals; waiting for the host pays the 66 ms of interpolation (D-HIF5COZLUTITDA4D).

## Consequences
- Each input carries the tick it was drawn at, the host's history grows facing, block stance and blow direction, and players' blows land in a second place beside `resolve`, where they are judged at the rewound tick through the same way of resolving a blow as the agents'.
- The 200 ms figure is a guide; the owner's play is the real test.
