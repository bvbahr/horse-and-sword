---
status: accepted
date: 2026-12-21
read_if:
  - you change bodies, shields or guard poses
refs:
  - content/render/bodies.json
---

# D-HOOPSH2WKQNBULBC The shield is its own limb, carried by the off arm

## Context
s-chop-thrust asked that a guard keep the shield's face within about 20 degrees of the front while the high and low guards keep their positions; the shield was part of the arm's sleeve, so it turned with the arm.

## Decision
The shield is a limb of its own, held at the hand of the off arm, whose sleeve is the "off_arm" limb. A guard raises the arm and turns the shield back: a high or a low guard keeps its face within 20 degrees of the front, and a side guard turns it toward the side it covers, by no more than half a right angle and a few degrees.

## Why
A guard that swung the shield with the arm turned its face sideways, which no fighter would do; the owner asked for guards within plausible bounds (s-chop-thrust). A side guard that kept the face to the front would leave the side it is for open, and would look like the high guard (s-four-aims).

## Consequences
A guard poses the arm and the shield apart, so a body needs an off_arm limb and a shield limb; a rig without a shield simply has no shield limb. Shield sizes and a shield wall (B-DWOTJ6AUMZ7TTODA) build on the shield being its own limb.
