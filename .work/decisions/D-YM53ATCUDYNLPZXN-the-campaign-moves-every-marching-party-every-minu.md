---
status: accepted
importance: structural
date: 2026-12-31
read_if:
  - you make the campaign's simulation faster, or think of moving parties only when something changes
  - you judge how long a simulated day of the campaign may take
refs:
  - core/campaign_world/movement.pmr
---

# D-YM53ATCUDYNLPZXN The campaign moves every marching party every minute, and a simulated day may take 100 ms

## Context
The big map has 1,000 settlements and 5,000 parties. A timing wheel was built that moved a party only when something about it changed, and the plan asked for a simulated day of at most 25 ms.

## Decision
Every marching party is moved every minute, in worlds of every size, and there is no wheel. A simulated day may take 100 ms on a quiet deb38.lan. The owner agreed to both on 2026-12-30.

## Why
What a player sees is the frame, and the frame has budgets of its own. The length of a day matters only when whole days are skipped. The wheel saved about 22 ms of a day and nothing visible in a frame, and every reader of a position had to know of it; it also decided some things otherwise than the plain steps did. The straight stretch that a party notes ahead of itself is what makes a minute cheap: 84 ms a day with it, 454 ms without, and it may be dropped at any minute without another outcome.

## Consequences
Whatever a noted stretch was worked out from has to drop it when it changes. A wheel is worth another look if many days are to be skipped at once, or for far more than 5,000 parties.
