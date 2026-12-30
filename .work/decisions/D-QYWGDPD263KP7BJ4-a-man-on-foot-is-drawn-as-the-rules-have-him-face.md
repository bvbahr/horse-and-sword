---
status: accepted
date: 2026-12-31
read_if:
  - you draw a man's facing or legs, or want men to turn about when they go back
refs:
  - client/observer.pmr
  - core/battle/sim.pmr
  - core/battle/drill.pmr#step
---

# D-QYWGDPD263KP7BJ4 A man on foot is drawn as the rules have him face

## Context
Men on the wing that goes back when their company wheels walk backwards for up to 39 m. A finished branch (`steps-back-again`, `7aa1b010`) turned them about in the picture after 2 m, which the owner had chosen on 2026-12-27. Two days later `c9fbb074` made the client draw every man on foot as the rules have him face, which cured the turning about at a halt that the branch was begun for.

## Decision
A man on foot is drawn facing as the rules have him face, and nothing in the client turns him otherwise (the player's own man aside, who follows their hand at once). Men who should turn about are turned by the rules. The branch is not used (the owner, 2026-12-31, on drive-calls/2026-12-30-company-wheels: `turn-by-the-rules`).

## Why
A man's face decides what he sees, wards and strikes. Drawn from behind while he faces front by the rules, he swings round and blocks as if he had seen the player all along. A turn in the picture alone also needs a bit on the wire and some 990 lines, where the rules already know the way to an ordered place.

## Consequences
What a man's facing looks like is a matter of the rules, and changes fights. The turn of a wheeling company is U-MOWI6OAVKYFXLPUU.
