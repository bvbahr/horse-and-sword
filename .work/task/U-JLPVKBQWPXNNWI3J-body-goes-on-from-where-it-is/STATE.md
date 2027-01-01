---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2027-01-01
success_criteria:
  - A reaction that follows another starts from the pose the body is in, as the kick of the picture does, held by a test
  - A stopped blow shows on the attacker from each of the four ways
  - A press costs the picture no more than before, on the processor, by more than the spread of the runs
  - The owner has seen a stopped blow on its attacker from each of the four ways, before and after
---

# task/body-goes-on-from-where-it-is

## Purpose
In a press blows come so close on each other that a body is often struck again while it still gives way to the last one. It then stands upright for one frame and starts over, which reads as a twitch and not as two blows. And who struck from the side and was stopped gives way as one who struck from above, so the player cannot tell from the body which blow it was.

## Scope
In: the reactions of bodies to hits, stopped and checked blows (`client/reactions.pmr`, `content/render/reactions.json`, where `client/pose.pmr` asks for them); the angles of a checked blow by the way it was struck.
Out: when a body reacts and to what (D-MHBKBKCYZ3WV3V3R), the kick of the picture, the angles of hits and blocks, which the owner has approved, marks, sound.

## Context & constraints
- The owner keeps the bodies' reactions as they are (`bodies-read: keep`, drive-calls/2026-12-30-hits-on-bodies, 2026-12-31). Going on from where the body is changes no reaction that stands alone. New angles for a checked side blow change what the owner has approved, so they are made and filmed but do not land before the owner has seen them.
- `client/kick.pmr` already goes on from where the picture is: what was left fades as the new one rises.
- A guard that keeps clear of man and mount lets only the head turn, and straight back (`reactions::head_back`); what is left over may not turn anything else there either.
- How far a body may reach against the culling is worked out from the content (D-T35VGH4NM46SFMPL), so what is left and what is new may not add up to more than that allows.
- The pose of thousands of bodies is a hot loop, and a body that does not react pays nothing today.

### Origin
Promoted from backlog: B-62254HR2KX2H67IT Reactions to a blow start from where the body stands, and a stopped side blow shows on the attacker. From the reviews of the hits on bodies: the jump is about 16 degrees in one frame, in 29 % of the reactions in a press.

## Next
A coder builds both parts, the new angles in a commit of their own that waits for the owner.

## Evidence

## Harvest
