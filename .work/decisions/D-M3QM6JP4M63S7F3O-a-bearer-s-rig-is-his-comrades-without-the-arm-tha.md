---
status: accepted
date: 2026-12-25
read_if:
  - you add a rig, a bearer or a weapon with poses
refs:
  - content/render/poses.json
---

# D-M3QM6JP4M63S7F3O A bearer's rig is his comrades' without the arm that holds the pole

## Context
Each of the bearers' bodies needs a pose for every blow and guard of his weapon, with a pole in the other hand. A full set of rigs per body would be written out by hand and drift from the comrades' poses it copies.

## Decision
A rig may be like another rig without some of its limbs, and says only those. The bearers' rigs are their comrades' without the arm that holds the pole. Troops with the same weapon share one bearer.

## Why
Whatever is mended in a comrade's blow is mended in the bearer's with it, and a new weapon costs one arm to pose.

## Consequences
The units loader takes a body that no rig moves without a word, so a bearer whose blows are not drawn is found only by the test that goes over the shipped units.
