---
created: 2026-12-20
---

# B-26H5EQYEHPIMCVJP Mix pose seed_byte with xorshift to avoid mod-18 face-tile collisions

## Why
client/pose.pmr computes seed_byte from a linear golden-ratio hash whose +56 index stride collides mod 18 inside ((seed >> 4) + 5*(seed & 15)) % 18 whenever (seed & 15) >= 8, reducing visual variety across adjacent soldiers.

## Done-when
- client/pose.pmr mixes the per-agent hash with a fast xorshift before extracting seed_byte and tint, and client/faces_test.pmr verifies uniform tile/tone/hair spread with zero adjacent-stride clustering

## Notes
Harvested from weathered-faces integration in task/art-style-sketches.
