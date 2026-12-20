---
status: accepted
importance: cornerstone
date: 2026-12-19
read_if:
  - you are designing battle control, command structure, roles in battle or netcode for players
refs:
supersedes:
  - D-SG4DTIWWZFQU3JDZ
---

# D-4V36OLH2HLC3LFL4 Players are fighting avatars who give orders

## Context
Owner's kickoff-2 answer `cornerstones` (choice `avatar`), 2026-12-19, with the owner's wording: players are fighting avatars who give orders. In large battles one player can be the commander and another a cavalry captain. This restates the kickoff answer `player-role`, whose comment was that order latency is acceptable because a commander's orders would be delayed in reality too.

## Decision
Every player is a fighting avatar who gives orders, and the players of a battle form a command hierarchy.

## Why
Fighting in person is the genre's core fantasy, and a hierarchy lets one player command a large battle while others lead parts of it.

## Consequences
Order latency is acceptable by design. Orders must pass down a hierarchy of players and troops. The netcode is host-authoritative snapshots (D-HIF5COZLUTITDA4D).
