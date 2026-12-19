---
status: accepted
importance: structural
date: 2026-12-19
read_if:
  - you are sizing netcode, servers, session limits or campaign pacing
refs:
---

# D-NR5SKYI3RXMGJM2M Player count: 2-8 players, co-op

## Context
Owner's kickoff answer `player-scale`, 2026-12-19: small (2-8). The owner is thinking of making the game exclusively co-op, so campaign-map time and battle time never have to be reconciled. A player or a small server can host, which keeps netcode and persistence tractable.

## Decision
The design target is 2-8 players sharing one campaign, co-op.

## Why
Larger scales (8-32 community servers, 100+ persistent worlds) need dedicated infrastructure and different time models; the small scale suits friends' co-op.

## Consequences
Community-scale servers, battle bubbles and persistent-world designs are out of scope; session and netcode budgets assume at most 8 players.
