---
phase: finalize
parent: U-YSXROH2DZUKYP4PQ
owner:
  - BR; agy lead
created: 2026-12-29
success_criteria:
  - client/{battle_view,poses,glide,pose,served,observer}.pmr plumb rider-vs-horse trunk_yaw (exact for local mounted player and observer; 0.0 default for remote agents, zero wire change), scale the lean limb by lean_share with outer R_y(trunk_yaw) rotation (including rot_y(trunk_yaw, scaled.shift)), normalize non-finite trunk_yaw (NaN/+Inf/-Inf) to 0.0, preserve the non-leaning fast path (L-5REH3S6WUC66HPSC), atomically reset Track state on rig switches (including fallen reuse), and enforce culling reach_of soundness (D-T35VGH4NM46SFMPL, bounding active lean-limb glide shifts <= 2*pose_shift_most and clearing trailing limb slots so drawn <= shift_most = 3*M unconditionally)
  - Combat landing pose exactness (first-observed unstopped and Stop(at=1.0) landings at wound == 1.0 leave 0 residual glide offset while early-stopped rebounds sync with arms and Stop(at=1.0) does not trigger spurious wind-up glides) and smooth rest_within_m idling fades hold without snap
  - Unit and proof tests in client/{poses,glide,pose,served,observer}_test.pmr verify lean_share/apply_lean rotation + non-finite yaw safety, same-origin client-vs-forms agreement <= 5.0 mm on non-leaning poses plus explicitly labelled pivot-relative full-lean agreement <= 5.0 mm (asserting explicit horse_standard 84.5 mm seat-lever offset and per-struck-form non-leaning swept-contact targets without forbidding leaning rigs in shipped content), world-space rearing + full lean trunk orientation <= 1.0 deg (both yaw signs, cp=1.0 and cp=0.78, zero double-pitching, unrotated banner), live-to-corpse death continuity <= 5.0 mm mid-lean, rig-switch culling soundness (with accurate tolerance print in pose_test.pmr), and combat-landing yaw-jump exactness
  - Zero content/ or core/ edits; mise run check, cross-OS pomar check --deny-warnings, fmt, check-line-starts, reuse lint, dp check, bit-identical mise run net:hash, and mise run save:resume all pass
---

# task/rig-lean-pose-and-wiring

## Purpose
Add pure `client/` mounted `trunk_yaw` plumbing, scaled rig-lean posing with outer `R_y(trunk_yaw)`, atomic `Track.rig` resets, unconditionally bounded lean-limb glide shifts, exact combat landing clearance, and full geometric/rearing/culling/death proofs on top of `U-4PX45GLCMIPB7ZS5` (`task/rig-lean-schema-and-forms`), with zero `content/` or wire edits.

## Scope
In: `client/{battle_view,poses,glide,pose,served,observer,stub}.pmr` and client unit/proof tests (`client/{poses,glide,pose,served,observer,blood,camera,scenario,stops,tier_hold}_test.pmr`).
Out: discrete rest-state `trunk_yaw` jump detection / smoothing (`U-QXY6QBTMGTFNAXWR`, `task/rig-lean-rest-yaw-glide`); `core/` schema/forms & `dev/fit_arms` (`U-4PX45GLCMIPB7ZS5`); any edits under `content/` (Task B `task/mounted-bearer-sword`); net snapshot wire replication of remote mounted `trunk_yaw` (0.0 default here); 2-DOF horse-heading + rider-yaw `forms.pmr`/`contact.pmr` origin alignment (`5m` `slice/s-contact-hits`).

## Context & constraints
- Narrowed under `Reviews end` after `astra` Verification Pass 1 on `e2b7c1e8` (`rig-lean-client-posing`) verified `0H/0M` across all posing, wiring, `Track.rig` reset, landing exactness, rearing, death continuity, culling, and content-proof paths, leaving only 1 Medium in the discrete rest-yaw jump threshold heuristic (`client/glide.pmr:146-147`), which split cleanly into `U-QXY6QBTMGTFNAXWR` (`task/rig-lean-rest-yaw-glide`).
- Reference branch `rig-lean-client-posing` (`e2b7c1e8`) holds the verified implementation for every file in scope; this task drops `yaw_jumped` (leaving discrete rest-yaw smoothing to `U-QXY6QBTMGTFNAXWR`) and fixes the `pose_test.pmr:4657,4662` tolerance print nit.
- Design report: `/scratch/agent1/horse-and-sword/scratch/mounted-bearer-sword-plan/REPORT.md`.
- `L-5REH3S6WUC66HPSC`, `D-T35VGH4NM46SFMPL`, `D-ENMXGY6ZVKDLQPSP`, `D-IXVTAKKSGLMVXCRF`.

