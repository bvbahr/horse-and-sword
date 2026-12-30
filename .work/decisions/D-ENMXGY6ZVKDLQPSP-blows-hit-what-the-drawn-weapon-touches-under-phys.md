---
status: accepted
importance: structural
date: 2026-12-27
read_if:
  - you design or implement melee hit detection, blocking, weapon contact, or soldier attack choice
  - you change pose or body definitions, or what belongs in the battle content digest
refs:
  - content/render/poses.json
  - content/render/bodies.json
  - core/battle/content.pmr#Content
---

# D-ENMXGY6ZVKDLQPSP Blows hit what the drawn weapon touches under physical blocking rules

## Context
Melee blows currently resolve against a target-and-guard lookup table, letting blades pass through lowered shields and wound men they never visually touch. A throwaway trial (U-3DRT6G3WLK3R2ORR) proved swept weapon-versus-body contact works deterministically across 1 and 4 threads and save/resume, and U-6RWQAFCZM22UHHNQ brought the 5,000-man crush 1-thread p99 down to 6.78 ms (within the 8 ms budget) using proven exact bounds.

## Decision
Once soldiers keep their weapon lengths, what the drawn weapon physically touches decides the blow. A shield (raised or at rest), any weapon in the way (whether actively guarding or not), and comrades all block or stop the blow. An attack that starts inside anything is blocked immediately; in a crush or cramped conditions, soldiers restrict themselves to overhead straight-down chops or thrusts that fit the space. Poses and body shapes become simulation rules and belong in the battle content digest.

## Why
The owner explicitly wants a realistic, near-physics-based melee system where visual contact and rule verdicts are one and the same, and where crowded fighting naturally forces compact vertical blows rather than passing blades through shields, weapons, or comrades (drive-calls/2026-12-26b-contact, 2026-12-27: touch=yes, starts-inside=blocked + cramped UP/DOWN only, weapon-in-the-way=always, comrades=stop). Waiting until weapon lengths land prevents men standing chest-to-chest from losing blows at start. On 2026-12-30 the owner kept the rule for a blow that starts inside a comrade as well (drive-calls/2026-12-30-contact-in-a-crush), over letting such a blow go on, knowing that dense fights become very slow by it: 81 of 5000 dead in the 20 s crush against 1194 by the table.

## Consequences
Pose, body, and unit-dress documents become part of battle determinism and the content digest: redrawing a pose changes the battle. Contact geometry ships first in core/battle/forms.pmr and contact.pmr (also serving weapon lengths' reach check), followed by contact verdicts, cramped attack choice, and player rewind after weapon lengths and body turns land.
