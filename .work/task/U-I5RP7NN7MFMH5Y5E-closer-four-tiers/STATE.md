---
phase: execute
parent: U-YSXROH2DZUKYP4PQ
owner:
  - BR; agy lead
created: 2026-12-29
success_criteria:
  - content/battle/scenarios/four_tiers.json uses the owner-approved closer layout (column formation, counts 100/80/60/40 at y=130/150/170/190 and x=170/230, keeping seed 20261227 and field 400x320)
  - Cross-OS pomar check (linux/macos/windows --deny-warnings), pomar fmt --check ., ./toolchain/check-line-starts.sh, reuse lint, dp check, mise run check, check:traps, net:hash (1t==4t), save:resume, smoke, and mise run bench:trials all pass with updated four_tiers pace reported
---

# task/closer-four-tiers

## Purpose
Update `content/battle/scenarios/four_tiers.json` to the owner-approved closer layout (`four_close.json`: `column` formation, counts 100/80/60/40 at `y = 130/150/170/190`, `x = 170/230`) now that `U-QBTQAPJUCRXS7ZGC` (`task/weapon-lengths-enable`) has landed on `main`, and verify all tests and `bench:trials`.

## Scope
In:
- `content/battle/scenarios/four_tiers.json`: apply the closer layout approved by the owner on `drive-calls/2026-12-25j-weapon-lengths` (`closer-fights: yes`, *"Yes, once the rest is in"*), matching `gpc21:/scratch/agent1/horse-and-sword/scratch/weapon-lengths/content/Jx/scenarios/four_close.json`.
- Any test adjustments strictly required if a test hardcodes the old `four_tiers` group counts or starting offsets (verify `core/battle/sim_test.pmr`, `core/battle/content_test.pmr`, `core/net/serve_test.pmr`, `core/save/battle_test.pmr`, `client/scenario_test.pmr`).
- Full verification gates plus `mise run bench:trials` measurement reporting updated `four_tiers` battle pace and troop worth ratios.
Out:
- Other scenarios, unit stats/reaches/tuning, Step 8 mounted standard bearer sword + lean (separate task).

## Context & constraints
- Approved by owner on `drive-calls/2026-12-25j-weapon-lengths` (`closer-fights: yes`, *"Yes, once the rest is in"*).
- `U-QBTQAPJUCRXS7ZGC` (`task/weapon-lengths-enable`) merged onto `main` at `104412eb` and closed at `ed917474`.
- Reference layout: `gpc21:/scratch/agent1/horse-and-sword/scratch/weapon-lengths/content/Jx/scenarios/four_close.json`.


## Next
Branch `closer-four-tiers` off `main`, apply the approved closer `four_tiers.json` layout, run all verification gates and `mise run bench:trials`, send to independent `astra` review, then merge and close.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
