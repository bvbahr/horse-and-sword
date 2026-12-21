---
created: 2026-12-21
---

# B-ZCLN57EX2BBKZNUA Strafe stance: small host/prediction gaps from its review

## Why
TODO: the need or problem, and who has it.

## Done-when
<!-- Optional. Write one observable outcome per line, starting each with "- ". -->

## Notes
From the verification of t-strafe-stance (2026-12-21), both low:
- When a guard goes up the host caps steers already queued at full pace, so the host slows the avatar a tick before the prediction does: a correction of a few centimetres. Fix by capping from the stamp the guard took, or accept if the owner never notices it.
- Seat.press survives a hand-over (taking or giving up a soldier), so a blow cocked on the old body can be let go from the new one. Clear the press on a hand-over.
- content/render/results.json has no load test (could join B-XWXSEDBSHOOZEP64).
