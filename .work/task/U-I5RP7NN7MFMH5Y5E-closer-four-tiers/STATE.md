---
phase: finalize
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
Finalized and verified on `main` (`c45f04ed`); ready to close.

## Evidence
- `content/battle/scenarios/four_tiers.json` updated in `a1739b4a` (merged `--no-ff` onto `main` at `c45f04ed`) to match owner-approved `/scratch/agent1/horse-and-sword/scratch/weapon-lengths/content/Jx/scenarios/four_close.json` byte-for-byte (`cmp -l` exit 0): `column` formation, counts `100/80/60/40` at `y = 130/150/170/190`, `x = 170/230`, `seed 20261227`, `field 400x320`.
- `mise-tasks/save/resume` updated with `--save-at 2900` for `four_tiers --bearer-falls --fell-at 0` because deeper `column` formations put center bearers into melee after `coop`'s default tick `2415` (`286/560` alive, `2` bearers fallen in a blow of their own, `1` avatar winding up, `1` blow in judge's hands, `undecided`, `300/300` ticks match & byte-identical `573310 B` final saves).
- All 13 branch gates passed on `a1739b4a` (logs under `gpc21:/scratch/agent1/horse-and-sword/scratch/U-I5RP7NN7MFMH5Y5E-closer-four-tiers/`): cross-OS `pomar check . --os linux|macos|windows --deny-warnings`, `pomar fmt --check .`, `./toolchain/check-line-starts.sh`, `reuse lint`, `dp check`, `mise run check` (`410/276/2/99/2/3/4` = 796 tests + Python unittest), `mise run check:traps` (`410/410`), `mise run net:hash` (`1t == 4t`, tick 3600 alive `3447`, hash `0x96d4ee2f53ebfc43`), `mise run save:resume` (`4/4` identical), `mise run smoke` (`smoke-resume` PASS, `0` misses `> 0.25 m`), and `mise run bench:trials` (`pace-four-tiers` digest `0xf2dab6a236e24bf9`: `72 s` [range `71..74 s`, 4/4 decided], `105` fallen at 20 s, `283` at 60 s, `21.7 %` of `33925` blows guard-stopped; worth ratios `159` retainers/levies, `161` levies/rabble, `170` guards/retainers; `pace-coop` `118 s`).
- Independent review (`astra`, Verification Pass 1, `01MB1GSPR2ZNRXR2YFHZZBX8Z1.7.md`): `APPROVE` (0 High, 0 Medium, 0 Low).
- Post-merge gates on `main` (`c45f04ed`, `gpc21:/scratch/agent1/horse-and-sword/scratch/m2-drive/post-merge-closer-four-tiers.log`) PASSED: cross-OS `pomar check` (`linux`/`macos`/`windows`), `pomar fmt --check .`, `./toolchain/check-line-starts.sh`, `reuse lint`, `dp check`, `mise run check`, and `mise run save:resume` (`4/4`, `16.38 s`).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
