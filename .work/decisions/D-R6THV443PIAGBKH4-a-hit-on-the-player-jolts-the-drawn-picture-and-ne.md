---
status: accepted
date: 2026-12-31
read_if:
  - you change what the player sees or feels when their own soldier is hit
  - you move, turn or shake the camera on an event of the battle
refs:
  - client/kick.pmr
  - content/render/reactions.json
---

# D-R6THV443PIAGBKH4 A hit on the player jolts the drawn picture and never the aim

## Context
In first person nothing but the screen's edge told a hit on oneself. The eye had been held still under walk and blows, so that the crosshair stays true (D-D3CZHTVLYVZBNKB2).

## Decision
When the player's own soldier is hit in first person, the finished picture turns the way the blow pushes the head and settles again. What the player aims at, what is sent to the host and what a blow meets are the same to the bit as without it. It is an exception to the still eye, for hits alone; the walk and one's own blows still leave the eye where it is. The owner chose the stronger of the two shown, up to 2 degrees up or down, 3 of tilt, 0.18 s (drive-calls/2026-12-30-hits-on-bodies, 2026-12-31).

## Why
On film a hit on oneself was not plain without it. Turning the aim as well would make every hit cost the player the next blow, which is a rule of the battle and not a way to show one.

## Consequences
While it lasts the crosshair is off the true aim by up to the jolt's angle. A moving picture makes some people sick, so a player must be able to turn it off.
