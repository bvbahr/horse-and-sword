---
status: accepted
date: 2026-12-19
read_if:
  - you are scoping the rules or campaign spike, or wondering where the campaign throughput test went
refs:
---

# D-QXUL6AZECWKWIQO5 Campaign throughput merged into the rules spike

## Context
Review of the M0 plan, 2026-12-19. The rules spike had no campaign to run at volume without the campaign throughput spike.

## Decision
The campaign throughput spike is merged into the rules spike as one campaign daily-tick spike, slice/s-campaign-tick: pathing plus rules evaluated together.

## Why
Neither half is meaningful alone: a pathing-only test says nothing of rules cost, and a rules evaluator needs a campaign-sized world to be measured. One spike measures the real daily tick.

## Consequences
If the time box is tight, the merged spike is reduced, not dropped, because the rule vocabulary is a pillar; the integration wave is cut first (D-YXRECRDVY7QL7TCF).
