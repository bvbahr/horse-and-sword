---
created: 2026-12-23
---

# B-ZLELNEALH4RR2PQR Strike the blow when the button is let go in the same frame as the guard goes up

## Why
A player who lets the strike go in the same frame as they press the guard loses the blow: `client/served.pmr#melee` raises the guard first, which drops the drawn blow, and only then sees the release. At 60 frames a second the two land in one frame about when they are within 16 ms, and more often on a slow machine. Nothing tells the player why no blow came.

## Done-when
- A release and a guard first seen in the same frame strike the blow, and the guard goes up as soon as the rules allow it after a blow
- A test plays both orders within one frame

## Notes
Found while the scripted fights of s-four-aims reported "0 blows struck".
