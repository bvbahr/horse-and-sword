---
status: accepted
date: 2026-12-31
read_if:
  - you change when a commander gives up, renews or replaces a company's order
  - you change what counts as a march that gets nowhere
refs:
  - core/battle/ai.pmr#engage_sector_stays_assigned
  - core/battle/ai.pmr#within_release
  - core/battle/ai.pmr#evaluate_transit_b3
  - core/battle/content.pmr#wheeling_pace
  - core/battle/geometry.pmr#turning_clearance
---

# D-BAJ73I22QFXZ6AM7 What ends an order may not be something that carrying the order out changes

## Context
An advancing company kept its foe only while the nearest foe was near enough to it as it stood. Turning towards him took it out of that, so it was ordered back, turned back, and was sent out again, without end. A wheeling company also walks more slowly than the clock of a march allowed for, and so counted as stuck.

## Decision
A test that ends an order reads only what obeying the order leaves alone: whether the foe is near enough at one of the headings the company can turn to, and the pace that its own drill gives it while it wheels. This goes on from D-RBO3HAGVEEIUFIWW, which says the same of how a foe is chosen.

## Why
A longer wait or a wider margin only slows such a swing down, since the order still undoes itself. Commander and drill have to take the pace from one place, or the one again reads the other's obedience as a failure.

## Consequences
A company goes on at a foe for a little longer than before (at most 4 s more in 22 battles). `engage_release_m` is how far he may get before it lets him go, and may be tuned for balance.
