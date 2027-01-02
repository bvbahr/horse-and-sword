---
status: accepted
date: 2027-01-02
read_if:
  - you change how the army commander sends, steers or calls back the second company of a breakthrough
refs:
  - core/battle/ai.pmr#compute_breakthrough_order
  - core/battle/ai.pmr#way_barred
  - core/battle/ai.pmr#shoulder_across
---

# D-CFSMAZNXEA3MDEA3 An echelon keeps the way it was given through a gap until a foe stands on it

## Context
The second company of a breakthrough was sent, called back before it had moved and sent again, and of 45 breakthroughs none got past its spearhead's front. Its way was asked anew every second from where it stood. It stood behind the spearhead's back, so it had to wheel first, and the wheel alone made the way count as blocked; and the axis by which the gap was judged is drawn from where the companies stand, so its own walk turned it.

## Decision
The echelon waits beside a shoulder of its spearhead, and the way it is given holds until it is walked. Only a foe fit to fight who stands on what is still to be walked calls it back. When the foe it was sent for falls, which is what opens the gap, it goes on to the next.

## Why
What ends an order may not be something that carrying it out changes (D-BAJ73I22QFXZ6AM7): the echelon changes the distance to its neighbours, the axis and the gap by walking, but not where a foe stands. Recall by the lane ahead of the spearhead was tried and let the echelon close its own gap. A way straight ahead, without the leg out beside the shoulder, was tried too: 68 of 90 got through instead of 77, because many echelons are chosen from behind the spearhead.

## Consequences
A breakthrough that is carried out takes its reserve away for about a minute, so more pressed companies wait for help that does not come. That is its price. Two companies of one side may brush where the spearhead turns in its fight; they make room.
