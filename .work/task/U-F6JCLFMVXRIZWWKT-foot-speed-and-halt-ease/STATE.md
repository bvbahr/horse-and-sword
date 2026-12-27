---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agy lead
created: 2026-12-27
success_criteria:
  - Foot soldier max speeds are tuned down by approximately 50% in content while mounted speeds stay unchanged
  - Formation/slot arrival smoothly reduces speed over the last 3 m (content-configured) so a halting company eases into its target position without overshooting and sliding back
  - Effects on battle pace, steering/formation tests, net:hash, save:resume, and smoke are measured and reported
  - Owner has seen before-and-after halt clips (including with steps-back-at-a-halt's 2 m backing rule) on a dert sheet and judged the speed and halt feel
---

# task/foot-speed-and-halt-ease

## Purpose
Try lowering foot soldier speeds by ~50% and braking over the last 3 m so companies ease smoothly into their target position instead of overshooting and sliding back (owner feedback on drive-calls/2026-12-26e-steps-back, halt).

## Scope
In: tuning foot soldier speeds down by ~50% in content (`content/battle/units.json` and any related walk/march pacing in content), adding content-configured deceleration over the last 3 m into a formation/slot target position in `core/battle/sim.pmr` (and client prediction `core/net/predict.pmr` if affected), measuring battle/gate effects, and filming before/after halt clips (with `steps-back-at-a-halt`'s `gives_ground_m = 2.0`) for a dert sheet.
Out: mounted cavalry speeds, combat strike timing/reaches, and merging before the owner judges the clips.

## Context & constraints
- Requested by the owner on `drive-calls/2026-12-26e-steps-back` (2026-12-27, question `halt`): *"the soldiers are unnaturally eased back into the target position. let's try: 1) overall tuning down foot soldier speeds by approx 50% 2) let the soldiers decrease speed the last 3 meters and ease _into_ the target position"*.
- Current foot `max_speed` in `content/battle/units.json`: `rabble`/`spearman` 3.2 m/s, `swordsman`/`household_guard`/`swordsman_bare` 3.6 m/s (so ~50% reduction is ~1.6 and ~1.8 m/s — also check gait/stride scaling in `content/render/` and idle settle thresholds so animations look natural at half speed!).
- Pairs with `U-P7FA2GQGFM5AUHLE` (`task/steps-back-at-a-halt`, branch `steps-back-at-a-halt` `94545df`, `gives_ground_m = 2.0`).

## Next
Queued for an open M2 coder slot (after `shaft-left` / `s-contact-shapes` or alongside M2 priorities): build the ~50% foot speed + 3 m halt ease-in trial, run checks/measurements, and film before/after halt clips (including with `steps-back-at-a-halt`) for a fresh dert review sheet.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
