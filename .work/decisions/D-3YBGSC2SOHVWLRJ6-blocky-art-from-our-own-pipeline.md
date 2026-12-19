---
status: accepted
importance: structural
date: 2026-12-19
read_if:
  - you are making or importing art, animation, rendering or LOD choices
refs:
---

# D-3YBGSC2SOHVWLRJ6 Blocky art from our own pipeline

## Context
The owner chose this on 2026-12-19 in the kickoff sheet, for simplicity. Rigid blocks instance cheaply, which makes large battle scale affordable, and the look is original and ours.

## Decision
Art is blocky and made in our own pipeline. A person is 5 rigid blocks (head, torso, arms, legs) and a horse is 8 (legs, body, neck, head, tail). Gear is worn on the blocks and the face is a procedural texture. M0 uses placeholders.

## Consequences
The animation and art scope stay small, and renderers can rely on rigid-block instancing; real art can replace placeholders later without engine changes.
