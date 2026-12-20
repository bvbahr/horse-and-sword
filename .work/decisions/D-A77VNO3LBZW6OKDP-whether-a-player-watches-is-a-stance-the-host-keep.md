---
status: accepted
date: 2026-12-20
read_if:
  - you change how the free camera or the take-soldier choice reaches the host
  - you change what Inputs saves
refs:
  - core/net/uplink.pmr#Stance
  - core/net/uplink.pmr#Inputs
---

# D-A77VNO3LBZW6OKDP Whether a player watches is a stance the host keeps, carried by every command and numbered by the player's changes of mind

## Context
s-spectate (U-YJ6CNRIV5QN6V5WU) let a fallen player watch from a free camera instead of being put into a soldier. The choice had to reach the host over a lossy link, where commands can arrive late or out of order.

## Decision
Whether a player watches is a stance: a state, not an event, sent with every command, and numbered by the player's own count of their changes of mind, so a reordered older command cannot overrule a newer choice, whatever input number it shares with it. The host keeps it in the seat's Inputs, which the save holds, not in the world's players.

## Why
- A client-only choice was rejected: the sim would still give the player a soldier, who would stand idle under their name.
- A state survives a lost datagram without resends; an event would need its own acknowledgement.
- It is input, like the steer, and the world advances from inputs each tick, so it belongs with them and is saved with them.

## Consequences
- A change in what the stance carries changes the protocol and the save layout.
