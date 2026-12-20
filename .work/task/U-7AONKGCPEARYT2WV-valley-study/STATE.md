---
phase: finalize
owner:
  - BR
  - Astra
created: 2026-12-20
success_criteria:
  - Show five settlements in a measured valley and compare an identical food shortfall under two crossing layouts.
  - Check travel and food accounting, share reproducible results and collect owner feedback on scale and next experiment.
  - Follow the owner-selected experiments from site search through first harvest and direct barter. Compare effects on both trading partners against isolation.
---

# task/valley-study

## Purpose
Test a mental model of distance for a small pre-player settlement simulation.

## Scope
An isolated shelf experiment, not a production campaign implementation, M1 scope change or canonical scale. Art exploration paused.

## Context & constraints
Owner confirmed 20 × 20 km for the study. Distinguish terrain sampling, physical distance and travel time. Use the same initial conditions across scenarios. Keep outputs off the game branch.

## Next
Close the isolated study. No follow-on experiment, balance or scope decision scheduled.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Shelf 4b0646e: valley model, notes, map and validated review sheet. Eight 30-day runs passed route, daily ration balance and travel assertions. At six walking hours Reed misses 0 versus 96 rations; varying hours changes severity. No production scale adopted.
- Owner confirmed 20 × 20 km for the laboratory and chose site selection before fixed villages, leaving room for eventual nomads.
- Shelf dd999d1: inspected founding maps for seeds 7 and 12 and ran 100 paired 14-day searches with movement, site and population checks. In 91 pairs a group settled elsewhere; village count changed in only three. Searching is not a model of nomadism.
- Owner chose provisions, foraging and first-season harvests in the founding review.
- Shelf 3fedc70: replayed 497 settlements over three crop yields, checking each food ledger and paired outcomes. 67 ran short before harvest; 5 of those went short again at 80% yield. Three mobile groups only have 14 days of data. Inspected chart and validated sheet.
- Owner declined the free-aid premise in the harvest review: explore basic trade first, with taking goods by force a possible alternative later.
- Shelf 0b9f266: five trading conditions, 100 seeds each. Checked conservation, isolation matching and trip limits. 400 basic exchanges across 43 valleys; 47 groups missed fewer rations, six sellers missed more. Validated the review sheet.
- Owner chose renewable production and labour allocation in the barter review.
- Shelf ca23a2a: five policies × three stocking targets × 100 valleys. Checked daily food and fuel balances. Seven-day stocks left no extra orders; three-day stocks led to 5,356 trades, falling to 2,460 with a gathering-cost floor and 4,181.86 fewer unmet rations. Validated review sheet.
- Owner chose bilateral bargaining and suggested geographic access to timber alongside fertility.
- Shelf bb21817: inspected terrain and deals on seed 74. Replayed 100 terrains under 10 conditions; mapped bilateral fixed vs midpoint at three-day stocks yielded 618 vs 1,877 exchanges. Confirmed prior baseline, price limits and stock conservation. D can buy but cannot flex domestic labour.
- Owner chose make versus buy. Treat resource abundance as a working simplification, not a ruling; retain geographic access and finite labour.
- Shelf 527f611: replayed 100 terrains under five choice rules and two stocking targets. D bought 74 / 0 / 26 loads at baseline, with local cutting, and with strict revised offers. Verified inventories, price bounds and labour charges. Review sheet checked.
- Owner chose synthesis across art, heraldry and history, explicitly balancing depth against forward movement. No further experiment requested.
- Shelf 1a793ae links the art and heraldry choices to all seven studies, distinguishes hypotheses and limits, and proposes one bounded player-facing test. Both documents passed relative link checks. Owner review applied.

## Harvest
- [x] learning: L-UVK6E6WZMSZ4C5JC preserves the missing-alternative caveat. The shelf review holds exploratory ideas, not commitments.
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 rescoped task/valley-study → task/valley-study (parent U-JM45EQVSSFFE54JJ → none)
- 2026-12-20 Standalone exploratory task so the active project keeps its M1 scope cursor unchanged.
- 2026-12-20 phase execute → finalize
