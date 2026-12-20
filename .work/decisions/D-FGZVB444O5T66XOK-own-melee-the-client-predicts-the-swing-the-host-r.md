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

# D-FGZVB444O5T66XOK Own melee: the client predicts the swing, the host rewinds hits and blocks, a result within 2 frames of the blade landing

## Context
Sheet drive-calls/2026-12-20c, answers `melee-latency` (predict-rewind-both) and `melee-budget` (approve-200). Options were a client that swings at once with the host rewinding, one that the host judges at the present tick, one that also predicts the result, and waiting for the host (about 233 ms). The owner added no comment.
Sheet drive-calls/2026-12-20e, after slice 1's probe measured input to result at p99 209 ms: answers `own-blow-budget` (landing-plus-early-send) and `defender-result` (show-block-early-judge), as recommended.

## Decision
The client starts the own swing at once. The host rewinds hits to the tick the blade lands as the player saw it, the land tick minus the view lag, and judges blocks at the player's view tick too. A blow's result shows within 2 frames (33 ms) at p99 of the blade landing on the player's own screen, under M0's link (8 players, 100 ms round trip, 20 ms jitter, 1 % loss), and the host sends a result on the next tick rather than with the next regular snapshot. A defender's client shows their own block at once when their guard met the blow in time, while hits wait for the host, which judges a blow at an avatar as soon as it has that player's input from the landing on, waiting at most `hold_ms`. If slice 1's probe misses it, the fallback is avatars out of melee at first.

## Why
- Without rewinding, a target moves up to about 0.6 m on foot and over 1 m on horseback in the 116 to 150 ms the view lags, against a reach of 1.1 to 1.7 m, so blows that looked like hits miss.
- Judging blocks at the view tick is what makes directional play fair: the defender is judged against the telegraph they saw, so their upload eats nothing of the window.
- Favouring the player both ways hurts only human opponents, and the game is co-op only (D-56PH74KVVMEHJP6V).
- Predicting the result as well would show reversals; waiting for the host pays the 66 ms of interpolation (D-HIF5COZLUTITDA4D).
- The budget is timed from the landing, not the input, because the wait from the input grows one for one with the wind-up, and a wind-up a person can read and block (about 300 ms) could never meet a budget from the input.
- The block is the one result shown before the host's word: a guard raised in the last frame still reaches the host before it judges under M0's link, so it is not taken back, while a hit can be (about 28 % of telegraphed blows never land).

## Consequences
- Each input carries the tick it was drawn at, the host's history grows facing, block stance and blow direction, and players' blows land in a second place beside `resolve`, where they are judged at the rewound tick through the same way of resolving a blow as the agents'.
- The 200 ms figure is a guide; the owner's play is the real test.
