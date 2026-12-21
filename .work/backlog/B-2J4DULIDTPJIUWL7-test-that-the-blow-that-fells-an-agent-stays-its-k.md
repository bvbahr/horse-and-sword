---
created: 2026-12-21
---

# B-2J4DULIDTPJIUWL7 Test that the blow that fells an agent stays its kill

## Why
`land` in core/battle/sim.pmr keeps the first blow that brings an agent down when more land on it in the same tick. Every client draws the kill from that, and no test covers it: the save and snapshot tests set the kill by hand.

## Done-when
- a sim test lands two felling blows on one agent in one tick, and the first one's kind and direction stay

## Notes
TODO
