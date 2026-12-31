---
phase: execute
parent: U-52SSQNBTD6VKASUS
owner:
  - BR; agent2's lead
created: 2026-12-31
success_criteria:
  - 'With contact_hits on, the player''s screen meets one who falls on the move where the host has them: the 504 staged blows of the review all end as the host rules, and the breakages the review found unseen each fail a test'
  - 'With contact_hits on, the watching view (client/observer.pmr) runs the blows by contact: its fighters are hurt, blocked and stopped as the battle rules, and its tests pass with the switch on and off'
  - With contact_hits on, bench/battle counts hits, blocks and stops by the touch, so that its figures are the battle's own; the sums are held against the dead and the health lost
  - 'With contact_hits off nothing changes: the picture of a scripted scenario, the bench''s figures and net:hash are main''s'
  - mise run check, net:hash, save:resume, pomar check for linux, macos and windows, fmt, line starts, reuse, dp check and smoke pass; the frame gate stays within its limits
---

# task/contact-seen-and-counted

## Purpose
Before contact is switched on, everything that shows or counts a blow must go by the touch: the player's screen where people fall, the watching view, and the bench whose figures the owner is shown.

## Scope
In: the mend and the tests in `client/served.pmr` and `client/stops.pmr` that the slice's PLAN.md lists under "Known before Task 7"; `client/observer.pmr`; the counting in `bench/battle/{main,workload}.pmr`.
Out: turning `contact_hits` on; new signs on the screen; how soldiers pick their blows (`U-KITSXOCYJXDH3JOO`); the wire and the save.

## Context & constraints
- Second part of Task 7 of the slice's PLAN.md, split off so that it runs beside `U-KITSXOCYJXDH3JOO`.
- Branch `contact-seen-and-counted` from `client-non-guard-stops` (`727090d9`), which is sound and lands first, in `gpc21:/scratch/agent2/horse-and-sword/contact-seen-and-counted`.

## Next
Built (`c61de0f1`); main merged in as `e3885b68`. Every gate and the frame gate pass on it. A fresh reviewer looks at it. Then one fix round if needed, and it lands with `contact_hits` off.

## Evidence
By the coder on `c61de0f1` (scripts, logs and films in `gpc21:/scratch/agent2/horse-and-sword/U-AVSPG63QZWPSWJMM-coder1/`):
- The review's 504 staged blows at riders who fall all end as the host rules (500 before). Each breakage the slice's PLAN lists as unseen fails a test, 18 in all with the coder's own.
- `sim::resolve` writes what came of each soldier's blow in `w.came`, neither saved nor hashed; the watching view, the trials and `--workload` read it, and hits are held against the health lost and the dead by a test. The readout and the bench agree in every bucket of a filmed crush.
- Contact off: `render_gate_melee` 150 and `observe_2v2 --observe` 250 frames byte for byte the same, 207 lines of bench figures the same, main's net:hash at one thread and four.
- Contact on, filmed crush of 11 s, 72 a side: of 810 blows begun 481 start inside somebody, 112 are stopped by a comrade, 95 hit. The same duel takes a median of 55 s, off 21 s (40 trials each; the better one wins all).
- Not covered: one who falls in a tick no snapshot tells stands a tick longer on the player's screen (103 of 864 blows where every fall is staged so); a horse halted in one tick whose rider falls in the next (26 blows of a wider sweep).
- On `e3885b68`, with main merged in: all 13 gates pass, and the frame gate is within its limits (3.34 / 5.50, 5.64 / 8.91 and 5.74 / 9.24 ms at p50 / p99 in the tiered, follow and crush scenes; limits 16.67 / 33.30).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] decision: what came of a blow is told once, by `sim::resolve` in `w.came`, for whoever counts or shows it
- [ ] learning: `swing_started` is cleared for those who fall, so swings are counted before `resolve`
- [ ] backlog: the tick of a fall on the wire; a scene for the bench with a blow of the rear rank