## Next
Finalize and close `U-J7OXDCCCCLESUOEM`.

## Evidence
- Commit `4cd4e866` (`17 files changed, 2797 insertions(+), 118 deletions(-)`, `0` files outside `client/`), merged `--no-ff` onto `main` at `c660f483`, independently reviewed by `astra` (`%240`, Round 1 `APPROVE`: `0 High, 0 Medium, 0 Low`, Criteria 1–4 PASS).
- Criterion 1 (`client/{battle_view,poses,glide,pose,served,observer}.pmr`): mounted `trunk_yaw` plumbed (exact local player & observer, `0.0` remote default, zero wire change), `lean_share` + outer `R_y(trunk_yaw)` + non-finite yaw normalization + non-leaning fast path verified (`poses_test.pmr` `10/10`), atomic `Track.rig` resets and `<= 2*pose_shift_most` / `<= 3M` culling bounds verified (`glide_test.pmr` `9/9`, `pose_test.pmr` `32/32`).
- Criterion 2 (combat landing exactness & smooth idle fades): `0.0` landing spin error, `0.0` stopped-glide sync diff, and `0.0 m / 0.0 deg` rendered landing error across all 12 first-observed and `Stop(at=1.0)` landing cases (`proofs.log`).
- Criterion 3 (unit & geometric proofs across `76/76` passing tests in `client/{poses,glide,pose,served,observer}_test.pmr`, stamped `/scratch/agent1/horse-and-sword/scratch/U-J7OXDCCCCLESUOEM-narrow/proofs.log`): same-origin worst `0.004782 mm (<= 5.0 mm)`, pivot-relative full-lean worst `0.004272 mm (<= 5.0 mm)`, analytic `horse_standard` seat-lever `84.52377 mm` (`err 0.002705 mm <= 1.0 mm`), rearing+lean `world_rot_err <= 0.7731 deg (<= 1.0 deg)` with `0.0 mm` banner drift, death continuity `0.000733 mm (<= 5.0 mm)`, and rig-switch culling tolerance print aligned to `0.001 m`.
- Criterion 4 (post-merge full gates on `c660f483` under `pomar 0.2.0`, log `/scratch/agent1/horse-and-sword/scratch/U-J7OXDCCCCLESUOEM-narrow/post-merge-gates.log`): cross-OS `pomar check --deny-warnings` (`linux`, `macos`, `windows`), `dp check` (`ok`), `reuse lint`, `mise run check` (`390.38s`), `mise run net:hash` (`20.73s`, bit-identical `0x34a5b8fbf1cdd8de` 1t==4t, matching pre-merge `PARITY=IDENTICAL`), and `mise run save:resume` (`33.70s`, 4/4 runs byte-identical) all PASS (`POST_MERGE_GATES=PASS`).

## Harvest
- [x] backlog: Mounted 2-DOF contact origin alignment folded directly into `slice/s-contact-hits` (`U-52SSQNBTD6VKASUS`) Task 1 (`task/contact-2dof-and-bounds`, opening immediately next)
- [x] learning: `L-KEFZSXVO7XHA4C24` — atomic `Track.rig` resets across standing/fallen paths and preserving live `glide.trunk_yaw` in `stand_again`
- [x] learning: `L-IOH6YNNXQ5FSF6SQ` — frame-aligned `rotate_y` on continuation frames plus unconditional `2 * pose_shift_most` shift clamping and trailing limb slot clearing
- [x] learning: `L-MPZPNUKGC24QEBN7` — `fight_poses::stopped_s` returns `some(0.0)` on exact `Stop(at=1.0)` landings (`since_s > 0.0` check required)
