---
status: accepted
date: 2026-12-20
read_if:
  - you change what happens when a player's avatar or soldier falls
  - you change the free camera or the take-soldier key
refs:
supersedes:
  - D-RB4TO5AOHJ4AFRBW
---

# D-V5EETXPLO65INUOS After a fall the player flies at once and takes a soldier only with a key, which also gives it back

## Context
Sheet drive-calls/2026-12-20l-fall-prompt, answer free-camera-first, comment "But let's make it F4 to gain control", confirmed 2026-12-20: F4 toggles both ways. D-RB4TO5AOHJ4AFRBW had the host take a soldier on its own after the delay unless the player chose the free camera, and Tab the toggle. On drive-calls/2026-12-20p-free-camera the owner moved the key to F3, since Alt (the point key) with F4 closes the window.

## Decision
After a fall the player flies a free camera at once, and a soldier is taken only when they ask for one with the take-soldier key (F3 in content), no sooner than the delay in content (take_over_s) after the fall. The same key while steering a soldier gives it back and flies again. A fallen avatar still keeps ordering. The host holds this: a client says at its join whether its player flies after a fall, the seat's stance is seeded from it, and the host keeps such a seat watching from the tick its agent is first seen fallen, a soldier's fall included. Seats nobody plays take a soldier as before. All this ends when the battle is decided (D-ROX2CFNMAAB5ENHU).

## Why
- The owner wants to see the battle after a fall, not be put into a soldier unasked.
- The stance is host state so a client that joins late, rejoins or resumes is not handed a soldier the moment it is back, and a late command cannot lose the race to the delay.

## Consequences
- Protocol 7 (the join says whether the player flies) and save 7 (the seat's inputs keep that flag).
- The key and the prompt's words are render content (controls.json, prompt.json).
