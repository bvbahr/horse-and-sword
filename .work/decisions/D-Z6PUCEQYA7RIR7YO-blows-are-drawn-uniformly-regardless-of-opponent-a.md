---
status: accepted
date: 2026-12-28
read_if:
  - you change a melee blow path, side guard, guard limb, or two-handed shaft parry in poses.json
refs:
  - core/shapes/poses.pmr#Guard
  - core/shapes/poses.pmr#guards_by
  - client/pose.pmr#Rig
---

# D-Z6PUCEQYA7RIR7YO Blows are drawn uniformly regardless of opponent and guards adapt via per-guard limbs and upright shaft-left posture

## Context
Level one-handed slashes passed under a rider's high shield, and a prototype that bent strikes upward toward a defending rider made attacks vary by opponent and forced the player's own blow to guess stops early. The owner rejected opponent-dependent attacks and chest-turning shaft parries (drive-calls/2026-12-25l-riders-slash, drive-calls/2026-12-27-shaft-left).

## Decision
Every blow is drawn identically whoever strikes and whoever is struck. Guards adapt to meet level blows by lowering side shields on foot and in the saddle, allowing each guard to name the limb it is held with, and holding the two-handed shaft left guard upright with its point up and zero chest yaw so the shaft meets level slashes perpendicularly.

## Why
Uniform attacks keep blow readability consistent across matchups and avoid premature stop prediction on the player's own swing, while per-guard limbs and an upright perpendicular shaft guard block cleanly without rotating the chest.

## Consequences
Body turns (`s-body-turns`) and contact shapes (`s-contact-shapes`) can treat every blow pose as opponent-independent and keep two-handed shaft parries free of chest yaw, while mounted or foot guards must always be posed to intercept incoming level strikes rather than relying on striker-side bending.
