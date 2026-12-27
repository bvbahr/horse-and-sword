---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2026-12-27
success_criteria:
  - 'Battles run as before: the digests of crush and four_tiers on the shipped content match origin/main 5a32731 tick for tick on 1 and 4 threads, and mise run check passes'
  - On deb19 on 1 thread with the shipped content, the crush's steer phase at p50 is lower by more than 0.35 ms, the spread that build layout alone gives it
  - 'mise run bench:gate -- sim is within on every bench: the frame gates measure drawing, which this does not touch'
---

# task/grid-holds-places

## Purpose
Half of the crush's tick is steer pushing each agent off the bodies it overlaps. That scan visits every agent of nine cells and fetches each one's place and width from three arrays scattered by agent index, so it waits on memory. The contact-hits trial sits just over the 8 ms bar (D-BL4EQ7G7ZG3F3M3I) on 1 thread, and every battle pays this cost.

## Scope
In: keep what the scans read of each agent beside its index in the grid as the grid is built, and read it there: the overlap push first, then the enemy searches where that pays.
Out: changing the grid's cell size or order, or what any scan decides; the contact code (task/contact-hits-cost).

## Context & constraints
The grid is rebuilt each tick from the tick's starting places, which do not change until resolve swaps the buffers, so a copy taken then is what the scans read now. The scans' order decides ties and float sums, so it stays. A trial of the overlap push on the contact-hits-cost branch kept the digests and took steer50 from 3.79 to 2.84 ms on deb19.


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

## Evidence
- Commits 1f1ee62 (places kept in the grid), d2179d6 (only the cells that could hold a touching body), 55fe027 (slack for rounding on a wide field, after review).
- Criterion 1: the digests at each commit equal 5a32731's: crush 600 ticks 0xaea37ea91e5edb38 and four_tiers 1800 ticks 0xc8aecd9904b11ddb, on 1 and 4 threads (bench-battle, shipped content). `mise run check` passed on every commit (hook), with the new test_the_cells_walked_beside_an_agent_hold_every_body_that_touches_it.
- Criterion 2: deb19, 1 thread, crush, shipped content, three runs each. Steer p50 was 3.81–3.83 ms at base, 3.27–3.30 at 1f1ee62, 2.23–2.25 at d2179d6 and 2.27–2.28 at 55fe027. That is a 1.55 ms drop against the 0.35 ms bar. Tick p99 went from 5.57 to 3.50–3.57.
- Criterion 3: `mise run bench:gate -- sim` at 55fe027 is within on all six benches, results in bench/results/gate.jsonl. crush-1t p99 median 3.53 ms, crush-4t 1.40, coop-paced-1t 2.79, campaign-tick 3.02, campaign-eval 16.8 s, campaign-frame 0.15.
- Review: astra (gpt-6.3-astra, pi) found the 1 mm slack too small on a 100 km field (a counterexample at 82.5 km). Fixed in 55fe027 with a test that fails without the fix; the re-review approves.
- The same change on the contact-hits-cost branch (b6e61d3) keeps that trial's digests.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] learning: the sim's grid walks were bound by memory, not arithmetic. A branch-free overlap push cost +1 ms of steer, while reading places from beside the grid's items saved 0.5 ms, and skipping the cells no touching body can be in saved 1 ms more.
- [x] learning: a skip decided by float geometry against the grid's cells needs slack that grows with the coordinate, since fields go up to 100 km, where f32 steps are 8 mm apart.
- [x] backlog: the enemy searches (best_enemy_in, nearest_enemy_in, unshoved) walk the grid the same way. nearest_enemy_in is also called between ticks by face_at_foe, when the grid's copy is stale, so it would need its own path.

