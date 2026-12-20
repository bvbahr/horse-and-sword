---
status: accepted
importance: structural
date: 2026-12-19
read_if:
  - you are making or importing art, animation, rendering or LOD choices
refs:
  - content/render/bodies.json
supersedes:
  - D-OAAYNJPTJ2CBZS4Z
---

# D-2LJ2I6WHLDORPTKO Blocky rigid-part art from our own pipeline, the person in six blocks

## Context
Owner's kickoff-2 answer `art-direction` (choice `fix-blocky`), 2026-12-19, which ended the deferral of the art pipeline to M0 exit; the earlier kickoff answer `art-source` had named blocky art as the owner's leaning. The owner's answer `person-blocks` (choice `six-blocks`) on the s-battle-render drive-calls sheet of 2026-12-19 splits the person: the battle render spike found that five blocks cannot both swing a weapon arm on its own and stride or sit astride a horse.

## Decision
Art is blocky rigid parts from our own pipeline: a person is 6 blocks (head, torso, two arms, two legs) and a horse is 8 (legs, body, neck, head, tail). Gear is worn on the blocks and the face is a procedural texture.

## Why
It is simple and gives an original look. Fixing it now lets the battle spike measure render cost with the real art instead of a stand-in. Two legs and two arms let a stride, a weapon arm swinging on its own and a rider astride a horse all read; the sixth block costs little against the render headroom the spike measured.

## Consequences
Rendering and animation can assume rigid parts. Placeholders in M0 follow this shape.
