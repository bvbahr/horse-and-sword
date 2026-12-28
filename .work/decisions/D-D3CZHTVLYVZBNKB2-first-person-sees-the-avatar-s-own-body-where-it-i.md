---
status: accepted
date: 2026-12-25
read_if:
  - you change what a player sees in first person, or the camera's eye
  - you want a blow or guard to show better from inside
refs:
  - client/pose.pmr#eyes_of
  - content/render/cameras/follow_avatar.json
---

# D-D3CZHTVLYVZBNKB2 First person sees the avatar's own body where it is, from its own eyes, without its head

## Context
In first person a player saw nothing of their own blow or guard. The blows and guards are poses that everyone sees, and from inside the head some of them are out of view.

## Decision
First person sees the avatar's own body where it is, from the body's own eyes, with only the head left out. The body is posed as others see it. There are no poses for first person, and nothing of the body is moved into view. The eye does not sway with the walk or with a blow, so that the crosshair stays where the player points it.

## Why
Arms and weapon carried half a metre ahead showed every pose, and the owner refused them on sight: the weapon then seems nearer the enemy than it is, which misleads the player about reach (2026-12-24). What is true to look at is worth more than what is always in view. Poses for first person alone would also have to be made twice for every new weapon.

## Consequences
Some blows and guards show nothing from inside, and some guards hide the enemy. The owner leaves them until they have played; to change one changes it for everybody. Since the view tells the truth, a weapon drawn longer than it reaches is seen through from inside, and the owner had the reach give way and not the drawing.
