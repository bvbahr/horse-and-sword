---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2026-12-27
success_criteria:
  - With the rule of contact-hits-trial add97d2, the crush's tick on deb19 on 1 thread is at most 8 ms at p99, median of five (D-BL4EQ7G7ZG3F3M3I), by bench:gate
  - The digests of the crush and the four tiers match add97d2's tick for tick on the same seeds, so only the cost changes; hash alike on 1 and 4 threads, and a saved battle resumes alike
  - Where the contact code's time goes is measured before and after each change
---

# task/contact-hits-cost

## Purpose
The owner wants contact hits to be affordable before deciding on them (2026-12-27, in the session: "we need to fix the perf issues first"). The trial needs two threads on the host, and the arrows the owner asked for come on top.

## Scope
In: making the trial's contact code cheaper without changing a verdict, on a branch `contact-hits-cost` from contact-hits-trial add97d2. Like the trial's code it is thrown away, and what it finds goes into the design's steps.
Out: changing the rule, tuning, weapon lengths, and the host on two threads.

## Context & constraints
- The trial (U-3DRT6G3WLK3R2ORR, DESIGN.md) measured 8.93 ms on 1 thread against 5.04 without it, on deb19. About 200 blow-ticks a tick cost about 10 us each (gpc21:/scratch/agent1/horse-and-sword/scratch/contact-hits/per-blow.txt), which is a lot for a few capsule tests.
- Weapon lengths adds about 0.7 ms (estimate) and arrows more, so headroom under 8 is worth reporting, but 8 is the bound.


## Next
Deliver: the branch stays as the evidence, and its fate, with the trial's, is the owner's call.

## Evidence
Branch contact-hits-cost from add97d2. Figures are from deb19 on 1 thread with the recommended rule (ignored_guarding).
- 71bc688 searches only as far as this battle's troops can be touched (`World.max_reach_m`), and a fighter whose weapon cannot stop the blow by its body alone. Strike phase p99 4.2–4.3 ms → 3.64–3.78.
- f666990 tests a fighter's solids by bounding balls, with the weapon turned to him once. Strike p99 → 3.40–3.48.
- 8743339 bounds each fighter by the pose he stands in, his weapon apart. Strike p99 → 3.24–3.34. The gate is still over: tick p99 median 8.035.
- A profile with perf by source line then showed steer's overlap push at half the tick, ahead of all contact code (about 21%). It is not contact code and every battle pays it, so it became task/grid-holds-places (U-U7WIANQZXTZVJ2PO) on main, reviewed and merged as 81a8c88. b6e61d3 ports it here.
- Review (astra, two rounds of CHANGES NEEDED, then APPROVE WITH NITS at e54559a) showed that matching digests did not prove the cuts kept every hit: the per-battle search, the per-pose bound by box reach, and the ball tests in the struck frame could each, in a corner the benches never reach, drop or add a hit. 17b7d1f and e54559a make the hit set add97d2's by construction: the search and its gates are the rule's again, a pose bounds only what its balls can let on (`level(pos) + round`, beside the form's reach), and within 1 mm of a ball's edge, or for a piece under 1 cm, the rule's own test decides.
- Criterion 1: `bench:gate` (5 repeats) at e54559a gives consistent-1t p99 median **6.78 ms** (worst repeat 6.85), within 8, against 8.93 at add97d2; 2t 3.80, 4t 2.48. The cuts the review took back cost about 0.7 ms (6.04 at b6e61d3). Lines are in bench/results/gate.jsonl on the branch.
- Criterion 2: at every commit the crush (600 ticks) is 0x380a0ab9df84af0e and four_tiers (1800 ticks) 0xf38403d8a49a167a, on 1 and 4 threads, as at add97d2. net:hash (eight, 3600 ticks) at 17b7d1f is 0xec40a0ab0461ddb6 on 1 and 4 threads, as at add97d2. save:resume passes on 1 and 4 threads with the same save bytes as add97d2 (3583664).
- Criterion 3: strike-phase p50 and p99 were taken per cut on deb19, and gprof (c1) and perf by source line (8743339) before the grid change. Contact is now about 1.3 ms a tick on average: grid scan 6% of the tick, the ball loop 3%, meets 3.5%, stepping 2%, is_in 1.3%.
- Tried without gain and dropped: a second cull by round and body in first_touch, moving follow's early reject first, a circle test before the form lookups in first_touch, and a branch-free overlap push (+1 ms).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] learning: in the trial, is_in's prefilter is not conservative. 1 mm of slack changes the digests, so what a weapon is "in" depends on the prefilter. The design must make what is in a solid a property of the geometry alone.
- [x] learning: between builds of the same steer code, build layout alone moves steer by ±0.2–0.35 ms. Judge a change to another phase by that phase, and the whole tick only by the gate.
- [x] learning: a cheaper bound in contact code must be proven against the test it guards, not measured by digests. Three cuts kept every digest yet could change a hit in corners the benches never reach. Exact and cheap: test in the cheap frame with a margin, and let the rule's own test decide inside the margin and for degenerate pieces. The margin assumes metre-scale coordinates relative to the striker.
- [x] process: perf was blocked on both hosts until the owner installed it on deb19 (perf_event_paranoid 1). With it, a profile by source line found the real cost (steer) after hours of cutting contact code blind.

