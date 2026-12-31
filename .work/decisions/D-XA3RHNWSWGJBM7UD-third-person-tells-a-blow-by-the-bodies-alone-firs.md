---
status: accepted
date: 2026-12-31
read_if:
  - you change melee feedback, hit reactions, the jolt of the picture, the third-person camera's start or combat sound
refs:
  - client/served.pmr#fate_told
  - client/crosshair.pmr#draw
  - client/kick.pmr
  - content/render/reactions.json
  - content/render/cameras/follow_avatar.json
supersedes:
  - D-F5DKX2I3LIIYXQX3
---

# D-XA3RHNWSWGJBM7UD Third person tells a blow by the bodies alone, first person keeps its signs at the crosshair until there is sound

## Context
The marks that told a blow's result over the player's soldier were to stay until bodies react to hits and combat has sound. Bodies react now; there is no sound yet. The owner saw both views filmed (drive-calls/2026-12-30-hits-on-bodies).

## Decision
A blow and a guard read from the fighters' bodies, with no bars or plates. In third person no mark tells what a blow did or what hit the player, and the camera starts 5.2 m behind so that the bodies can be read; the wheel still goes out to 55 m. In first person the signs at the crosshair stay until there is sound, and a hit on the player jolts the picture by up to 2 degrees up or down and 3 of tilt for 0.18 s, which the player can turn off. The diamond over the player's soldier stays.

## Why
Once the camera is near enough, the reactions say in third person what the marks said. In first person the own body is out of view, so a hit needs the jolt, and the own blow needs its sign.

## Consequences
In a dense press a hit on the own soldier is hard to see in third person until there is sound. Combat sound must tell hit, blocked and missed before the signs at the crosshair go. A change of `start_zoom` moves every scripted view, since the scripts zoom from it.
