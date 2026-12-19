---
status: accepted
importance: structural
date: 2026-12-19
read_if:
  - you are making or importing art, animation, rendering or LOD choices
refs:
supersedes:
  - D-2EVLKNX4Q6HEGYSP
---

# D-OAAYNJPTJ2CBZS4Z Blocky rigid-part art from our own pipeline

## Context
Owner's kickoff-2 answer `art-direction` (choice `fix-blocky`), 2026-12-19. This ends the deferral of the art pipeline to M0 exit; the earlier kickoff answer `art-source` named this as the owner's leaning.

## Decision
Art is blocky rigid parts from our own pipeline: a person is 5 blocks (head, torso, arms, legs) and a horse is 8 (legs, body, neck, head, tail). Gear is worn on the blocks and the face is a procedural texture.

## Why
It is simple and gives an original look. Fixing it now lets the battle spike measure render cost with the real art instead of a stand-in.

## Consequences
Rendering and animation can assume rigid parts. Placeholders in M0 follow this shape.
