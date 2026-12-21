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
- From t-strafe-rider-judge's review (low): the judge clamps a rider's facing to the horse's heading at judging time, 200-300 ms after the release, so on a turning horse an honest blow at the arc's edge can miss; keep the heading in the pending blow at the release. The smoke strike step ends at --frames 600 or 20 s, so on a fast GPU it could stop before a ruling; drop --frames there. smoke's fixed ports 17776/17777 collide when two worktrees run smoke at once.
- From t-cocked-read's review (2026-12-21), low: sim::foe_ahead's reader can differ from the judge's victim in a tight crowd or for a rider turned past its torso limit; a release arriving later than about 200 ms one way gets no read benefit; no deterministic bot holds blows, so net:hash and save:resume never cover the release read across ticks.
